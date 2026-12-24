import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { webcrypto } from "node:crypto";
import { runInNewContext } from "node:vm";
import { test } from "node:test";

const source = readFileSync(new URL("../worker/index.js", import.meta.url), "utf8")
  .replace(/^import \{ EmailMessage \} from "cloudflare:email";\r?\n/m, "")
  .replace("export default {", "const worker = {");

function setup(overrides = {}, brevoOk = true) {
  const store = new Map();
  const owner = [];
  const brevo = [];
  const context = {
    crypto: webcrypto, TextEncoder, TextDecoder, URL, URLSearchParams, Request, Response, btoa, atob, console: { log() {}, error() {}, warn() {} },
    EmailMessage: class { constructor(from, to, raw) { Object.assign(this, { from, to, raw }); } },
    fetch: async (url, options) => {
      if (String(url).includes("brevo")) { brevo.push(JSON.parse(options.body)); return new Response("{}", { status: brevoOk ? 201 : 500 }); }
      return new Response("{}", { status: 200 });
    },
  };
  runInNewContext(source + "\nglobalThis.worker = worker;", context);
  const env = {
    CONTACT_KV: {
      get: async (k, type) => { const v = store.get(k); return v == null ? null : type === "json" ? JSON.parse(v) : v; },
      put: async (k, v) => { store.set(k, v); },
      list: async ({ prefix }) => ({ keys: [...store.keys()].filter((n) => n.startsWith(prefix)).map((name) => ({ name })), list_complete: true }),
    },
    BREVO_API_KEY: "k", VERIFY_FROM: "hello@example.com", VERIFY_SECRET: "s",
    ENQUIRY_FROM: "website@example.com", ENQUIRY_TO: "owner@example.com",
    ENQUIRY_EMAIL: { send: async (m) => owner.push(Buffer.from(m.raw.split("\r\n\r\n")[1].replace(/\r\n/g, ""), "base64").toString() + "\n" + m.raw.split("\r\n\r\n")[0]) },
    ...overrides,
  };
  const call = (path, body, method = "POST", headers = {}) => context.worker.fetch(new Request(`https://sreejithdigital.com${path}`, {
    method, headers: { "content-type": "application/json", "CF-Connecting-IP": "203.0.113.5", ...headers }, body: method === "GET" ? undefined : JSON.stringify(body),
  }), env, { waitUntil() {} });
  return { env, call, owner, brevo, store, worker: context.worker, pending: [] };
}

const enquiry = (extra = {}) => ({
  name: "Asha Nair", email: "asha@example.org", website: "https://example.org", message: "I want help with local SEO for my clinic in Kochi.",
  consent: "yes", started_at: String(Date.now() - 60000), reference: "SD-20261224-ABC123", ...extra,
});

async function submit(t, extra) {
  const res = await t.call("/api/enquiry", enquiry(extra));
  return res.json();
}

test("a normal enquiry is held, not emailed to the owner, until verified", async () => {
  const t = setup();
  const out = await submit(t);
  assert.equal(out.verify, true);
  assert.deepEqual(out.methods, ["email"]);
  assert.equal(t.owner.length, 0);
  assert.equal(t.brevo.length, 0);
});

test("email code: wrong code fails, right code delivers once, marked verified", async () => {
  const t = setup();
  const { reference } = await submit(t);
  const sent = await (await t.call("/api/enquiry/send-code", { reference, method: "email" })).json();
  assert.equal(sent.sent, true);
  const code = t.brevo[0].subject.slice(0, 6);
  assert.ok(!t.brevo[0].textContent.includes("http"), "mail has no link");
  const bad = await t.call("/api/enquiry/verify", { reference, method: "email", code: code === "123456" ? "654321" : "123456" });
  assert.equal(bad.status, 400);
  const good = await (await t.call("/api/enquiry/verify", { reference, method: "email", code })).json();
  assert.equal(good.delivered, true);
  assert.equal(t.owner.length, 1);
  assert.match(t.owner[0], /\[Verified email\]|Verified%20email|Verification: email code/);
  const again = await t.call("/api/enquiry/verify", { reference, method: "email", code });
  assert.equal(again.status, 404);
});

test("five wrong tries lock the code", async () => {
  const t = setup();
  const { reference } = await submit(t);
  await t.call("/api/enquiry/send-code", { reference, method: "email" });
  for (let i = 0; i < 5; i++) await t.call("/api/enquiry/verify", { reference, method: "email", code: "000000" });
  const res = await t.call("/api/enquiry/verify", { reference, method: "email", code: t.brevo[0].subject.slice(0, 6) });
  assert.equal(res.status, 429);
  assert.equal(t.owner.length, 0);
});

test("email service down: enquiry still reaches the owner, marked not verified, not counted as a lead", async () => {
  const t = setup({}, false);
  const { reference } = await submit(t);
  const out = await (await t.call("/api/enquiry/send-code", { reference, method: "email" })).json();
  assert.equal(out.fallback, true);
  assert.equal(t.owner.length, 1);
  assert.match(t.owner[0], /NOT verified/);
});

test("daily email cap reached: delivered as not verified", async () => {
  const t = setup({ ENQUIRY_EMAIL_DAILY_CAP: "1" });
  const a = await submit(t);
  await t.call("/api/enquiry/send-code", { reference: a.reference, method: "email" });
  const b = await submit(t, { reference: "SD-20261224-ZZZ999", email: "other@example.org" });
  const out = await (await t.call("/api/enquiry/send-code", { reference: b.reference, method: "email" })).json();
  assert.equal(out.fallback, true);
});

