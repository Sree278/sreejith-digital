# Project log — sreejithdigital.com (complete history, A–Z)

This is the single record of everything planned and done on this website, from the empty repository onwards. It is written for two uses: a historical record, and the source material for the final case study. It is the only log; the other documents link here.

**How to read it.** Entries run **oldest first**, grouped into phases. Each entry answers five questions: **What** changed, **Why**, **When** (UTC, with the release or PR), **Where** (repo files, Cloudflare, third-party tools) and **How** (method and checks), followed by the **Evidence** and anything left **Open**. IST = UTC + 5:30.

| Resource | Where |
| --- | --- |
| Strategy, milestones, KPIs, keyword map | [`SEO-STRATEGY.md`](SEO-STRATEGY.md) |
| Deployment and owner checklist | [`DEPLOYMENT.md`](DEPLOYMENT.md) |
| Live tracker (milestones, actions, KPIs, 20 keywords) | https://claude.ai/artifact/Vf1ESoPRJQ3FEnYbBuLxpG |
| Case study deck (updated after each task) | https://claude.ai/artifact/QNtkQzmRkkaafw8Jju5Kae |
| Task briefs given to other tools | [`docs/briefs/`](docs/briefs/) |
| Repository | https://github.com/Sree278/sreejith-digital (PRs #1–#29) |

## Logbook rules (mandatory for every person and AI tool)

This file is the permanent log book of the website. It lives in the repo and is never replaced by another document.

1. **Log every core change in the same PR that makes it.** A PR that changes the site, the Worker, Cloudflare/DNS/email settings, measurement, SEO strategy, content plan or a business fact is not complete until its entry is here. Typo fixes and pure formatting do not need an entry.
2. **Log decisions too**, including ones not implemented: proposals accepted, proposals rejected, and owner choices (with who decided).
3. **Log work done outside the repo** (Cloudflare dashboard, Search Console, GA4/GTM, Brevo, registrar) in the next PR, with the date it happened.
4. **Append, never rewrite history.** Add new entries at the end of the latest phase or start a new phase. Correct a wrong fact by adding a dated correction, not by deleting it. Keep entries oldest first.
5. **Every entry answers What, Why, When, Where, How**, then Evidence and Open. Use the template below.
6. **When:** date and UTC time, plus the PR number and release (`/version.txt`). **Where:** file paths, URLs, dashboards and tools touched.
7. **Evidence is something checkable:** a command output, a live URL check, a screenshot description, a test result. No "should work". If it was not verified, say "not verified".
8. **Update the "At a glance" table, "Where things stand" and "Open items"** when an entry changes them.
9. **Never write secrets** (API keys, passwords, tokens, the phone number) in this file.
10. **Never invent** dates, results, rankings, clients or approvals. Mark anything unconfirmed as such.

### Entry template

```markdown
### <Phase letter><n>. <Short title> (PR #<n>, release <yyyy-mm-dd.n>)
- **What:** what changed or was decided.
- **Why:** the problem, request or evidence behind it; who decided.
- **When:** <date>, <hh:mm> UTC (merged / done).
- **Where:** files, URLs, dashboards, tools.
- **How:** method, tools, checks run.
- **Evidence:** checkable results.
- **Open:** what is left, and who owns it.
```

---

**Who did the work.** Owner: Sreejith (decisions, approvals, merges, passkeys, sign-ins, payments). Builders: the Arena coding agent (site build on 26 Nov; Tamil Nadu pages on 27 Nov) and Claude (audit, SEO, infrastructure, measurement, contact safeguards from 27 Nov). Every change reached production through a GitHub pull request merged by the owner.

---

## At a glance

| # | When (UTC) | Phase | What | Where | Status |
| --- | --- | --- | --- | --- | --- |
| A | 26 Nov, 08:37–11:23 | Build and launch | Static site built, deployed on Cloudflare Workers, custom domain attached | PRs #1–#3 | Done |
| B | 26 Nov, 13:50–18:31 | First SEO pass | India SEO strategy v1, homepage, navigation, site-wide title pattern | PRs #4–#10 | Done; pattern later reversed |
| C | 27 Nov, 02:58 | Audit and repair | Doorway and spam fixes, case study, enquiry form, schema, privacy | PR #11, release 27.1 | Done |
| D | 27 Nov | Research | Kerala competitors, Mindtech playbook, keyword and AI-prompt research | `SEO-STRATEGY.md` §6, §15–17 | Done |
| E | 27 Nov, 14:16–15:23 | Location build-out | 8 Kerala city pages, Tamil Nadu hub and 3 city pages | PR #12, release 27.2 | Done |
| F | 27 Nov, 17:58 | Positioning | "Senior SEO expert"; no "independent"/"freelancer" | PR #13 | Done |
| G | 27 Nov, 18:06–18:41 | Domain hardening | HTTPS, HSTS, www, DNSSEC, email routing, consoles, favicons, form to inbox, auto-deploy fix | Cloudflare; PRs #14–#15, release 27.4 | Done |
| H | 27 Nov, 18:41 | Measurement | GTM, GA4, Clarity behind consent; Consent Mode v2 | PR #16, release 27.5 | Done |
| I | 28 Nov, 07:01–08:31 | Competing nationally | Gap plan vs Jijo Joseph; "SEO consultant India" pages and pricing; owner inputs | PRs #17, #20, #21, release 28.1 | Done |
| J | 28 Nov, 07:54–08:05 | Contact details | Area address in schema; phone shown only after email + mobile checks; hours; "SEO since 2015" | PRs #18–#19, releases 28.2–28.3 | Done |
| K | 28 Nov, 08:56–10:21 | Phone safeguards | Signed email link, daily cap (KV), Turnstile | PRs #22–#25 | Done |
| L | 28 Nov, 10:39–11:20 | Email verification switched on and debugged | Brevo sender, invalid key replaced, token reuse fixed, logs on, link bug fixed | PRs #26–#29 | Done (PR #29 merged 18:13) |
| M | 28 Nov, 12:04 | Log book | Complete history; mandatory logging rules for every PR | PR #30, `AGENTS.md` | Done |
| N | 28 Nov, 15:09 | Evidence and accuracy (Codex) | Unverified dates removed, consulting scope, pricing claims trimmed | PR #31 | Done |
| O | 28 Nov | Customer-facing content | City pages rebuilt for buyer intent; internal research and process notes removed from live pages | PR #33, release 28.6 | Done |
| P | 28 Nov, 18:12 | Pricing plans (Codex) | SEO and Google Ads monthly plans and hourly fees on service and location pages | PR #34 | Done |
| Q | 28 Nov, 18:15 | Phone reveal verified live | End-to-end test passed; confirmation made instant and the number scrolled into view | PR #35 | Done |
| R | 29 Nov | Quieter consent | Analytics ask shown after scroll or 10 s as a small corner bar; phone CTA stays visible | PR #36, release 29.1 | Done |
| S | 29 Nov, 18:58 | Release 29.1 live | #30, #33, #35, #36 merged and deployed; live checks passed | PR #37 | Done |
| T | 29 Nov, 09:10–10:40 | SEO lead review | Real-world baseline; Bing gap found; IndexNow on every deploy; contractor flagship page; off-site plan and owner kit | PR #38, release 29.2 | PR open |
| U | 29 Nov | Kerala consulting offer | Pricing, free written review and Kerala consultant search intent | Draft PR #39, proposed release 29.3 | Draft |

---

## Starting state (26 Nov 2026, before any work)

- **Domain:** `sreejithdigital.com` registered through Cloudflare Registrar on 26 Nov 2026 (expires 26 Nov 2027).
- **Repository:** `Sree278/sreejith-digital` created 26 Nov 2026 08:37 UTC with only a README.
- **Search presence:** 0 indexed pages, 0 rankings, 0 referring domains, 0 reviews, 0 enquiries, no Google Business Profile.
- **Business:** Sreejith, SEO consultant from Thrissur, Kerala, now based in Chennai (Perungalathur, GST Road), selling SEO consulting across India. One named client result available: Mindtech Solutions (MEP/HVAC contractor).

---

## Phase A — Build and launch (26 Nov 2026)

### A1. Static site built
- **What:** a deployment-ready static website: home, about, contact, 8 services, 4 industries, location pages (Bengaluru, Chennai, Kochi, Mumbai), 4 resources, privacy, 404, robots, sitemap. A Python generator (`scripts/generate_site.py`) writes every page from one source.
- **Why:** a fast, crawlable site with no CMS to maintain or patch.
- **When:** 26 Nov, 09:03 UTC (commit `982acb1`), by the Arena agent.
- **Where:** `scripts/generate_site.py`, `public/` (output), `assets/css`, `assets/js/main.js`.
- **How:** generated HTML with shared header/footer components, canonical tags and JSON-LD.

