import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { test } from "node:test";
import { runInNewContext } from "node:vm";

const siteScript = readFileSync(new URL("../public/assets/js/main.js", import.meta.url), "utf8");
const workerScript = readFileSync(new URL("../worker/index.js", import.meta.url), "utf8")
  .replace(/^import \{ EmailMessage \} from "cloudflare:email";\r?\n/m, "")
  .replace("export default {", "const worker = {") + "\nglobalThis.worker = worker;\n";
const reference = "SD-20261202-ABC123";

function page({ analytics = null, ads = null, confirmed = false, ref = reference, previousSession = [], failLocalWrite = false, formValues = [], firstPartyTags = undefined } = {}) {
  const local = new Map();
  const session = new Map(previousSession);
  if (analytics !== null) local.set("sd-analytics-consent", analytics);
  if (ads !== null) local.set("sd-advertising-consent", ads);
  if (confirmed) session.set("sd-last-enquiry", ref);
  const listeners = new Map();
  const formListeners = new Map();
  const windowListeners = new Map();
  const formFields = {
    name: { name: "name", type: "text", value: "" },
    email: { name: "email", type: "email", value: "" },
    message: { name: "message", type: "textarea", value: "" },
    company_url: { name: "company_url", type: "text", value: "" },
  };
  const scripts = [];
  const analyticsCheckbox = { checked: false };
  const adsCheckbox = { checked: false };
  const strong = { textContent: "" };
  class HTMLFormElement {}
  class HTMLInputElement {}
  const banner = {
    hidden: true,
    querySelector(selector) {
      if (selector === "[data-consent-analytics]") return analyticsCheckbox;
      if (selector === "[data-consent-ads]") return adsCheckbox;
      return null;
    },
  };
  const submitButton = { disabled: false };
  const formStatus = { textContent: "", dataset: {}, removeAttribute() {} };
  const requests = [];
  class EnquiryData extends Map {
    constructor() {
      super(Object.entries(formFields).map(([name, field]) => [name, field.value]));
    }
  }
  const fetch = async (url, { body }) => {
    const payload = JSON.parse(body);
    requests.push(payload);
    return { ok: true, status: 200, json: async () => ({ ok: true, delivered: true, reference: payload.reference }) };
  };
  const enquiryForm = Object.assign(Object.create(HTMLFormElement.prototype), {
    dataset: {},
    elements: { namedItem: (name) => formFields[name] || null },
    addEventListener(name, fn) {
      const group = formListeners.get(name) || [];
      group.push(fn);
      formListeners.set(name, group);
    },
    reportValidity: () => true,
    getAttribute: (name) => name === "action" ? "/api/enquiry" : null,
    querySelector(selector) {
      if (selector === '[name="form_location"]') return { value: "contact" };
      if (selector === 'button[type="submit"]') return submitButton;
      if (selector === "[data-form-status]") return formStatus;
      return null;
    },
    querySelectorAll: () => formValues,
  });
  const refHolder = { hidden: true, querySelector: () => strong };
  class Element {
    constructor(attribute) { this.attribute = attribute; }
    closest(selector) { return selector.includes(this.attribute) ? this : null; }
    hasAttribute(attribute) { return attribute === this.attribute; }
  }
  const document = {
    body: { classList: { toggle() {} } },
    head: { appendChild(script) { scripts.push(script); } },
    createElement: () => ({}),
    querySelector(selector) {
      if (selector === "[data-consent-banner]") return banner;
      if (selector === "[data-enquiry-ref]") return refHolder;
      return null;
    },
    querySelectorAll: (selector) => selector === "[data-enquiry-form]" ? [enquiryForm] : [],
    addEventListener(name, fn) {
      const group = listeners.get(name) || [];
      group.push(fn);
      listeners.set(name, group);
    },
  };
  const window = {
    SD_ANALYTICS: { gtm: "GTM-K4MJL3SM", ga4: "", clarity: "" },
    google_tags_first_party: firstPartyTags,
    localStorage: { getItem: (key) => local.get(key) ?? null, setItem: (key, value) => { if (failLocalWrite) throw new Error("storage full"); local.set(key, value); } },
    sessionStorage: { getItem: (key) => session.get(key) ?? null, setItem: (key, value) => session.set(key, value), removeItem: (key) => session.delete(key) },
    location: { search: `?ref=${ref}`, pathname: "/thank-you/", origin: "https://sreejithdigital.com", href: "https://sreejithdigital.com/thank-you/", reload() { window.reloads++; } },
    reloads: 0,
    addEventListener(name, fn) {
      const group = windowListeners.get(name) || [];
      group.push(fn);
      windowListeners.set(name, group);
    },
    removeEventListener() {},
    setTimeout: () => 1,
    clearTimeout() {},
    matchMedia: () => ({ matches: false }),
    innerWidth: 1280,
    scrollY: 0,
  };
  runInNewContext(siteScript, { window, document, Element, HTMLFormElement, HTMLInputElement, URLSearchParams, URL, Date, Math, Set, FormData: EnquiryData, fetch });
  const click = (attribute) => {
    for (const fn of listeners.get("click") || []) fn({ target: new Element(attribute) });
  };
  const leads = () => (window.dataLayer || []).filter((item) => item.event === "generate_lead");
  const adsLeads = () => (window.dataLayer || []).filter((item) => item.event === "ads_generate_lead");
  const defaults = () => (window.dataLayer || []).filter((item) => item[0] === "consent" && item[1] === "default");
  const fire = (name, event) => { for (const fn of listeners.get(name) || []) fn(event); };
  const events = (name) => (window.dataLayer || []).filter((item) => item.event === name);
  const fireForm = (name, event) => { for (const fn of formListeners.get(name) || []) fn(event); };
  const fireWindow = (name, event) => { for (const fn of windowListeners.get(name) || []) fn(event); };
  const tagScripts = () => scripts.filter((script) => !String(script.src || "").includes("web-vitals"));
  const submit = () => formListeners.get("submit")[0]({ preventDefault() {} });
  return { fire, fireForm, fireWindow, formFields, submit, submitButton, formStatus, requests, tagScripts, events, window, local, session, scripts, banner, analyticsCheckbox, adsCheckbox, strong, click, leads, adsLeads, defaults };
}

