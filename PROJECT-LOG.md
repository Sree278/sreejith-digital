# Project log — sreejithdigital.com

Newest first. Each entry records what changed, why, the evidence, and what comes next.

| Resource | Where |
| --- | --- |
| Strategy, milestones, KPIs | [`SEO-STRATEGY.md`](SEO-STRATEGY.md) |
| Live tracker (milestones, actions, KPIs, 20 keywords) | https://claude.ai/artifact/Vf1ESoPRJQ3FEnYbBuLxpG |
| Case study deck (updated after each task) | https://claude.ai/artifact/QNtkQzmRkkaafw8Jju5Kae |
| Deployment and owner checklist | [`DEPLOYMENT.md`](DEPLOYMENT.md) |

---

## Phase P1 — Clear SEO and Google Ads pricing (28 Nov 2026)

**What:** Added the owner's approved SEO and Google Ads monthly plans, time limits and hourly support fees to service pages, and added pricing summaries to location pages. Clarified the enquiry form's service-fee budget and separated Google advertising spend.

**Why:** Help prospective clients choose support that matches their needs and budget while setting clear expectations for scope and time.

**When:** 28 Nov 2026. **Where:** Site generator, generated service and location pages, enquiry forms, privacy wording, enquiry Worker and email fallback. **How:** Reused a shared pricing component, linked location summaries to the full plans, kept the existing form field, and aligned the email labels.

**Evidence:** Owner confirmed the three monthly fees, monthly hour limits, and hourly fees in this chat. The generator rebuilt 53 indexable pages; JavaScript syntax checks and generated-price checks passed.

**Open:** Review and publish through the applicable release workflow; verify the rendered pages and enquiry flow after deployment. Location-specific fee differences are not approved and are not presented as market prices.

---

## Phase S2 — Buyer clarity and accurate article dates (28 Nov 2026)

**What:** Expanded consulting deliverables and responsibilities; removed unsupported India-wide pricing generalizations and the Kochi ranking timeline; omitted unverified shared article dates from visible bylines, Open Graph and article schema; corrected FAQ rich-result guidance.

**Why:** Buyers need a clear, honest scope and reliable information; article dates should reflect their actual publication or significant update, not a site-wide default.

**When:** 28 Nov 2026. **Where:** scripts/generate_site.py, generated public pages, SEO-STRATEGY.md and this log. **How:** Reviewed the existing consulting and location copy, compared Google Search guidance, updated the generator and rebuilt the site.

**Evidence:** The consultant-versus-agency guide entered the repository on 28 Nov, while the previous shared date said 27 Nov. Google stopped displaying FAQ rich results on 7 May 2026 and says publication dates should reflect real dates. Search Console data is still insufficient to select keywords by performance.

**Open:** Confirm actual per-article dates before publishing them; review remaining city pages for distinctive value and freshness; validate eligible structured data with Google's Rich Results Test and confirm business days. Owner merge, deployment and live verification remain pending.

---

## Phase S1 — Evidence-led SEO foundations (28 Nov 2026)

**What:** Documented a Google Search competitor snapshot and phased SEO programme; removed unverified shared modification dates from the sitemap and WebPage schema; clarified the case study's AI Overview observation.

**Why:** Google result positions depend on context, and similarity to source text does not establish ranking or citation causation. Search engines should receive modification dates only when accurate per page.

**When:** 28 Nov 2026. **Where:** SEO-STRATEGY.md, scripts/generate_site.py and generated public pages and sitemap. **How:** Reviewed competitor pages, Google Search Central guidance, Search Console and one Google India results page; regenerated the site.

**Evidence:** The Search Console Web report showed zero clicks and impressions for the available 26 Nov data; indexing was still processing. A Chennai desktop search for “seo consultant in india” showed MysticDigi first among web results, below the AI Overview and local results. This is a dated observation, not a universal ranking. Google says sitemap lastmod should reflect significant changes and be consistently accurate.

**Open:** Recheck Search Console as data matures; audit location pages for distinct value and article-specific dates; evaluate priority service pages and use only verifiable client proof. Release and live verification remain pending.

---

## 2026-11-28 — Phone safeguards switched on