### A2. Deployed on Cloudflare Workers (PRs #1–#2)
- **What:** site moved to `public/`, Wrangler pinned in `package.json`, Workers Builds configuration, deployment guide; Worker name aligned and `preview_urls = false`.
- **Why:** Cloudflare's build was failing because `main` held only the README.
- **When:** PR #1 merged 11:02 UTC; PR #2 merged 11:11 UTC.
- **Where:** `wrangler.toml`, `package.json`, `DEPLOYMENT.md`, Cloudflare Workers Builds.

### A3. Custom domain attached (PR #3)
- **What:** custom-domain route for `sreejithdigital.com` (no hyphen) in Wrangler.
- **Why:** DNS had been set up on the hyphenated `sreejith-digital.com` by mistake.
- **When:** PR #3 merged 11:23 UTC.
- **Where:** `wrangler.toml`, Cloudflare DNS, `DEPLOYMENT.md`.

---

## Phase B — First SEO pass (26 Nov 2026)

| PR | Merged (UTC) | What | Why |
| --- | --- | --- | --- |
| #4 | 13:51 | India SEO strategy v1; Delhi NCR, Hyderabad, Pune location guides; 4 India resources; keyword alias redirects; `SEO-STRATEGY.md` | Give the site an India-wide keyword map |
| #5 | 14:03 | Homepage title, H1, India content structure, FAQ content and schema | Homepage targets "SEO expert in India" |
| #6 | 14:29 | `/version.txt` release marker; fresh commit to trigger a build | Confirm which release is live |
| #7 | 17:15 | Navigation dropdowns: complete, viewport-safe, scrollable, close on scroll/outside focus | Menus were cut off and missing items |
| #8 | 17:36 | Slow "breathing" hover on the secondary button, with reduced-motion fallback | Owner design request |
| #9–#10 | 18:18, 18:31 | "SEO Expert & Consultant \| …" pattern on every title, H1, meta, schema and first sentence of all 37 pages (releases 26.4–26.5) | Owner request |

- **Result:** 36 indexable pages. The site-wide title pattern was later judged a spam signal and removed in Phase C.

---

## Phase C — Audit and repair (27 Nov 2026, release 2026-11-27.1, PR #11)

- **What:**
  - **Doorway fix:** 7 template city pages → 5 project-based pages (Bengaluru and Delhi NCR: client results; Hyderabad: in progress; Chennai: home base; Kerala: home state). Mumbai and Pune 301 → `/locations/`; Kochi 301 → `/locations/kerala/`.
  - **Spam-pattern fix:** the forced "SEO Expert & Consultant" pattern removed; every page got a unique, intent-matched title and a natural H1; home targets India, the Chennai page owns Chennai.
  - **Proof:** `/case-studies/` hub and the Mindtech Solutions case study (Aug 2026 baseline → page-1 positions 6 Nov 2026 → Google AI Overview citation 25 Nov 2026), including what had not moved.
  - **New pages:** AI search optimisation service; construction and MEP contractors industry page; "City pages without doorway risk" guide; free SEO review offer; thank-you page.
  - **Conversion:** `/api/enquiry` Worker endpoint with a `mailto:` fallback, enquiry references, header and sticky mobile "Free SEO review" buttons, a short qualifying form.
  - **Entity and schema:** one graph per page — ProfessionalService → founder Person "Sreejith"; ProfilePage on About; author bylines; Service and FAQPage only where content is visible.
  - **Fixes:** phone menu button pushed off-screen by a CSS specificity bug; SVG social image replaced by a 1200 × 630 PNG; privacy policy rewritten for India's DPDP Act; terms updated.
- **Why:** a deep-research audit found a `mailto:`-only form and no analytics; city pages 81–87% identical once city names were removed (doorway risk); the same title pattern on all 37 files; at least six other "Sreejith" SEO professionals in search (entity collision). Opportunity: Chennai and Kerala results full of unverifiable "No.1" claims and few dated case studies.
- **When:** PR opened 27 Nov 02:58 UTC; merged 15:23 UTC.
- **Where:** `scripts/generate_site.py`, `worker/index.js` (new), `SEO-STRATEGY.md` v2 §1–14, `public/`.
- **How / evidence:** city-page similarity after removing city names fell from **81–87% to 41–56%**; 40 sitemap URLs, no broken links, unique titles and descriptions, valid JSON-LD; Chrome renders at 390, 700, 1024 and 1440 px with no overflow or console errors; `npx wrangler deploy --dry-run` passes (Wrangler 4.168.0).
- **Rule adopted — the city-name test:** swap the city name for another. If the page is still true, it is a doorway page and does not go live.
- **Also created:** the live tracker and the 12-slide case study deck (links above). Milestones M0–M6 set in `SEO-STRATEGY.md` §10.

---

## Phase D — Research (27 Nov 2026)

### D1. Kerala competitor research
- **What:** Google India results for five Kerala "seo expert in" queries; leaders' sites read. Top 3: Jijo Joseph, Nikhil Soman, Prasad Karthik.
- **Why:** decide how to outrank Kerala consultants.
- **Decision:** the earlier idea of thin Kochi, Calicut, Mumbai, Kolkata and Noida pages dropped (doorway policy).
- **Where:** `SEO-STRATEGY.md` §15.

### D2. Mindtech playbook applied
- **What:** what produced the Mindtech results (page 1 for five terms, one AI Overview citation) mapped to this site; home and five location pages retitled "SEO expert in …" to match Google autocomplete.
- **Gap found:** no third-party profiles yet; Mindtech's lesson was to start them in week one.
- **Where:** `SEO-STRATEGY.md` §16.

### D3. AI-prompt and question research
- **What:** LSIGraph top AI prompts and AnswerThePublic data for "seo expert in kerala" (1.9K searches/month and the freelance/best/top-10 variants). The Kerala page now answers all five LSIGraph prompts.