test("no optional consent loads GTM denied and sends only one anonymous lead ping", () => {
  const current = page({ confirmed: true });
  assert.equal(current.tagScripts().length, 1);
  assert.match(current.scripts[0].src, /gtm\.js\?id=GTM-K4MJL3SM/);
  const consent = current.defaults()[0][2];
  assert.equal(consent.analytics_storage, "denied");
  assert.equal(consent.ad_storage, "denied");
  assert.equal(consent.ad_user_data, "denied");
  assert.equal(consent.ad_personalization, "denied");
  const redaction = current.window.dataLayer.find((item) => item[0] === "set" && item[1] === "ads_data_redaction");
  assert.equal(redaction[2], true);
  // GA4 gets one cookieless generate_lead, never the enquiry reference.
  assert.equal(current.leads().length, 1);
  assert.equal(current.leads()[0].reference, undefined);
  assert.equal(current.adsLeads().length, 0);
  assert.equal(current.strong.textContent, reference);
  current.click("data-consent-reject");
  assert.equal(current.window.reloads, 0);
  assert.equal(current.tagScripts().length, 1);
  assert.equal(current.leads().length, 1);
  assert.equal(current.adsLeads().length, 0);
  const next = page({ analytics: "denied", ads: "denied", previousSession: current.session });
  assert.equal(next.leads().length, 0);
});

test("ad only choice updates consent, refreshes and records one confirmed Ads lead", () => {
  const current = page({ confirmed: true });
  current.adsCheckbox.checked = true;
  current.click("data-consent-save");
  const update = current.window.dataLayer.find((item) => item[0] === "consent" && item[1] === "update");
  assert.equal(update[2].analytics_storage, "denied");
  assert.equal(update[2].ad_storage, "granted");
  assert.equal(current.window.reloads, 1);
  assert.equal(current.adsLeads().length, 0);
  const next = page({ analytics: "denied", ads: "granted", previousSession: current.session });
  assert.equal(next.defaults()[0][2].analytics_storage, "denied");
  assert.equal(next.defaults()[0][2].ad_storage, "granted");
  assert.equal(next.defaults()[0][2].ad_user_data, "granted");
  assert.equal(next.defaults()[0][2].ad_personalization, "denied");
  assert.equal(next.leads().length, 0);
  assert.equal(next.adsLeads().length, 1);
  assert.equal(next.adsLeads()[0].reference, reference);
  next.click("data-consent-save");
  assert.equal(next.adsLeads().length, 1);
});

test("granting Ads after analytics preserves an unfinished enquiry and records only the new event", () => {
  const first = page({
    analytics: "granted", ads: "denied", confirmed: true,
    formValues: [
      { name: "name", type: "text", value: "Buyer Name" },
      { name: "email", type: "email", value: "buyer@example.com" },
      { name: "company_url", type: "hidden", value: "" },
    ],
  });
  assert.equal(first.leads().length, 1);
  assert.equal(first.adsLeads().length, 0);
  first.analyticsCheckbox.checked = true;
  first.adsCheckbox.checked = true;
  first.click("data-consent-save");
  assert.equal(first.window.reloads, 1);
  const saved = JSON.parse(first.session.get("sd-pending-form-state"));
  assert.deepEqual(saved.forms[0].map((field) => field.name), ["name", "email"]);
  const restoredFields = [
    { name: "name", type: "text", value: "" },
    { name: "email", type: "email", value: "" },
    { name: "company_url", type: "hidden", value: "" },
  ];
  const next = page({ analytics: "granted", ads: "granted", previousSession: first.session, formValues: restoredFields });
  assert.deepEqual(restoredFields.map((field) => field.value), ["Buyer Name", "buyer@example.com", ""]);
  assert.equal(next.session.has("sd-pending-form-state"), false);
  assert.equal(next.leads().length, 0);
  assert.equal(next.adsLeads().length, 1);
});

test("granting analytics after Ads records only the newly permitted event", () => {
  const first = page({ analytics: "denied", ads: "granted", confirmed: true });
  assert.equal(first.adsLeads().length, 1);
  // The cookieless GA4 ping already counted this enquiry, without its reference.
  assert.equal(first.leads().length, 1);
  assert.equal(first.leads()[0].reference, undefined);
  first.analyticsCheckbox.checked = true;
  first.adsCheckbox.checked = true;
  first.click("data-consent-save");
  assert.equal(first.window.reloads, 1);
  const next = page({ analytics: "granted", ads: "granted", previousSession: first.session });
  assert.equal(next.leads().length, 0);
  assert.equal(next.adsLeads().length, 0);
});

