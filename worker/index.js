/**
 * sreejithdigital.com — enquiry endpoint (Cloudflare Worker + static assets).
 *
 * Only requests matching `run_worker_first` in wrangler.toml (/api/*) reach
 * this code; every page and asset is served straight from ./public.
 *
 * POST /api/enquiry
 *   - accepts JSON (from main.js) or a normal form post (no-JS fallback)
 *   - validates input, drops obvious bots (honeypot + time check)
 *   - emails the enquiry through Cloudflare Email Routing (send_email binding)
 *   - optionally keeps a copy in Workers KV (ENQUIRIES binding, 180-day TTL)
 *
 * Until Email Routing and the ENQUIRY_EMAIL binding are configured it answers
 * 503 "not_configured", and main.js falls back to preparing the email in the
 * visitor's own mail app — so the form never silently loses a lead.
 *
 * Configuration (see DEPLOYMENT.md → "Enquiry form"):
 *   [[send_email]] name = "ENQUIRY_EMAIL"        (wrangler.toml)
 *   ENQUIRY_FROM  — sender on this domain       ([vars] in wrangler.toml)
 *   ENQUIRY_TO    — your verified inbox          (secret: wrangler secret put ENQUIRY_TO)
 */
import { EmailMessage } from "cloudflare:email";

const MAX_BODY_BYTES = 20000;
const MIN_FILL_MS = 4000;
const LIMITS = { name: 100, email: 200, website: 300, phone: 30, service: 120, budget: 120, message: 4000, offer: 60, form_location: 60, page: 200, came_from: 200, landing_page: 200, arrived_from: 120, campaign: 200, reference: 40, arrived_at: 40, journey: 2400, journey_path: 400, visit_number: 6, device: 80 };
const EMAIL_RE = /^[^\s@<>"',;]+@[^\s@<>"',;]+\.[^\s@<>"',;]{2,}$/;

export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);
    if (url.pathname === "/api/enquiry") {
      return handleEnquiry(request, env, ctx);
    }
    if (url.pathname.startsWith("/api/enquiry/")) {
      return handleVerification(request, env, ctx, url.pathname.slice("/api/enquiry/".length));
    }
    if (url.pathname === "/api/contact") {
      return handleContactReveal(request, env, ctx);
    }
    if (url.pathname === "/api/contact/verify") {
      return handleContactVerify(request, env, ctx);
    }
    if (url.pathname.startsWith("/api/")) {
      return json({ ok: false, code: "not_found" }, 404);
    }
    return env.ASSETS.fetch(request);
  },
  // Daily summary of enquiries that were never verified (cron in wrangler.toml).
  async scheduled(event, env, ctx) {
    ctx.waitUntil(sendUnverifiedDigest(env));
  },
};

/* ---------------------------------------------------------------------
   POST /api/contact — reveal the phone number to a verified-looking visitor.
   The number lives only in the CONTACT_PHONE secret, never in the HTML or the
   schema, so scrapers reading pages never see it. A visitor must give an email
   that (1) is well formed, (2) is not a disposable or relay address, and
   (3) is either from a reputable provider or a domain that really receives
   mail (MX record). Optional Cloudflare Turnstile adds a human challenge.
   --------------------------------------------------------------------- */
const REPUTABLE_EMAIL_DOMAINS = new Set([
  "gmail.com", "googlemail.com", "outlook.com", "hotmail.com", "live.com", "msn.com",
  "yahoo.com", "yahoo.in", "yahoo.co.in", "ymail.com", "icloud.com", "me.com", "mac.com",
  "proton.me", "protonmail.com", "zoho.com", "zohomail.in", "rediffmail.com", "aol.com",
  "fastmail.com", "hey.com",
]);
const BLOCKED_EMAIL_DOMAINS = new Set([
  // Disposable / temporary inboxes
  "mailinator.com", "guerrillamail.com", "guerrillamail.net", "guerrillamail.org", "guerrillamail.biz",
  "sharklasers.com", "grr.la", "guerrillamailblock.com", "pokemail.net", "spam4.me",
  "10minutemail.com", "10minutemail.net", "20minutemail.com", "tempmail.com", "temp-mail.org",
  "temp-mail.io", "tempmail.net", "tempmailo.com", "tempail.com", "tempr.email", "tmpmail.org",
  "tmpmail.net", "throwawaymail.com", "trashmail.com", "trashmail.net", "trashmail.de",
  "yopmail.com", "yopmail.net", "yopmail.fr", "cool.fr.nf", "jetable.org", "nospam.ze.tc",
  "getnada.com", "nada.email", "maildrop.cc", "mailnesia.com", "mailcatch.com", "mintemail.com",
  "dispostable.com", "fakeinbox.com", "fakemail.net", "emailondeck.com", "spamgourmet.com",
  "mytemp.email", "mohmal.com", "burnermail.io", "inboxkitten.com", "moakt.com", "mailsac.com",
  "dropmail.me", "emailfake.com", "fakemailgenerator.com", "email-fake.com", "generator.email",
  "mail.tm", "1secmail.com", "1secmail.net", "1secmail.org", "wegwerfmail.de", "wegwerfmail.net",
  "discard.email", "discardmail.com", "mailforspam.com", "spambox.us", "spamex.com", "tempinbox.com",
  "harakirimail.com", "mailpoof.com", "tempmailaddress.com", "minuteinbox.com", "luxusmail.org",
  "anonbox.net", "mailtemp.net", "tmail.ws", "mail7.io", "mailnator.com", "yomail.info",
  "linshiyouxiang.net", "bccto.me", "chacuo.net", "33mail.com", "trbvm.com", "owlymail.com",
  "temporary-mail.net", "tempsky.com", "boxformail.in", "vusra.com", "nowmymail.com",
  // Generated forwarding / relay addresses
  "privaterelay.appleid.com", "relay.firefox.com", "mozmail.com", "simplelogin.com", "simplelogin.co",
  "simplelogin.fr", "aleeas.com", "slmail.me", "anonaddy.com", "anonaddy.me", "addy.io",
  "duck.com", "passmail.net", "passinbox.com", "mailnull.com",
]);

const contactHits = new Map(); // best-effort, per isolate: ip/email -> [timestamps]

function tooManyRequests(key, limit, windowMs) {
  const now = Date.now();
  const recent = (contactHits.get(key) || []).filter((time) => now - time < windowMs);
  if (recent.length >= limit) {
    contactHits.set(key, recent);
    return true;
  }
  recent.push(now);
  contactHits.set(key, recent);
  if (contactHits.size > 5000) contactHits.clear();
  return false;
}

// Visitor's own number (spam-proofing, like the email). Indian mobiles or
// international E.164 numbers; obvious fillers such as 9999999999 are refused.
function normaliseVisitorPhone(value) {
  const compact = String(value || "").trim().replace(/[\s().-]/g, "");
  if (!/^\+?[0-9]{8,15}$/.test(compact)) return null;
  let digits = compact.replace(/^\+/, "");
  let national;
  if (compact.startsWith("+")) {
    if (digits.startsWith("91")) {
      national = digits.slice(2);
      if (!/^[6-9][0-9]{9}$/.test(national)) return null;
    } else if (digits.length < 9 || digits.startsWith("0")) {
      return null;
    } else {
      national = digits.slice(-9);
    }
  } else {
    national = digits.replace(/^(?:91|0)(?=[6-9][0-9]{9}$)/, "");
    if (!/^[6-9][0-9]{9}$/.test(national)) return null;
    digits = `91${national}`;
  }
  if (/^(.)\1{6,}$/.test(national) || /0123456789|1234567890|9876543210|0987654321/.test(national)) return null;
  return `+${digits}`;
}

function emailDomainBlocked(domain) {
  if (BLOCKED_EMAIL_DOMAINS.has(domain)) return true;
  const parts = domain.split(".");
  for (let i = 1; i < parts.length - 1; i += 1) {
    if (BLOCKED_EMAIL_DOMAINS.has(parts.slice(i).join("."))) return true;
  }
  return /(^|[.-])(temp|tmp|trash|throwaway|disposable|burner|fakeinbox|10min|guerrilla)[a-z0-9-]*\./.test(domain);
}