- Turnstile widget created and enforced on `/api/contact` (a request without a token is refused with `challenge_failed`). The widget renders on `/contact/`.
- KV namespace `sreejith-contact` bound as `CONTACT_KV`: daily reveal cap of 20 and single-use email links. Main build succeeded.
- 28 Nov 2026: Brevo domain authenticated, sender added, send-only API key and Worker secrets set; email-link verification switched ON. Open: end-to-end test with a real inbox.

## 2026-11-28 — Phone safeguards stage 2 (code)

- `/api/contact` can now require a signed, 30-minute email link before showing the number (`/api/contact/verify`), enforce a daily reveal cap via KV, and check Turnstile. Each piece activates only when its secret or binding exists; production behaviour is unchanged until then. Steps in `DEPLOYMENT.md`.

## 2026-11-28 — Owner inputs recorded

**Recorded:** Mindtech Solutions naming and ranking publication approved by the client (by phone, confirmed by owner). No LinkedIn or headshot yet, so `OWNER_PROFILES` and `OWNER_PHOTO` stay empty and no `sameAs` is published.
**Site impact:** none — Mindtech is already named on the case study, location and homepage proof.
**Next:** owner sets `CONTACT_PHONE`; ask Mindtech for a one-line email confirming the permission; create LinkedIn and a headshot when ready, then add them.

---

## 2026-11-28 — Visitor number required, hours, SEO since 2015

**Why:** owner asked that visitors give their own mobile number (like the email) before the phone is shown, and supplied working hours and the year he started in SEO.
**Changed:** `/api/contact` now also validates the visitor's mobile (Indian mobile or international; rejects fillers like 9999999999 and 1234567890) and includes it in the owner's notification. Contact form has the new field. "SEO since 2015" added to the About hero, homepage trust list and Person schema description. Working hours 9am–6pm IST added to the contact page and `openingHoursSpecification` (Monday–Friday assumed). Release 2026-11-28.3.
**Not stored in repo:** the phone number itself — it must be set as the `CONTACT_PHONE` Cloudflare secret by the owner (see DEPLOYMENT.md).
**Evidence:** 14 phone/email gating cases tested; contact page rendered at 390 and 1280 px, no overflow; invalid number blocked client-side and a valid one sends `visitor_phone`.
**Open:** set the secret; confirm working days; profile links, headshot, Mindtech permission.

---

## 2026-11-28 — Area address in schema and gated phone number

**Why:** owner confirmed Perungalathur, Chennai 600063 and wants the phone number hidden from scrapers and spam, shown only after a legitimate email.
**Changed:** postal code 600063 in Organization/ProfessionalService schema and a visible "where I work from" panel on `/contact/` (area only; no flat or street). New `/api/contact` Worker route: email format, disposable/relay blocklist, reputable-provider allowlist, MX check for other domains, honeypot, time check, per-IP/email limits, optional Turnstile; the number comes from the `CONTACT_PHONE` secret. Every reveal emails the owner the visitor's address. Privacy page updated. Release 2026-11-28.2.
**Not in schema:** no `telephone` property, on purpose, so scrapers cannot read it.
**Evidence:** 11 gating cases tested (valid, disposable, relay, no-MX, malformed, honeypot, rate limit, unset secret); contact page rendered at 390 and 1280 px with no overflow; reveal flow tested in a browser with a mocked endpoint.
**Open:** owner must set `CONTACT_PHONE` (and optionally Turnstile) — see DEPLOYMENT.md.

---

## 2026-11-28 — Gap plan against Jijo Joseph

**Why:** owner wants to compete with jijojosephseo.in for Kerala and India rankings.
**Changed:** `SEO-STRATEGY.md` section 18 — competitor snapshot (sitemaps and homepage), winnable-now vs later keyword tiers, actions. Docs only; no site change.
**Evidence:** page sitemap ~26 URLs, post sitemap 36 URLs, homepage claims fetched 28 Nov 2026. No backlink or traffic data.
**Next:** industry-in-Kerala pages, pricing and agency-vs-expert pages (done in the next entry), reviews and referring domains.

---

## 2026-11-28 — "SEO consultant India" page set and pricing