test("both choices emit one reference per destination across reloads", () => {
  const first = page({ analytics: "granted", ads: "granted", confirmed: true });
  assert.equal(first.leads().length, 1);
  assert.equal(first.adsLeads().length, 1);
  assert.equal(first.leads()[0].reference, reference);
  assert.equal(first.adsLeads()[0].reference, reference);
  const next = page({ analytics: "granted", ads: "granted", previousSession: first.session });
  assert.equal(next.leads().length, 0);
  assert.equal(next.adsLeads().length, 0);
});

test("a forged thank-you URL cannot emit a lead", () => {
  const current = page({ analytics: "granted", ads: "denied" });
  assert.equal(current.tagScripts().length, 1);
  assert.equal(current.leads().length, 0);
});

test("analytics only choice does not grant advertising signals", () => {
  const current = page({ analytics: "granted", ads: "denied", confirmed: true });
  assert.equal(current.defaults()[0][2].analytics_storage, "granted");
  assert.equal(current.defaults()[0][2].ad_storage, "denied");
  assert.equal(current.leads().length, 1);
});

test("rejecting a previous grant refreshes into a page with every signal denied", () => {
  const current = page({ analytics: "granted", ads: "denied" });
  assert.equal(current.tagScripts().length, 1);
  current.click("data-consent-reject");
  assert.equal(current.window.reloads, 1);
  assert.equal(current.local.get("sd-analytics-consent"), "denied");
  const refreshed = page({
    analytics: current.local.get("sd-analytics-consent"),
    ads: current.local.get("sd-advertising-consent"),
  });
  assert.equal(refreshed.tagScripts().length, 1);
  assert.equal(refreshed.defaults()[0][2].analytics_storage, "denied");
  assert.equal(refreshed.defaults()[0][2].ad_storage, "denied");
  assert.equal(refreshed.leads().length, 0);
});

test("revocation survives local storage write failure in the current tab", () => {
  const current = page({ analytics: "granted", ads: "granted", failLocalWrite: true });
  current.click("data-consent-reject");
  assert.equal(current.window.reloads, 1);
  const refreshed = page({ analytics: "granted", ads: "granted", previousSession: current.session });
  assert.equal(refreshed.defaults()[0][2].analytics_storage, "denied");
  assert.equal(refreshed.defaults()[0][2].ad_storage, "denied");
  assert.equal(refreshed.events("cta_click").length, 0);
});

test("Worker confirms delivery only for an emailed enquiry, not its bot decoy", async () => {
  const context = { Request, Response, URL, TextEncoder, Uint8Array, crypto: globalThis.crypto, btoa, atob, EmailMessage: class {} };
  runInNewContext(workerScript, context);
  let sent = 0;
  const env = {
    ENQUIRY_EMAIL: { async send() { sent++; } },
    ENQUIRY_TO: "owner@example.com",
    ENQUIRY_FROM: "site@example.com",
  };
  const submit = async (extra = {}) => {
    const body = {
      name: "Example Buyer", email: "buyer@example.com", consent: "yes",
      started_at: Date.now() - 5000, reference, offer: "SEO review",
      message: "Please review our company website", ...extra,
    };
    const request = new Request("https://sreejithdigital.com/api/enquiry", {
      method: "POST", headers: { "Content-Type": "application/json", Accept: "application/json" },
      body: JSON.stringify(body),
    });
    return context.worker.fetch(request, env, {});
  };
  const dropped = await submit({ company_url: "https://spam.example" });
  const droppedBody = await dropped.json();
  assert.equal(droppedBody.ok, true);
  assert.equal(droppedBody.delivered, undefined);
  // Browser autofill can fill the hidden field for a real person, so a bare
  // filled field is emailed as "[Possible spam]" (never a lead), not dropped.
  assert.equal(sent, 1);
  sent = 0;
  const delivered = await submit();
  const deliveredBody = await delivered.json();
  assert.equal(deliveredBody.delivered, true);
  assert.equal(deliveredBody.reference, reference);
  assert.equal(sent, 1);
});

test("the search words reach the enquiry email, and leaving them blank never changes the spam result", async () => {
  const messages = [];
  const context = { Request, Response, URL, TextEncoder, Uint8Array, crypto: globalThis.crypto, btoa, atob, EmailMessage: class { constructor(from, to, raw) { this.raw = raw; } } };
  runInNewContext(workerScript, context);
  const env = {
    ENQUIRY_EMAIL: { async send(message) { const raw = String(message.raw); const [head, body] = raw.split("\r\n\r\n"); messages.push(head + "\n" + Buffer.from(body.replace(/\s/g, ""), "base64").toString("utf8")); } },
    ENQUIRY_TO: "owner@example.com", ENQUIRY_FROM: "site@example.com",
  };
  const submit = async (extra) => {
    const request = new Request("https://sreejithdigital.com/api/enquiry", {
      method: "POST", headers: { "Content-Type": "application/json", Accept: "application/json" },
      body: JSON.stringify({ name: "Example Buyer", email: "buyer@example.com", consent: "yes", started_at: Date.now() - 5000, offer: "Enquiry", message: "Please help with our clinic website", ...extra }),
    });
    return (await context.worker.fetch(request, env, {})).json();
  };
  assert.equal((await submit({ found_by: "seo expert in Calicut" })).ok, true);
  assert.match(messages[0], /Searched for: seo expert in Calicut/);
  assert.equal((await submit({})).ok, true);
  assert.match(messages[1], /Searched for: /);
  assert.ok(!/Possible spam/.test(messages[0]) && !/Possible spam/.test(messages[1]));
  // Words that look like a sales pitch in this field alone do not raise the spam score.
  assert.equal((await submit({ found_by: "cheap seo agency boost your traffic https://x.example" })).ok, true);
  assert.ok(!/Possible spam/.test(messages[2]));
});

