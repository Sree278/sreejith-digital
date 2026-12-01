# Project log — sreejithdigital.com

Newest first. Each entry records what changed, why, the evidence, and what comes next.

| Resource | Where |
| --- | --- |
| Strategy, milestones, KPIs | [`SEO-STRATEGY.md`](SEO-STRATEGY.md) |
| Live tracker (milestones, actions, KPIs, 20 keywords) | https://claude.ai/artifact/Vf1ESoPRJQ3FEnYbBuLxpG |
| Case study deck (updated after each task) | https://claude.ai/artifact/QNtkQzmRkkaafw8Jju5Kae |
| Deployment and owner checklist | [`DEPLOYMENT.md`](DEPLOYMENT.md) |

---

## 2026-12-01 — Google Tag Manager wired in behind the consent gate (release 2026-12-01.1)

- **Changed:** added `GTM_CONTAINER_ID = "GTM-T69LXV7Z"` to `scripts/generate_site.py`. All 54 generated HTML files now carry `window.SD_ANALYTICS = {"ga4": "", "clarity": "", "gtm": "GTM-T69LXV7Z"}` in `<head>`. `public/assets/js/main.js` injects the GTM container (`gtm.js?id=GTM-T69LXV7Z`, plus the `gtm.start` / `gtm.js` dataLayer bootstrap in Google's documented order) **only after the visitor chooses "Allow analytics"**, and pushes `form_start` / `generate_lead` to the `dataLayer` once the container is loaded. `analytics_enabled()` now also returns true when only a GTM ID is set, so the consent banner and the "Cookie settings" footer link appear. The privacy page, the consent banner copy, `README.md`, `DEPLOYMENT.md` and `SEO-STRATEGY.md` §2/§4 now name Google Tag Manager. `SITE_VERSION` is `2026-12-01.1` so the changed `main.js` is cache-busted.
- **Why:** the request was to add the supplied GTM snippet. The snippet was **not** pasted raw into the HTML template, because this site's privacy policy promises analytics load only after **Allow analytics**, and the site must hold that promise under India's DPDP Act. Loading `gtm.js` unconditionally would have broken the published policy and fired a Google request before consent. Gating the container is also the approach Google documents for basic consent mode and the one recommended after the March 2025 German ruling that loading GTM itself needs consent.
- **Deliberate omissions:** no `gtag('config', …)` call, because no GA4 measurement ID was supplied and inventing one would send hits nowhere; publish the GA4/Clarity tags inside container `GTM-T69LXV7Z` (they then inherit the consent gate). No `<noscript>` `ns.html` iframe, which is the JS-disabled fallback and cannot honour consent. The `gtag('js', new Date())` line from the supplied snippet was not copied literally, because that is gtag.js syntax and `main.js` already emits the correct GTM `dataLayer` bootstrap; if `GA4_MEASUREMENT_ID` is set it still calls `gtag('js')` and `gtag('config')` as before.
- **Evidence — checks:**
  - `python3 scripts/generate_site.py`: `Generated 52 indexable pages plus thank-you, 404.html, sitemap.xml and version.txt`
  - GTM config present in **54 of 54** HTML files.
  - Full audit (titles/descriptions unique and within length, one H1, self-referencing canonicals, JSON-LD parses, every internal href resolves, sitemap complete): `files: 54, sitemap urls: 52, redirect sources: 50` / `PROBLEMS: 0` / `RESULT: PASS`.
  - Regression check: after stripping the analytics config line, the consent banner and the privacy paragraph, all 54 files are byte-identical to the pre-change commit — no page content, link or schema changed.
  - Consent gate, executed in Node against the real `main.js`: `stored consent=null -> gtm.js injected: false`, `stored consent=denied -> gtm.js injected: false`, `stored consent=granted -> gtm.js injected: true`; clicking "Allow analytics" loads `https://www.googletagmanager.com/gtm.js?id=GTM-T69LXV7Z` exactly once (before: 0, after: 1, second click: 1).
- **Sources:** container IDs are `GTM-XXXXXXX` and the snippet loads `https://www.googletagmanager.com/gtm.js?id=…` with the `{'gtm.start': …, event: 'gtm.js'}` dataLayer push ([sgtm.space](https://sgtm.space/en/academy/web-gtm-setup), [alexhost](https://alexhost.com/faq/how-to-set-up-and-find-your-google-tag-manager-id/)); basic consent mode blocks the container until consent and Google's guidance is to "load the Tag Manager container when the user grants consent" ([anelitics](https://anelitics.com/blog/google-consent-mode-v2-gdpr/)); the German Administrative Court of Hanover held on 19 March 2025 that GTM requires prior consent ([iubenda](https://www.iubenda.com/en/blog/google-tag-manager-and-gdpr-what-a-recent-german-court-decision-means/), [adrenalead](https://adrenalead.com/en/blog/consent-mode-cmp/)).
- **Next (owner):** publish at least one tag in container `GTM-T69LXV7Z` (GTM will not publish an empty container), then confirm in Tag Assistant that no `gtm.js` request fires before **Allow analytics** and exactly one fires after. Nothing is deployed by this change until the branch is merged and Workers Builds runs.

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