**Why:** SERP checks (28 Nov) showed MysticDigi and Jijo Joseph winning "seo consultant in india" with a dedicated page and price/experience in the snippet; Google's AI Overview for "seo expert in india" quotes ₹ ranges. We had neither.
**Changed:** `/services/seo-consulting/` retargeted to "SEO consultant in India" (title, meta, intro, 2 new FAQs incl. price range); `/resources/seo-cost-india/` gained a dated "published price ranges" section; new guide `/resources/seo-consultant-vs-agency-india/`; homepage guide links updated. Release 2026-11-28.1.
**Pricing source:** owner-approved placeholder ₹10,000–₹50,000/month market range (published Kerala packages, Nov 2026; AI summary on Google India, 28 Nov). Own quote left "set after a free review" until owner supplies a figure.
**Evidence:** rebuilt 53 pages; 0 matches for independent/freelanc in `public/`.
**Next:** owner supplies PIN code, phone/WhatsApp, profile URLs; then add schema contact/sameAs and start citations.

---

## 2026-11-27 — Measurement live: GTM, GA4, Clarity (release 2026-11-27.5)

- **Set up:** GA4 account "Sreejith Digital" → property `sreejithdigital.com` (565911323), web stream `G-EP5M7JTRXK`, enhanced measurement on, event and user data retention 14 months, linked to the Search Console Domain property. Microsoft Clarity project `zkbxk7xkbk`. Google Tag Manager web container `GTM-K4MJL3SM` (version 2 published) with the GA4 Google tag, GA4 event tags for `generate_lead` and `form_start`, and the Clarity tag.
- **Changed in the repo:** `GTM_CONTAINER_ID` in the generator; `main.js` loads GTM only after "Allow analytics", sets Consent Mode v2 defaults (analytics granted, all ad signals denied) and pushes `form_start` / `generate_lead` to the dataLayer; privacy policy names GTM and says advertising cookies stay off.
- **Why:** owner plans Google Ads and conversion tracking; one GTM container lets Ads conversion tags be added later without code changes. Loading GTM only after consent keeps the DPDP-based privacy promise ("nothing loads unless you allow it").
- **Evidence:** headless Chromium against the built site: before consent no third-party request and the banner shows; after "Allow" one request to `gtm.js?id=GTM-K4MJL3SM` with the consent defaults in the dataLayer; on `/thank-you/?ref=…` the dataLayer gets `{event: "generate_lead", reference}`; after "No thanks" and a reload, no third-party request. The published container (`gtm.js`) contains `G-EP5M7JTRXK`, `zkbxk7xkbk`, `generate_lead` and `form_start`.
- **Next:** mark `generate_lead` as a GA4 key event when it first arrives; add an advertising consent choice before any Google Ads tag.

---

## 2026-11-27 — Domain hardening (Cloudflare) + release 2026-11-27.4