const ctaLink = (href, className = "btn btn--primary", text = "  Book a free review ") => ({
  closest: (selector) => selector === "a[href]" ? { getAttribute: () => href, className, textContent: text } : null,
});

test("the first page of a visit is kept in the tab for the enquiry", () => {
  const current = page({ analytics: "granted" });
  const arrival = JSON.parse(current.session.get("sd-arrival"));
  assert.equal(arrival.landing_page, "/thank-you/");
  assert.equal(arrival.arrived_from, "direct");
  assert.equal(arrival.campaign, "");
});

test("call to action clicks reach the dataLayer only with analytics consent", () => {
  const denied = page({});
  denied.fire("click", { target: ctaLink("/free-seo-review/") });
  assert.equal(denied.events("cta_click").length, 0);
  const granted = page({ analytics: "granted" });
  granted.fire("click", { target: ctaLink("/free-seo-review/#form") });
  granted.fire("click", { target: ctaLink("/about/", "nav-link", "About") });
  granted.fire("click", { target: ctaLink("https://example.com/", "btn") });
  const clicks = granted.events("cta_click");
  assert.equal(clicks.length, 1);
  assert.equal(clicks[0].cta_text, "Book a free review");
  assert.equal(clicks[0].cta_url, "/free-seo-review/#form");
});

test("opening an FAQ answer is recorded with its question", () => {
  const current = page({ analytics: "granted" });
  const summary = { textContent: " How much does SEO cost? " };
  current.fire("toggle", { target: { open: true, classList: { contains: (name) => name === "faq-item" }, querySelector: () => summary } });
  current.fire("toggle", { target: { open: false, classList: { contains: () => true }, querySelector: () => summary } });
  const opens = current.events("faq_open");
  assert.equal(opens.length, 1);
  assert.equal(opens[0].faq_question, "How much does SEO cost?");
});

test("page speed library loads only with analytics consent, from this site", () => {
  const vitals = (current) => current.scripts.filter((script) => String(script.src || "").includes("web-vitals"));
  assert.equal(vitals(page({})).length, 0);
  assert.equal(vitals(page({ ads: "granted" })).length, 0);
  const granted = vitals(page({ analytics: "granted" }));
  assert.equal(granted.length, 1);
  assert.equal(granted[0].src, "/assets/js/vendor/web-vitals-6.2.3.js");
});

test("Back from confirmation unlocks the cached form without allowing double sends", async () => {
  const p = page({ analytics: "granted" });
  p.window.location.pathname = "/contact/";
  p.formFields.message.value = "First question";
  p.fireForm("input", { target: p.formFields.message });
  const first = p.submit();
  assert.equal(p.submitButton.disabled, true);
  await Promise.all([first, p.submit()]);
  assert.equal(p.requests.length, 1);
  assert.equal(p.window.location.href, "/thank-you/?ref=" + p.requests[0].reference);
  p.fireWindow("pageshow", { persisted: false });
  await p.submit();
  assert.equal(p.requests.length, 1);
  assert.equal(p.submitButton.disabled, true);

  p.fireWindow("pagehide", { persisted: true });
  p.fireWindow("pageshow", { persisted: true });
  assert.equal(p.submitButton.disabled, false);
  assert.equal(p.formStatus.textContent, "");
  assert.equal(p.requests.length, 1);
  assert.equal(p.events("form_abandon").length, 0);
  p.formFields.message.value = "Second question";
  p.fireForm("input", { target: p.formFields.message });
  await Promise.all([p.submit(), p.submit()]);
  assert.deepEqual(p.requests.map(item => item.message), ["First question", "Second question"]);
  assert.equal(p.submitButton.disabled, true);
  assert.equal(p.window.location.href, "/thank-you/?ref=" + p.requests[1].reference);
});

test("a started form left unsent reports the last question, never the answers", () => {
  const current = page({ analytics: "granted" });
  current.formFields.name.value = "Private Name";
  current.fireForm("focusin", { target: current.formFields.company_url });
  current.fireForm("input", { target: current.formFields.name });
  current.fireForm("focusin", { target: current.formFields.email });
  current.fireWindow("pagehide", {});
  current.fireWindow("pagehide", {});
  const left = current.events("form_abandon");
  assert.equal(left.length, 1);
  assert.equal(left[0].form_location, "contact");
  assert.equal(left[0].form_field, "email");
  assert.equal(left[0].fields_filled, 1);
  assert.equal(JSON.stringify(left).includes("Private Name"), false);
  const untouched = page({ analytics: "granted" });
  untouched.fireWindow("pagehide", {});
  assert.equal(untouched.events("form_abandon").length, 0);
  const denied = page({});
  denied.fireForm("input", { target: denied.formFields.name });
  denied.fireWindow("pagehide", {});
  assert.equal(denied.events("form_abandon").length, 0);
});

test("enquiry email carries one paste-ready row for the lead sheet", () => {
  const context = { Request, Response, URL, TextEncoder, Uint8Array, crypto: globalThis.crypto, btoa, atob, EmailMessage: class {} };
  runInNewContext(workerScript, context);
  const row = context.leadSheetRow({
    received_at: "2026-12-11T12:00:00.000Z", reference: "SD-20261211-ABC123", name: "Asha\tK",
    page: "/contact/", landing_page: "/seo-consultant-kochi/", arrived_from: "google.com",
    campaign: "", service: "Local SEO",
  });
  const cells = row.split("\t");
  assert.equal(cells.length, 13);
  assert.deepEqual(cells, ["2026-12-11", "SD-20261211-ABC123", "Asha K", "/contact/", "/seo-consultant-kochi/", "google.com", "", "Local SEO", "Open", "", "", "", ""]);

  const risky = context.leadSheetRow({ name: "=HYPERLINK(\"x\")", service: "+1", campaign: "-2", device: "@SUM(1)" }).split("\t");
  assert.equal(risky[2], "'=HYPERLINK(\"x\")");
  assert.equal(risky[6], "'-2");
  assert.equal(risky[7], "'+1");
  assert.equal(risky[10], "'@SUM(1)");
});