async function domainReceivesMail(domain) {
  try {
    const response = await fetch(
      `https://cloudflare-dns.com/dns-query?name=${encodeURIComponent(domain)}&type=MX`,
      { headers: { Accept: "application/dns-json" }, cf: { cacheTtl: 3600 } }
    );
    if (!response.ok) return null;
    const data = await response.json();
    if (data.Status !== 0) return false;
    return Array.isArray(data.Answer) && data.Answer.some((record) => record.type === 15);
  } catch (error) {
    return null;
  }
}

async function handleContactReveal(request, env, ctx) {
  if (request.method !== "POST") {
    return json({ ok: false, code: "method_not_allowed" }, 405, { Allow: "POST" });
  }
  const raw = await request.text();
  if (raw.length > 2000) return json({ ok: false, code: "too_large" }, 413);
  let fields;
  try {
    fields = JSON.parse(raw);
  } catch (error) {
    return json({ ok: false, code: "bad_request" }, 400);
  }

  const phone = String(env.CONTACT_PHONE || "").replace(/[\s()-]/g, "");
  if (!/^\+?[0-9]{10,15}$/.test(phone)) {
    return json({ ok: false, code: "not_configured" }, 503);
  }

  const email = String(fields.email || "").trim().toLowerCase().slice(0, 200);
  const startedAt = Number(fields.started_at || 0);
  const botLike = String(fields.company_url || "").trim() !== "" || (startedAt > 0 && Date.now() - startedAt < 2000);
  if (botLike) return json({ ok: false, code: "invalid_email" }, 422);

  const visitorPhone = normaliseVisitorPhone(fields.visitor_phone);

  const ip = request.headers.get("CF-Connecting-IP") || "unknown";
  if (tooManyRequests(`ip:${ip}`, 3, 60 * 60 * 1000) || tooManyRequests(`email:${email}`, 2, 60 * 60 * 1000)) {
    return json({ ok: false, code: "rate_limited" }, 429);
  }

  if (!EMAIL_RE.test(email) || email.length > 120 || email.split("@").length !== 2) {
    return json({ ok: false, code: "invalid_email" }, 422);
  }
  if (!visitorPhone) {
    return json({ ok: false, code: "invalid_phone" }, 422);
  }
  const [local, domain] = email.split("@");
  if (local.length > 64 || !/^[a-z0-9.!#$%&'*+/=?^_`{|}~-]+$/.test(local) || !/^[a-z0-9.-]+\.[a-z]{2,}$/.test(domain)) {
    return json({ ok: false, code: "invalid_email" }, 422);
  }
  if (emailDomainBlocked(domain)) {
    return json({ ok: false, code: "email_not_accepted" }, 422);
  }

  if (!REPUTABLE_EMAIL_DOMAINS.has(domain)) {
    const receivesMail = await domainReceivesMail(domain);
    if (receivesMail === null) return json({ ok: false, code: "try_again" }, 503);
    if (!receivesMail) return json({ ok: false, code: "email_not_accepted" }, 422);
  }

  if (env.TURNSTILE_SECRET) {
    const token = String(fields.turnstile_token || "");
    let passed = false;
    if (token) {
      try {
        const verify = await fetch("https://challenges.cloudflare.com/turnstile/v0/siteverify", {
          method: "POST",
          headers: { "Content-Type": "application/x-www-form-urlencoded" },
          body: new URLSearchParams({ secret: env.TURNSTILE_SECRET, response: token, remoteip: ip }),
        });
        passed = Boolean((await verify.json()).success);
      } catch (error) {
        passed = false;
      }
    }
    if (!passed) return json({ ok: false, code: "challenge_failed" }, 403);
  }

  // Email verification (when a sender is configured): mail a signed, expiring
  // link. The number is shown only when the visitor opens it, which proves the
  // inbox is really theirs. Without a sender the checks above are the gate.
  if (verificationConfigured(env)) {
    if (await dailyCapReached(env)) return json({ ok: false, code: "daily_limit" }, 429);
    const token = await signToken(env, { e: email, p: visitorPhone, x: Date.now() + VERIFY_TTL_MS });
    const sent = await sendVerificationEmail(env, email, token);
    if (!sent) return json({ ok: false, code: "try_again" }, 503);
    return json({ ok: true, step: "verify_sent" });
  }

  if (await dailyCapReached(env)) return json({ ok: false, code: "daily_limit" }, 429);
  return revealNumber(env, ctx, email, visitorPhone, phone);
}

const VERIFY_TTL_MS = 30 * 60 * 1000;
const DAILY_REVEAL_CAP = 20;

function verificationConfigured(env) {
  return Boolean(env.VERIFY_SECRET && env.BREVO_API_KEY && env.VERIFY_FROM);
}

function b64url(bytes) {
  let text = "";
  for (const byte of bytes) text += String.fromCharCode(byte);
  return btoa(text).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
}

function b64urlDecode(value) {
  const padded = value.replace(/-/g, "+").replace(/_/g, "/") + "=".repeat((4 - (value.length % 4)) % 4);
  return Uint8Array.from(atob(padded), (char) => char.charCodeAt(0));
}

async function hmacKey(env, usage) {
  return crypto.subtle.importKey("raw", new TextEncoder().encode(env.VERIFY_SECRET), { name: "HMAC", hash: "SHA-256" }, false, [usage]);
}

async function signToken(env, payload) {
  const body = b64url(new TextEncoder().encode(JSON.stringify(payload)));
  const signature = await crypto.subtle.sign("HMAC", await hmacKey(env, "sign"), new TextEncoder().encode(body));
  return `${body}.${b64url(new Uint8Array(signature))}`;
}

async function readToken(env, token) {
  try {
    const [body, signature] = String(token || "").split(".");
    if (!body || !signature || token.length > 600) return null;
    const ok = await crypto.subtle.verify("HMAC", await hmacKey(env, "verify"), b64urlDecode(signature), new TextEncoder().encode(body));
    if (!ok) return null;
    const payload = JSON.parse(new TextDecoder().decode(b64urlDecode(body)));
    if (!payload || typeof payload.e !== "string" || typeof payload.p !== "string" || !(payload.x > Date.now())) return null;
    return payload;
  } catch (error) {
    return null;
  }
}

async function sendVerificationEmail(env, email, token) {
  const link = `https://sreejithdigital.com/contact/?verify=${encodeURIComponent(token)}`;
  try {
    const response = await fetch("https://api.brevo.com/v3/smtp/email", {
      method: "POST",
      headers: { "api-key": env.BREVO_API_KEY, "Content-Type": "application/json", Accept: "application/json" },
      body: JSON.stringify({
        sender: { name: "Sreejith Digital", email: env.VERIFY_FROM },
        to: [{ email }],
        subject: "Confirm your email to see my phone number",
        textContent: `Open this link within 30 minutes to see my phone number and WhatsApp:\n\n${link}\n\nIf you did not ask for this, ignore this email.\n\nSreejith, sreejithdigital.com`,
        htmlContent: `<p>Open this link within 30 minutes to see my phone number and WhatsApp:</p><p><a href="${link}">Show my contact number</a></p><p>If you did not ask for this, ignore this email.</p><p>Sreejith, sreejithdigital.com</p>`,
      }),
    });
    if (!response.ok) {
      // Log Brevo's reason (no secrets, no address) so a failed send can be diagnosed.
      const detail = await response.text().catch(() => "");
      console.error("brevo_send_failed", response.status, detail.slice(0, 300));
    }
    return response.ok;
  } catch (error) {
    console.error("brevo_send_error", String(error));
    return false;
  }
}

// Daily ceiling on reveals, kept in Workers KV (CONTACT_KV) when bound.
function todayKey() {
  return `reveals:${new Date().toISOString().slice(0, 10)}`;
}

async function dailyCapReached(env) {
  if (!env.CONTACT_KV) return false;
  const cap = Number(env.DAILY_REVEAL_CAP) || DAILY_REVEAL_CAP;
  return Number(await env.CONTACT_KV.get(todayKey())) >= cap;
}

async function countReveal(env) {
  if (!env.CONTACT_KV) return;
  const key = todayKey();
  await env.CONTACT_KV.put(key, String(Number(await env.CONTACT_KV.get(key)) + 1), { expirationTtl: 2 * 24 * 60 * 60 });
}

async function handleContactVerify(request, env, ctx) {
  if (request.method !== "POST") {
    return json({ ok: false, code: "method_not_allowed" }, 405, { Allow: "POST" });
  }
  const phone = String(env.CONTACT_PHONE || "").replace(/[\s()-]/g, "");
  if (!verificationConfigured(env) || !/^\+?[0-9]{10,15}$/.test(phone)) {
    return json({ ok: false, code: "not_configured" }, 503);
  }
  let fields;
  try {
    fields = JSON.parse(await request.text());
  } catch (error) {
    return json({ ok: false, code: "bad_request" }, 400);
  }
  const ip = request.headers.get("CF-Connecting-IP") || "unknown";
  if (tooManyRequests(`verify:${ip}`, 10, 60 * 60 * 1000)) return json({ ok: false, code: "rate_limited" }, 429);
  const payload = await readToken(env, fields.token);
  if (!payload) return json({ ok: false, code: "link_invalid" }, 410);
  if (env.CONTACT_KV) {
    const usedKey = `used:${String(fields.token).slice(-40)}`;
    if (await env.CONTACT_KV.get(usedKey)) return json({ ok: false, code: "link_invalid" }, 410);
    if (await dailyCapReached(env)) return json({ ok: false, code: "daily_limit" }, 429);
    await env.CONTACT_KV.put(usedKey, "1", { expirationTtl: 2 * 60 * 60 });
  }
  return revealNumber(env, ctx, payload.e, payload.p, phone);
}

async function revealNumber(env, ctx, email, visitorPhone, phone) {
  // Counting and the owner notification run after the response is sent, so the
  // visitor sees the number at once (sending the email took several seconds).
  const background = (task) => (ctx && ctx.waitUntil ? ctx.waitUntil(task) : task);
  await background(countReveal(env).catch(() => {}));
  await background(notifyOwnerOfReveal(env, email, visitorPhone));
  const digits = phone.replace(/^\+/, "");
  return json({ ok: true, phone: `+${digits}`, whatsapp: `https://wa.me/${digits}` });
}

// Tell the owner who asked — every reveal is also a lead. Best effort.
async function notifyOwnerOfReveal(env, email, visitorPhone) {
  if (env.ENQUIRY_EMAIL && env.ENQUIRY_TO && env.ENQUIRY_FROM) {
    try {
      const record = {
        name: "Phone number request", email, offer: "Phone reveal", form_location: "contact-phone",
        page: "/contact/", website: "", service: "", budget: "",
        message: `This visitor passed the email and phone checks and was shown your phone number.\nTheir phone: ${visitorPhone}`,
        reference: makeReference(), received_at: new Date().toISOString(),
      };
      await env.ENQUIRY_EMAIL.send(new EmailMessage(env.ENQUIRY_FROM, env.ENQUIRY_TO, buildMessage(env.ENQUIRY_FROM, env.ENQUIRY_TO, record)));
    } catch (error) {
      // The reveal must not depend on the notification.
    }
  }
}

/* ---------------------------------------------------------------------
   Spam check for the enquiry forms (12 Dec 2026, see PROJECT-LOG.md X1).
   Each signal adds points. 8 or more: blocked (kept 30 days in CONTACT_KV
   under spam:<reference>, never emailed, never a lead). 3 to 7: emailed with
   "[Possible spam]" in the subject, not counted as a lead. Below 3: normal.
   Extra phrases can be added without a code change: put a JSON list such as
   [{"pattern":"some phrase","weight":3}] in CONTACT_KV under spam:phrases.
   --------------------------------------------------------------------- */
const SITE_DOMAIN = "sreejithdigital.com";
const OWN_NAME_RE = /sreejith[\s._-]*digital/i;
const SPAM_BLOCK_SCORE = 8;
const SPAM_FLAG_SCORE = 3;
const SPAM_KEEP_SECONDS = 30 * 24 * 60 * 60;
const SPAM_TLDS = "com|in|net|org|co|io|pro|online|site|xyz|info|biz|me|app|dev|store|shop|top|agency|digital|tech|live|ai|us|uk|ca|au|website|space|club|click|link|world|today|ru|cn|tk|ml|ga|cf|gq|buzz|icu|cyou|sbs|life|services|solutions|marketing|seo";
const DOMAIN_RE = new RegExp(`\\b((?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\\.)+(?:${SPAM_TLDS}))\\b`, "gi");
const PITCH_RULES = [
  // Selling SEO, links or indexing to the site owner
  [/\bseo (?:packages?|plans?|proposal)\b/, 3, "offers SEO packages"],
  [/\b(?:link[- ]building|backlinks?|guest[- ]post(?:ing|s)?)\b.{0,40}\b(?:services?|packages?|offer|sites?)\b|\bguest[- ]post/, 3, "offers links or guest posts"],
  [/\bwhite[- ]label (?:seo |link |marketing )?(?:services|packages|reseller)\b/, 2, "white-label offer"],
  [/\b(?:search (?:engine )?(?:index|registration|submission)|google.?s (?:search )?index|index(?:ing)? (?:registration|submission))\b/, 3, "search-index registration offer"],
  [/\b(?:register|submit|add|include|list)\b.{0,30}\b(?:your|this|the)?\s?(?:site|website|domain)\b.{0,20}\b(?:here|to google|in google|on google|with google)\b/, 3, "asks to register this site somewhere"],
  [/\b(?:we are|we're|i am|i'm) an? (?:professional |expert |certified |leading |top )?(?:seo|digital marketing|marketing|web design|web development|website design|it|software|outsourcing) (?:agency|company|firm|expert|specialist|consultant|team|freelancer|professional)\b/, 3, "introduces a selling agency"],
  [/\b(?:boost|increase|improve|grow|double|skyrocket) your (?:online |website |web |google |search )?(?:traffic|rankings?|visibility|presence|sales|leads|revenue)\b/, 3, "promises to grow this site"],
  [/\byour (?:web ?)?site\b.{0,120}\b(?:rank|ranking|seo score|traffic|visibility|optimi[sz]|redesign|outdated|not good|poor)/, 3, "talks about this site's ranking or design"],
  [/\b(?:optimi[sz]e|redesign|revamp|audit|fix) your (?:web ?)?site\b/, 3, "offers to work on this site"],
  [/\b(?:we|i) (?:help|helped|can help) (?:businesses|companies|brands|clients|websites|you rank)\b/, 2, "sales line"],
  [/\b(?:can|may|shall|could) i (?:send|share|email|show) (?:you|over)?\b/, 2, "asks permission to send an offer"],
  [/\bwould you (?:be interested|like (?:me|us) to|like to (?:optimi[sz]e|improve|grow|rank))\b/, 2, "asks if the owner is interested"],
  [/\b(?:price list|pricing list|rate card|quote (?:&|and) price)\b/, 2, "offers a price list"],
  [/\bour (?:seo|marketing|digital|web|design|development|link building) (?:services|packages|team|experts)\b/, 2, "describes the sender's own services"],
  [/\b(?:website owner|business owner|site owner|dear webmaster|dear (?:sir|madam|sir\/madam))\b/, 1, "generic greeting"],
  // Bulk messaging, form-spam services and scams
  [/\bcontact forms?\b/, 2, "mentions contact forms"],
  [/\b(?:free trial|per (?:one )?million|bulk (?:email|e-mail|sms|messag\w*)|commercial messag\w*|mass messag\w*)\b/, 3, "bulk messaging offer"],
  [/\b(?:crypto(?:currency)?|bitcoin|forex|casino|betting|loan offer|investment opportunit\w*)\b/, 3, "money or crypto offer"],
  [/\b(?:unsubscribe|opt[- ]out|reply (?:stop|no|remove))\b/, 2, "mass-mail opt-out wording"],
  // A buyer asks about the owner's services and fees; a seller talks about theirs.
  [/\b(?:what (?:are|is) your|do you (?:offer|provide|do|have)|how much (?:do you|does it|would)|what does it cost|what do you charge|your (?:fees?|pricing|rates|packages|services))\b/, -4, "asks about the owner's own services or fees"],
  // Weak signals: buyers say these too, so they count for little
  [/\b(?:rank higher|first page|page one|top of google|top position)\b/, 1, "ranking wording"],
  [/\b(?:affordable|cheap|lowest price|budget[- ]friendly)\b/, 1, "price wording"],
];

function normaliseForSpam(value) {
  return String(value || "").toLowerCase().replace(/[’‘`]/g, "'").replace(/\s+/g, " ");
}

function hostOf(value) {
  const text = String(value || "").trim().toLowerCase();
  if (!text) return "";
  try {
    return new URL(/^[a-z][a-z0-9+.-]*:\/\//.test(text) ? text : `https://${text}`).hostname.replace(/^www\./, "");
  } catch (error) {
    return "";
  }
}

// A domain that carries this site's name but is not this site, such as
// search-sreejithdigital.com or sreejithdigital.com.example.net.
function imitatesOwnDomain(domain) {
  const host = String(domain || "").toLowerCase().replace(/^www\./, "").replace(/\.$/, "");
  if (!host || host === SITE_DOMAIN) return false;
  return OWN_NAME_RE.test(host.replace(/\.[a-z]+$/, "").replace(/[.-]/g, " ")) || host.includes(SITE_DOMAIN);
}

async function extraSpamRules(env) {
  if (!env.CONTACT_KV) return [];
  try {
    const list = JSON.parse((await env.CONTACT_KV.get("spam:phrases")) || "[]");
    return Array.isArray(list)
      ? list.filter((item) => item && typeof item.pattern === "string" && item.pattern.length <= 120).slice(0, 50)
      : [];
  } catch (error) {
    return [];
  }
}

function assessSpam(record, signals = {}, extraRules = []) {
  const reasons = [];
  let score = 0;
  let behaviour = 0;
  let certain = false;
  const add = (points, reason) => { score += points; reasons.push(`${reason} (+${points})`); };
  const addBehaviour = (points, reason) => { behaviour += points; add(points, reason); };
  // Weak signs that honest visitors sometimes show (a business name in the
  // website field, a shop called "WhatsApp Hub"). They can mark an enquiry
  // "[Possible spam]" and, only several together, block one.
  let soft = 0;
  const addSoft = (points, reason) => { soft += points; add(points, reason); };

  const message = normaliseForSpam(record.message);
  const text = normaliseForSpam(`${record.name} ${record.message}`);
  const emailDomain = String(record.email || "").toLowerCase().split("@")[1] || "";
  const websiteHost = hostOf(record.website);

  // Browser autofill can fill a hidden "company" field for a real person, so the
  // hidden field alone only marks "[Possible spam]"; with pitch wording it blocks.
  if (signals.honeypot) addBehaviour(6, "hidden field filled in");
  if (signals.tooFast) addBehaviour(5, "sent within seconds of opening the page");
  // Many real visitors never tick the check (it can show a box), so a missing
  // check alone is only a note; it still tips pitch wording into a block below.
  const noCheck = signals.turnstile === "missing" || signals.turnstile === "failed";
  if (signals.turnstile === "missing") addBehaviour(1, "no human check");
  if (signals.turnstile === "failed") addBehaviour(4, "human check failed");
  if (signals.recentFromNetwork >= 15) { certain = true; addBehaviour(SPAM_BLOCK_SCORE, "flood of forms from one network this hour"); }
  // 7 to 14 in an hour could be an office or a mobile network sharing one address.
  else if (signals.recentFromNetwork >= 7) addBehaviour(6, "many forms from one network this hour");
  else if (signals.recentFromNetwork >= 4) addBehaviour(3, "several forms from one network this hour");

  const messageDomains = Array.from(message.matchAll(DOMAIN_RE), (match) => match[1].replace(/^www\./, ""));
  if ([emailDomain, websiteHost, ...messageDomains].some(imitatesOwnDomain)) { certain = true; add(8, "address or link imitates this site's name"); }
  if (message.includes(SITE_DOMAIN) || OWN_NAME_RE.test(String(record.name || ""))) add(2, "mentions this site's own address");
  if (/\b(?:t\.me|wa\.me|telegram\.me|bit\.ly|tinyurl\.com)\b|\btelegram\b/.test(message)) add(3, "messaging-app or short link");
  // Added after the 23 Dec 2026 spam "Telegram Darymarket": a messaging-app handle
  // in the name, a website field that is not an address, or a no-reply sender.
  if (/\b(?:telegram|whats ?app|skype)\b/.test(normaliseForSpam(record.name))) addSoft(4, "messaging app named in the name field");
  const websiteText = String(record.website || "").trim().toLowerCase();
  if (websiteText && !/^(?:none|no|na|n\/a|nil|-+|not yet|no website|don'?t have)\b/.test(websiteText) && !websiteHost.includes(".")) addSoft(2, "website field is not a web address");
  if (/^(?:no[._-]?reply|do[._-]?not[._-]?reply|donotreply)/.test(String(record.email || "").toLowerCase())) addSoft(3, "no-reply sender address");
  // A link to the sender's own website or email domain is normal; others count a little.
  const strangers = new Set(messageDomains.filter((domain) => domain !== SITE_DOMAIN && domain !== websiteHost && domain !== emailDomain
    && !/^(?:t\.me|wa\.me|telegram\.me|bit\.ly|tinyurl\.com)$/.test(domain)));
  if (strangers.size >= 2) add(2, "links to other websites");
  else if (strangers.size === 1) add(1, "link to another website");

  let phrasePoints = 0;
  const phraseReasons = [];
  for (const [pattern, weight, reason] of PITCH_RULES) {
    if (pattern.test(text)) { phrasePoints += weight; phraseReasons.push(reason); }
  }
  for (const rule of extraRules) {
    const phrase = normaliseForSpam(rule.pattern);
    if (phrase && text.includes(phrase)) {
      const weight = Math.min(Math.max(Number(rule.weight) || 2, 1), 8);
      phrasePoints += weight;
      phraseReasons.push(`phrase "${phrase.slice(0, 40)}"`);
    }
  }
  if (phrasePoints > 0) add(Math.min(phrasePoints, 10), `sales or spam wording: ${phraseReasons.join(", ")}`);

  // Block only on strong evidence, so a real visitor whose human check did not
  // load is never dropped for that alone: a certain sign, clear pitch wording,
  // pitch wording plus bot behaviour, or a failed check sent within seconds.
  const content = score - behaviour - soft;
  const block = certain || content >= SPAM_BLOCK_SCORE || (content >= 5 && behaviour >= 3) || (content >= 3 && behaviour >= 6) || (content >= 6 && noCheck)
    || (content >= 3 && soft >= 6 && noCheck) || behaviour >= 9;
  const verdict = block ? "block" : score >= SPAM_FLAG_SCORE ? "flag" : "pass";
  return { score, verdict, reasons };
}

async function verifyTurnstile(env, token, ip) {
  if (!env.TURNSTILE_SECRET) return "off";
  if (!token) return "missing";
  try {
    const response = await fetch("https://challenges.cloudflare.com/turnstile/v0/siteverify", {
      method: "POST",
      headers: { "Content-Type": "application/x-www-form-urlencoded" },
      body: new URLSearchParams({ secret: env.TURNSTILE_SECRET, response: token, remoteip: ip }),
    });
    const result = await response.json();
    if (!result.success) return "failed";
    if (result.hostname && result.hostname !== SITE_DOMAIN && !result.hostname.endsWith(`.${SITE_DOMAIN}`)) return "failed";
    return "passed";
  } catch (error) {
    // Cloudflare unreachable: neither punish nor trust the visitor.
    return "unchecked";
  }
}

// Forms sent from one network in the current hour. In-memory per isolate
// plus a KV counter keyed by a hash of the IP (the IP itself is not stored).
async function recentFormsFromNetwork(env, ip) {
  const hour = new Date().toISOString().slice(0, 13);
  const digest = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(`${ip}|${hour}|enquiry`));
  const key = `rl:enq:${b64url(new Uint8Array(digest)).slice(0, 22)}`;
  tooManyRequests(key, 1000, 60 * 60 * 1000);
  let count = (contactHits.get(key) || []).length;
  if (env.CONTACT_KV) {
    try {
      const stored = Number(await env.CONTACT_KV.get(key)) || 0;
      count = Math.max(count, stored + 1);
      await env.CONTACT_KV.put(key, String(count), { expirationTtl: 2 * 60 * 60 });
    } catch (error) {
      // The counter is a convenience; the other checks still run.
    }
  }
  return count;
}

async function quarantine(env, record, assessment) {
  globalThis.console?.log("enquiry_blocked", record.reference, assessment.score, assessment.reasons.join("; ").slice(0, 400));
  if (!env.CONTACT_KV) return;
  try {
    const kept = {
      reference: record.reference, received_at: record.received_at, score: assessment.score, reasons: assessment.reasons,
      name: record.name, email: record.email, website: record.website, page: record.page,
      form_location: record.form_location, message: String(record.message || "").slice(0, 1500),
    };
    await env.CONTACT_KV.put(`spam:${record.reference}`, JSON.stringify(kept), { expirationTtl: SPAM_KEEP_SECONDS });
  } catch (error) {
    // Blocking must not depend on the copy.
  }
}

// Our own test submissions: emailed with [TEST] and never counted as a lead.
function isInternalTest(record) {
  return /\binternal (?:qa|test)\b/i.test(`${record.name} ${record.message}`);
}

async function handleEnquiry(request, env, ctx) {
  if (request.method === "OPTIONS") {
    return new Response(null, { status: 204, headers: { Allow: "POST, OPTIONS" } });
  }
  if (request.method !== "POST") {
    return json({ ok: false, code: "method_not_allowed" }, 405, { Allow: "POST, OPTIONS" });
  }

  const contentType = (request.headers.get("content-type") || "").toLowerCase();
  const wantsJson = contentType.includes("application/json");
  const raw = await request.text();
  if (raw.length > MAX_BODY_BYTES) {
    return respond(wantsJson, { ok: false, code: "too_large" }, 413);
  }

  let fields;
  try {
    fields = wantsJson ? JSON.parse(raw) : Object.fromEntries(new URLSearchParams(raw));
  } catch (error) {
    return respond(wantsJson, { ok: false, code: "bad_request" }, 400);
  }

  const clean = {};
  for (const [key, limit] of Object.entries(LIMITS)) {
    clean[key] = String(fields[key] ?? "").replace(/\r\n?/g, "\n").trim().slice(0, limit);
  }

  let reference = /^SD-[0-9]{8}-[A-Z0-9]{6}$/.test(clean.reference) ? clean.reference : makeReference();
  // The phone number is optional. Keep it only if it is a usable number.
  clean.phone = clean.phone ? normaliseVisitorPhone(clean.phone) || "" : "";

  const consent = String(fields.consent || "").toLowerCase();
  if (!clean.name || !EMAIL_RE.test(clean.email) || !["yes", "on", "true"].includes(consent)) {
    // Incomplete details are always refused, even when the hidden field is
    // filled: that field now only flags an enquiry (browser autofill can fill it).
    return respond(wantsJson, { ok: false, code: "invalid" }, 422);
  }

  const record = { ...clean, reference, received_at: new Date().toISOString() };
  // Approximate place from the network, only for visitors whose browser sent
  // a visit story (analytics consent). The IP address itself is never kept.
  if (record.journey) record.location = approximateLocation(request);

  // Spam check: hidden field, fill time, human check, sender network, wording.
  const ip = request.headers.get("CF-Connecting-IP") || "unknown";
  const startedAt = Number(fields.started_at || 0);
  const signals = {
    honeypot: String(fields.company_url || "").trim() !== "",
    tooFast: startedAt > 0 && Date.now() - startedAt < MIN_FILL_MS,
    turnstile: await verifyTurnstile(env, String(fields.turnstile_token || fields["cf-turnstile-response"] || ""), ip),
    recentFromNetwork: await recentFormsFromNetwork(env, ip),
  };
  const assessment = assessSpam(record, signals, await extraSpamRules(env));
  if (assessment.verdict === "block") {
    record.spam = assessment;
    await quarantine(env, record, assessment);
    // Quiet answer: the sender sees the thank-you page; nothing is emailed or measured.
    return respond(wantsJson, { ok: true, reference }, 200);
  }
  record.spam = assessment;
  record.test = isInternalTest(record);

  if (env.ENQUIRIES && typeof env.ENQUIRIES.put === "function") {
    try {
      await env.ENQUIRIES.put(reference, JSON.stringify(record), { expirationTtl: 60 * 60 * 24 * 180 });
    } catch (error) {
      // Storage is a convenience copy; email delivery below is what matters.
    }
  }

  if (!env.ENQUIRY_EMAIL || !env.ENQUIRY_TO || !env.ENQUIRY_FROM) {
    return respond(wantsJson, { ok: false, code: "not_configured", reference }, 503);
  }

  // Normal, human-checked enquiries must be verified (email code or SMS code)
  // before they reach the inbox. Flagged, test and unconfigured cases skip it.
  if (assessment.verdict === "pass" && !record.test && !wantsJson) {
    record.verification = "not verified"; // plain HTML post: no way to enter a code
  } else if (assessment.verdict === "pass" && !record.test && emailCodesConfigured(env)) {
    const stored = await holdForVerification(env, record, signals.turnstile, ip);
    if (stored === "pending") {
      return respond(wantsJson, { ok: true, verify: true, reference: record.reference, methods: verificationMethods(env, record), email_hint: maskEmail(record.email) }, 200);
    }
    if (stored === "held") {
      return respond(wantsJson, { ok: true, held: true, reference: record.reference, review: true }, 200);
    }
    // "unavailable": fall through and deliver, marked as not verified.
    record.verification = "not verified";
  }

  try {
    const message = buildMessage(env.ENQUIRY_FROM, env.ENQUIRY_TO, record);
    await env.ENQUIRY_EMAIL.send(new EmailMessage(env.ENQUIRY_FROM, env.ENQUIRY_TO, message));
  } catch (error) {
    return respond(wantsJson, { ok: false, code: "send_failed", reference }, 502);
  }

  // Only a delivered enquiry that passed the spam check may be measured as a
  // lead. Blocked, flagged and test submissions return ok without the marker.
  if (assessment.verdict === "flag" || record.test || record.verification === "not verified") {
    return respond(wantsJson, { ok: true, reference, review: true }, 200);
  }
  return respond(wantsJson, { ok: true, delivered: true, reference }, 200);
}

/* ---------------------------------------------------------------------
   Enquiry verification. A normal enquiry is held in KV (30 days) until the
   visitor proves a real inbox (6-digit code by email, Brevo) or a real phone
   (SMS code through Firebase Authentication). One of the two is required.
   Nothing is lost: enquiries never verified are summarised once a day by
   sendUnverifiedDigest(), and if a code service is down the enquiry is
   delivered at once, marked "[Not verified]".
   --------------------------------------------------------------------- */
const PENDING_KEEP_SECONDS = 30 * 24 * 60 * 60;
const CODE_TTL_MS = 15 * 60 * 1000;
const MAX_CODE_TRIES = 5;
const MAX_EMAIL_SENDS = 3;
const RESEND_GAP_MS = 60 * 1000;
const DEFAULT_EMAIL_DAILY_CAP = 100; // Brevo free plan allows 300 a day, shared with the phone reveal
const DEFAULT_SMS_DAILY_CAP = 20;
const DEFAULT_SMS_PER_NUMBER_DAY = 3;
const DEFAULT_SMS_PER_NETWORK_DAY = 5;
const DEFAULT_SMS_COUNTRIES = "91";   // calling codes, comma separated, set SMS_COUNTRIES in Cloudflare
const pendingKey = (reference) => `enqv:pending:${reference}`;
const dayStamp = () => new Date().toISOString().slice(0, 10);

function emailCodesConfigured(env) {
  return Boolean(env.CONTACT_KV && env.BREVO_API_KEY && env.VERIFY_FROM && env.VERIFY_SECRET);
}

function smsConfigured(env) {
  return Boolean(env.CONTACT_KV && env.FIREBASE_PROJECT_ID && env.FIREBASE_API_KEY && env.FIREBASE_AUTH_DOMAIN && env.FIREBASE_APP_ID);
}

function smsCountries(env) {
  return String(env.SMS_COUNTRIES || DEFAULT_SMS_COUNTRIES).split(",").map((code) => code.replace(/\D/g, "")).filter(Boolean);
}

function phoneCountryAllowed(env, phone) {
  const digits = String(phone || "").replace(/^\+/, "");
  return smsCountries(env).some((code) => digits.startsWith(code));
}

function verificationMethods(env, record) {
  const methods = [];
  if (emailCodesConfigured(env)) methods.push("email");
  if (smsConfigured(env) && record.phone && phoneCountryAllowed(env, record.phone)) methods.push("sms");
  return methods;
}

function maskEmail(email) {
  const [user, domain] = String(email).split("@");
  return `${user.slice(0, 2)}${"*".repeat(Math.max(1, Math.min(user.length - 2, 6)))}@${domain}`;
}

function verificationLine(record) {
  if (record.verification === "email") return "email code confirmed by the visitor";
  if (record.verification === "phone") return `phone confirmed by SMS code (${record.phone})`;
  if (record.verification === "not verified") return "NOT verified (code service unavailable or no code entered)";
  return "not required";
}

async function networkHash(request, tag) {
  const ip = request.headers.get("CF-Connecting-IP") || "unknown";
  return (await hashText(`${ip}|${tag}`)).slice(0, 24);
}

async function hashText(text) {
  const bytes = new Uint8Array(await crypto.subtle.digest("SHA-256", new TextEncoder().encode(text)));
  return Array.from(bytes, (byte) => byte.toString(16).padStart(2, "0")).join("");
}

async function bumpCounter(env, key, ttlSeconds) {
  const value = (Number(await env.CONTACT_KV.get(key)) || 0) + 1;
  await env.CONTACT_KV.put(key, String(value), { expirationTtl: ttlSeconds });
  return value;
}

// Stores the enquiry until verified. Returns "pending", "held" or "unavailable".
async function holdForVerification(env, record, turnstile, ip) {
  if (!emailCodesConfigured(env)) return "unavailable";
  try {
    if (await env.CONTACT_KV.get(pendingKey(record.reference))) record.reference = makeReference();
    const entry = {
      record, state: "pending", created: Date.now(), turnstile,
      emailSends: 0, lastSend: 0, tries: 0, digested: false,
    };
    // Visitors whose human check failed or was missing never trigger a code.
    if (!["passed", "unchecked", "off"].includes(turnstile)) entry.held = true;
    await env.CONTACT_KV.put(pendingKey(record.reference), JSON.stringify(entry), { expirationTtl: PENDING_KEEP_SECONDS });
    return entry.held ? "held" : "pending";
  } catch (error) {
    return "unavailable";
  }
}

async function loadPending(env, reference) {
  if (!env.CONTACT_KV || !/^SD-[0-9]{8}-[A-Z0-9]{6}$/.test(String(reference || ""))) return null;
  const entry = await env.CONTACT_KV.get(pendingKey(reference), "json");
  if (!entry || entry.state !== "pending") return null;
  return entry;
}

async function savePending(env, entry) {
  await env.CONTACT_KV.put(pendingKey(entry.record.reference), JSON.stringify(entry), { expirationTtl: PENDING_KEEP_SECONDS });
}

async function deliverRecord(env, record) {
  const message = buildMessage(env.ENQUIRY_FROM, env.ENQUIRY_TO, record);
  await env.ENQUIRY_EMAIL.send(new EmailMessage(env.ENQUIRY_FROM, env.ENQUIRY_TO, message));
}

async function readJsonBody(request) {
  const raw = await request.text();
  if (raw.length > 4000) return null;
  try {
    const body = JSON.parse(raw);
    return body && typeof body === "object" && !Array.isArray(body) ? body : null;
  } catch (error) {
    return null;
  }
}

async function handleVerification(request, env, ctx, action) {
  if (action === "options") {
    if (request.method !== "GET") return json({ ok: false, code: "method_not_allowed" }, 405);
    const sms = smsConfigured(env);
    return json({
      ok: true, email: emailCodesConfigured(env), sms,
      firebase: sms ? { apiKey: env.FIREBASE_API_KEY, authDomain: env.FIREBASE_AUTH_DOMAIN, projectId: env.FIREBASE_PROJECT_ID, appId: env.FIREBASE_APP_ID } : null,
    }, 200, { "Cache-Control": "no-store" });
  }
  if (request.method !== "POST") return json({ ok: false, code: "method_not_allowed" }, 405, { Allow: "POST" });
  const body = await readJsonBody(request);
  if (!body) return json({ ok: false, code: "bad_request" }, 400);
  const entry = await loadPending(env, body.reference).catch(() => null);
  if (!entry) return json({ ok: false, code: "not_found" }, 404);
  if (entry.held) return json({ ok: false, code: "held" }, 403);
  if (Date.now() - entry.created > 24 * 60 * 60 * 1000) return json({ ok: false, code: "expired" }, 410);

  if (action === "send-code") {
    if (body.method === "sms") return startSms(request, env, entry);
    return sendEmailCode(request, env, entry);
  }
  if (action === "verify") {
    return body.method === "sms" ? verifySms(env, entry, String(body.id_token || "")) : verifyEmailCode(env, entry, String(body.code || ""));
  }
  return json({ ok: false, code: "not_found" }, 404);
}

async function fallbackDeliver(env, entry) {
  entry.record.verification = "not verified";
  try {
    await deliverRecord(env, entry.record);
  } catch (error) {
    return json({ ok: false, code: "send_failed", reference: entry.record.reference }, 502);
  }
  entry.state = "delivered-unverified";
  await savePending(env, entry).catch(() => {});
  return json({ ok: true, fallback: true, reference: entry.record.reference, review: true });
}

async function sendEmailCode(request, env, entry) {
  if (!emailCodesConfigured(env)) return fallbackDeliver(env, entry);
  const now = Date.now();
  if (entry.emailSends >= MAX_EMAIL_SENDS) return json({ ok: false, code: "too_many_codes" }, 429);
  if (now - entry.lastSend < RESEND_GAP_MS) return json({ ok: false, code: "wait", retry_after: Math.ceil((RESEND_GAP_MS - (now - entry.lastSend)) / 1000) }, 429);
  // Abuse limits: one address cannot be mailed from many different enquiries,
  // and one network can only ask for a few codes an hour. Over a limit, the
  // enquiry is kept and summarised, never lost.
  const emailKey = `enqv:email:${(await hashText(entry.record.email.toLowerCase())).slice(0, 24)}`;
  const owner = await env.CONTACT_KV.get(emailKey);
  const ipKey = `enqv:ip:${await networkHash(request, "code")}:${new Date().toISOString().slice(0, 13)}`;
  const overNetwork = (Number(await env.CONTACT_KV.get(ipKey)) || 0) >= 5 || tooManyRequests(`enqcode:${ipKey}`, 5, 60 * 60 * 1000);
  if ((owner && owner !== entry.record.reference) || overNetwork) {
    entry.held = true;
    await savePending(env, entry);
    return json({ ok: false, code: "held" }, 403);
  }
  const dayKey = `enqv:emails:${dayStamp()}`;
  const cap = Number(env.ENQUIRY_EMAIL_DAILY_CAP) || DEFAULT_EMAIL_DAILY_CAP;
  if ((Number(await env.CONTACT_KV.get(dayKey)) || 0) >= cap) return fallbackDeliver(env, entry);

  const code = String(100000 + (crypto.getRandomValues(new Uint32Array(1))[0] % 900000));
  entry.codeHash = await hashText(`${entry.record.reference}:${code}:${env.VERIFY_SECRET}`);
  entry.codeExpires = now + CODE_TTL_MS;
  entry.tries = 0;
  const sent = await sendCodeEmail(env, entry.record.email, code);
  if (!sent) return fallbackDeliver(env, entry);
  entry.emailSends += 1;
  entry.lastSend = now;
  await Promise.all([
    savePending(env, entry),
    bumpCounter(env, dayKey, 2 * 86400),
    bumpCounter(env, ipKey, 2 * 3600),
    env.CONTACT_KV.put(emailKey, entry.record.reference, { expirationTtl: 10 * 60 }),
  ]);
  return json({ ok: true, sent: true, email_hint: maskEmail(entry.record.email) });
}

// The mail holds only the code: no link and no text typed by the sender,
// so it cannot be used to deliver anyone's message to a stranger.
async function sendCodeEmail(env, email, code) {
  try {
    const response = await fetch("https://api.brevo.com/v3/smtp/email", {
      method: "POST",
      headers: { "api-key": env.BREVO_API_KEY, "Content-Type": "application/json", Accept: "application/json" },
      body: JSON.stringify({
        sender: { name: "Sreejith Digital", email: env.VERIFY_FROM },
        to: [{ email }],
        subject: `${code} is your Sreejith Digital code`,
        textContent: `Your code is ${code}\n\nEnter it on the enquiry form within 15 minutes so your enquiry reaches me.\n\nIf you did not send an enquiry on sreejithdigital.com, ignore this email.\n\nSreejith, sreejithdigital.com`,
      }),
    });
    if (!response.ok) console.error("enquiry_code_send_failed", response.status);
    return response.ok;
  } catch (error) {
    console.error("enquiry_code_send_error", String(error));
    return false;
  }
}

async function finishVerified(env, entry, method) {
  entry.record.verification = method;
  try {
    await deliverRecord(env, entry.record);
  } catch (error) {
    return json({ ok: false, code: "send_failed", reference: entry.record.reference }, 502);
  }
  entry.state = "verified";
  entry.verified_at = new Date().toISOString();
  await env.CONTACT_KV.put(pendingKey(entry.record.reference), JSON.stringify(entry), { expirationTtl: 3 * 86400 }).catch(() => {});
  return json({ ok: true, delivered: true, reference: entry.record.reference });
}

async function verifyEmailCode(env, entry, code) {
  if (!entry.codeHash || Date.now() > entry.codeExpires) return json({ ok: false, code: "code_expired" }, 400);
  if (entry.tries >= MAX_CODE_TRIES) return json({ ok: false, code: "too_many_tries" }, 429);
  entry.tries += 1;
  const attempt = await hashText(`${entry.record.reference}:${code.replace(/\D/g, "")}:${env.VERIFY_SECRET}`);
  if (attempt !== entry.codeHash) {
    await savePending(env, entry);
    return json({ ok: false, code: "wrong_code", tries_left: Math.max(0, MAX_CODE_TRIES - entry.tries) }, 400);
  }
  return finishVerified(env, entry, "email");
}

/* SMS through Firebase Authentication. Firebase sends the text from the
   visitor's browser, so before the browser is allowed to ask, the Worker
   applies its own limits per number, per network and per day. */
async function startSms(request, env, entry) {
  if (!smsConfigured(env) || !entry.record.phone || !phoneCountryAllowed(env, entry.record.phone)) {
    return json({ ok: false, code: "sms_unavailable" }, 400);
  }
  const day = dayStamp();
  const numberKey = `enqv:smsnum:${(await hashText(entry.record.phone)).slice(0, 24)}:${day}`;
  const netKey = `enqv:smsnet:${await networkHash(request, "sms")}:${day}`;
  const dayKey = `enqv:sms:${day}`;
  const [number, network, total] = await Promise.all([numberKey, netKey, dayKey].map(async (key) => Number(await env.CONTACT_KV.get(key)) || 0));
  if (number >= (Number(env.SMS_PER_NUMBER_DAY) || DEFAULT_SMS_PER_NUMBER_DAY)
    || network >= (Number(env.SMS_PER_NETWORK_DAY) || DEFAULT_SMS_PER_NETWORK_DAY)
    || total >= (Number(env.SMS_DAILY_CAP) || DEFAULT_SMS_DAILY_CAP)) {
    return json({ ok: false, code: "sms_limit" }, 429);
  }
  await Promise.all([bumpCounter(env, numberKey, 2 * 86400), bumpCounter(env, netKey, 2 * 86400), bumpCounter(env, dayKey, 2 * 86400)]);
  return json({ ok: true, phone: entry.record.phone });
}

let jwksCache = { keys: null, until: 0 };

async function firebaseKeys() {
  if (jwksCache.keys && Date.now() < jwksCache.until) return jwksCache.keys;
  const response = await fetch("https://www.googleapis.com/service_accounts/v1/jwk/securetoken@system.gserviceaccount.com");
  if (!response.ok) throw new Error("jwks");
  jwksCache = { keys: (await response.json()).keys || [], until: Date.now() + 60 * 60 * 1000 };
  return jwksCache.keys;
}

// Checks a Firebase ID token the way Google documents: RS256 signature from
// Google's published keys, issuer, audience, expiry and sign-in provider.
async function verifyFirebaseToken(env, token) {
  const parts = token.split(".");
  if (parts.length !== 3) return null;
  const decode = (part) => JSON.parse(new TextDecoder().decode(b64urlDecode(part)));
  const header = decode(parts[0]);
  const claims = decode(parts[1]);
  if (header.alg !== "RS256") return null;
  const jwk = (await firebaseKeys()).find((key) => key.kid === header.kid);
  if (!jwk) return null;
  const key = await crypto.subtle.importKey("jwk", jwk, { name: "RSASSA-PKCS1-v1_5", hash: "SHA-256" }, false, ["verify"]);
  const valid = await crypto.subtle.verify("RSASSA-PKCS1-v1_5", key, b64urlDecode(parts[2]), new TextEncoder().encode(`${parts[0]}.${parts[1]}`));
  const now = Math.floor(Date.now() / 1000);
  if (!valid || claims.aud !== env.FIREBASE_PROJECT_ID || claims.iss !== `https://securetoken.google.com/${env.FIREBASE_PROJECT_ID}`
    || !(claims.exp > now) || claims.iat > now + 60 || !claims.sub || !(now - Number(claims.auth_time || 0) < 600)
    || !claims.firebase || claims.firebase.sign_in_provider !== "phone") return null;
  return claims;
}

async function verifySms(env, entry, token) {
  if (!smsConfigured(env) || !token) return json({ ok: false, code: "sms_unavailable" }, 400);
  let claims = null;
  try {
    claims = await verifyFirebaseToken(env, token);
  } catch (error) {
    // Google's keys unreachable: the visitor can still use the email code.
    return json({ ok: false, code: "sms_unavailable" }, 503);
  }
  if (!claims || claims.phone_number !== entry.record.phone) return json({ ok: false, code: "wrong_code" }, 400);
  return finishVerified(env, entry, "phone");
}

// Once a day: one email listing enquiries older than two hours that were
// never verified. Sent only when there are any; each is listed once.
async function sendUnverifiedDigest(env) {
  if (!env.CONTACT_KV || !env.ENQUIRY_EMAIL || !env.ENQUIRY_TO || !env.ENQUIRY_FROM) return 0;
  const waiting = [];
  let cursor;
  do {
    const page = await env.CONTACT_KV.list({ prefix: "enqv:pending:", cursor });
    for (const item of page.keys) {
      const entry = await env.CONTACT_KV.get(item.name, "json");
      if (entry && entry.state === "pending" && !entry.digested && Date.now() - entry.created > 2 * 60 * 60 * 1000) waiting.push([item.name, entry]);
    }
    cursor = page.list_complete ? undefined : page.cursor;
  } while (cursor);
  if (!waiting.length) return 0;
  const shown = waiting.slice(0, 30);
  const lines = [
    `${waiting.length} enquiry(ies) were sent on the website but never confirmed with a code.`,
    "They are real submissions that passed the spam check. Reply if they look genuine. Copies are kept 30 days.",
    "",
    ...shown.flatMap(([, entry]) => {
      const r = entry.record;
      return [
        `Reference: ${r.reference}   Received: ${r.received_at}`,
        `Name: ${r.name}   Email: ${r.email}   Phone: ${r.phone || "—"}`,
        `Website: ${r.website || "—"}   Form: ${r.form_location || "—"}`,
        `Message: ${String(r.message || "—").replace(/\s+/g, " ").slice(0, 300)}`,
        "",
      ];
    }),
    ...(waiting.length > shown.length ? [`…and ${waiting.length - shown.length} more, kept in storage for 30 days.`] : []),
  ].join("\r\n");
  const domain = String(env.ENQUIRY_FROM).split("@")[1] || "sreejithdigital.com";
  const message = [
    `From: Sreejith Digital website <${headerSafe(env.ENQUIRY_FROM)}>`,
    `To: <${headerSafe(env.ENQUIRY_TO)}>`,
    `Subject: ${encodeWord(`[Unverified] ${waiting.length} enquiry(ies) not confirmed`)}`,
    `Message-ID: <digest.${Date.now()}@${headerSafe(domain)}>`,
    `Date: ${new Date().toUTCString()}`,
    "MIME-Version: 1.0", "Content-Type: text/plain; charset=UTF-8", "Content-Transfer-Encoding: base64",
  ].join("\r\n") + `\r\n\r\n${wrapBase64(base64Utf8(lines))}\r\n`;
  await env.ENQUIRY_EMAIL.send(new EmailMessage(env.ENQUIRY_FROM, env.ENQUIRY_TO, message));
  for (const [name, entry] of waiting) {
    entry.digested = true;
    await env.CONTACT_KV.put(name, JSON.stringify(entry), { expirationTtl: PENDING_KEEP_SECONDS }).catch(() => {});
  }
  return waiting.length;
}

function approximateLocation(request) {
  const cf = (request && request.cf) || {};
  return [cf.city, cf.region, cf.country].map((part) => String(part || "").replace(/[\t\r\n]+/g, " ").trim().slice(0, 60)).filter(Boolean).join(", ");
}

// One tab-separated line matching the columns of the "Enquiry to client"
// sheet: Date, Reference, Name, Form page, Landed on, Arrived from,
// Campaign, Service, Status, Visit no., Device, Location, Path.
// Pasted into column A it fills one row.
function leadSheetRow(record) {
  // A cell that starts with = + - or @ would run as a formula when the row is
  // pasted into a spreadsheet, so a leading apostrophe keeps it as plain text.
  const cell = (value) => {
    const text = String(value || "").replace(/[\t\r\n]+/g, " ").trim();
    return /^[=+\-@]/.test(text) ? `'${text}` : text;
  };
  return [
    cell(String(record.received_at || "").slice(0, 10)),
    cell(record.reference),
    cell(record.name),
    cell(record.page),
    cell(record.landing_page),
    cell(record.arrived_from),
    cell(record.campaign),
    cell(record.service),
    record.test ? "Test" : record.spam && record.spam.verdict === "flag" ? "Possible spam" : "Open",
    cell(record.visit_number),
    cell(record.device),
    cell(record.location),
    cell(record.journey_path),
  ].join("\t");
}

// The visit story the visitor's browser sent (analytics consent only), with
// the approximate place and a way to find the matching Clarity recording.
function visitStory(record) {
  if (!record.journey) return [];
  return [
    "Visit story (how this person arrived and what they did before writing):",
    `Arrived:   ${record.arrived_at || "—"}`,
    `Location:  ${record.location || "—"} (approximate, from their network)`,
    ...String(record.journey).split("\n"),
    `Recording: in Microsoft Clarity, filter Custom tags > enquiry_ref = ${record.reference}`,
    "",
  ];
}

function buildMessage(from, to, record) {
  const flagged = record.spam && record.spam.verdict === "flag";
  const verifiedTag = record.verification === "email" ? "[Verified email] " : record.verification === "phone" ? "[Verified phone] " : record.verification === "not verified" ? "[Not verified] " : "";
  const prefix = (record.test ? "[TEST] " : flagged ? "[Possible spam] " : "") + verifiedTag;
  const subject = `${prefix}${record.offer || "Enquiry"} — ${record.name} [${record.reference}]`;
  const body = [
    "New enquiry from sreejithdigital.com",
    ...(record.test ? ["", "TEST SUBMISSION: not a real lead, not counted in analytics."] : []),
    ...(flagged
      ? ["", `Spam check: score ${record.spam.score}, so this may be a sales pitch or spam. It was not counted as a lead.`,
         `Why: ${record.spam.reasons.join("; ")}`,
         "If it is a real enquiry, reply as normal and change its status in the lead sheet to Open."]
      : []),
    "",
    `Reference: ${record.reference}`,
    `Verification: ${verificationLine(record)}`,
    `Received:  ${record.received_at}`,
    `Type:      ${record.offer || "—"}`,
    `Form:      ${record.form_location || "—"} (${record.page || "—"})`,
    `Came from: ${record.came_from || "—"}`,
    `Landed on: ${record.landing_page || "—"} (first page this visit)`,
    `Arrived from: ${record.arrived_from || "—"}`,
    `Campaign:  ${record.campaign || "—"}`,
    "",
    `Name:      ${record.name}`,
    `Email:     ${record.email}`,
    `Phone:     ${record.phone || "—"}`,
    `Website:   ${record.website || "—"}`,
    `Service:   ${record.service || "—"}`,
    `Service fee budget: ${record.budget || "—"}`,
    "",
    "Message:",
    record.message || "—",
    "",
    "Reply directly to this email to answer the enquiry.",
    "",
    ...visitStory(record),
    "Lead sheet row (copy the line below into the next empty row, column A):",
    leadSheetRow(record),
  ].join("\r\n");

  const domain = String(from).split("@")[1] || "sreejithdigital.com";
  const headers = [
    `From: Sreejith Digital website <${headerSafe(from)}>`,
    `To: <${headerSafe(to)}>`,
    `Reply-To: ${encodeWord(record.name)} <${headerSafe(record.email)}>`,
    `Subject: ${encodeWord(subject)}`,
    `Message-ID: <${record.reference}.${Date.now()}@${headerSafe(domain)}>`,
    `Date: ${new Date().toUTCString()}`,
    "MIME-Version: 1.0",
    "Content-Type: text/plain; charset=UTF-8",
    "Content-Transfer-Encoding: base64",
  ];
  return `${headers.join("\r\n")}\r\n\r\n${wrapBase64(base64Utf8(body))}\r\n`;
}

function headerSafe(value) {
  return String(value).replace(/[\r\n<>]/g, "").trim();
}

function encodeWord(value) {
  const text = String(value).replace(/[\r\n]/g, " ");
  return /^[\x20-\x7E]*$/.test(text) && !/[=?"]/.test(text) ? text : `=?UTF-8?B?${base64Utf8(text)}?=`;
}

function base64Utf8(text) {
  const bytes = new TextEncoder().encode(text);
  let binary = "";
  for (const byte of bytes) binary += String.fromCharCode(byte);
  return btoa(binary);
}

function wrapBase64(value) {
  return value.replace(/.{1,76}/g, "$&\r\n").trim();
}

function makeReference() {
  const now = new Date();
  const pad = (number) => String(number).padStart(2, "0");
  const date = `${now.getUTCFullYear()}${pad(now.getUTCMonth() + 1)}${pad(now.getUTCDate())}`;
  const random = crypto.getRandomValues(new Uint8Array(4));
  const code = Array.from(random, (byte) => byte.toString(36).toUpperCase().padStart(2, "0")).join("").slice(0, 6);
  return `SD-${date}-${code.padEnd(6, "0")}`;
}

function json(payload, status = 200, extraHeaders = {}) {
  return new Response(JSON.stringify(payload), {
    status,
    headers: { "Content-Type": "application/json; charset=utf-8", "Cache-Control": "no-store", ...extraHeaders },
  });
}

function respond(wantsJson, payload, status) {
  if (wantsJson) return json(payload, status);
  // No-JavaScript form post: send people somewhere useful either way.
  if (payload.ok) {
    return new Response(null, { status: 303, headers: { Location: `/thank-you/?ref=${encodeURIComponent(payload.reference || "")}` } });
  }
  const html = `<!doctype html><html lang="en-IN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex"><title>Enquiry not sent | Sreejith Digital</title></head><body style="font-family:system-ui,sans-serif;max-width:40rem;margin:4rem auto;padding:0 1rem;line-height:1.6"><h1>Your enquiry wasn’t sent</h1><p>Please email <a href="mailto:hello@sreejithdigital.com">hello@sreejithdigital.com</a> with your website and goal, or go back and try again.</p><p><a href="/contact/">Back to the contact page</a></p></body></html>`;
  return new Response(html, { status, headers: { "Content-Type": "text/html; charset=utf-8", "Cache-Control": "no-store" } });
}
