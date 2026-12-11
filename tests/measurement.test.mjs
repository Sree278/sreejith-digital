import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { test } from "node:test";
import { runInNewContext } from "node:vm";

const siteScript = readFileSync(new URL("../public/assets/js/main.js", import.meta.url), "utf8");
const workerScript = readFileSync(new URL("../worker/index.js", import.meta.url), "utf8")
  .replace(/^import \{ EmailMessage \} from "cloudflare:email";\r?\n/m, "")
  .replace("export default {", "const worker = {") + "\nglobalThis.worker = worker;\n";
const reference = "SD-20261202-ABC123";

function page({ analytics = null, ads = null, confirmed = false, ref = reference, previousSession = [], failLocalWrite = false, formValues = [] } = {}) {
  const local = new Map();
  const session = new Map(previousSession);
  if (analytics !== null) local.set("sd-analytics-consent", analytics);
  if (ads !== null) local.set("sd-advertising-consent", ads);
  if (confirmed) session.set("sd-last-enquiry", ref);
  const listeners = new Map();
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
  const enquiryForm = Object.assign(Object.create(HTMLFormElement.prototype), {
    dataset: {},
    addEventListener() {},
    querySelector: () => null,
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
    localStorage: { getItem: (key) => local.get(key) ?? null, setItem: (key, value) => { if (failLocalWrite) throw new Error("storage full"); local.set(key, value); } },
    sessionStorage: { getItem: (key) => session.get(key) ?? null, setItem: (key, value) => session.set(key, value), removeItem: (key) => session.delete(key) },
    location: { search: `?ref=${ref}`, pathname: "/thank-you/", origin: "https://sreejithdigital.com", href: "https://sreejithdigital.com/thank-you/", reload() { window.reloads++; } },
    reloads: 0,
    addEventListener() {},
    removeEventListener() {},
    setTimeout: () => 1,
    clearTimeout() {},
    matchMedia: () => ({ matches: false }),
    innerWidth: 1280,
    scrollY: 0,
  };
  runInNewContext(siteScript, { window, document, Element, HTMLFormElement, HTMLInputElement, URLSearchParams, URL, Date, Math, Set });
  const click = (attribute) => {
    for (const fn of listeners.get("click") || []) fn({ target: new Element(attribute) });
  };
  const leads = () => (window.dataLayer || []).filter((item) => item.event === "generate_lead");
  const adsLeads = () => (window.dataLayer || []).filter((item) => item.event === "ads_generate_lead");
  const defaults = () => (window.dataLayer || []).filter((item) => item[0] === "consent" && item[1] === "default");
  const fire = (name, event) => { for (const fn of listeners.get(name) || []) fn(event); };
  const events = (name) => (window.dataLayer || []).filter((item) => item.event === name);
  return { fire, events, window, local, session, scripts, banner, analyticsCheckbox, adsCheckbox, strong, click, leads, adsLeads, defaults };
}

test("no optional consent sends no tags or lead event", () => {
  const current = page({ confirmed: true });
  assert.equal(current.scripts.length, 0);
  assert.equal(current.leads().length, 0);
  assert.equal(current.strong.textContent, reference);
  current.click("data-consent-reject");
  assert.equal(current.scripts.length, 0);
  assert.equal(current.leads().length, 0);
});

test("ad only choice loads GTM with analytics denied and records one confirmed lead", () => {
  const current = page({ confirmed: true });
  current.adsCheckbox.checked = true;
  current.click("data-consent-save");
  assert.match(current.scripts[0].src, /gtm\.js\?id=GTM-K4MJL3SM/);
  assert.equal(current.defaults()[0][2].analytics_storage, "denied");
  assert.equal(current.defaults()[0][2].ad_storage, "granted");
  assert.equal(current.defaults()[0][2].ad_user_data, "granted");
  assert.equal(current.defaults()[0][2].ad_personalization, "denied");
  assert.equal(current.leads().length, 0);
  assert.equal(current.adsLeads().length, 1);
  assert.equal(current.adsLeads()[0].reference, reference);
  current.click("data-consent-save");
  assert.equal(current.adsLeads().length, 1);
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
  first.analyticsCheckbox.checked = true;
  first.adsCheckbox.checked = true;
  first.click("data-consent-save");
  assert.equal(first.window.reloads, 1);
  const next = page({ analytics: "granted", ads: "granted", previousSession: first.session });
  assert.equal(next.leads().length, 1);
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
  assert.equal(current.scripts.length, 1);
  assert.equal(current.leads().length, 0);
});

test("analytics only choice does not grant advertising signals", () => {
  const current = page({ analytics: "granted", ads: "denied", confirmed: true });
  assert.equal(current.defaults()[0][2].analytics_storage, "granted");
  assert.equal(current.defaults()[0][2].ad_storage, "denied");
  assert.equal(current.leads().length, 1);
});

test("rejecting a previous grant refreshes into a page with no tags", () => {
  const current = page({ analytics: "granted", ads: "denied" });
  assert.equal(current.scripts.length, 1);
  current.click("data-consent-reject");
  assert.equal(current.window.reloads, 1);
  assert.equal(current.local.get("sd-analytics-consent"), "denied");
  const refreshed = page({
    analytics: current.local.get("sd-analytics-consent"),
    ads: current.local.get("sd-advertising-consent"),
  });
  assert.equal(refreshed.scripts.length, 0);
  assert.equal(refreshed.leads().length, 0);
});

test("revocation survives local storage write failure in the current tab", () => {
  const current = page({ analytics: "granted", ads: "granted", failLocalWrite: true });
  current.click("data-consent-reject");
  assert.equal(current.window.reloads, 1);
  const refreshed = page({ analytics: "granted", ads: "granted", previousSession: current.session });
  assert.equal(refreshed.scripts.length, 0);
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
  assert.equal(sent, 0);
  const delivered = await submit();
  const deliveredBody = await delivered.json();
  assert.equal(deliveredBody.delivered, true);
  assert.equal(deliveredBody.reference, reference);
  assert.equal(sent, 1);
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