test("a visit story is kept only with analytics consent and records pages and actions", () => {
  const denied = page({ previousSession: [["sd-journey", "{\"steps\":[]}"]] });
  assert.equal(denied.session.has("sd-journey"), false);
  assert.equal(denied.local.has("sd-visits"), false);
  const granted = page({ analytics: "granted" });
  granted.fire("click", { target: ctaLink("/free-seo-review/#form") });
  const journey = JSON.parse(granted.session.get("sd-journey"));
  assert.equal(journey.visit, 1);
  assert.equal(journey.steps[0].k, "page");
  assert.equal(journey.steps[0].p, "/thank-you/");
  assert.equal(journey.steps[1].d, 'clicked "Book a free review"');
  const visits = JSON.parse(granted.local.get("sd-visits"));
  assert.equal(visits.count, 1);
});

test("enquiry email tells the visit story with an approximate place, never the IP", async () => {
  const sentMessages = [];
  const context = { Request, Response, URL, TextEncoder, Uint8Array, crypto: globalThis.crypto, btoa, atob,
    EmailMessage: class { constructor(from, to, raw) {
      const [, encoded] = String(raw).split("\r\n\r\n");
      sentMessages.push(Buffer.from(encoded.replace(/\s+/g, ""), "base64").toString("utf8"));
    } } };
  runInNewContext(workerScript, context);
  const env = { ENQUIRY_EMAIL: { async send() {} }, ENQUIRY_TO: "owner@example.com", ENQUIRY_FROM: "site@example.com" };
  const send = async (extra) => {
    const request = new Request("https://sreejithdigital.com/api/enquiry", {
      method: "POST", headers: { "Content-Type": "application/json", Accept: "application/json", "CF-Connecting-IP": "203.0.113.9" },
      body: JSON.stringify({ name: "Example Buyer", email: "buyer@example.com", consent: "yes", started_at: Date.now() - 5000,
        reference, message: "Please review our company website", ...extra }),
    });
    Object.defineProperty(request, "cf", { value: { city: "Kochi", region: "Kerala", country: "IN" } });
    return context.worker.fetch(request, env, {});
  };
  await send({ journey: "First visit from this browser\n1. /seo-consultant-kochi/ (40s)\n   - scrolled 50%", journey_path: "/seo-consultant-kochi/ (40s)", visit_number: "1", device: "Phone · Chrome · Android" });
  const told = sentMessages[0];
  assert.ok(told.includes("Visit story"));
  assert.ok(told.includes("Kochi, Kerala, IN"));
  assert.ok(told.includes("   - scrolled 50%"));
  assert.ok(told.includes(`enquiry_ref = ${reference}`));
  assert.equal(told.includes("203.0.113.9"), false);
  await send({});
  assert.equal(sentMessages[1].includes("Visit story"), false);
  assert.equal(sentMessages[1].includes("Kochi"), false);
});

test("a container already injected by Cloudflare's tag gateway is not loaded twice", () => {
  const current = page({ firstPartyTags: ["GTM-K4MJL3SM"], confirmed: true });
  assert.equal(current.tagScripts().length, 0);
  assert.equal(current.defaults()[0][2].analytics_storage, "denied");
  assert.equal(current.leads().length, 1);
  assert.equal(current.leads()[0].reference, undefined);
});

test("with Cloudflare's gateway loading the container, the site starts it once after the consent default", () => {
  const current = page({ firstPartyTags: ["GTM-K4MJL3SM"] });
  const layer = current.window.dataLayer;
  const startAt = layer.findIndex((item) => item && item.event === "gtm.js");
  const defaultAt = layer.findIndex((item) => item[0] === "consent" && item[1] === "default");
  assert.equal(current.events("gtm.js").length, 1);
  assert.ok(defaultAt !== -1 && defaultAt < startAt);
  assert.equal(current.tagScripts().length, 0);
});

test("the site's own start event also comes after the consent default", () => {
  const current = page({});
  const layer = current.window.dataLayer;
  const startAt = layer.findIndex((item) => item && item.event === "gtm.js");
  const defaultAt = layer.findIndex((item) => item[0] === "consent" && item[1] === "default");
  assert.equal(current.events("gtm.js").length, 1);
  assert.ok(defaultAt !== -1 && defaultAt < startAt);
});