- **Changed in Cloudflare:** Always Use HTTPS on; minimum TLS 1.2; SSL Full (strict); HSTS 6 months with includeSubDomains (no preload); Certificate Transparency alerts on; `www` record + 301 Redirect Rule to the apex (path and query kept); DNSSEC on; Email Routing `hello@` → owner inbox with SPF, DKIM and DMARC `p=reject`; Google Search Console Domain property and Bing Webmaster Tools verified by DNS, sitemap submitted to both; Worker secret `ENQUIRY_TO` added.
- **Changed in the repo (release 2026-11-27.4):** `[[send_email]]` binding enabled so the form emails enquiries directly; favicon set added (`/favicon.ico` 16/32/48, `/apple-touch-icon.png` 180, 192 and 512 PNG icons, `/site.webmanifest`) and linked on every page; `logo` ImageObject added to the ProfessionalService schema; DEPLOYMENT.md records the hardened settings.
- **Why:** `http://` and `https://` both returned 200 (every page existed twice); `www` did not resolve; TLS 1.0 was accepted; the site and schema listed `hello@sreejithdigital.com` while the domain had no MX, so enquiries bounced; nothing was verified in a search console; Google needs a crawlable favicon that is a multiple of 48 px; production was two releases behind `main`.
- **Root cause of stale deploys (fixed):** the Cloudflare Workers and Pages GitHub App only had access to `Sree278/dotmiracle`, so Workers Builds showed "disconnected from your Git account" and merges to `main` started no build. `Sree278/sreejith-digital` was added to the app's repository access (owner confirmed with passkey); the warning is gone. Release 27.4 was built by hand at 18:15 UTC.
- **Evidence:** SSL Labs A+ on all four edge IPs (TLS 1.2/1.3 only, HSTS present). DNS-over-HTTPS: DS + AD=true, MX ×3, SPF, DMARC. `http://sreejithdigital.com/about/?a=1` → 301 `https://sreejithdigital.com/about/?a=1`; `https://www.sreejithdigital.com/services/local-seo/?utm_source=x` → 301 to the apex with the query. Release 27.2 on production: 52 sitemap URLs all 200, self-canonical, one H1, unique titles and descriptions, valid JSON-LD, 0 broken internal links; 390 px and 1280 px renders with no overflow or console errors (Tamil Nadu brief section 4 item 4: PASS). Release 27.4 locally: 54 HTML files, valid JSON-LD, icon links on every page, `wrangler deploy --dry-run` lists `env.ENQUIRY_EMAIL (Send Email)`.
- **Registrar:** transfer lock, WHOIS privacy and auto-renew on; expires 26 Nov 2027.
- **Verified live (release 2026-11-27.4):** `/favicon.ico`, `/apple-touch-icon.png`, `/site.webmanifest` (`application/manifest+json`) and both PNG icons return 200; the logo is in the schema; all 52 URLs 200 with self-canonicals and valid JSON-LD. A test email to `hello@` shows **Forwarded** in the Email Routing activity log. A test enquiry from `/free-seo-review/` returned 200, landed on `/thank-you/?ref=SD-20261127-6EP28L`, and the email from `website@sreejithdigital.com` arrived in the Gmail inbox (not spam). Crawler Hints (IndexNow) turned on with the owner's OK. Billing: the four "payment failed" notices were retries; every invoice is paid and two cards are on file, so auto-renew can charge.
- **Next (owner):** request indexing for `/`, `/about/`, the case study and `/free-seo-review/` in Search Console; GA4 and Clarity IDs.

---

## 2026-11-27 — Positioning reworded: no "independent" / "freelancer"

**Why:** the site should read as a senior, master-level SEO specialist, not a solo freelancer.
**Changed:** every self-description in `scripts/generate_site.py` (titles, H1s, meta, FAQs incl. Tamil Nadu pages, schema job title, byline, footer, OG image) now says "SEO expert / senior SEO consultant"; agency-vs-expert FAQs say "dedicated expert". Competitor SERP notes say "individual consultants". Positioning lines in `SEO-STRATEGY.md` and the TN brief updated. OG image SVG and PNG regenerated.
**Kept on purpose:** search-query data in `SEO-STRATEGY.md` (e.g. "freelance seo expert india") because it records what people type, not our wording.
**Evidence:** site rebuilt; 0 matches for independent/freelanc across `public/`.

---

## 2026-11-27 — Tamil Nadu hub and three city pages (release 2026-11-27.2)