### D4. Keyword research with free tools
- **What:** Google, Bing and YouTube autosuggest, Google Trends, Ahrefs free keyword generator and backlink checker, added to Keyword Planner, AnswerThePublic and LSIGraph data. `SEO-STRATEGY.md` §6 became a data-backed keyword → page map.
- **Findings:** Kerala has India's highest Trends interest in "seo expert" (down 50% YoY); "seo expert in kerala/kochi", "seo company in kerala" and "seo services in chennai" rated Ahrefs "Easy"; Chennai leads "seo company in" and "seo services in" suggestions. Competitor authority: Nikhil DR 55, Jijo DR 32, Prasad DR 18, Sreehari DR 0 (still #2 in Kochi).
- **Correction recorded:** a batched Ahrefs check first showed DR 32 for this site; a one-at-a-time recheck showed DR 0 and 0 backlinks (the 32 was Jijo Joseph's).

### D5. Owner facts added
- **What:** home town Thrissur; consults in English and Malayalam; based in Chennai and meets Kerala clients in person when travelling. Applied to Person schema (`knowsLanguage`), About, home, Kerala hub and all city pages.
- **Limit:** a Chennai-based Google Business Profile cannot list Kerala service areas, so Kerala map-pack results stay out of reach; organic and AI-answer visibility are the target there.

---

## Phase E — Location build-out (27 Nov 2026, PR #12, release 2026-11-27.2)

### E1. Eight Kerala city pages
- **What:** `/locations/kerala/{kochi,trivandrum,calicut,thrissur,malappuram,kannur,kollam,palakkad}/`, each with local sectors, search behaviour, localities, a dated page-1 snapshot, city FAQs, an "In short" answer and nested Service schema (City > District > State > Country, Wikipedia `sameAs`). Kerala FAQs answer cost, "best SEO expert" and "company vs independent expert".
- **Why:** owner asked to rank for "SEO expert in <city>" across Kerala first, routed Country > State > City > Town.
- **Policy change (owner, 27 Nov):** the proof gate was dropped; kept were the city-name test, honesty (no fake office or borrowed results) and a **demand gate** (Google autocomplete suggestion or 100+ searches/month in Keyword Planner).
- **Evidence:** 48 indexable pages pass title, description, H1, canonical, JSON-LD and link checks; city pages 50–60% similar (shared part is navigation components).

### E2. Tamil Nadu hub and three city pages
- **What:** `/locations/tamil-nadu/` plus Coimbatore, Madurai and Salem; `KERALA_CITIES` refactored into `STATE_CITIES`; four-level breadcrumbs, FAQPage schema, ItemList, `areaServed`, five redirect rules.
- **Why:** Chennai is in Tamil Nadu, and Tamil Nadu tier-2 cities dominate "seo company in" suggestions.
- **When:** built by the Arena agent from brief [`docs/briefs/2026-11-27-tamil-nadu-pages-and-deploy.md`](docs/briefs/2026-11-27-tamil-nadu-pages-and-deploy.md) in six checkpoints (14:54–15:21 UTC); PR #12 merged 15:23 UTC.
- **How:** each page has four verified sectors (district `.nic.in` sources), ten localities, five city FAQs and three dated page-1 observations from logged-out Google India searches (`gl=in`, `hl=en`, `pws=0`). No Tamil-language consulting, local office, "best" or "No. 1" claim.
- **Evidence:** 52 indexable pages; titles unique ≤ 62 chars; descriptions 70–160; one H1 each; JSON-LD parses; canonicals self-referencing; all hrefs resolve; Tamil Nadu city pages 55.6–57.9% similar (gate ≤ 60%); 390/1280 px renders passed live.

---

## Phase F — Positioning (27 Nov 2026, PR #13)

- **What:** every self-description says "SEO expert / senior SEO consultant"; agency-vs-expert FAQs say "dedicated expert"; schema job title, byline, footer and OG image updated.
- **Why:** the site should read as a senior specialist, not a solo freelancer.
- **When:** merged 17:58 UTC.
- **Evidence:** 0 matches for "independent"/"freelanc" across `public/`. Search-query data that people type (e.g. "freelance seo expert india") kept in the strategy on purpose.

---

## Phase G — Domain hardening (27 Nov 2026, PRs #14–#15, release 2026-11-27.4)

- **What (Cloudflare):** Always Use HTTPS; minimum TLS 1.2; SSL Full (strict); HSTS 6 months with includeSubDomains (no preload); Certificate Transparency alerts; `www` record + 301 to the apex (path and query kept); DNSSEC; Email Routing `hello@` → owner Gmail with SPF, DKIM and DMARC `p=reject`; Google Search Console Domain property and Bing Webmaster Tools verified by DNS, sitemaps submitted; Crawler Hints (IndexNow) on; Worker secret `ENQUIRY_TO`.
- **What (repo):** `[[send_email]]` binding so the form emails enquiries straight to the inbox; favicon set (`/favicon.ico`, `/apple-touch-icon.png`, 192 and 512 PNGs, `/site.webmanifest`); `logo` in ProfessionalService schema.
- **Why:** `http://` and `https://` both returned 200 (every page existed twice); `www` did not resolve; TLS 1.0 was accepted; `hello@` had no MX, so enquiries bounced; nothing was verified in a search console; Google needs a favicon that is a multiple of 48 px; production was two releases behind `main`.
- **Root cause of stale deploys (fixed):** Cloudflare's GitHub App could only see `Sree278/dotmiracle`, so merges to `main` started no build. `sreejith-digital` was added to its access (owner passkey).
- **When:** PR #14 merged 18:11 UTC; PR #15 (verified results) 18:41 UTC.
- **Evidence:** SSL Labs **A+** on all four edge IPs; DNSSEC DS + AD=true; MX ×3, SPF, DMARC; `http://…/about/?a=1` → 301 HTTPS with query; `www` → 301 apex; all 52 URLs 200 with self-canonicals and valid JSON-LD; test email to `hello@` shows **Forwarded**; test enquiry landed on `/thank-you/?ref=SD-20261127-6EP28L` and arrived in Gmail (not spam). Billing "payment failed" notices were retries; all invoices paid; registrar lock, WHOIS privacy and auto-renew on.

---

## Phase H — Measurement (27 Nov 2026, PR #16, release 2026-11-27.5)

- **What:** GA4 property `sreejithdigital.com` (565911323), stream `G-EP5M7JTRXK`, 14-month retention, linked to Search Console; Microsoft Clarity `zkbxk7xkbk`; Google Tag Manager `GTM-K4MJL3SM` with the GA4 tag, `generate_lead` and `form_start` events and the Clarity tag. `main.js` loads GTM only after "Allow analytics" and sets Consent Mode v2 defaults (analytics granted, all ad signals denied).
- **Why:** owner plans Google Ads; one GTM container lets Ads conversion tags be added later without code changes. Loading only after consent keeps the DPDP privacy promise.
- **When:** merged 18:41 UTC.
- **Evidence:** headless Chromium: no third-party request before consent; after "Allow" one request to `gtm.js`; `generate_lead` pushed on the thank-you page; after "No thanks" no third-party request. GA4 live report showed 1 visitor and 1 test lead (`SD-20261127-TESTGA`, internal). Indexing for 6 key pages requested in Search Console (status: "Discovered – currently not indexed"); all 52 pages submitted to Bing. Auto-deploy proven by this merge.
- **Open:** mark `generate_lead` as a GA4 key event; filter internal traffic; add an advertising consent choice before any Google Ads tag.

---

## Phase I — Competing nationally (28 Nov 2026)

### I1. Gap plan against Jijo Joseph (PR #20)
- **What:** competitor snapshot (~26 pages, 36 posts), winnable-now vs later keyword tiers, actions. Docs only.
- **Where:** `SEO-STRATEGY.md` §18. **When:** written 07:01, merged 08:16 UTC.

### I2. "SEO consultant India" page set and pricing (PR #17, release 2026-11-28.1)
- **What:** `/services/seo-consulting/` retargeted to "SEO consultant in India" with 2 new FAQs incl. price range; `/resources/seo-cost-india/` gained dated published price ranges (₹10,000–₹50,000/month market range, owner-approved placeholder); new guide `/resources/seo-consultant-vs-agency-india/`.
- **Why:** SERP checks showed MysticDigi and Jijo Joseph winning "seo consultant in india" with a dedicated page and prices in the snippet; Google's AI Overview for "seo expert in india" quotes ₹ ranges.
- **When:** merged 07:19 UTC. **Evidence:** 53 pages rebuilt.

### I3. Owner inputs recorded (PR #21)
- **What:** Mindtech approved naming and rankings (by phone, owner confirmed). No LinkedIn or headshot yet, so no `sameAs` published. **When:** merged 08:31 UTC.

---

## Phase J — Contact details and gated phone number (28 Nov 2026)

### J1. Area address and gated phone (PR #18, release 2026-11-28.2)
- **What:** postal code 600063 (Perungalathur, Chennai) in schema and a "where I work from" panel on `/contact/` (area only, no street). New `/api/contact` Worker route shows the phone only after checks: email format, disposable/relay blocklist, reputable-provider allowlist, MX check, honeypot, fill-time check, per-IP/email limits. The number lives only in the `CONTACT_PHONE` secret; no `telephone` in schema. Every reveal emails the owner.
- **Why:** owner wanted the number hidden from scrapers and spam and shown only to genuine people.
- **When:** merged 07:54 UTC. **Evidence:** 11 gating cases tested; contact page at 390/1280 px.

### J2. Visitor mobile, hours, "SEO since 2015" (PR #19, release 2026-11-28.3)
- **What:** visitors must also give their own mobile (fillers like 9999999999 rejected), included in the owner's notification; hours 9am–6pm IST (`openingHoursSpecification`, Mon–Fri assumed); "SEO since 2015" on About, home and Person schema.
- **When:** merged 08:05 UTC. **Evidence:** 14 gating cases tested.

---

## Phase K — Phone safeguards (28 Nov 2026)

| PR | Merged (UTC) | What | Where |
| --- | --- | --- | --- |
| #22 | 08:56 | Signed 30-minute email link (`/api/contact/verify`, HMAC with `VERIFY_SECRET`), daily reveal cap, Turnstile hook — each inert until its secret/binding exists | `worker/index.js`, `main.js`, `DEPLOYMENT.md` |
| #23 | 10:15 | Turnstile widget created (managed mode); public site key on the form; `TURNSTILE_SECRET` set | Cloudflare Turnstile, generator |
| #24 | 10:19 | KV namespace `sreejith-contact` bound as `CONTACT_KV`: daily cap of 20 reveals and single-use links | `wrangler.toml`, Cloudflare KV |
| #25 | 10:21 | Status recorded | `DEPLOYMENT.md`, this log |

- **Why:** the first gate (Phase J) only checked the email's format and domain. A real person must now prove they own the inbox, pass a bot check, and there is a hard ceiling per day.
- **How:** stateless signed token — no database of pending requests; KV only records used links and the daily count. Tested locally: send, verify, reuse refused, tampered token refused.
- **Evidence:** a request without a Turnstile token is refused with `challenge_failed`; the widget renders on `/contact/`.

---

## Phase L — Email verification switched on and debugged (28 Nov 2026)

1. **Brevo set up (owner + Claude).** Free Brevo account; domain `sreejithdigital.com` authenticated (two DKIM records, Brevo code, DMARC); sender `hello@sreejithdigital.com`; Brevo phone verification done by the owner; send-only API key; Worker secrets `BREVO_API_KEY` and `VERIFY_SECRET`. **Why Brevo:** a free transactional sender for visitors' own addresses (Cloudflare's `send_email` binding is kept for owner notifications).
2. **PR #26 (10:40 UTC):** `VERIFY_FROM` pinned in `wrangler.toml` so git deploys keep it.
3. **Bug — "Please complete the check" after a green Turnstile tick.** Cause: Turnstile tokens work once, and the widget was not reset after a failed attempt. **PR #27 (10:53 UTC):** reset the widget after every attempt; log Brevo's status and message on a failed send.
4. **Bug — "We couldn't check that address just now".** Worker logs were off, so the reason was invisible. **PR #28 (10:59 UTC):** `[observability] enabled = true`. The log then showed Brevo **401 "Key not found"**: the stored key had been pasted wrongly.
5. **Key replaced (≈11:13 UTC, 16:43 IST).** A new Brevo key was generated and pasted into the `BREVO_API_KEY` secret in the owner's Chrome, then deployed. **Evidence:** the form showed "Check your inbox", and the email "Confirm your email to see my phone number" from `hello@sreejithdigital.com` arrived in Gmail at 16:46 IST (inbox, not spam).
6. **Bug — link opened, no number shown.** Cause: in `main.js` the `?verify=` handler called `setStatus` before its `const` declaration (temporal dead zone), so the script stopped before asking the server. Confirmed live with a dummy link: no message appears at all. **PR #29 (opened 11:20 UTC):** moves the declaration above its first use; `node --check` passes.
   - The red "Workers Builds" check on PR #29 is the branch-preview deploy (`wrangler preview` wants Preview values for `<REPLACE_ME>` placeholders), not the change. Production deploys from `main`.