// Spam check (PROJECT-LOG X1). The pitches below are shortened from real
// form spam the site received between 29 Nov and 9 Dec 2026; addresses are
// changed to example ones except where the trick is the address itself.
function spamWorker(envExtra = {}) {
  const context = { Request, Response, URL, URLSearchParams, TextEncoder, Uint8Array, crypto: globalThis.crypto, btoa, atob, EmailMessage: class {} };
  runInNewContext(workerScript, context);
  const sent = [];
  const kv = new Map();
  const env = {
    ENQUIRY_EMAIL: { async send(message) { sent.push(message); } },
    ENQUIRY_TO: "owner@example.com",
    ENQUIRY_FROM: "site@example.com",
    CONTACT_KV: { async get(key) { return kv.get(key) ?? null; }, async put(key, value) { kv.set(key, value); } },
    ...envExtra,
  };
  let n = 0;
  const submit = async (fields, ip) => {
    n++;
    const body = { consent: "yes", started_at: Date.now() - 30000, offer: "Free SEO review", ...fields };
    const request = new Request("https://sreejithdigital.com/api/enquiry", {
      method: "POST",
      headers: { "Content-Type": "application/json", "CF-Connecting-IP": ip || `203.0.113.${n}` },
      body: JSON.stringify(body),
    });
    return (await context.worker.fetch(request, env, {})).json();
  };
  return { context, env, sent, kv, submit };
}

test("review forms accept bare domains and Contact still accepts a blank website", async () => {
  const stored = [];
  const { submit, sent } = spamWorker({ ENQUIRIES: { put: async (_, v) => stored.push(JSON.parse(v)) } });
  const buyer = { name: "Example Buyer", email: "buyer@example.com", form_location: "free-seo-review" };
  for (const website of ["", " ", "not a site", "ftp://example.com", "https://user:pw@example.com", "https://a..com", "https://", "example.com/" + "a".repeat(290)]) {
    const result = await submit({ ...buyer, website });
    assert.equal(result.code, "invalid_website", website);
    assert.equal(result.delivered, undefined);
  }
  assert.equal(sent.length, 0);
  assert.equal(stored.length, 0);
  for (const [website, expected] of [
    ["  example.com  ", "https://example.com"],
    ["https://example.com/path?test=1", "https://example.com/path?test=1"],
    ["http://example.co.in/seo", "http://example.co.in/seo"],
  ]) {
    assert.equal((await submit({ ...buyer, website })).delivered, true);
    assert.equal(stored.at(-1).website, expected);
  }
  assert.equal((await submit({ ...buyer, form_location: "contact", offer: "General enquiry", website: "" })).delivered, true);
});

test("the Worker never confirms a lead when mail delivery fails", async () => {
  const { submit } = spamWorker({ ENQUIRY_EMAIL: { async send() { throw new Error("test mail failure"); } } });
  const result = await submit({ name: "Example Buyer", email: "buyer@example.com", website: "example.com", form_location: "home" });
  assert.equal(result.code, "send_failed");
  assert.equal(result.delivered, undefined);
});

test("each published plan reaches the owner and the existing lead sheet column", async () => {
  const stored = [];
  const { context, submit, sent } = spamWorker({ ENQUIRIES: { put: async (_, v) => stored.push(JSON.parse(v)) } });
  const buyer = { name: "Example Buyer", email: "buyer@example.com", form_location: "contact", offer: "General enquiry" };
  for (const group of ["SEO", "Google Ads"]) {
    for (const tier of ["Starter", "Growth", "Advanced"]) {
      const plan = group + " " + tier;
      const service = group === "SEO" ? "SEO Services" : "Google Ads Management";
      assert.equal((await submit({ ...buyer, plan, service })).delivered, true);
      const record = stored.at(-1);
      assert.equal(record.plan, plan);
      assert.equal(context.leadSheetRow(record).split("\t")[7], service + " / " + plan);
      const mail = context.buildMessage("site@example.com", "owner@example.com", record);
      const body = Buffer.from(mail.split("\r\n\r\n").at(-1), "base64").toString("utf8");
      assert.ok(body.includes("Monthly plan: " + plan));
    }
  }
  assert.equal((await submit({ ...buyer, plan: "unknown" })).code, "invalid_plan");
  assert.equal(sent.length, 6);
});

const subjectOf = (message) => {
  const line = message.split("\r\n").find((item) => item.startsWith("Subject: ")).slice(9);
  const encoded = line.match(/^=\?UTF-8\?B\?(.*)\?=$/);
  return encoded ? Buffer.from(encoded[1], "base64").toString("utf8") : line;
};

const realSpam = [
  { name: "Iona Escamilla", email: "domains@search-sreejithdigital.com", message: "Include sreejithdigital.com in Google's Search Index. Register sreejithdigital.com here: addwebsite.pro" },
  { name: "Glen Strayer", email: "domains@search-sreejithdigital.com", message: "Your domain needs to be listed in search. Submit it today." },
  { name: "Radhika Sunar", email: "radhika@example.com", budget: "₹40,000 – ₹1,00,000", message: "Hello http://sreejithdigital.com, I checked your website and your ranking is not good on Google, Yahoo and Bing. Would you like to optimize your site? I can send you SEO Packages. Can I send?" },
  { name: "Lucy Johnson", email: "lucy@example.com", website: "http://027digitalmedia.online/", message: "I'd love to help you grow your online visibility. We help businesses rank higher on Google and AI-powered search. May I send you a quote & price list? http://027digitalmedia.online/" },
  { name: "Andrewvoile", email: "no.reply.example@gmail.com", website: "https://www.no-site.com", message: "Hi! Your message, like this one, can be submitted through a contact form on millions of sites. Free trial. $59 per one million messages. Telegram t.me/example WhatsApp wa.me/123" },
];