- **Changed:** refactored `KERALA_CITIES` into `STATE_CITIES = {"kerala": [...], "tamil-nadu": [...]}`, generalised `city_place()`, `state_city_cards()` and `state_city_page()`, added `/locations/tamil-nadu/`, `/locations/tamil-nadu/coimbatore/`, `/locations/tamil-nadu/madurai/` and `/locations/tamil-nadu/salem/`, added Chennai/home-page/locations-hub linking, nested Service schema, FAQPage schema, four-level breadcrumbs, ItemList entries, `areaServed` entries and five `_redirects` rules. `SITE_VERSION` is `2026-11-27.2`; Kerala city data, entity answers, `areaServed` nodes and non-shared visible content remain unchanged.
- **Why:** the brief’s demand gate and city-name test. Each new page has four verified sectors, two search-behaviour paragraphs, ten localities, five city-specific FAQs, one company-vs-independent FAQ and three dated page-1 observations from real logged-out Google India searches. No Tamil-language consulting, local office, local client result, "best" or "No. 1" claim was added.
- **Evidence — local facts:** Coimbatore district economy and hospitals ([economy](https://coimbatore.nic.in/economy/), [hospitals](https://coimbatore.nic.in/public-utility-category/hospitals/)) plus ward/pincode locality lists; Madurai district tourism, industries and colleges ([tourism](https://madurai.nic.in/tourist-places/), [industries](https://madurai.nic.in/industries-commerce/), [colleges](https://madurai.nic.in/public-utility-category/colleges/)) plus [Aravind Eye Hospital](https://uat.aravind.org/hospitals/madurai/); Salem district economy, GI and transport pages ([at a glance](https://salem.nic.in/about-district/salem-at-a-glance/), [GI](https://salem.nic.in/geographical-indications), [tourism](https://salem.nic.in/tourism-2/)) plus Salem locality/municipal-zone lists. Wikipedia city/district pages were used for schema `sameAs` URLs.
- **Evidence — page-1 snapshots:** logged-out Google India searches with `gl=in`, `hl=en`, `pws=0` and `num=10` for `seo expert in coimbatore`, `seo company in coimbatore`, `seo expert in madurai`, `seo company in madurai`, `seo expert in salem` and `seo company in salem`, checked 27 Nov 2026. Snapshot sections were included because real results were retrievable; none were invented.
- **Evidence — checks:**
  - `python3 scripts/generate_site.py`: `Generated 52 indexable pages plus thank-you, 404.html, sitemap.xml and version.txt`

```text
Titles unique and <=62 chars: PASS
Descriptions unique and 70-160 chars: PASS
Exactly one H1 per HTML file: PASS
All JSON-LD parses: PASS
Self-referencing canonicals on indexable pages: PASS
Every internal href resolves: PASS
Sitemap complete: PASS
Kerala content unchanged (excluding shared components): PASS
  /locations/tamil-nadu/coimbatore/ vs /locations/tamil-nadu/madurai/: 57.0%
  /locations/tamil-nadu/coimbatore/ vs /locations/tamil-nadu/salem/: 55.6%
  /locations/tamil-nadu/madurai/ vs /locations/tamil-nadu/salem/: 57.9%
  maximum: 57.9%
City-name similarity <=60%: PASS
Tamil Nadu guardrails: PASS
Section 4 item 4 (390 px / 1280 px headless Chrome render): PENDING INSTRUCTOR
HTML files: 54; sitemap URLs: 52; redirect sources: 47
Overall section 4 items 1-3: PASS
```

- **Guardrails:** section 4 item 4 (390 px / 1280 px headless Chrome render) is pending with the instructor by reassignment; no browser tooling was installed. Deployment, PR creation and PR merging were not performed; section 6 of the brief is instructor-handled.
- **Next:** instructor runs the 390 px / 1280 px render check on the pushed branch, then handles deployment; measure impressions per Tamil Nadu city page in Search Console from M1.

---

## 2026-11-27 — Keyword research with more free tools

- Added Google and Bing autosuggest, YouTube autosuggest, Google Trends, and Ahrefs' free keyword generator and backlink checker to the Keyword Planner, AnswerThePublic and LSIGraph data. `SEO-STRATEGY.md` §6 is now a data-backed keyword → page map.
- Findings: Kerala has India's highest Trends interest in "seo expert" (down 50% YoY). "seo expert in kerala", "seo expert in kochi", "seo company in kerala" and "seo services in chennai" are all Ahrefs "Easy". Chennai leads both "seo company in" and "seo services in" suggestions. Tamil Nadu tier-2 cities dominate "seo company in" suggestions.
- Competitor authority: Nikhil DR 55, Jijo DR 32, Prasad DR 18, Sreehari DR 0 (still #2 in Kochi).
- Shipped: AI search service title targets "AI SEO expert"; Chennai description and FAQ cover "SEO services/company in Chennai"; Trivandrum and Calicut FAQs cover the "SEO company" phrasing, which outnumbers "SEO expert" in Trivandrum.
- Correction: a batched Ahrefs check first showed DR 32 against sreejithdigital.com. A one-at-a-time recheck showed DR 0 and 0 backlinks; the 32 was Jijo Joseph's.
- Next (owner): Chennai Google Business Profile as a service-area business (you meet Chennai clients in person). Next build: Tamil Nadu hub plus Coimbatore.

---

## 2026-11-27 — AI-prompt and question research applied

- LSIGraph (via Chrome) listed the top AI prompts for "seo expert in kerala"; AnswerThePublic's free report gave 1.9K searches a month and the freelance / best / top-10 variants.
- Kerala page now answers all five LSIGraph prompts: hiring checklist, local rankings and ecommerce added to the existing best and cost answers. "Freelance" is used where it accurately describes an independent consultant.
- Next: run LSIGraph's free brand check for "Sreejith Digital" after launch, as an AI-visibility baseline.

---

## 2026-11-27 — Owner facts added: Thrissur, Malayalam, in-person meetings

- Owner confirmed: home town Thrissur; consults in English and Malayalam; based in Chennai and meets Kerala clients in person when travelling.
- Applied: `OWNER_ORIGIN`, `OWNER_LANGUAGES` (feeds Person `knowsLanguage` and the About page); home hero; Kerala hub lede, description, FAQ and "How it works"; all eight city pages (answer block, office FAQ, working-together list); Thrissur page marked "Home town" with a home-town lede.
- Checked: 48 pages pass the title, description, H1 and JSON-LD checks; city pages are 51–60% similar after the change.
- Limit: a Chennai-based Google Business Profile can't list Kerala service areas, so Kerala map-pack results stay out of reach. Organic and AI-answer visibility remain the target there.

---

## 2026-11-27 — Location hierarchy and eight Kerala city pages

- Owner asked to rank for "SEO expert in <city>" across Kerala first, then South and North, routed Country > State > City > Town.
- Demand data: Google autocomplete (popular suggestions) and Keyword Planner (India, 12 months, 44 keywords). Page-1 snapshots for all 8 cities captured in the in-app browser. Summary in `SEO-STRATEGY.md` §17.
- Shipped: `/locations/kerala/{kochi,trivandrum,calicut,thrissur,malappuram,kannur,kollam,palakkad}/`, each with local sectors, search behaviour, localities, a dated page-1 snapshot, city FAQs, an entity "In short" answer and nested Service schema (City > District > State > Country with Wikipedia sameAs). Kerala hub links all eight; the home page and locations hub route to them; the locations hub has an ItemList. Kerala FAQs now answer the People-also-ask questions on cost and "best SEO expert", plus "SEO company vs independent expert" (the 1k–10k "seo company in kerala" intent). Redirects for old and alternate city URLs.
- Checked: 48 indexable pages; titles and descriptions unique and within length; one H1 each; canonicals correct; JSON-LD parses; no broken internal links; all pages in the sitemap. City-name test on the 8 city pages: 50–59% similar (SequenceMatcher), at most 33% 5-gram overlap; the shared part is navigation-style components. Rendered at 390 px and 1280 px in headless Chrome.
- Not done: deploy; LSIGraph (Cloudflare human check); case-study deck update.
- Next: owner confirms hometown in Kerala, languages (Malayalam?) and whether he ever meets Kerala clients in person — each would add real local substance. Then the South rollout (§17).

---

## 2026-11-27 — Mindtech playbook applied

- Extracted what produced the Mindtech results (page-1 for five terms, one AI Overview citation) from its repo docs and mapped each tactic to this site: `SEO-STRATEGY.md` §16.
- Shipped: home and five location pages retitled to "SEO expert in …" to match Google's autocomplete phrasing. No new pages; the doorway policy stands.
- Checked: build passes; 40 indexable pages; one H1 each; titles and descriptions unique; JSON-LD parses.
- Gap found: no third-party profiles yet. Mindtech's own lesson was to start these in week one. Ledger added to §16.
- Caveat: not deployed. Needs a Wrangler deploy.
- Next (owner): Search Console and Bing, LinkedIn, Clutch, GoodFirms, Justdial; answer the Chennai in-person question; confirm Mindtech permission.

---

## 2026-11-27 — Kerala competitor research

- Captured Google India results for five Kerala "seo expert in" queries in the in-app browser; read the leaders' sites with web fetch (the in-app browser refused them).
- Top 3 overall: Jijo Joseph, Nikhil Soman, Prasad Karthik. Per-city top 3 and the plan to outperform are in `SEO-STRATEGY.md` §15.
- Decision: the earlier idea of new Kochi, Calicut, Mumbai, Kolkata and Noida pages is dropped; it conflicts with the doorway policy (§3–4). Depth on the Kerala page comes first.
- Limits: one snapshot, no traffic or backlink data, schema unconfirmed.
- Next: owner confirms Mindtech case-study permission and any Kerala client evidence; then rebuild the Kerala page.

---

## 2026-11-27 — Audit, doorway/spam fixes, case study, conversion layer (release 2026-11-27.1)

### Research findings (deep research, 27 Nov 2026)

- Domain registered 26 Nov 2026 (Cloudflare Registrar). No pages indexed, no links, no reviews, no Google Business Profile.
- Risks found: a `mailto:`-only form and no analytics; 7 near-duplicate city pages; the "SEO Expert & Consultant | …" pattern on all 37 HTML files; at least six other "Sreejith" SEO professionals visible in search (entity collision); Google Business Profile requires in-person contact.
- Opportunity: Chennai and Kerala results are crowded with unverifiable "No.1" claims; few consultants show dated case studies; contractor-niche SEO terms have little competition.
- Possible billing issue: Cloudflare "payment failed" notices in the inbox — check so the domain cannot lapse.

### What changed

- **Doorway fix:** 7 city pages → 5 project-based pages (Bengaluru and Delhi NCR: client results; Hyderabad: in progress; Chennai: home base; Kerala: home state). Mumbai and Pune 301 → `/locations/`; Kochi 301 → `/locations/kerala/`.
  - Duplication between city pages after removing city names: **81–87% → 41–56%**; what remains is navigation and shared components.
- **Spam-pattern fix:** removed the forced title/H1/meta/intro pattern. All 42 HTML files now have unique titles and descriptions; the home page targets India, and the Chennai page owns Chennai.
- **Proof:** new `/case-studies/` hub and the Mindtech Solutions case study (Aug 2026 baseline → page-1 positions on 6 Nov 2026 → AI Overview citation on 25 Nov 2026), including what has not moved yet. Work history on About and the hub.
- **New pages:** AI search optimisation service; construction and MEP contractors industry page; "City pages without doorway risk" guide; free SEO review offer; thank-you page.
- **Conversion:** a Worker endpoint at `/api/enquiry` (Cloudflare Email Routing) with a `mailto:` fallback; enquiry references; consent-gated GA4 and Clarity hooks; header and sticky mobile "Free SEO review" buttons; a short, qualifying form.
- **Entity and schema:** one graph per page with ProfessionalService → founder Person "Sreejith CU"; ProfilePage on About; author bylines on every guide; Service and FAQPage only where content is visible.
- **Fixes:** the phone menu button was pushed off-screen by a CSS specificity bug (pre-existing); the SVG social image was replaced with a 1200 × 630 PNG; the privacy policy was rewritten for the DPDP Act; the terms were updated.

### Verified

- The generator runs. The sitemap lists 40 URLs, with no broken internal links, no duplicate titles or descriptions, and valid JSON-LD.
- Rendered in Chrome at 390, 700, 1024 and 1440 px with no horizontal overflow and no console errors.
- `npx wrangler deploy --dry-run` passes with Wrangler 4.168.0.

### Baseline

Indexed pages 0 · rankings none · referring domains 0 · reviews 0 · enquiries 0.

### Tracking

The tracker and the 12-slide case study deck were created for this project (links above).

### Next

**M1 — Measurement live, due 4 Dec 2026.** Owner actions are listed on the tracker's Actions sheet and in `DEPLOYMENT.md`.

---

## 2026-11-26 — Site built and domain registered

- `sreejithdigital.com` registered through Cloudflare Registrar; the static generator site deploys on Cloudflare Workers (PRs #1–#10).
- 36 indexable pages: 8 services, 4 industries, 7 location guides and 8 resources, with a site-wide "SEO Expert & Consultant | …" title pattern (removed on 27 Nov).
