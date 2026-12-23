import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { webcrypto } from "node:crypto";
import { runInNewContext } from "node:vm";
import { test } from "node:test";

const source = readFileSync(new URL("../worker/index.js", import.meta.url), "utf8")
  .replace(/^import \{ EmailMessage \} from "cloudflare:email";\r?\n/m, "")
  .replace("export default {", "const worker = {");

function setup() {
  const values = new Map();
  const sent = [];
  const notifications = [];
  const context = {
    crypto: webcrypto, TextEncoder, TextDecoder, URL, URLSearchParams, Request, Response,
    btoa, atob, console,
    EmailMessage: class { constructor(from, to, body) { Object.assign(this, { from, to, body }); } },
    fetch: async (url, options) => {
      sent.push({ url, body: JSON.parse(options.body) });
      return new Response("{}", { status: 200 });
    },
  };
  runInNewContext(source + "\nglobalThis.api = { requestEnquiryConfirmation, confirmEnquiry };", context);
  const env = {
    CONTACT_KV: {
      get: async (key, type) => {
        const value = values.get(key);
        return value == null ? null : type === "json" ? JSON.parse(value) : value;
      },
      put: async (key, value) => { values.set(key, value); },
    },
    BREVO_API_KEY: "test", VERIFY_FROM: "test@example.com",
    ENQUIRY_FROM: "website@example.com", ENQUIRY_TO: "owner@example.com",
    ENQUIRY_EMAIL: { send: async (msg) => notifications.push(msg) },
  };
  return { api: context.api, env, values, sent, notifications };
}

test("confirmation needs a deliberate POST and updates the stored status", async () => {
  const { api, env, values, sent, notifications } = setup();
  const record = { reference: "SD-20261223-ABC123", name: "Test", email: "test@example.com",
    website: "https://example.com", received_at: new Date().toISOString() };
  await api.requestEnquiryConfirmation(env, record);
  const token = sent[0].body.textContent.match(/token=([a-f0-9]{64})/)[1];
  const url = "https://sreejithdigital.com/api/enquiry/confirm";
  assert.equal((await api.confirmEnquiry(new Request(url + "?token=" + token), env)).status, 200);
  const leadKey = [...values.keys()].find((key) => key.startsWith("lead:"));
  assert.equal(JSON.parse(values.get(leadKey)).status, "New");
  await api.confirmEnquiry(new Request(url, { method: "POST", body: new URLSearchParams({ token }) }), env);
  assert.equal(JSON.parse(values.get(leadKey)).status, "Verified");
  assert.equal(notifications.length, 1);
  await api.confirmEnquiry(new Request(url, { method: "POST", body: new URLSearchParams({ token }) }), env);
  assert.equal(notifications.length, 1);
  await api.requestEnquiryConfirmation(env, record);
  assert.equal(sent.length, 1);
});

test("invalid tokens cannot verify a lead", async () => {
  const { api, env, notifications } = setup();
  const response = await api.confirmEnquiry(new Request("https://sreejithdigital.com/api/enquiry/confirm",
    { method: "POST", body: "token=invalid" }), env);
  assert.equal(response.status, 400);
  assert.equal(notifications.length, 0);
});