const spam23Dec = { name: "Telegram Darymarket", email: "darymarket@example.com", website: "Darymarket", message: "Message me on Telegram Darymarket" };
const realEnquiries = [
  { name: "Meera", email: "meera.k@example.com", website: "none", service: "Not sure yet", budget: "Not sure yet", message: "" },
  { name: "Anitha Menon", email: "anitha@example.com", website: "thrissurtextiles.in", message: "We are a textile shop in Thrissur. We want to rank higher on Google for saree shops near me. Can you send me a quote for local SEO?" },
  { name: "Rahul K", email: "rahul@example.com", message: "My site is not ranking after the redesign last month. Traffic dropped by half. Can we talk this week?" },
  { name: "Priya S", email: "priya@example.com", website: "https://www.coimbatorepumps.com", message: "We are a manufacturing company in Coimbatore with a WordPress site. Looking for an SEO consultant for 6 months. What does it cost?" },
  { name: "Joseph", email: "joseph@example.com", message: "Need help with Google Business Profile for my clinic in Kochi" },
];

test("spam check blocks the real pitches the site received, quietly and without a lead", async () => {
  const { submit, sent, kv } = spamWorker();
  for (const sample of realSpam) {
    const result = await submit(sample);
    assert.equal(result.ok, true, sample.name);
    assert.equal(result.delivered, undefined, `${sample.name} must not count as a lead`);
  }
  // The clear pitches are dropped and kept for review; none is a lead.
  const blocked = [...kv.keys()].filter((key) => key.startsWith("spam:SD-"));
  assert.ok(blocked.length >= 4, `expected at least 4 blocked, got ${blocked.length}`);
  assert.ok(sent.length <= realSpam.length - blocked.length);
});

test("the 23 Dec Telegram spam is blocked, and a bare enquiry with no message still counts", async () => {
  const { submit, kv } = spamWorker({ TURNSTILE_SECRET: "test-secret" });
  const result = await submit(spam23Dec);
  assert.equal(result.delivered, undefined);
  assert.equal([...kv.keys()].filter((key) => key.startsWith("spam:SD-")).length, 1);
});

test("edge cases: a buyer's price-list questions, autofill and shared networks still reach the owner", async () => {
  const { submit, sent } = spamWorker({ TURNSTILE_SECRET: "test-secret" });
  const buyer = await submit({ name: "Suresh", email: "suresh@example.com", message: "What are your SEO packages? Do you offer backlink services? Please share your price list" });
  assert.equal(buyer.ok, true);
  assert.ok(sent.length >= 1, "a buyer asking for packages and a price list must reach the owner");
  const autofill = await submit({ name: "Lakshmi", email: "lakshmi@example.com", message: "Need SEO for my school website", company_url: "Lakshmi School" });
  assert.equal(autofill.review, true);
  const bakery = await submit({ name: "Fathima", email: "f@example.com", website: "Fathima Bakes", message: "Please contact me on Telegram about SEO for my bakery" });
  assert.equal(bakery.review, true);
});

test("a filled hidden field never lets an incomplete enquiry through", async () => {
  const { context, env, sent } = spamWorker();
  const post = async (fields) => {
    const request = new Request("https://sreejithdigital.com/api/enquiry", {
      method: "POST", headers: { "Content-Type": "application/json", "CF-Connecting-IP": "203.0.113.200" }, body: JSON.stringify(fields),
    });
    return context.worker.fetch(request, env, {});
  };
  const base = { name: "Lakshmi", email: "lakshmi@example.com", message: "Need SEO for my school", consent: "yes", started_at: Date.now() - 30000, company_url: "Lakshmi School" };
  for (const bad of [{ name: "" }, { email: "not-an-email" }, { consent: "" }]) {
    assert.equal((await post({ ...base, ...bad })).status, 422, JSON.stringify(bad));
  }
  assert.equal(sent.length, 0);
  assert.equal((await post(base)).status, 200);
  assert.equal(sent.length, 1);
});

test("spam check delivers real enquiries as leads, even ones that mention ranking or a quote", async () => {
  const { submit, sent } = spamWorker();
  for (const sample of realEnquiries) {
    const result = await submit(sample);
    assert.equal(result.delivered, true, `${sample.name} should be a lead`);
  }
  assert.equal(sent.length, realEnquiries.length);
});

// Buyers use the words sellers use. Before X54 (PROJECT-LOG.md), 16 of these 18
// were marked "[Possible spam]" or blocked when the human check was missing,
// because they name a plan, a proposal, backlinks or a price list.
const buyersWhoNameAPlan = [
  "I would like the Growth SEO plan at Rs 10,000 per month for our clinic website.",
  "Enquiry on behalf of Priya Nair, Acme Clinic, Kochi. She is interested in the Growth SEO plan (up to 10 hours, Rs 10,000 per month) for acmeclinic.in. Please confirm availability and next steps.",
  "Please send an SEO proposal for our dental clinic in Kochi. Goal: more appointment enquiries.",
  "Please share an SEO proposal and price list for our website acmeclinic.in. We are a dental clinic in Kochi.",
  "I am comparing three freelance SEO consultants for a clinic in Kochi. Could you confirm what is included in the Starter and Growth SEO plans, and share a proposal?",
  "We need technical SEO and backlinks services for our store. Please share an SEO proposal.",
  "Looking for an SEO package for my furniture shop in Chennai.",
  "Hi, can you send me your price list?",
  "Which SEO plan suits a small textile shop?",
  "We provide dental services in Kochi. Please send an SEO proposal.",
  "We sell pumps in Coimbatore and need an SEO package.",
  "Interested in your Growth SEO plan. Please call me.",
  "Need SEO package for my hotel in Munnar",
  "How much is the Starter SEO plan per month?",
  "Do you offer backlinks services?",
  "I want to know more about your SEO plans.",
  "Kindly provide an SEO proposal for our school website, budget Rs. 15,000.",
  "I'm looking for an SEO package, what do you charge?",
];
// The same words from someone selling. None of these may count as a lead.
const sellersWhoNameAPlan = [
  "We offer SEO packages from $99 a month. Reply for details.",
  "Our SEO plans start at $99. Interested?",
  "I can send you an SEO proposal for your website. Would you like me to?",
  "Affordable SEO packages, 50% off this week only.",
  "We provide high quality backlinks service and guest posts on DA 50 sites. Please send me your target URLs.",
  "Are you interested in our SEO plans? We need your website details to prepare an SEO proposal.",
  "I would like to offer you an SEO proposal for sreejithdigital.com.",
  "We are looking for website owners who need SEO packages.",
  "I want to share our SEO packages with you.",
  "Please send me your number and I will share an SEO proposal.",
  "Do you need an SEO package? Please share your budget.",
  "If you run a shop and need an SEO package, reply to this email.",
  "Interested in SEO packages? Reply YES and we will call you.",
  "Looking for an SEO package? We can help.",
  "Grow faster with monthly SEO packages. Please share your phone number.",
  "Your SEO proposal is ready. Please confirm your email to receive it.",
  "We help shops that rank low and need an SEO package.",
  "SEO packages for our clients start at $49. Please send your website.",
  "Can you share your website URL? I want to prepare an SEO proposal.",
];