**Open (Phase L):** merge PR #29, then test end to end: fresh link → number and WhatsApp shown → second click refused → owner notification received. Delete the two unused Brevo keys. Decide on branch-preview builds (fill Preview values or turn them off).

**Owner suggestion not adopted:** "force users to accept analytics". Advised against: the privacy policy promises nothing loads without consent (DPDP), and a forced wall costs enquiries. Alternative offered: cookieless Cloudflare Web Analytics for basic counts. Awaiting the owner's decision.

---

## Phase M — Log book rules (28 Nov 2026)

### M1. Complete history and mandatory logging (PR #30)
- **What:** this file rewritten as the complete A–Z history (oldest first) with Logbook rules and an entry template; new `AGENTS.md` (instructions for every person and AI tool) and `CLAUDE.md` (points to `AGENTS.md`) make a log entry mandatory in the same PR as each core change or decision.
- **Why:** owner decision: keep one permanent log book in the repo of every decision and implementation (what, why, when, where, how) for the historical record and the final case study.
- **When:** 28 Nov 2026, PR #30 opened 12:04 UTC.
- **Where:** `PROJECT-LOG.md`, `AGENTS.md`, `CLAUDE.md`, `README.md`.
- **How:** history rebuilt from GitHub PRs #1–#29, the full git history, `SEO-STRATEGY.md`, `DEPLOYMENT.md` and the earlier log; dates and PR numbers checked against the GitHub API.
- **Evidence:** all 29 PRs and their merge times appear in the phases above.
- **Open:** owner merges PR #30.

---

## Phase N — Evidence and accuracy pass by Codex (28 Nov 2026, PR #31)

Recorded by Codex in the earlier log format and moved here when the log was rebuilt. Merged by the owner 15:09 UTC.

### N1. Evidence-led SEO foundations
- **What:** documented a Google Search competitor snapshot and a phased SEO programme; removed unverified shared modification dates from the sitemap and WebPage schema; clarified the case study's AI Overview observation.
- **Why:** result positions depend on context, and similarity to source text does not prove ranking or citation causes. Search engines should get modification dates only when accurate per page.
- **Where:** `SEO-STRATEGY.md`, `scripts/generate_site.py`, `public/` and the sitemap.
- **How:** reviewed competitor pages, Google Search Central guidance, Search Console and one Google India results page; regenerated the site.
- **Evidence:** Search Console showed zero clicks and impressions for the available 26 Nov data; indexing still processing. A Chennai desktop search for "seo consultant in india" showed MysticDigi first among web results (a dated observation, not a universal ranking).
- **Open:** recheck Search Console as data matures; audit location pages for distinct value; use only verifiable client proof.

### N2. Buyer clarity and accurate article dates
- **What:** expanded consulting deliverables and responsibilities; removed unsupported India-wide pricing generalisations and the Kochi ranking timeline; removed unverified shared article dates from bylines, Open Graph and article schema; corrected FAQ rich-result guidance.
- **Why:** buyers need a clear, honest scope; article dates must reflect real publication or major updates. Google stopped showing FAQ rich results on 7 May 2026.
- **Where:** `scripts/generate_site.py`, `public/`, `SEO-STRATEGY.md`.
- **Evidence:** 53 indexable pages regenerated; sitemap URLs unique with canonicals, one H1 and parseable JSON-LD.
- **Open:** confirm real per-article dates before publishing them; run Google's Rich Results Test; confirm business days.

## Phase O — Customer-facing content only (28 Nov 2026)

### O1. City pages rebuilt around buyer intent; internal notes removed (PR #33, release 2026-11-28.6)
- **What:**
  - On all 11 city pages (8 Kerala, 3 Tamil Nadu), removed the "What page 1 looked like" research section and replaced it with **"How I'd start with a <city> business"**: three steps written for that city's buyers (e.g. Thrissur jewellers and Guruvayur hospitality, Kollam cashew exporters, Salem sago and steel suppliers).
  - Removed other internal notes from live pages: "a town gets its own page only when…", "page-1 snapshot" and "page-1 observations" intros, dated autocomplete research (Calicut, Trivandrum, Malappuram), "Tamil-language consulting is not claimed", "No … office … is claimed" answer blocks, and the Tamil Nadu hub paragraphs about schema and the doorway test.
  - Locations hub: replaced "The rule behind these pages" (internal doorway policy) with "How working together goes" and "Results you can check"; new aside "One specialist, start to finish"; closing call to action now "Want more enquiries from your area?".
  - Madurai and Salem: title and H1 changed from "SEO company in…" to "SEO services in…", because the business is one consultant, not a company. The "company or dedicated expert?" FAQs stay.
  - Proof sections renamed "Results you can check"; the no-local-result line now appears once, framed as "it will be here with its dates". Tamil content FAQ now explains how Tamil pages are produced (native writer, SEO planned and checked by Sreejith).
  - Chennai meta description shortened from 182 to 153 characters.