test("one address cannot be mailed from different enquiries: the second is held for the digest", async () => {
  const t = setup();
  const a = await submit(t);
  await t.call("/api/enquiry/send-code", { reference: a.reference, method: "email" });
  const b = await submit(t, { reference: "SD-20261224-ZZZ999", name: "Someone Else" });
  const res = await t.call("/api/enquiry/send-code", { reference: b.reference, method: "email" });
  assert.equal(res.status, 403);
  assert.equal(t.brevo.length, 1);
});

test("resend has a gap and a cap", async () => {
  const t = setup();
  const { reference } = await submit(t);
  await t.call("/api/enquiry/send-code", { reference, method: "email" });
  const soon = await t.call("/api/enquiry/send-code", { reference, method: "email" });
  assert.equal(soon.status, 429);
});

test("SMS option is hidden until Firebase is configured, and limited by country", async () => {
  const off = setup();
  assert.equal((await (await off.call("/api/enquiry/options", null, "GET")).json()).sms, false);
  const on = setup({ FIREBASE_PROJECT_ID: "p", FIREBASE_API_KEY: "a", FIREBASE_AUTH_DOMAIN: "p.firebaseapp.com", FIREBASE_APP_ID: "i", SMS_COUNTRIES: "91,971" });
  assert.equal((await (await on.call("/api/enquiry/options", null, "GET")).json()).sms, true);
  const india = await submit(on, { phone: "94471 23456" });
  assert.deepEqual(india.methods, ["email", "sms"]);
  const us = await submit(on, { reference: "SD-20261224-USA111", email: "u@example.org", phone: "+1 415 555 0132" });
  assert.deepEqual(us.methods, ["email"]);
});

test("SMS limits per number, per network and per day", async () => {
  const mk = async (env) => {
    const t = setup({ FIREBASE_PROJECT_ID: "p", FIREBASE_API_KEY: "a", FIREBASE_AUTH_DOMAIN: "d", FIREBASE_APP_ID: "i", ...env });
    const refs = [];
    for (let i = 0; i < 3; i++) {
      const r = await submit(t, { reference: `SD-20261224-AAA00${i}`, email: `u${i}@example.org`, phone: "9447123456" });
      refs.push(r.reference);
    }
    return { t, refs };
  };
  const { t, refs } = await mk({ SMS_PER_NUMBER_DAY: "2", SMS_PER_NETWORK_DAY: "50", SMS_DAILY_CAP: "50" });
  const codes = [];
  for (const ref of refs) codes.push((await t.call("/api/enquiry/send-code", { reference: ref, method: "sms" })).status);
  assert.deepEqual(codes, [200, 200, 429]);
  const net = await mk({ SMS_PER_NUMBER_DAY: "50", SMS_PER_NETWORK_DAY: "1", SMS_DAILY_CAP: "50" });
  assert.equal((await net.t.call("/api/enquiry/send-code", { reference: net.refs[0], method: "sms" })).status, 200);
  assert.equal((await net.t.call("/api/enquiry/send-code", { reference: net.refs[1], method: "sms" })).status, 429);
  const day = await mk({ SMS_PER_NUMBER_DAY: "50", SMS_PER_NETWORK_DAY: "50", SMS_DAILY_CAP: "1" });
  assert.equal((await day.t.call("/api/enquiry/send-code", { reference: day.refs[0], method: "sms" })).status, 200);
  assert.equal((await day.t.call("/api/enquiry/send-code", { reference: day.refs[1], method: "sms" })).status, 429);
});

test("a forged Firebase token is refused", async () => {
  const t = setup({ FIREBASE_PROJECT_ID: "p", FIREBASE_API_KEY: "a", FIREBASE_AUTH_DOMAIN: "d", FIREBASE_APP_ID: "i" });
  const { reference } = await submit(t, { phone: "9447123456" });
  const fake = (o) => Buffer.from(JSON.stringify(o)).toString("base64url");
  const token = `${fake({ alg: "RS256", kid: "x" })}.${fake({ aud: "p", phone_number: "+919447123456" })}.sig`;
  const res = await t.call("/api/enquiry/verify", { reference, method: "sms", id_token: token });
  assert.notEqual(res.status, 200);
  assert.equal(t.owner.length, 0);
});

test("unverified enquiries are summarised once, only when there are any", async () => {
  const t = setup();
  const runDigest = () => t.worker.scheduled({}, t.env, { waitUntil: (p) => t.pending.push(p) }).then(() => Promise.all(t.pending));
  await runDigest();
  assert.equal(t.owner.length, 0, "nothing waiting, no email");
  await t.call("/api/enquiry", enquiry());
  await runDigest();
  assert.equal(t.owner.length, 0, "too recent: still has time to enter the code");
  for (const [k, v] of t.store) if (k.startsWith("enqv:pending:")) { const e = JSON.parse(v); e.created -= 3 * 3600 * 1000; t.store.set(k, JSON.stringify(e)); }
  await runDigest();
  assert.equal(t.owner.length, 1);
  assert.match(t.owner[0], /never confirmed/);
  assert.match(t.owner[0], /asha@example.org/);
  await runDigest();
  assert.equal(t.owner.length, 1, "each enquiry is listed once");
});