test("a buyer who names a plan, a proposal, backlinks or a price list is a lead", async () => {
  for (const env of [{}, { TURNSTILE_SECRET: "test-secret" }]) {
    const { submit } = spamWorker(env);
    for (const message of buyersWhoNameAPlan) {
      const result = await submit({ name: "Priya Nair", email: "priya@acmeclinic.example", website: "https://acmeclinic.in", message });
      assert.equal(result.delivered, true, message);
    }
  }
});

test("a seller using the same words is never a lead", async () => {
  for (const env of [{}, { TURNSTILE_SECRET: "test-secret" }]) {
    const { submit } = spamWorker(env);
    for (const message of sellersWhoNameAPlan) {
      const result = await submit({ name: "Sam Seller", email: "sam@example.com", message });
      assert.equal(result.delivered, undefined, message);
    }
  }
});

test("a borderline enquiry is emailed with [Possible spam] and not counted", async () => {
  const { context, submit, sent } = spamWorker();
  // Sent within a second of opening the page: suspicious, but could be a person.
  const result = await submit({ name: "Quick Person", email: "q@example.com", message: "Please call me about SEO", started_at: Date.now() - 500 });
  assert.equal(result.ok, true);
  assert.equal(result.review, true);
  assert.equal(result.delivered, undefined);
  assert.equal(sent.length, 1);
  const record = { name: "Quick Person", reference: "SD-20261212-AAAAAA", received_at: "2026-12-12T00:00:00Z", spam: { verdict: "flag", score: 5, reasons: ["sent within seconds of opening the page (+5)"] } };
  const message = context.buildMessage("site@example.com", "owner@example.com", record);
  assert.match(subjectOf(message), /^\[Possible spam\] /);
});

test("our own test submissions are emailed as [TEST] and never counted as a lead", async () => {
  const { context, submit, sent } = spamWorker();
  const result = await submit({ name: "INTERNAL TEST - EXCLUDE FROM LEAD PIPELINE", email: "qa@example.com", message: "Checking the form" });
  assert.equal(result.delivered, undefined);
  assert.equal(result.review, true);
  assert.equal(sent.length, 1);
  const message = context.buildMessage("site@example.com", "owner@example.com", { name: "INTERNAL TEST", reference: "SD-20261212-BBBBBB", received_at: "2026-12-12T00:00:00Z", test: true, spam: { verdict: "pass", score: 0, reasons: [] } });
  assert.match(subjectOf(message), /^\[TEST\] /);
});

test("the human check counts against a sender only when it is switched on", async () => {
  const off = spamWorker();
  assert.equal((await off.submit(realEnquiries[1])).delivered, true);
  // Switched on but no token sent: a real enquiry still counts as a lead,
  // because many real visitors never tick the box.
  const on = spamWorker({ TURNSTILE_SECRET: "test-secret" });
  for (const sample of realEnquiries) assert.equal((await on.submit(sample)).delivered, true, sample.name);
  // Pitch wording with no human check is still blocked.
  for (const sample of realSpam) assert.equal((await on.submit(sample)).delivered, undefined, sample.name);
});

test("many forms from one network in an hour are flagged, then blocked", async () => {
  const { submit } = spamWorker();
  const results = [];
  for (let i = 0; i < 16; i++) results.push(await submit({ ...realEnquiries[3], name: `Person ${i}` }, "198.51.100.7"));
  assert.equal(results[0].delivered, true);
  assert.equal(results[4].review, true);
  // 7th to 14th from one network (an office, a shared mobile address): still emailed, as possible spam.
  assert.equal(results[7].review, true);
  assert.equal(results[13].review, true);
  // A flood of 15 or more in an hour is dropped.
  assert.equal(results[15].delivered, undefined);
  assert.equal(results[15].review, undefined);
});

test("extra blocked phrases can be added in storage without a code change", async () => {
  const { submit, kv } = spamWorker();
  kv.set("spam:phrases", JSON.stringify([{ pattern: "magic backlinks", weight: 8 }]));
  const result = await submit({ name: "New Pitch", email: "n@example.com", message: "Buy magic backlinks today" });
  assert.equal(result.delivered, undefined);
  assert.ok([...kv.keys()].some((key) => key.startsWith("spam:SD-")));
});