- **Why:** owner decision: live pages must carry only marketing content mapped to commercial and user intent. No internal strategy, research steps or process notes; no spam, doorway pages, keyword stuffing or deceptive SEO. The snapshot section served no visitor intent and named competitors.
- **When:** 28 Nov 2026, PR #33.
- **Where:** `scripts/generate_site.py` (new `CITY_PLANS`; `landscape` data and `SERP_DATE` removed), `public/` (regenerated), this log.
- **How:** searched every page's visible text for research and process terms (snapshot, logged out, autocomplete, page 1 looked, is claimed, doorway, schema, observations) and rewrote each hit. Kept client-facing method content: the doorway guide for businesses, the Mindtech case study timeline and service pages.
- **Evidence:** 53 indexable pages; titles unique and ≤ 62 chars; descriptions 70–160; one H1 each; JSON-LD parses; canonicals self-referencing; 0 broken internal links. City pages with city names removed: Kerala 29–48% similar, Tamil Nadu 27–31% (limit 60%); after merging the pricing plans (PR #34), which add a shared pricing summary, Kerala 35–52% and Tamil Nadu 32–36%. "SEO expert/services/company in" appears 6–7 times in about 1,000 words per city page, mostly navigation links. Rendered Thrissur, Salem, the locations hub and both state hubs at 390 and 1280 px: no overflow, no script errors. Research terms: 0 visible hits outside client-facing guides and the case study.
- **Open:** owner merges PR #33 (after #29 and #30); check the live pages after deploy.

---

## Phase P — Pricing plans (28 Nov 2026, PR #34)

Recorded by Codex in the earlier log format and moved here. Merged by the owner 18:12 UTC.

### P1. Clear SEO and Google Ads pricing
- **What:** the owner's approved SEO and Google Ads monthly plans, monthly hour limits and hourly support fees added to service pages, with pricing summaries on location pages. The enquiry form's budget field now reads "Monthly service fee budget" and separates Google advertising spend.
- **Why:** help prospective clients choose support that matches their needs and budget, with clear expectations for scope and time. Owner confirmed the three monthly fees, hour limits and hourly fees.
- **Where:** `scripts/generate_site.py`, generated service and location pages, enquiry forms, privacy wording, `worker/index.js` and the email fallback.
- **How:** a shared pricing component reused across pages; location summaries link to the full plans; email labels aligned.
- **Evidence:** 53 indexable pages rebuilt; JavaScript syntax and generated-price checks passed.
- **Open:** verify rendered pages and the enquiry flow after deployment. Location-specific fee differences are not approved and are not shown.

---

## Phase Q — Phone reveal verified live; faster and visible (28 Nov 2026)

### Q1. End-to-end test after PR #29
- **What:** the full phone-reveal journey tested on the live site in the owner's Chrome after PR #29 deployed.
- **When:** 28 Nov 2026, 18:15–18:20 UTC.
- **Where:** `https://sreejithdigital.com/contact/`, Gmail, Cloudflare Worker.
- **How:** dummy link first, then a real request: Turnstile passed on its own, form submitted with the owner's email and mobile, link taken from the email and opened, then opened a second time.
- **Evidence:** dummy link → "That confirmation link has expired or was already used". Real request → "Check your inbox"; email "Confirm your email to see my phone number" arrived 18:16:51 UTC; opening the link showed the number and a valid WhatsApp link and removed the token from the address bar; second open refused with the same expired message; owner notification "Phone reveal — Phone number request [SD-20261128-0V3M4N]" arrived. Found two problems: the confirmation took 8.3 s, and the page stayed at the top while the number appeared far down.

### Q2. Instant confirmation and number brought into view (PR #35)
- **What:** the Worker now counts the reveal and emails the owner after responding (`ctx.waitUntil`), so the visitor gets the number at once. The contact page scrolls the phone panel into view while confirming and centres the number when it appears (instant scroll when reduced motion is preferred).
- **Why:** an 8-second wait with the number off-screen looks like "nothing happened", which is what the owner reported earlier.
- **Where:** `worker/index.js` (`revealNumber`, new `notifyOwnerOfReveal`), `public/assets/js/main.js`.
- **How:** local `wrangler dev` with test secrets and a signed test token; headless Chromium at 390 and 1280 px.
- **Evidence:** verify endpoint answered in 0.16 s with the number; the owner notification was still sent (`send_email binding called`); reused and forged tokens returned `link_invalid` (410); at both widths the number was inside the viewport after opening the link, with no script errors (the only console message was Turnstile rejecting the localhost test domain). `node --check` passes on both files.
- **Open:** owner merges; then re-run one live request to confirm the speed in production.

---

## Phase R — Quieter analytics consent (29 Nov 2026)

### R1. Consent popup becomes a small, delayed corner bar (PR #36, release 2026-11-29.1)
- **What:** the analytics consent popup no longer appears the moment a page opens. It shows only after the visitor scrolls past 300 px or after 10 seconds, as a small corner card (about 400 px wide on desktop; a slim bar above the "Get a free SEO review" button on phones). Text shortened to "Allow Google Analytics and Clarity to help improve this site? Details" with "Allow" and "No". The sticky mobile call to action is no longer hidden while the bar is open.
- **Why:** owner found the popup disturbing and annoying. Choice offered: a quiet bar (keeps GA4/Clarity data for future Google Ads), no popup (Cloudflare's cookieless counter only), or no change. **Owner chose the quiet bar.** Analytics still load only after "Allow", as the privacy policy and India's DPDP Act require.
- **When:** 29 Nov 2026, PR #36.
- **Where:** `scripts/generate_site.py` (`consent_banner`), `public/assets/js/main.js`, `public/assets/css/styles.css`, all generated pages.
- **How:** headless Chromium at 390 and 1280 px on the Thrissur page and the home page.
- **Evidence:** not shown on load; shown after a scroll and after 10 s idle; not shown again after "No" and a reload; footer "Cookie settings" reopens it; no Google Tag Manager request after "No", requests start after "Allow"; on phones the bar (y 645–724) sits above the call to action (y 736–788) with no overlap; no script errors; 53 indexable pages pass the build checks.
- **Open:** owner merges (after #30, #33 and #35, on which this branch is built).

---

## Phase S — Release 2026-11-29.1 live (29 Nov 2026)

### S1. PRs #30, #33, #35 and #36 merged and deployed
- **What:** the log book (#30), customer-facing city pages (#33), instant phone reveal (#35) and the quieter consent bar (#36) merged to `main` and deployed by Cloudflare Workers Builds.
- **Why:** owner asked to merge and push to production.
- **When:** merged 29 Nov 2026 about 18:56 UTC (merge commits, in that order; #36 needed `main` merged into it first, with no conflicts); `/version.txt` showed `release: 2026-11-29.1` at 18:58 UTC.
- **Where:** GitHub `main`, Cloudflare Workers, `https://sreejithdigital.com`.
- **How:** merged through the GitHub API, polled `/version.txt`, then checked live pages with curl and the owner's Chrome.
- **Evidence:** all 53 sitemap URLs return 200; Thrissur shows "How I’d start with a Thrissur business" and no "What page 1 looked like"; Salem H1 is "SEO services in Salem"; home page carries the new consent text; live `main.js` has the scroll-into-view and 10-second consent timer; the consent bar appeared as the small bottom-left card on `/contact/`; a forged verify token returns 410.
- **Open:** a live phone-reveal run to confirm the faster response: Turnstile showed an interactive "Verify you are human" box in the test, which only a person may tick, so the owner runs it. Codex's PR #32 still adds an entry to the old log format and needs moving into this log.

---

## Phase T — SEO lead review: evidence, calls and first experiments (29 Nov 2026)

**Correction (29 Nov 2026) to Phases R and S and the "At a glance" rows R and S:** the GitHub API shows the merges on **28 Nov** UTC, not 29 Nov: #30 18:56:51, #33 18:56:58, #35 18:57:04, #36 18:57:31 and #37 19:01:00 UTC (29 Nov 00:26–00:31 IST). The release name 2026-11-29.1 follows the IST date.

### T1. Real-world baseline (no code)
- **What:** Search Console, Bing Webmaster Tools and nine live Google and Bing results checked and recorded as the day-3 baseline in `SEO-STRATEGY.md` §20.
- **Why:** owner asked Claude to act as SEO lead: find missed opportunities, question assumptions, make the call and test it in the real world.
- **When:** 29 Nov 2026, 09:10–09:45 UTC. The owner was away; nothing that needed approval was done.
- **Where:** Search Console (Performance, Overview, URL Inspection), Bing Webmaster Tools (Sitemaps, URL Submission, URL Inspection, IndexNow), Google India and Bing India results, `SEO-STRATEGY.md` §20.
- **How:** the owner's signed-in built-in browser (Chennai IP); Google with `gl=in&hl=en&pws=0`; result URLs read from the page with a script; no Google `site:` query (it adds impressions to Search Console). Perplexity asked for sign-up and was skipped.
- **Evidence:**
  - Google: 41 indexed URLs in the HTTPS report; `/services/seo-consulting/` "URL is on Google"; the only impressions (3 per page on 10 pages, position 1) match `site:` checks.
  - Bing: 0 pages indexed; `/` "Discovered but not crawled" since 27 Nov; sitemap last read 27 Nov with 36 URLs; IndexNow report empty, so Crawler Hints sends nothing for this site.
  - Brand: "sreejith digital" ranks the site #1, #2 and #4 on Google, but the AI Overview describes other people named Sreejith; on Bing the site is not in the top 10 for "sreejith digital seo".
  - Core terms: not in the top 9 for "seo expert in kerala" or "seo consultant in chennai"; both pages hold a LinkedIn profile, directories or listicles, a map pack and an AI Overview.
  - Niche terms: not ranked yet; "seo for mep contractors" shows only 8 results, all agency service pages or blogs (judged from their titles and URLs).
- **Open:** re-checks on 3, 10, 13 and 27 Dec 2026 and 24 Jan 2027 (`SEO-STRATEGY.md` §20, experiments E1–E4).

### T2. IndexNow on every deploy (PR #38, release 2026-11-29.2)
- **What:** IndexNow key file `public/0e3534535e2618238beb261c7b65557b.txt`; `scripts/indexnow.py` submits changed pages (or every sitemap URL) to `api.indexnow.org`; `.github/workflows/indexnow.yml` runs it after each push to `main` that touches `public/`, waiting until Cloudflare serves the new build. The first run submits all 53 URLs because the key file is new. `DEPLOYMENT.md` and `README.md` updated; the Crawler Hints row in `DEPLOYMENT.md` corrected.
- **Why:** T1 showed no page in Bing and no IndexNow submissions received. Bing's index feeds ChatGPT search and Copilot, so the site cannot be cited there until Bing crawls it.
- **When:** 29 Nov 2026, PR #38.
- **Where:** `public/<key>.txt`, `scripts/indexnow.py`, `.github/workflows/indexnow.yml`, `DEPLOYMENT.md`, `README.md`.
- **How:** checked that live HTML is byte-identical to the build (`/`, `/about/`, the contractor page), so the deploy wait can compare files; dry runs for `--all` (53 URLs) and `--changed` (nothing changed → nothing sent); `python3 -m py_compile`.
- **Evidence:** dry runs as above. The real submission is not verified yet: it runs after the merge.
- **Open:** after merge, check the IndexNow workflow run is green and Bing's IndexNow report lists the URLs; E1 thresholds on 3 and 10 Dec.

### T3. Construction & MEP contractors becomes the flagship niche page (PR #38, release 2026-11-29.2)
- **What:** `/industries/construction-mep-contractors/` gains an "In short" answer, the dated client rankings table with the AI Overview citation and the misses, a buyer table (who searches, for what, what they check), six deliverables, a fit / not-a-fit section (government e-tenders, next-week leads and guarantees named as poor fits), the approved pricing summary, six visible FAQs, a contractor CTA, and Service + FAQPage structured data. Title: "SEO for Construction & MEP Contractors in India"; meta description leads with the dated result. A stacked phone layout for that buyer table (`.data-table--stack`, below 560 px). Main content 498 → 1,377 words. The other four industry pages are byte-identical apart from the release marker.
- **Why:** the site's only published proof is an MEP contractor, contractor-SEO results pages are thin (T1), and contractor projects are high value, which fits "the right clients". Owner rules kept: every fact comes from the case study or the approved plans; no new prices, guarantees or claims.
- **When:** 29 Nov 2026, PR #38.
- **Where:** `scripts/generate_site.py` (`flagship` data on the industry, `industry_page()`), `public/assets/css/styles.css`, `public/` regenerated (`SITE_VERSION` 2026-11-29.2).
- **How:** build checks over all 53 sitemap URLs; headless Chromium at 390 and 1280 px.
- **Evidence:** 53 URLs: titles ≤ 62 characters and unique, descriptions 70–160 and unique, one H1, self-canonicals, JSON-LD parses, 0 broken internal links. JSON-LD on the page: ProfessionalService, Person, WebSite, WebPage, BreadcrumbList, Service, FAQPage. Renders: no page overflow at either width, no script errors, the buyer table fits phones (360 of 360 px) and the case study table still renders as a table.
- **Open:** owner merges; then check the page live, request indexing in Search Console, and track E2.

### T4. Decisions and recommendations
- **What:** calls C3–C6 in `SEO-STRATEGY.md` §20. Adopted by Claude as lead: pause new location and industry pages until the 27 Dec review (owner can override). Recommended, owner to decide: make the GitHub repository private; a business phone/WhatsApp number; Google Business Profile if he meets Chennai clients in person; LinkedIn first, then three free directories and the Mindtech credit link (ready-to-paste kit in §20). Rejected: Semrush Agency Partners (paid, $90/month), Upwork (freelance marketplace). Open question: whether published plans cover a multi-city contractor programme.
- **Why:** T1 shows the gaps are off-site (profiles, reviews, links, entity) and on Bing, not page count. The public repository exposes the strategy, competitor research and the spam-filter rules, against the owner's rule that internal strategy is not exposed.
- **When:** 29 Nov 2026.
- **Where:** `SEO-STRATEGY.md` §20, this log.
- **Evidence:** T1; Semrush knowledge base (Agency Partners listing is part of the paid Lead Generation Solution).
- **Open:** owner decisions on C5 (private repo), C6 (business number) and Business Profile eligibility; owner creates LinkedIn and sends the URL for `sameAs`.

---

## Phase U — Kerala small-business SEO consulting (29 Nov 2026)

### U1. Consulting scope, pricing and free review ([PR #39](https://github.com/Sree278/sreejith-digital/pull/39), proposed release 2026-11-29.3)

- **What:** Put published hourly and monthly SEO options and the free written review at the top of the Kerala page. Aligned its price FAQ and the keyword map with the consulting offer.
- **Why:** The owner chose contractor SEO across India and consulting for small businesses in Kerala. The contractor work is covered by PR #38. This follow-up makes Kerala’s distinct offer easier to evaluate before enquiring.
- **When:** 29 Nov 2026, 09:44 UTC (follow-up prepared).
- **Where:** `scripts/generate_site.py`, `public/locations/kerala/index.html`, `public/version.txt`, `SEO-STRATEGY.md` and Google Search Console.
- **How:** Reused the existing landing-page layout, approved SEO pricing and free-review form. Regenerated the site and checked the Kerala page, its form and price links, FAQ markup and sitemap.
- **Evidence:** All 53 sitemap pages passed canonical, title, H1 and JSON-LD checks. All 3,700 internal links resolved. The Kerala pricing FAQ matched its structured data. The form link opened at 390 and 1280 px with zero horizontal overflow, and the plan link opened the consulting pricing section. The generated contractor page matched PR #38 byte for byte. Google URL Inspection showed the Kerala hub and contractor pages indexed. Google’s live test found the Kochi page eligible and Google accepted its indexing request.
- **Release check (29 Nov 2026):** [Contractor PR #38](https://github.com/Sree278/sreejith-digital/pull/38) merged. The [production marker](https://sreejithdigital.com/version.txt) returned 2026-11-29.2 with 53 indexable pages. Kerala PR #39 was open for review against main. Its Cloudflare Workers build check reported failure without a cause in the GitHub summary. The local Wrangler dry run compiled the Worker and reported 133 assets.
- **Open:** The Kerala change awaits release. After deployment, verify the live offer and form. Review query and landing-page impressions and clicks weekly in Search Console, then review qualified enquiries and paid work monthly. Recheck Kochi in URL Inspection.

---

## Phase R1 — Owner's automated release preference (28 Nov 2026)

**What:** Recorded the owner's preference for agents to implement, review, merge and verify explicitly requested changes without repeated approval when permitted.

**Why:** Reduce manual handoffs while preserving traceability, validation and production verification. **When:** 28 Nov 2026. **Where:** `DEPLOYMENT.md` and this log. **How:** Documented the preference and the boundary that higher-priority instructions, permissions and branch protections still apply.

**Evidence:** The owner explicitly requested direct updates in this chat. The current session's Codex instructions require owner merges; the repository's deployment guide alone does not change that requirement. PR #31 was merged by the owner and release `2026-11-28.4` was verified live.

**Open:** Merge this documentation update through the applicable owner-merge workflow; agent merge authority remains dependent on the instructions governing future sessions.


---

### W1. Contractor ranking observations and Kerala consulting offers

- **What and why:** Added dated contractor search examples, an early written-review offer on the contractor page, and pricing and next steps for Kochi and Thrissur prospects.
- **When and where:** 30 November 2026, release 2026-11-30.1. Updated the generator, resulting pages and the dated case study. The shared Hyderabad navigation summary also needed correction.
- **How and evidence:** Counted standard organic results in Google India from Kerala. Mindtech appeared seventh in Chennai and Delhi, fifth for Delhi NCR and sixth for MEP companies in Chennai. Hyderabad varied between absent and seventh. Kept the earlier November baseline dated separately. Regenerated 53 sitemap pages and checked headings, structured data and both city offers.
- **Open:** Compare later Search Console periods and genuine enquiries. Rankings are dated observations.

---

### W2. Bengaluru trade searches on the contractor page and case study

- **What and why:** Show prospective contractors which client service page appeared for each buyer search, including a trade that still needs work.
- **When and where:** 30 November 2026, release 2026-11-30.2, contractor SEO page and Mindtech case study.
- **How and evidence:** Checked Google India web results from Kerala. Mindtech’s Bengaluru MEP page appeared first for “MEP contractors in Bangalore” and its fire protection page third for “fire fighting contractors in Bangalore”. Mindtech did not appear on the first organic page for “HVAC contractors Bangalore” in this check. The case study links to both ranking pages.
- **Open:** Recheck positions over time. These observations establish visibility only.

---

### W3. Test commercial SEO enquiries in Kochi and Thrissur

- **What and why:** The owner approved targeting Kochi SEO services and Thrissur consulting on the existing pages. The Kalamassery contractor offer uses the existing Mindtech case study. Kakkanad firms see a technical audit offer and Koratty firms see a project enquiry example.
- **When and where:** 30 Nov 2026, 09:06 UTC. Release 2026-11-30.3, city records in scripts/generate_site.py and their generated pages.
- **How and evidence:** Generated 53 indexable pages. Checked both titles, headings, city examples, case study and written-review destinations. The existing Chennai service-area Business Profile was corrected separately. Its last observed verification step required an owner-recorded video.
- **Open:** Weekly India/Web Search Console checks for both landing pages. On the first weekly review each month, compare qualified organic enquiries and paid work by customer market. Record unknown attribution separately. No ranking or revenue lift established at release.

---

### W4. Screen unsolicited sales pitches on the enquiry forms

- **What and why:** Two unsolicited sales templates reached the owner through the contact form. Screen their specific combinations of seller language before enquiry storage or email and clarify the buyer prompt on both forms.
- **When and where:** 30 Nov 2026, 09:18 UTC, release 2026-11-30.4. Shared Worker enquiry endpoint, contact and free-review forms, and browser submission handler.
- **How and evidence:** Twelve local endpoint checks covered JSON and native form posts with mocked storage and mail. Both pitch templates produced HTTP 422 with zero writes and sends. Buyer quote, indexing, agency and empty-message controls passed. JS syntax checks and site generation passed.
- **Open:** Watch for different pitches and genuine enquiries that encounter the filter. Broad keywords and email providers remain valid.

---

### X1. Second GTM container found; Google Ads tracking is not live (no code change)

- **What:** The owner pasted a Google Tag Manager snippet for `GTM-T69LXV7Z` and asked for it to be added to the site. It was **not** added. Both published containers were fetched from Google and compared. `GTM-K4MJL3SM` (live, set on 27 Nov) holds the GA4 tag `G-EP5M7JTRXK`, the `form_start` tag (reads `form_location`) and the `generate_lead` tag (reads `reference`); its Clarity tag is **paused**. `GTM-T69LXV7Z` holds only Google Ads conversion tags for `AW-18605691972` and enhanced-conversion settings — no GA4, no events. Decision: keep one container, `GTM-K4MJL3SM`, and add the Ads tags there once advertising consent exists. Decision made by the owner (merge into `K4MJL3SM`); the consent call below was made by the agent and flagged as reversible.
- **Why:** Two half-built containers would mean two loaders behind one consent gate and two things to keep in sync. `main.js` loads exactly one container ID. Adding the Ads tags on the existing "Allow analytics" choice would also break the documented rule in `DEPLOYMENT.md` §2: advertising needs its own consent choice and `ad_storage` / `ad_user_data` / `ad_personalization` updates first. The agent first suggested shipping Ads tags with ad signals left denied, then found that rule on `main` and corrected the recommendation — ad signals stay **denied** for now.
- **When:** 1 Dec 2026. No release; no site code changed.
- **Where:** `DEPLOYMENT.md` §2a and §2b (new); `PROJECT-LOG.md`. Verified by reading `origin/main` (`680996a`, release 2026-11-30.4) and the live site.
- **How:** `fetch_page` against `https://www.googletagmanager.com/gtm.js?id=GTM-T69LXV7Z` and `?id=GTM-K4MJL3SM`, reading the `tags` block of each published container. Live checks of `/version.txt`, `/`, `/privacy/`, `/locations/`, `/locations/tamil-nadu/coimbatore/`, `/locations/kerala/kochi/` and `/sitemap.xml`.
- **Evidence:** Live `/version.txt` reports `release: 2026-11-30.4`, `indexable-pages: 53`; the sitemap lists 53 URLs including the Tamil Nadu hub, Coimbatore, Madurai and Salem. `GTM-T69LXV7Z` → `__ccd_ads_first` with `AW-18605691972`, `__ccd_add_1p_data`, `__dest_aw`, `__rep`. `GTM-K4MJL3SM` → `__googtag` `G-EP5M7JTRXK`, `__gaawe` `form_start`, `__gaawe` `generate_lead`, and `__paused` for the Clarity custom HTML tag.
- **Open (owner):** (1) Decide whether to build the advertising consent choice; until then no Ads tag ships and no Ads conversion is recorded individually. (2) Unpause or remove the Clarity tag to make that decision explicit — right now Clarity records nothing. (3) Configure the Ads conversion tag inside `GTM-K4MJL3SM` per `DEPLOYMENT.md` §2a, using the conversion label from Google Ads (not in this repository). (4) Archive `GTM-T69LXV7Z`. (5) An earlier agent commit on this branch (`b80ac56`, container `T69LXV7Z`) was built on a stale checkout and superseded; the branch was reset to `main` on 1 Dec and that commit must not be merged.

---

### X2. Google Ads tag installed behind its own advertising consent (release 2026-12-01.2)

- **What:** Added `GOOGLE_ADS_ID = "AW-18605691972"` to `scripts/generate_site.py`; every generated page now carries `window.SD_ANALYTICS = {"gtm": "GTM-K4MJL3SM", "ga4": "", "clarity": "", "ads": "AW-18605691972"}`. The consent bar gained a third choice — **Allow all**, **Analytics only**, **No** — with advertising stored separately in `sd-ads-consent`. `main.js` now sets Consent Mode v2 defaults to all-denied before any tag loads and sends `consent update` calls, injects the Ads loader `https://www.googletagmanager.com/gtm.js?id=AW-18605691972` only after advertising consent, and updates the privacy page. `SITE_VERSION` is `2026-12-01.2`. Also fixed a pre-existing failure: the Thrissur description was 163 characters (limit 160).
- **Why:** The owner asked for the Google Ads snippet on every page. Pasting it raw would have (a) loaded Google Ads before any consent and (b) contradicted the published line "Advertising cookies stay off." The URL was checked first: `gtm.js?id=AW-18605691972` serves the same Ads tag set as container `GTM-T69LXV7Z` (same `__ccd_ads_first`, `__dest_aw`, `__rep` tags for `AW-18605691972`, no GA4), so it is the Ads destination rather than a second GTM container. Per the rule in `DEPLOYMENT.md` §2, advertising needed its own consent choice before any Ads tag could ship — so the banner and privacy policy were changed with it.
- **When:** 1 Dec 2026. Proposed release `2026-12-01.2`; not deployed by the agent.
- **Where:** `scripts/generate_site.py` (`GOOGLE_ADS_ID`, banner, privacy copy, `SITE_VERSION`, Thrissur description), `public/assets/js/main.js` (consent logic), regenerated `public/`, `DEPLOYMENT.md` §2a, `README.md`, `PROJECT-LOG.md`.
- **How:** Fetched the Ads loader from Google and compared its published tag data with `GTM-T69LXV7Z` and `GTM-K4MJL3SM`. Ran the Node consent harness against the real `main.js` for seven scenarios. Ran the full page audit.
- **Evidence:**
```

fresh visitor (no choice)            gtm=0 ads=0 gtag=0 gtm.js-events=0
clicked 'No'                         gtm=0 ads=0 gtag=0 gtm.js-events=0
clicked 'Analytics only'             gtm=1 ads=0 gtag=0 gtm.js-events=1
clicked 'Allow all'                  gtm=1 ads=1 gtag=0 gtm.js-events=1
  ads src: https://www.googletagmanager.com/gtm.js?id=AW-18605691972
returning: analytics only            gtm=1 ads=0 gtag=0 gtm.js-events=1
returning: allow all                 gtm=1 ads=1 gtag=0 gtm.js-events=1
legacy stored 'granted' (pre-ads)    gtm=1 ads=0 gtag=0 gtm.js-events=1

files: 55, sitemap urls: 53, redirect sources: 50
PROBLEMS: 0
RESULT: PASS
```

  - Consent Mode defaults on a fresh visit: `analytics_storage`, `ad_storage`, `ad_user_data`, `ad_personalization` all `denied`; `functionality_storage` and `security_storage` granted.
  - `Analytics only` sends `consent update {analytics_storage: granted}` and then `{ad_storage: denied, ad_user_data: denied, ad_personalization: denied}` — analytics stays granted.
  - `Allow all` sends `consent update` with all three ad signals granted and injects exactly one Ads script.
  - No `googletagmanager` reference exists in the raw HTML on any page.
- **Open (owner):** add the Google Ads conversion action itself (Goals → Conversions) and, if it should fire from the site, a conversion tag keyed to the `generate_lead` dataLayer event; the conversion label is not in this repository. Confirm in Tag Assistant that `gtm.js?id=AW-18605691972` appears only after **Allow all**. Clarity remains paused (see X1).

---

### X3. Enquiry form hardened after real seller spam (release 2026-12-03.1)

- **What:** the contact and free-review forms now require a real phone number and a real website (with an **“I don’t have a website yet”** checkbox for businesses that have none), refuse free-mail inboxes, run a 26-pattern seller-pitch filter, and carry a Cloudflare Turnstile widget that the Worker verifies when `TURNSTILE_SECRET` is set. Added `phone`, `no_website` handling, per-IP enquiry rate limiting, an `enquiry_rejected` log line, and phone/website lines in the notification email. `SITE_VERSION` is `2026-12-03.1`.
- **Why:** the owner reported a lot of spam enquiries and asked for a spam-proof form with a mandatory genuine phone number and website. The inbox confirmed it: between 29 Nov and 3 Dec, four seller pitches arrived from Gmail or a look-alike domain (`domainindex.pro`, `search-sreejithdigital.com`, two domain brokers), none with a website. The old filter, which required an exact phrase, caught one of four. Turnstile existed but only on the phone-reveal form, so the enquiry forms had no bot challenge at all.
- **When:** 3 Dec 2026. Proposed release `2026-12-03.1`; not deployed by the agent.
- **Where:** `worker/index.js` (validators, pitch filter, Turnstile verification, rate limit, logging, email body), `scripts/generate_site.py` (phone field, no-website checkbox, Turnstile widget, privacy wording, `SITE_VERSION`), `public/assets/js/main.js` (shared Turnstile loader, no-website toggle, server rejection messages), `public/assets/css/styles.css`, `DEPLOYMENT.md` §2c, `PROJECT-LOG.md`.
- **How:** extracted the real validators and ran them against the actual inbox spam and six genuine-buyer samples; ran the whole Worker through `fetch` with a stubbed email binding; ran the page audit.
- **Evidence — validators (`41 passed, 0 failed`):**
  - All four real pitches rejected: Radhika Sunar (SEO packages), Christel Dias (`domainindex.pro`), and the domain-broker template used by Glen, Lucy and Dinah.
  - Also rejected: generic agency cold pitch, guaranteed first-page rankings, guest-post sellers, "increase your traffic by 300%".
  - All six genuine enquiries accepted, including a SaaS founder with no website and a customer asking why competitors rank higher.
  - Phones: `+91 98765 43211`, `9876543210`-style national, `+44 20 7946 0958` accepted; `9999999999`, `0000000000`, `1234567890` and the canonical dummy `9876543210` refused.
- **Evidence — end-to-end (`18 passed, 0 failed`):** real spam rejected with the right code; MEP contractor, clinic with no website, and SaaS founder accepted and emailed; no phone, fake phone, Gmail address, missing website, junk website and missing consent all refused; honeypot still silently dropped. Turnstile: `3 passed` — with the secret set, a missing or bogus token is `challenge_failed` and nothing is emailed.
- **Evidence — page audit:** `files: 55, sitemap urls: 53, redirect sources: 50` / `PROBLEMS: 0` / `RESULT: PASS`.
- **Honest limit:** this is filtering, not proof of identity. A seller with a business domain who rewrites their pitch can still get through, and the phone number they type is not verified by callback. Turnstile plus the log line are the two levers that keep working as patterns change.
- **Open (owner):** confirm `TURNSTILE_SECRET` is set on the Worker so the enquiry forms are challenged (the site key is already live). Decide whether to keep refusing Gmail — it blocks some genuine small businesses who only have Gmail, and the form tells them to email instead. Read `wrangler tails` or the Cloudflare log for `enquiry_rejected` weekly and add patterns as needed.

---

## Where things stand (29 Nov 2026)

| Area | State |
| --- | --- |
| Pages | 53 indexable pages (release 2026-11-29.2 live; Kerala follow-up in PR #39): 6 location pages, 8 Kerala and 3 Tamil Nadu city pages, services, industries, resources, case study |
| Infrastructure | Cloudflare Workers; auto-deploy from `main`; SSL Labs A+; DNSSEC; HSTS; www → apex; observability on; IndexNow workflow merged in PR #38 |
| Email | `hello@` forwards to Gmail; enquiry form delivers to the inbox; Brevo sends visitor verification links |
| Measurement | GSC + Bing verified; GA4, Clarity via GTM behind consent |
| Contact safeguards | Turnstile, email + mobile checks, signed single-use email link, daily cap 20, owner notified per reveal |
| Search results | Google: about 41 of 53 URLs indexed; ranks #1 for "sreejith digital" but the brand AI Overview describes other people; no organic queries yet. Bing: 0 pages indexed. 0 referring domains, 0 reviews, no profiles (29 Nov baseline, `SEO-STRATEGY.md` §20) |

## Decisions and rules adopted (for the case study)

- **No doorway pages:** the city-name test and a demand gate decide every location page.
- **No boilerplate keyword patterns** in titles or headings (the 26 Nov pattern was reversed on 27 Nov).
- **Proof over promises:** results carry a date and method; misses are published; no invented clients, reviews or offices.
- **Privacy first:** no analytics before consent; phone never in HTML or schema.
- **Free tools only** for research, measurement and email.
- **One canonical host:** `https://sreejithdigital.com`.
- **Every change through a PR**, merged by the owner; secrets live only in Cloudflare.

## Lessons learned

- A site-wide keyword pattern looks like optimisation but reads as spam; unique, intent-matched titles replaced it within a day.
- Most launch-day risks were outside the code: bouncing email, duplicate http/https pages, a disconnected GitHub App that silently stopped deploys.
- Turn on logs before debugging a third-party integration: the Brevo failure took one log line to diagnose once observability was on.
- Single-use tokens (Turnstile) need a reset after every attempt, not just after success.
- A JavaScript error on a rarely used path (the emailed link) hides easily; test the whole journey, not just the form.
- A setting that says "On" is not proof it works: Crawler Hints showed On while Bing's IndexNow report had received nothing. Check the receiving end.
- Three days after launch, Google had indexed most pages while Bing had indexed none. Check every engine that feeds AI answers, not only Google.

## Open items and next milestones

- **Phase U:** Review Kerala PR #39 and verify the live page after release. Review its performance weekly in Search Console and recheck Kochi indexing.
- **Now:** check Bing receipt after the [first IndexNow workflow run](https://github.com/Sree278/sreejith-digital/actions/runs/46249773168). Earlier items still open: delete unused Brevo keys; decide branch-preview builds; one live phone-reveal run (S1). PR #29's end-to-end test passed on 28 Nov (Q1).
- **Owner, from the lead review (29 Nov):** LinkedIn profile first (kit in `SEO-STRATEGY.md` §20), then a business number, Google Business Profile if eligible, Clutch, GoodFirms and DesignRush, and the Mindtech credit link; decide on making the repository private; answer the pricing question in §20.
- **Re-checks:** 3 and 10 Dec (Bing, E1), 13 Dec (contractor-query impressions, E2), 27 Dec review (E2–E4, and whether to resume new pages), 24 Jan 2027.
- **Owner, measurement (1 Dec):** the Google Ads tag `AW-18605691972` ships only after advertising consent (X2); add the Ads conversion action and its label, confirm it in Tag Assistant, unpause the paused Clarity tag, and archive the unused container `GTM-T69LXV7Z` (X1). Star `generate_lead` in GA4; internal-traffic filter; LinkedIn, headshot and other profiles (`sameAs`); written Mindtech permission; "from" prices; whether he meets Chennai clients in person (Google Business Profile eligibility); DotMiracle's role.
- **Milestones:** M1 measurement live (due 4 Dec 2026, mostly done); M2 indexed + entity (26 Dec 2026); M3 first traction (25 Jan 2027) — see `SEO-STRATEGY.md` §10.
