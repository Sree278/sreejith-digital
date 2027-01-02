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
| W5 | 2 Dec, 17:40 UTC | Consent-aware Ads leads | Separate optional choices; delivered-enquiry gate; Ads and GTM draft configuration | Draft PR pending, proposed release 2026-12-02.1 | Draft |
| X | 4 Dec | Commercial SEO visibility | Competitor gap review; consultant-page buyer fit, search intent, pricing snippet, contextual internal links; early Search Console baseline; IndexNow accepted | PR #48, release 2026-12-04.1 | Live; early baseline only |
| X5 | 5 Dec, 10:11 UTC | Kochi and Thrissur page titles | Exact SEO expert titles/H1s; natural descriptions; matching FAQ and generated schema | PR #51, `scripts/generate_site.py`, `public/locations/kerala/{kochi,thrissur}/`, `docs/seo-briefs/2026-12-05-baseline-top5.md` | Merged and verified live |
| X6 | 5 Dec, 10:22 UTC | Kerala internal links and entity profiles | B2 city links and B3 shared profile configuration | PR #52, release 2026-12-05.1 | Merged and verified live |
| X7 | 5 Dec, 10:33 UTC | Industry and case-study pages | B5 sector guidance, audit steps, deliverables, 90-day plans and FAQs | PR #53 | Merged and verified live |
| X8 | 5 Dec, 10:55 UTC | Kerala city-link tap targets | 44px targets; mobile two-column grid; asset cache bust | PR #54, proposed release 2026-12-05.2 | Open for review |
| X9 | 5 Dec, 11:13 UTC | Free SEO review journey | Earlier review form, Kerala hero CTA and dedicated mobile dock | PR #55, proposed release 2026-12-05.3 | Open for review |
| X10 | 5 Dec, 11:48 UTC | Warm paper and serif redesign | Shared templates, ruled services, dated home proof and regression gate | PR #56, proposed release 2026-12-05.4 | Open for review |
| X11 | 5 Dec, 12:22 UTC | Full tap target audit | 44px minimum for links and controls on 55 generated routes | PR #57, proposed release 2026-12-05.5 | Open for review |
| X35 | 19 Dec | Kerala search split with DotMiracle | Kerala hub retargeted from "SEO expert in Kerala" to SEO freelancer / freelance SEO consultant in Kerala | PR #83, release 2026-12-19.1 | Done |
| X37 | 23 Dec | Calicut "digital marketer" page | New page for the competitor's top-earning Calicut search; Calicut SEO page keeps "freelance SEO expert" | Open PR, release 2026-12-23.1 | Open for review |
| X43 | 26 Dec, 11:35 UTC | Design pass on the shared components | Card layouts by purpose, clearer prices and proof, shorter phone pages, small-phone and faint-text faults fixed | PR #94, release 2026-12-26.2, `docs/ux/2026-12-26-design-pass.md` | Open for review |
| X45 | 26 Dec | Fee and "no office" stated up front on the Calicut and Thrissur pages | Meta descriptions and the "In short" answer on `/locations/kerala/calicut/` and `/locations/kerala/thrissur/` | Draft PR, release 2026-12-26.5 | Open for review |
| X49 | 29 Dec, 23:00 UTC | Service page headings and links for the main searches | H1s on eight service pages, own subheadings on five, descriptions on seven; home page linked as "freelance SEO expert in India" from guides, hire, About, locations and the case study; related services and guides chosen per page | PR #100, release 2026-12-29.3 | Merged 30 Dec, 08:06 UTC; verified live (see X50) |
| X50 | 30 Dec | Sections and FAQs on the five main service pages | New prose sections and FAQs on consulting, technical, local, AI search and SEO services; AI search copy matched to Google's current guidance; outside sources linked; indexing requested for the AI search page | PR #101, release 2026-12-30.1 | Merged 30 Dec, 08:27 UTC; verified live (see X51) |
| X51 | 30 Dec, 13:30 UTC | Lead review: what limits enquiries | Search Console, GA4, Google Ads and the inbox read together; the enquiry forms ask for "Email" instead of "Business email"; the promised three-point review drafted, unsent, for the one genuine enquiry | PR #102, release 2026-12-30.2 | Merged 30 Dec, 13:30 UTC; verified live (see X52) |
| X52 | 30 Dec, 14:02 UTC | Bot Fight Mode switched off | Cloudflare had challenged PerplexityBot and Perplexity-User since 6 Dec; read-only check, then switched off with Sree's approval; Perplexity's reader now gets through | Cloudflare dashboard; PR #103 (log and notes only, no release) | Done; re-check in a week |
| X53 | 31 Dec, 05:02 UTC | Enquiries, fees and navigation | Editable plans, domain handling, restored form after Back, structured offers and shorter navigation with Locations retained | PR #104, release `2026-12-31.1` | Merged 31 Dec, 07:35 UTC; verified live (see X55) |
| X54 | 31 Dec, 07:15 UTC | Spam filter: buyers who name a plan get through | "SEO plan", "SEO proposal", backlinks services and "price list" no longer mark or block a sender who is asking for one; senders offering one are still caught | PR #105; no release number (no page change) | Merged 31 Dec, 07:19 UTC; verified live (see X55) |
| X55 | 31 Dec, 07:42 UTC | Kerala guide links to the Kerala service page; first AI-answer baseline | The guide on choosing an SEO expert in Kerala now links to the Kerala page as well as the three city pages; Perplexity and ChatGPT asked 11 neutral buyer questions, and the site was named in 4 | PR #106, release 2026-12-31.2 | Merged 31 Dec, 07:47 UTC; verified live (see X56) |
| X56 | 31 Dec, 08:10 UTC | First counted study of published SEO prices in Kerala | New guide with 94 monthly prices from 35 Kerala providers, a quote checker, a free price table and links from the Kerala, city, hire and India cost pages | PR #107, release 2026-12-31.3 | Merged 31 Dec, 08:23 UTC; verified live (see X57) |
| X57 | 31 Dec, 08:41 UTC | One set of rules for the three AI tools | `AGENTS.md` now says who leads which job, how a job is claimed and how work is handed over between Claude, ChatGPT and Perplexity; tested on one real question | PR #108 (rules and log only, no release) | Approved 31 Dec, 08:40 UTC |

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

### W5. Consent-aware Google Ads lead measurement (draft PR pending, proposed release 2026-12-03.1)

- **What:** Added independent analytics and Google Ads measurement choices. Consent Mode v2 grants `analytics_storage` only for analytics and `ad_storage` plus `ad_user_data` only for Ads measurement; `ad_personalization` remains denied. GTM loads after either choice, while GA4 and Clarity require analytics consent in GTM. The Ads conversion uses a delivered enquiry reference as its transaction ID. A typed thank-you URL or the Worker's decoy success for a dropped bot cannot create a lead event. Updated the privacy policy and deployment instructions.
- **Why:** The owner asked for a professional Google Ads and GTM setup. The earlier site always denied ad storage and trusted any `?ref=` URL for `generate_lead`; the Worker also returned `ok: true` to silently dropped bot submissions. This could leave Ads unmeasured or count a false lead.
- **When:** Prepared 2 Dec 2026, with the review fix on 3 Dec 2026 (not released).
- **Where:** `scripts/generate_site.py`, generated `public/` pages, `public/assets/js/main.js`, `public/assets/css/styles.css`, `worker/index.js`, `tests/measurement.test.mjs`, `DEPLOYMENT.md`; Google Ads account Sreejith Digital (207-064-4725) and GTM container `GTM-K4MJL3SM` (draft, not published).
- **How:** Added a success-only `delivered` marker after the Worker sends the email and saved the reference in the browser session. The matching thank-you URL emits `generate_lead` for analytics and `ads_generate_lead` for Ads with separate consent and deduplication. A consent-change refresh now restores non-empty enquiry fields once from tab session storage, then clears that draft. Existing Ads action **Submit lead form** was set to count One. Ads auto-tagging and the link to the correct GA4 property were checked. GTM draft tags require the applicable consent signals; the direct Website conversion is the only Primary enquiry action.
- **Evidence:** `python scripts/generate_site.py` generated 53 indexable pages; `node --check public/assets/js/main.js` and all 10 focused measurement tests pass, including one-time restoration of unfinished form fields. `git diff --check` passes. Ads and GTM settings were inspected in the account UI. No production tag or live conversion is claimed yet.
- **Open:** Address PR review and the failing Cloudflare Workers Builds check, deploy site and Worker together, test all four consent combinations in GTM Preview, publish the GTM draft after the site release, and verify one labelled internal enquiry against its email reference. Google Ads conversion status may take time to update. Exclude test enquiries from business totals.

### X1. Commercial SEO visibility and competitor gaps (PR #48, proposed release 2026-12-04.1)

- **What:** Updated the SEO consultant page's buyer fit, H1, description, answer-first summary and cross-sector FAQ; added contextual links to the two existing consultant buyer guides. Kept the homepage mapped to “SEO expert in India” and the service URL to “SEO consultant in India.” Added a dated competitor and implementation record at `docs/briefs/2026-12-04-seo-commercial-visibility.md`.
- **Why:** The previous page was framed around in-house teams with developers or writers, excluding owner-led buyers. Public competitor pages show strong local identity, direct consultant access and visible proof. The opportunity is a clear offer with evidence buyers can inspect, not unsupported ranking claims.
- **When:** 3 Dec 2026, 19:17 UTC (PR #48 opened; release pending).
- **Where:** `scripts/generate_site.py`, generated `public/` pages, `public/version.txt`, and the dated SEO implementation record.
- **How:** Sampled public consultant pages across India, Kerala, Delhi NCR, Jaipur and Bengaluru; checked the copy against current Google Search Central guidance; preserved existing location-page intent and dated Mindtech evidence; regenerated all static pages.
- **Evidence:** `python scripts/generate_site.py` generated 53 indexable pages; `git diff --check` passed; the target title, description, canonical, H1, FAQ, guide links, case-study link and JSON-LD were checked locally. PR #48 is open and mergeable; GitHub reports no branch checks. Search Console and enquiry attribution are not refreshed. Competitor figures remain first-party claims unless independently corroborated; the sample is not a controlled city-by-city ranking report.
- **Open:** Complete the build and release, verify the live version and service-page metadata/content, then manually review Search Console after a complete reporting window. Strengthen independent entity evidence only with accurate owner-approved profiles, genuine reviews and client-authorized mentions.

### X2. SEO release deployed and live page verified (PR #48, release 2026-12-04.1)

- **What:** Merged PR #48 and published the SEO consultant-page changes to the Cloudflare Worker. The page now presents the India commercial H1, the evidence-led cross-sector offer, current entry price, case-study proof and consultant-selection guide links.
- **Why:** Put the owner-approved commercial SEO improvements on the production site while preserving separate homepage and consulting-page intents.
- **When:** PR #48 merged 3 Dec 2026, 19:19:41 UTC; Cloudflare production build became Ready at 100% on 3 Dec 2026, 19:23:35 UTC; live URLs verified at 19:26 UTC.
- **Where:** `https://sreejithdigital.com/services/seo-consulting/`, `https://sreejithdigital.com/version.txt`, Cloudflare Workers → `sreejith-digital` → Production deployments; merge commit `15589b21ab18564229e86f0bf3146699354f078c`.
- **How:** Workers Builds deployed the merged `main` commit. The Cloudflare deployment page showed commit `15589b21`, status Ready, and 100% traffic. Checked both public URLs returned HTTP 200 and confirmed the release file, page title, canonical, H1, price, FAQ, both buyer-guide links and Mindtech case-study link.
- **Evidence:** `/version.txt` returns `release: 2026-12-04.1` with 53 indexable pages. The live page title remains “SEO Consultant in India | Senior-Led, With Pricing Guide”; its H1 is “SEO consultant in India.” The IndexNow workflow was triggered for the 53 changed indexable URLs and was still running at the time of this entry; acceptance by Bing or another search engine is not yet confirmed. Search Console and qualified enquiries were not refreshed.
- **Open:** Manually review complete Search Console periods, indexing/canonical status and qualified enquiries. Check the IndexNow run's final result. Top rankings and enquiry growth remain unverified outcomes, not a promise.

### X3. Manual Search Console baseline review

- **What:** Reviewed the verified `sreejithdigital.com` property in Search Console's 28-day Web performance view and captured the domain totals, leading query rows and leading page rows.
- **Why:** Ground follow-up commercial SEO work in actual query and landing-page visibility across Kerala and the wider India target, instead of assuming the new page has already gained rankings.
- **When:** 4 Dec 2026, 19:34 UTC.
- **Where:** Google Search Console → `sc-domain:sreejithdigital.com` → Performance → Search results; 28-day range. No settings or site data were changed.
- **How:** Manually read the report totals and visible query/page tables. Totals were 280 impressions, 0 clicks, 0% CTR and average position 78.6. The chart displayed data from 26 Nov through 1 Dec, so this is not treated as a complete 28-day comparison or evidence of post-release impact.
- **Evidence:** Visible commercial/local queries included “seo consultant in kerala” (9 impressions), “seo expert in kerala” (8), “seo expert in thrissur” (9), “best seo company in thrissur” (8), and “seo expert calicut” (7); all had 0 clicks. Leading pages were Calicut (64 impressions), Kerala hub (45), Thrissur (39), Trivandrum (25), homepage (20), and Kochi (16); all had 0 clicks. Search Console last updated 6.5 hours before review. Live release remains `2026-12-04.1`.
- **Open:** Recheck a complete aligned period after Search Console data matures; compare home vs consulting-page queries and CTR; confirm URL indexing/canonicals; review qualified enquiries manually. The 0-click reading makes click-through and landing-page fit the next diagnostic, but the small and time-limited sample is not sufficient to justify another broad content expansion.

### X4. IndexNow accepted the production URL update

- **What:** The IndexNow submission for all 53 changed indexable URLs completed successfully after the production build was confirmed live.
- **Why:** Notify IndexNow search engines about the updated site URLs so they can consider recrawling them; a successful submission does not guarantee crawling, indexing or rankings.
- **When:** 3 Dec 2026, 19:35:08 UTC (GitHub Actions run completed at 19:35:11 UTC).
- **Where:** GitHub Actions [IndexNow run 47183764884](https://github.com/Sree278/sreejith-digital/actions/runs/47183764884); workflow `.github/workflows/indexnow.yml`; script `scripts/indexnow.py`.
- **How:** The workflow waited until the changed build matched the live site, then submitted the changed sitemap URLs.
- **Evidence:** Job completed with success; its log states `Live site matches this build.`, lists 53 URLs, and reports `IndexNow answered 200`.
- **Open:** Check Bing Webmaster Tools later for receipt and indexing. Submission acceptance is not evidence that Bing or Google has indexed the pages.

### X5. Kochi and Thrissur titles and H1s aligned (PR #51; current live release 2026-12-04.1)

- **What:** Applied brief B1 to the Kochi and Thrissur city records: exact requested SEO Expert titles and H1s, updated natural meta descriptions, and FAQ wording consistent with the page intent. Page metadata and FAQ structured data are generated from these records; stable city canonicals and the existing Service schema remain intact.
- **Why:** The live pages were using different title and heading intent from the approved brief. Kochi and Thrissur need consistent, clear search-result and page headings without changing the other city pages.
- **When:** 5 Dec 2026, 10:11 UTC (PR #51 open; not merged). Production remains on release 2026-12-04.1.
- **Where:** `scripts/generate_site.py`, generated `public/locations/kerala/kochi/index.html` and `public/locations/kerala/thrissur/index.html`, and `docs/seo-briefs/2026-12-05-baseline-top5.md` (copied from commit `529e565`).
- **How:** Built with `python scripts/generate_site.py`; ran `node --test tests/measurement.test.mjs`; checked generated page metadata and structured data.
- **Evidence:** Build generated 53 indexable pages. All 10 measurement tests passed. Both generated pages have the exact requested titles and H1s, unique self-canonicals, meta descriptions under 155 characters (Kochi 144; Thrissur 122), and parseable JSON-LD with WebPage metadata derived from the updated title and description.
- **Open:** PR review and owner merge are pending. After merge, verify the Cloudflare auto-build and both live pages; until then the changes are not live.

### X6. Kerala internal links and entity profiles (PR #52, proposed release 2026-12-05.1)

- **What:** Added visible links to the eight Kerala city guides in the homepage's Kerala section, the footer, Local SEO and SEO Consulting. The homepage and both service sections also link to the Kerala hub. Added shared profile configuration for Person and ProfessionalService and kept their existing entity IDs and the public name Sreejith.
- **Why:** The owner requested briefs B2 and B3 together. Each city needed more links from other pages, and confirmed profiles need one source across the schema and About page.
- **When:** 5 Dec 2026, 10:22 UTC. Proposed release 2026-12-05.1.
- **Where:** `scripts/generate_site.py`, the generated HTML and version marker under `public/`, `public/assets/css/styles.css`, and the B3 checklist in `docs/seo-briefs/2026-12-05-baseline-top5.md`.
- **How:** Built from `origin/main` after PR #51 merged. Counted distinct indexable linking pages, excluding self-links. Reviewed the profile references already in the repository. The proposed LinkedIn slug was unverified and no other public profile URLs were confirmed.
- **Evidence:** The generator produced 53 indexable pages and all 10 measurement tests passed. JSON-LD parsed on all 55 changed HTML pages with one Person and one ProfessionalService using stable IDs. The header navigation was unchanged. Inlinks rose from 7, 10, 6, 5, 4, 7, 4 and 5 to 52 each for Kochi, Thrissur, Calicut, Trivandrum, Kollam, Malappuram, Kannur and Palakkad, respectively.
- **Open:** Owner review and merge. After Cloudflare builds release 2026-12-05.1, verify it and the live links. Fill the B3 checklist as each public profile is confirmed.

### X7. Expand five industry and case-study pages (PR #53)

- **What:** Expanded B2B and SaaS, ecommerce, local and multi-location, professional services, and the case-studies hub. Each page explains who it helps, what can go wrong, how I audit the site, what I deliver and how I would use the first 90 days. Added four FAQs per page and matching JSON-LD. The hub links to the published Mindtech Solutions case study and explains how I distinguish dated visibility observations from enquiries and sales.
- **Why:** The owner asked for B5 so visitors could judge fit, understand what the work involves and see how any outcomes would be checked.
- **When:** 5 Dec 2026, 10:33 UTC. Built from the merged PR #52 base. The branch retains the existing 2026-12-05.1 marker.
- **Where:** `scripts/generate_site.py`, the four scoped pages under `public/industries/`, and `public/case-studies/index.html`.
- **How:** Wrote page-specific guidance in the generator and reused the existing FAQ renderer and schema builder. Checked catalogue crawl guidance against [Google’s faceted navigation documentation](https://developers.google.com/crawling/docs/faceted-navigation) and location eligibility against [Google Business Profile Help](https://support.google.com/business/answer/13763036).
- **Evidence:** The generator built 53 indexable pages and all 10 measurement tests passed. The five updated pages retain their canonicals and one H1 each. Their FAQ text matches the structured data and all internal links in their main content resolve locally. Main-content word counts went from 286 to 830 for B2B and SaaS, 270 to 793 for ecommerce, 266 to 796 for local and multi-location, 268 to 816 for professional services, and 213 to 873 for the case-studies hub.
- **Open:** Owner review and merge. After Cloudflare builds from `main`, confirm the build commit and check the five live pages.

### X8. Improve Kerala city-link tap targets (PR #54, proposed release 2026-12-05.2)

- **What:** Raised the Kerala city links to a 44px minimum tap height. At viewports up to 640px the lists use a two-column grid; desktop retains the existing wrapping flex layout and link appearance. Bumped `ASSET_VERSION` so the shared stylesheet cache refreshes.
- **Why:** Playwright measurement on the live homepage at 390px found 16–21px link boxes, too small to tap; the owner requested consistent mobile wrapping.
- **When:** 5 Dec 2026, 10:55 UTC. Proposed release 2026-12-05.2.
- **Where:** `public/assets/css/styles.css`, `scripts/generate_site.py`, generated `public/` asset references, this log.
- **How:** Added scoped link hit-area styles and a mobile grid breakpoint; regenerated the static site; checked live and generated pages in Playwright at 390px and 1366px.
- **Evidence:** The generator produced 53 indexable pages and all 10 measurement tests passed. Live link heights were 18–21px at both widths. Locally, all links measured at least 44px at both widths; the Kerala lists used two columns at 390px and wrapping flex at 1366px. Document width matched viewport width at both sizes. Screenshot captures at both widths were visually reviewed; desktop inline wrapping and link styling matched the live page.
- **Open:** Owner review and merge. After Cloudflare builds from `main`, verify the cache-busted stylesheet and both viewports live.

---

### X9. Bring the free SEO review forward (PR #55, proposed release 2026-12-05.3)

- **What:** Moved the free review form ahead of the benefit cards and grouped optional fields in a disclosure. Added a first-screen review action and dated Mindtech proof to the Kerala hub and eight city pages. The mobile button gets its own strip after the hero action scrolls away. Recorded the separate consent banner proposal.
- **Why:** The owner commissioned a mobile conversion pass after the UX review found a form nearly two screens down and a fixed button obscuring pricing copy on the Kerala ad landing page.
- **When:** 5 Dec 2026, 11:13 UTC. PR #55, proposed release 2026-12-05.3.
- **Where:** `scripts/generate_site.py`, generated `public/` pages, shared CSS and JS, and `docs/ux/2026-12-05-conversion-journey.md`.
- **How:** Built from updated `origin/main`, measured live and loopback at 390×844 and 1366×900, and exercised the real Worker handler with a local test email binding.
- **Evidence:** Form top moved from 1,659px to 427px on mobile and 1,225px to 538px on desktop. The Kerala hero actions fit in the first screen at both sizes and the dock cleared the content. Keyboard order, labels, draft restoration and the delivered test enquiry’s thank-you reference passed. Generator built 53 indexable pages and 10 measurement tests passed.
- **Open:** Owner review, release and live verification. Compare delivered enquiries over comparable traffic periods. Evaluate the consent proposal separately.

---

### X10. Rebuild the site in approved Direction B (PR #56, proposed release 2026-12-05.4)

- **What:** Applied warm paper, ink, deep green and self-hosted Fraunces across the shared templates. Replaced the home chart with the five published Mindtech results, added the stat strip, and restyled the service lists, review form, consent panel and mobile dock.
- **Why:** The owner approved Direction B to improve readability and the path from service and case evidence to a free review.
- **When:** 5 Dec 2026, 11:48 UTC. PR #56, proposed release 2026-12-05.4.
- **Where:** `scripts/generate_site.py`, `public/assets/`, generated `public/`, `scripts/check_site_regression.py`, and `docs/ux/2026-12-05-design-overhaul.md` with screenshots and the gate report.
- **How:** Audited the template families, defined accessible tokens, rebuilt the shared components, checked the content and SEO invariants against merged PR #55, ran the regression gate and measurement tests, compared both Playwright viewports, then bumped the stylesheet and site release marker. Prepared one PR for owner review.
- **Evidence:** 55 HTML routes and 53 indexable URLs checked. All eight Kerala city pages retained 52 inlinks, all 10 measurement tests passed, and only home word count changed (−0.45%). Playwright measured no mobile overflow across the 55 routes, and the five sampled pages reached 1.55–1.93s mobile LCP and 0 CLS in the throttled local run.
- **Open:** Owner review, merge and live verification. Check the visual sweep and field performance after release. Revert the PR to roll back the shared visual changes.

---

### X11. Size links and controls for touch (PR #57, proposed release 2026-12-05.5)

- **What:** Sized shared link boxes and checkbox inputs to at least 44×44 CSS px. Rebalanced review page padding and gaps to retain its first-screen submit button on mobile.
- **Why:** The owner requested a full rendered audit. The Direction B checks sampled selected controls, and the broader baseline found 650 undersized targets at each viewport.
- **When:** 5 Dec 2026, 12:22 UTC. PR #57, proposed release 2026-12-05.5.
- **Where:** `public/assets/css/styles.css`, generator release constants, generated asset references and `public/version.txt`. Checkpoint counts by page type are in [the regression report](docs/ux/2026-12-05-design-regression.md#full-tap-target-audit).
- **How:** Swept a fresh build of merged PR #56 in Playwright at 390×844 and 1366×900. Sized links first, enlarged checkbox hit areas, then adjusted review spacing and repeated the builds and checks.
- **Evidence:** At each width, the checkpoint totals were 650 → 112 → 0 → 0, with no horizontal overflow on 55 routes. The generator, 10 measurement tests and regression gate passed. There were zero word-count differences. Checkbox pointer and keyboard checks passed, and mobile submit ended at y=832px.
- **Open:** Owner review and production verification after release. The browser evidence covers Chromium.

### X12. Compact optional-measurement prompt (PR #58, proposed release 2026-12-06.1)

- **What:** Replaced the consent card's first layer with one line ("Optional analytics and Google Ads measurement are off unless you turn them on." + Details link) and one row: **Choose** (disclosure, `aria-expanded`), **Reject optional**, **Save choices**. The two purpose checkboxes moved behind Choose and stay unticked by default. Reject and Save have identical size, colour and border. Save stores only explicit ticks, so Save with nothing ticked stores denied. Reopening from the footer with a choice on shows the ticked boxes so it can be withdrawn. Copy, defaults and consent logic otherwise unchanged; no tag loads before consent.
- **Why:** The X9 proposal (`docs/ux/2026-12-05-conversion-journey.md`, "Consent banner proposal"). First Google Ads clicks on 5 Dec landed on /locations/kerala/ and produced no enquiry; the card covered about 28% of the first mobile screen. The owner approved the change for production on 6 Dec 2026.
- **When:** 6 Dec 2026. Proposed release 2026-12-06.1.
- **Where:** `scripts/generate_site.py` (`consent_banner()`, release constants), `public/assets/js/main.js` (Choose toggle, reopen state), `public/assets/css/styles.css` (hidden options, Choose style), regenerated HTML, `public/version.txt`.
- **How:** Generated the site twice (identical output), `node --check`, measurement tests, regression gate against `origin/main` (aa199f1), and a Python Playwright check at 390×844 and 1366×900 on /locations/kerala/ and / for both builds.
- **Evidence:** Banner height 233 → 135 px at 390 (27.6% → 16.0% of the screen) and 248 → 143 px at 1366. Reject and Save both 118×44 (390) / 141×44 (1366), same colours. Boxes unticked on open; Choose opens by click and closes by Enter; Save with no ticks stored `denied`/`denied`; footer reopen with both granted showed both ticked. No horizontal overflow, no page errors. Tests 10/10 pass. Regression gate: titles, meta, H1/H2, canonicals, JSON-LD, links, forms, tracking, sitemap, robots and word counts unchanged; only `main.js` flagged (intended). Kerala city pages keep 52 inlinks.
- **Open:** Legal review of the wording remains the owner's call. Safari/real devices unverified. Compare consent rate and enquiries from paid visits once more clicks arrive.

---

### X13. Answer-first blocks and two AI-search resource pages (PR #59, proposed release 2026-12-06.2)

- **What:** Added a short "In short" answer block at the top of the Kerala hub and every resource page (11 of them, including the two new ones). Added two resources: "How to Choose an SEO Expert in Kerala" and "GEO and AEO for Small Businesses in India: What to Expect". The Kerala offer panel and the related-resource lists link to the new Kerala guide. Home and the non-Kerala location pages were not given answer blocks.
- **Why:** The GEO audit of 6 Dec 2026 (Project doc `geo-ai-visibility-plan`) found that "best SEO expert in Kerala" results are self-declared pages, agency lists and directories, and that a plain, extractable answer near the top of a page is the stable part of the advice. The owner approved publishing on 6 Dec 2026 ("add it in production live").
- **When:** 6 Dec 2026. Proposed release 2026-12-06.2.
- **Where:** `scripts/generate_site.py` (`RESOURCE_ANSWERS`, `RESOURCE_RELATED`, `KERALA_HUB_ANSWER`, two new `RESOURCES` entries, `RESOURCE_SERVICE_LINKS`, `resource_page()`, `location_page()`), regenerated `public/` (nav panel, sitemap, two new pages), `SITE_VERSION`.
- **How:** Generated the site, ran `node --test tests/measurement.test.mjs` (10 of 10 passed) and the regression gate against `origin/main`. Wording avoids guarantees and says plainly that no Kerala client result is published yet. The GEO page states only what Google's AI features documentation and OpenAI's crawler documentation say, as read on 6 Dec 2026.
- **Evidence:** The regression gate reported only intended changes: two added routes, the new nav links on every page, +5% to +11% main-copy words on the pages that gained an answer block, and the sitemap. Titles, canonicals, JSON-LD, forms and tracking scripts showed no failures. Cloudflare was checked the same day: no AI crawler blocked, Bot Fight Mode and AI Labyrinth off, AI Crawl Control policies for search, training and agents all set to Allow (no change made).
- **Open:** The 12-prompt manual AI audit, Google Business Profile, directory profiles and `sameAs`, and the pre-consent GTM fix remain with the owner. Re-run the audit prompts in about 4 weeks; no AI mention is guaranteed.

---

### X14. Company/agency intent copy, Calicut ecommerce and AI-SEO, longer Local SEO page (proposed release 2026-12-06.3)

- **What:** On the Thrissur, Calicut and Trivandrum pages: kept the "SEO expert" title and H1, added the line "I'm an independent SEO consultant, not an agency." to the intro, changed the market subheading to "SEO services ... businesses need from search", and added an FAQ "Are you an SEO company or an agency in ...?". Calicut also gained two market cards (ecommerce sellers; AI search and answer engines) and two FAQs. `/services/local-seo/` grew from about 550 to about 1,180 words (five sections, two FAQs).
- **Why:** The 26 Nov to 4 Dec Search Console export (about 9 days, 421 impressions, 1 click) showed 55 to 72 percent of Calicut, Thrissur and Trivandrum impressions were for company, agency or services wording, and Calicut had ecommerce and AI-SEO queries with no matching copy. Directional only: most impressions sit at positions 75 to 115.
- **When:** 7 Dec 2026 (UTC 6 Dec). Proposed release 2026-12-06.3.
- **Where:** `scripts/generate_site.py` (Thrissur, Calicut and Trivandrum city dicts; `local-seo` service entry with a new optional `sections` key; `md_links()` helper; city card grid uses 3 columns when there are 6 cards), regenerated `public/`.
- **How:** Honest framing only: no agency claim, no invented results, no new city pages (no Kottayam or Alappuzha). The AI-SEO copy says no mention can be guaranteed.
- **Evidence:** `node --test` 10 of 10. The regression gate failed only on intended items: headings, FAQ JSON-LD and word counts on the four pages (Calicut +28.5%, Thrissur +6.1%, Trivandrum +6.3%, local-seo +116%). Titles, H1s, canonicals, sitemap, forms and tracking were unchanged.
- **Open:** Re-export Search Console on 12 to 19 Dec and compare impressions for company and agency queries. The design-critique fixes (answer block position, sticky bar, breadcrumb, hero CTA) are a separate PR.

---

### X15. Design-critique fixes: location hero CTA, dock timing, breadcrumbs, services guide, duplicate chips (proposed release 2026-12-07.1)

- **What:** (1) Every location page, including Bengaluru, Chennai, Delhi NCR, Hyderabad and the Tamil Nadu pages, now has the hero "Get a free SEO review" button and the Mindtech proof line. (2) On the Kerala journey pages the sticky mobile button now appears only after the "In short" answer has scrolled past, not just the hero button. (3) Breadcrumbs stay on one line on small screens and scroll sideways if a trail is long. (4) `/services/` gained a "Which service fits?" table that maps eight common situations to a service. (5) Removed hero chips that repeated the status tag ("Client results", "Home base", "Chennai, same state").
- **Why:** The 6 Dec design critiques found no hero action on non-Kerala location pages, a sticky bar that appeared before the answer was read, wrapping breadcrumbs, no guidance on the services hub and repeated chips.
- **When:** 7 Dec 2026. Proposed release 2026-12-07.1 (asset version bumped for the CSS and JS change).
- **Where:** `scripts/generate_site.py` (`page_hero` `hero_cta`, `location_page`, `state_city_page`, `SERVICES_GUIDE`, `services_guide_table`, `services_hub`), `public/assets/js/main.js` (`updateDock`), `public/assets/css/styles.css` (breadcrumb rule), regenerated `public/`.
- **How:** No new claims; the services table only links existing pages and the AI row says no mention can be guaranteed. Not changed: the Kerala answer block already comes before the contents panel in the page order, so it was left as is.
- **Evidence:** `node --test` 10 of 10. The regression gate failed only on intended items: word counts on four location pages (+2.1% to +2.5%) and the services page (+60%), and services headings. Playwright at 390 and 1366: no overflow, no script errors, breadcrumbs on one row on seven checked pages, hero button present on all location pages checked. Dock check on `/locations/kerala/` at 390: inactive at the top and after the hero button, active only after the answer block.
- **Open:** Real-device phone check, and whether to add a hero button to the services hub. The GSC re-export on 12 to 19 Dec is unchanged.

---

### X16. Freelance SEO consultant wording on home, Thrissur, Kochi and Calicut (release 2026-12-11.1)

- **What:** Titles and H1s now start with "Freelance": home "Freelance SEO Expert in India | Sreejith Digital" (was "SEO Expert in India | Sreejith Digital"), Thrissur, Kochi (Ernakulam) and Calicut (Kozhikode) the same way. New meta descriptions say "freelance SEO expert" and, on home and Thrissur, "independent consultant". Home eyebrow "Senior SEO consultant" → "Independent SEO consultant"; home intro adds "a freelance SEO consultant … I work independently". Kochi intro adds "I'm an independent SEO consultant, not an agency." (already on Thrissur and Calicut since X14). The company-or-agency FAQs now say "freelance". Each of the four pages gains one FAQ, "How much does a freelance SEO expert cost …?", answered only with the published fees (`SEO_HOURLY_FEE`, `SEO_STARTER_FEE`, `SEO_STARTER_HOURS`). `version.txt` homepage title follows a new `HOME_TITLE` constant.
- **Why:** Owner decision on 11 Dec 2026: "when ever someone searching for an Freelancer or independant consultant for SEO My website link should appear in Google Serps." This reverses the Phase F positioning ("senior specialist, not a solo freelancer") and overrides the SEO-STRATEGY §19 caution on the homepage title. The owner asked for it to go live in production, not as a draft. Google India autocomplete (Keyword Tool free, 11 Dec, no volumes) showed "freelance seo expert in thrissur", "freelance seo expert in kochi", "freelance seo expert in calicut" and "freelance seo consultant india". The old exact phrases ("SEO Expert in Thrissur" and so on) are kept inside the new titles to limit ranking risk.
- **When:** 11 Dec 2026. Release 2026-12-11.1 (asset version unchanged).
- **Where:** `scripts/generate_site.py` (`SITE_VERSION`, `HOME_TITLE`, `HOME_DESCRIPTION`, Kochi, Calicut and Thrissur entries in `STATE_CITIES`, `home_page`, `write_version_marker`), regenerated `public/` (four pages, `version.txt`, `main.js` query string on two pages).
- **How:** `DEFAULT_DESCRIPTION` left unchanged because other schema uses it. No new clients, reviews, prices or offices. Canonicals, schema types and internal links unchanged; FAQPage gains one question per page. Rollback: revert this PR; the previous values are in the "was" text above and in git.
- **Evidence:** `node --test` 10 of 10. The regression gate against `origin/main` flagged only the four intended routes (title, meta, headings, FAQ schema, word count +3.8% to +4.7%); sitemap, robots, `main.js`, canonicals, links and forms unchanged; Kerala city pages keep 54 inlinks each. Live check and IndexNow result are recorded in the PR.
- **Open:** Search Console URL inspection and recrawl requests for the four URLs (owner). GSC query check for "freelance" terms after 2 to 4 weeks; revert the home title if impressions for "seo expert in india" fall without a gain in freelance queries. Chennai and Bengaluru freelance wording is the next step in the owner's city order.

---

### X17. Freelance SEO consultant wording on Chennai and Bengaluru (release 2026-12-11.2)

- **What:** Chennai title "SEO Expert in Chennai | Sreejith Digital" → "Freelance SEO Expert in Chennai | Sreejith Digital"; H1 "SEO expert in Chennai" → "Freelance SEO expert in Chennai"; meta now says "an independent consultant" instead of "a senior specialist"; intro "I’m a freelance SEO consultant based in south Chennai"; company-or-expert FAQ says "freelance SEO expert"; new cost FAQ. Bengaluru title "SEO Expert in Bengaluru | Sreejith Digital" → "Freelance SEO Expert in Bengaluru (Bangalore) | Sreejith Digital"; H1 "Freelance SEO expert in Bengaluru"; meta starts "Freelance SEO consultant"; intro adds "I'm an independent SEO consultant, not an agency."; two new FAQs (freelancer or agency, and cost in Bangalore). Cost answers use only the published fee constants.
- **Why:** Owner asked on 11 Dec 2026 to "Do Chennai and Bangalore" next, under the X16 decision to target freelance and independent SEO consultant searches. "Bangalore" is added in brackets because the owner and many buyers use that name; Google India autocomplete showed "freelance seo expert in bangalore" and "seo freelancer in chennai".
- **When:** 11 Dec 2026. Release 2026-12-11.2 (asset version unchanged).
- **Where:** `scripts/generate_site.py` (`SITE_VERSION`, `LOCATIONS` entries for Bengaluru and Chennai), regenerated `public/` (two pages, `version.txt`, `main.js` query string on two pages).
- **How:** No new clients, results, prices or offices; the Bengaluru results stay as dated in Nov 2026. Canonicals, schema types and internal links unchanged; FAQPage gains one (Chennai) or two (Bengaluru) questions. Rollback: revert this PR.
- **Evidence:** `node --test` 10 of 10. Regression gate against `origin/main` flagged only `/locations/chennai/` and `/locations/bengaluru/` (title, meta, headings, FAQ schema, word count +6.2% and +13.6%); everything else unchanged. Live check and IndexNow result are in the PR.
- **Open:** The Bengaluru title is 64 characters, so Google may shorten the brand part. Owner to request indexing in Search Console. Check "freelance" queries in GSC after 2 to 4 weeks.

---

### X18. Enquiry-path fixes: per-page lead source, independent consultant page, guide links (release 2026-12-11.3)

- **What:** (1) Each enquiry now records where it came from: the form sends `came_from` (the same-site page the visitor read before the form, `external: <hostname>` for another site, or `direct`); the Worker adds a "Came from" line to the owner email; the thank-you page's `generate_lead` / `ads_generate_lead` events carry `form_location`, `lead_page` and `came_from` (consent rules unchanged). (2) `/services/seo-consulting/` retitled "SEO Consultant in India | Senior-Led, With Pricing Guide" → "Independent SEO Consultant in India | Sreejith Digital"; H1 "SEO consultant in India" → "Independent SEO consultant in India"; new meta; intro and short answer say "independent"; new FAQ "Are you a freelance SEO consultant or an agency?". (3) Each of the 12 guides gets one in-body paragraph (`RESOURCE_HIRE_LINKS`) linking to the consulting page and city pages with descriptive anchors ("freelance SEO expert in Kochi", "independent SEO consultant"). (4) Privacy page (updated 2026-12-11) describes the page and source sent with forms and Cloudflare Web Analytics; lead line now says "cookie-based analytics".
- **Why:** Owner approved on 11 Dec 2026 ("Yes, put all 3 live") the top three fixes from the search-to-enquiry maps: measure enquiries per page, one page per search phrase ("independent SEO consultant" → consulting page; "freelance SEO expert in <city>" → city pages), and in-body links so Google sees which page is the main one for each phrase (menu and footer links are the same on every page).
- **When:** 11 Dec 2026. Release 2026-12-11.3.
- **Where:** `public/assets/js/main.js`, `worker/index.js` (`LIMITS.came_from`, `buildMessage`), `scripts/generate_site.py` (`SITE_VERSION`, `PRIVACY_UPDATED`, seo-consulting entry, `SERVICE_SEO_TITLES`, `SERVICE_ANSWERS`, `RESOURCE_HIRE_LINKS`, `inline_links`, `resource_page`, privacy copy), regenerated `public/`.
- **How:** No tracking loads before consent; `came_from` holds a path or hostname only (Referrer-Policy keeps external referrers to the origin). Cloudflare Web Analytics is not added in code: the owner turns it on in the Cloudflare dashboard (Web Analytics, Add a site, automatic setup), which injects the beacon without a site token in the repo. Canonicals, schema types and sitemap unchanged. Rollback: revert this PR.
- **Evidence:** `node --test tests/measurement.test.mjs` 10 of 10; `node --check` on both JS files. Regression gate against `origin/main` flagged only the intended changes: consulting page (title, meta, headings, schema, words +7.8%), privacy (+15%), the 12 guides (words +2.9% to +6.0%) and `main.js`. All guide links resolve to built pages. Live check in the PR.
- **Open:** Owner: enable Cloudflare Web Analytics; in GTM add `lead_page`, `form_location` and `came_from` (Data Layer Variables) as event parameters on the GA4 `generate_lead` tag, then in GA4 mark `generate_lead` as a key event and register the three as event-scoped custom dimensions; request indexing for the consulting page in Search Console.

---

### X19. Hire landing page, review form on city and consulting pages, freelance wording on six more locations (release 2026-12-11.4)

- **What:** (1) New page `/hire-freelance-seo-consultant/` ("Hire a freelance SEO consultant in India"): published fees, five hiring steps, the SEO price plans, a general freelancer vs agency vs marketplace table, dated proof, good fit / not a fit, the free-review form on the page and six FAQs; Service and FAQ schema, self canonical, in the sitemap, breadcrumb label and a footer link on every page. (2) The closing call to action on every location page, every state city page and `/services/seo-consulting/` is now the short free-review form itself (`inline_review_section`, compact layout) with a "what happens next" panel and real trust facts (published fees, dated results, independent, no guarantees). `form_location` values: `location-<slug>`, `city-<slug>`, `service-seo-consulting`, `hire-page`. (3) "Freelance" wording (title, H1, meta, lede) on Kerala, Malappuram, Palakkad, Coimbatore, Delhi NCR and Hyderabad; "freelancer or agency" and "cost" FAQs added to Delhi NCR, Hyderabad, Malappuram and Palakkad; Kerala and Coimbatore company-vs-expert FAQs now say "freelance SEO expert". (4) Links to the hire page from the home hero ("freelance SEO consultant"), the consulting page guide cards and three guides (cost, consultant vs agency, choosing a consultant). (5) `main.js`: on Kerala pages the mobile call-to-action dock also hides while an inline form is on screen. `ASSET_VERSION` bumped so every page loads the current `main.js`.
- **Why:** Owner approved on 11 Dec 2026 ("Yes, build and go live") dedicated landing pages and a clearer enquiry path. The hire page owns the hiring-intent phrases ("hire freelance SEO consultant", "SEO freelancer charges"), distinct from home ("freelance SEO expert India") and consulting ("independent SEO consultant"), so the pages do not compete. A form on the page removes one click for visitors ready to ask.
- **When:** 11 Dec 2026. Release 2026-12-11.4.
- **Where:** `scripts/generate_site.py` (`SITE_VERSION`, `ASSET_VERSION`, `HIRE_URL`, `STATIC_LABELS`, footer, `enquiry_form(compact=)`, `inline_review_section`, `hire_page`, location/state-city/service page closers, six location entries, `RESOURCE_HIRE_LINKS`, home hero, consulting guide cards, `main()`), `public/assets/js/main.js`, regenerated `public/`.
- **How:** No new CSS; the form section reuses the free-review page markup. No phone number or WhatsApp link (SEO-STRATEGY §7: needs a separate business number, the owner's decision). No invented clients, reviews or numbers; the comparison table is general and says so. Rollback: revert this PR.
- **Evidence:** `node --test tests/measurement.test.mjs` pass; `node --check` on `main.js`. Regression gate against `origin/main` flagged only the intended changes: the new page, closing sections on location, city and consulting pages (forms, headings, words +15% to +46%), six titles and metas, link sets from the new footer link, sitemap and `main.js`. Titles 51 to 59 characters, metas 136 to 157. No duplicate element ids. Live check in the PR.
- **Open:** Owner: request indexing for the hire page in Search Console; decide on a separate business number if a WhatsApp or call option is wanted. Check Search Console late Dec for hire-intent queries.

---

### X20. Hire page layout fix (release 2026-12-11.5)

- What: removed the extra panel box inside the hire page hero aside; moved the three result stats below the "What you can check today" header, full width.
- Why: the live page at 1280px showed a double border in the hero aside and the stats squeezed into half a column with a horizontal scrollbar.
- When: 11 December 2026.
- Where: `hire_page()` in scripts/generate_site.py; public/hire-freelance-seo-consultant/.
- How: layout markup only. No copy, title, meta, schema or form change.
- Evidence: generator 56 pages; measurement tests 10/10; live check after deploy.
- Open: none.

### X21. Arrival source on enquiries and engagement events (release 2026-12-11.6)

- What: (1) the first page of a visit, the site that sent the visitor and any UTM or Google Ads click tags are kept in sessionStorage and added to every enquiry email ("Landed on", "Arrived from", "Campaign"); (2) with analytics consent only, dataLayer events cta_click (cta_text, cta_url), scroll_depth (25/50/75) and faq_open (faq_question); phone_reveal already existed.
- Why: owner asked for the best tracking from the moment a visitor arrives, free tools only, inside consent. GA4 Enhanced Measurement already covers page views, 90% scroll, outbound clicks; Clarity covers recordings and heatmaps after consent; Cloudflare Web Analytics (cookieless) is the only layer that counts every arrival before consent and still needs the owner's Cloudflare sign-in.
- When: 11 December 2026.
- Where: public/assets/js/main.js, worker/index.js, privacy page text in scripts/generate_site.py, tests/measurement.test.mjs; GTM tag for the new events.
- How: no third-party script added; arrival data leaves the browser only inside an enquiry the visitor sends. Privacy page updated before release.
- Evidence: measurement tests 13/13; live check after deploy.
- Open: Cloudflare Web Analytics needs the owner's sign-in.

### X22. Form drop-off, real page speed and a lead sheet row (release 2026-12-11.7)

- What: (1) form_abandon (form_location, form_field = last question touched, fields_filled count) on pagehide when a form was started and not sent; never field values. (2) Core Web Vitals from real visitors: web_vitals events (metric_name LCP/INP/CLS/TTFB, metric_value in ms or CLS x1000, metric_rating) using web-vitals 6.2.3, self-hosted in public/assets/js/vendor (Apache-2.0, tarball checked against the npm shasum), loaded only after analytics consent. (3) Every enquiry email ends with one tab-separated row for the "Enquiry to client" Google Sheet (Date, Reference, Name, Form page, Landed on, Arrived from, Campaign, Service, Status).
- Why: owner said "Yes, do all 5" to the next tracking steps. Advanced Consent Mode (pings before consent) was held back: GA4 models declined visitors only with about 1,000 consented daily users and 1,000 denied events a day for 7 days, far above this site's traffic, so it would send data from visitors who said no with no report gain. Cloudflare Web Analytics (cookieless, all visits) is the free way to count them; it waits on the owner's sign-in.
- When: 11 December 2026.
- Where: public/assets/js/main.js, public/assets/js/vendor/, worker/index.js, privacy page text in scripts/generate_site.py, tests/measurement.test.mjs; GTM engagement trigger and GA4 definitions; Search Console linked to GA4.
- Evidence: measurement tests 16/16; live check after deploy.

## Where things stand (5 Dec 2026; Direction B merged; touch sizing pending)

**31 Dec 2026 update.** PR #104 prepares release `2026-12-31.1`. The tested build keeps 68 indexable pages and all six monthly plan choices. See X53 for the local checks and release steps. PR #107 (X56) prepares release `2026-12-31.3` with 69 indexable pages.

| Area | State |
| --- | --- |
| Pages | 53 indexable pages. PR #56 merged. The touch sizing update passed local checks on all 55 generated routes. |
| Infrastructure | Cloudflare Workers; auto-deploy from `main`; SSL Labs A+; DNSSEC; HSTS; www → apex; observability on; IndexNow workflow merged in PR #38 |
| Email | `hello@` forwards to Gmail; enquiry form delivers to the inbox; Brevo sends visitor verification links |
| Measurement | GSC + Bing verified; current GSC view: 280 impressions, 0 clicks; chart data shown through 1 Dec, so a complete 28-day comparison and post-release outcome are not yet established. GA4 and Clarity behind analytics consent. Separate Ads consent and delivered-enquiry conversion remain pending live verification. |
| Design | Signal look (12 Dec). The 26 Dec design pass (X43, PR #94) is open for review and not live. |
| Contact safeguards | Turnstile, email + mobile checks, signed single-use email link, daily cap 20, owner notified per reveal |
| Search results | Manual GSC review on 4 Dec: the selected 28-day view reports 280 impressions and 0 clicks, with chart data shown only for 26 Nov–1 Dec; this is not a complete 28-day comparison or post-release result. Qualified enquiries and post-release attribution remain unverified. Previous profile/referring-domain baseline is dated 29 Nov (`SEO-STRATEGY.md` §20). |

## Decisions and rules adopted (for the case study)

- **No doorway pages:** the city-name test and a demand gate decide every location page.
- **No boilerplate keyword patterns** in titles or headings (the 26 Nov pattern was reversed on 27 Nov).
- **Proof over promises:** results carry a date and method; misses are published; no invented clients, reviews or offices.
- **Privacy first:** no analytics before consent; phone never in HTML or schema.
- **Free tools only** for research, measurement and email.
- **One canonical host:** `https://sreejithdigital.com`.
- **Every change through a PR**, merged by the owner; secrets live only in Cloudflare.
- **Freelance and independent positioning (11 Dec 2026, owner):** sreejithdigital.com targets freelance and independent SEO consultant searches; this replaces the 27 Nov "not a solo freelancer" positioning.
- **Kerala search split (19 Dec 2026, owner):** dotmiracle.in owns "SEO expert in Kerala" (its page `/seo-expert-kerala/`); sreejithdigital.com's Kerala hub targets "SEO freelancer in Kerala" and freelance / independent SEO consultant searches. Do not put "SEO expert in Kerala" back in this site's titles, H1s or descriptions.

## Lessons learned

- A site-wide keyword pattern looks like optimisation but reads as spam; unique, intent-matched titles replaced it within a day.
- Most launch-day risks were outside the code: bouncing email, duplicate http/https pages, a disconnected GitHub App that silently stopped deploys.
- Turn on logs before debugging a third-party integration: the Brevo failure took one log line to diagnose once observability was on.
- Single-use tokens (Turnstile) need a reset after every attempt, not just after success.
- A JavaScript error on a rarely used path (the emailed link) hides easily; test the whole journey, not just the form.
- A setting that says "On" is not proof it works: Crawler Hints showed On while Bing's IndexNow report had received nothing. Check the receiving end.
- Three days after launch, Google had indexed most pages while Bing had indexed none. Check every engine that feeds AI answers, not only Google.

## Open items and next milestones

- **X53.** Live since 31 Dec (see X55). Still to check: actual enquiry delivery, crawler access and subsequent form completion.
- **X57.** Rules approved by Sree on 31 Dec. Older open pull requests #42 and #50 still need a keep-or-close answer.
- **X56.** Live since 31 Dec (see X57). Still to do: request indexing, then share the study, because a page nobody links to is likely to rank slowly. Recount the prices in December 2027, or change the date in the title and text.
- **X58.** PR with the Tamil Nadu menu and footer links and the sitemap change dates (release 2027-01-02.1). Not released: waiting for Sree's approval. The AI search page was still not in Google on 2 Jan.
- **X55.** Live since 31 Dec (see X56). Repeat the 11 AI-answer questions in late January 2027 and compare with the baseline. Owner: one verified Google Business Profile with genuine client reviews, if eligible.

- **Phase W5:** Merge the site and Worker change together, test consent paths in GTM Preview, then publish the GTM draft and verify one labelled internal lead against its email reference. Do not count that test as an organic lead or paid win.
- **Phase X1:** After a complete Search Console window is available, compare homepage and SEO consultant page queries/CTR; confirm canonical/indexing and evaluate qualified enquiries. Build independent entity evidence only from accurate, owner-approved profiles and client-authorized mentions.
- **Phase U:** Review Kerala PR #39 and verify the live page after release. Review its performance weekly in Search Console and recheck Kochi indexing.
- **Phase X6:** Fill the public profile checklist as URLs are confirmed. The owner confirmed B2 and B3 live.
- **Phase X9:** Review the free SEO review journey and verify both viewports after release. Review the optional measurement prompt proposal separately.
- **Phase X10:** Review the Direction B PR and verify the shared redesign and field performance after release.
- **Phase X11:** Review the tap target PR and verify the live layouts after release.
- **Phase X43:** Review the design pass PR. After release, check the home, contact and thank-you pages on a real iPhone and a real Android phone, and compare enquiry form starts in GA4 with the weeks before.
- **Phase X49:** Review the service page headings and links PR (#100). After release, request indexing for the AI search optimisation page and close PR #74. Late January 2027: check which page Google shows for "freelance seo expert india" and "seo consultant india".
- **Now:** check Bing receipt/indexing after the [successful IndexNow submission](https://github.com/Sree278/sreejith-digital/actions/runs/47183764884). Earlier items still open: delete unused Brevo keys; decide branch-preview builds; one live phone-reveal run (S1). PR #29's end-to-end test passed on 28 Nov (Q1).
- **Owner, from the lead review (29 Nov):** LinkedIn profile first (kit in `SEO-STRATEGY.md` §20), then a business number, Google Business Profile if eligible, Clutch, GoodFirms and DesignRush, and the Mindtech credit link; decide on making the repository private; answer the pricing question in §20.
- **Phase X54:** Live since 31 Dec (see X55). Read each "[Possible spam]" email and the blocked list for a month; note any buyer that was marked and any pitch that got through.
- **Re-checks:** 3 and 10 Dec (Bing, E1), 13 Dec (contractor-query impressions, E2), 27 Dec review (E2–E4, and whether to resume new pages), 24 Jan 2027.
- **Owner:** star `generate_lead` in GA4; internal-traffic filter; LinkedIn, headshot and other profiles (`sameAs`); written Mindtech permission; "from" prices; whether he meets Chennai clients in person (Google Business Profile eligibility); DotMiracle's role.
- **Milestones:** M1 measurement live (due 4 Dec 2026, mostly done); M2 indexed + entity (26 Dec 2026); M3 first traction (25 Jan 2027) — see `SEO-STRATEGY.md` §10.

## X23 Visit story attached to each enquiry (release 2026-12-11.7)
- With analytics consent only: sessionStorage `sd-journey` keeps pages in order with time on each, key actions (CTA, scroll, FAQ, form start/abandon, phone), device/browser family, time zone; localStorage `sd-visits` keeps visit count and first/last date. Both cleared when analytics is not granted.
- Sent only inside an enquiry. Worker adds approximate city/region/country from `request.cf` (IP never stored), a "Visit story" section, and a Clarity filter line (custom tag `enquiry_ref`). Lead sheet row gains Visit no., Device, Location, Path.
- "Why" is inferred from landing page, campaign and referrer. Google does not pass the search words for a single visit; Search Console gives them per page, in aggregate.
- Rollback: revert the PR.

## X24 Lead row formula guard (Dec 11)
- Cells in the paste-ready lead row that start with = + - or @ now get a leading apostrophe, so a visitor's text can't run as a formula in the Enquiry to client sheet. Found by the automated review on #68.

## X25 Cloudflare Web Analytics (Dec 11)
- Cloudflare Web Analytics site tag added to every page (release 2026-12-11.8). It counts all visits, including visitors who decline optional measurement, with no cookies or local storage. Privacy page updated. Site added in the Cloudflare dashboard (Web Analytics). Rollback = revert this PR.

## X26 GA4 advanced consent mode (Dec 11)
- Owner chose to turn on Google Consent Mode v2 advanced mode now (release 2026-12-11.9). GTM loads on every visit with analytics_storage, ad_storage and ad_user_data "denied" until a choice is saved, plus ads_data_redaction while ads are denied. GA4 sends cookieless pings while denied; one generate_lead ping per enquiry goes without the enquiry reference.
- Still behind consent: Microsoft Clarity, the visit story, cta_click / scroll_depth / faq_open / form drop-off / page speed events, and both Google Ads tags.
- GTM: "tag – GA4 G-EP5M7JTRXK" and "GA4 event – generate_lead" set to "No additional consent required" (Version 9). Other tags unchanged.
- Rollback: revert this PR, and in GTM re-publish Version 8 (or set those two tags back to require analytics_storage).
- Live check found Cloudflare's Google tag gateway injecting the GTM snippet (loaded from /ug4r/) at the top of every page, before the site's consent default, so tags fired for every visitor and the container loaded twice. Release 2026-12-11.10: main.js no longer loads GTM again when the gateway already injected it (window.google_tags_first_party). Real fix pending the owner's yes: turn off the gateway's automatic tag injection in Cloudflare so main.js is the only loader.

- Dec 11 (X26 follow-up): Sree said to go ahead, so Cloudflare Google tag gateway "Set up tag" was switched off (gateway stays on, path /ug4r). Cloudflare still injects the /ug4r/ loader but no longer starts the container, so Clarity and Ads tags stopped firing before consent, and so did GA4. Release 2026-12-11.11: main.js now pushes the gtm.js start event itself, after the consent default, when the gateway has loaded the container (never twice). Rollback: revert this PR; to restore the old Cloudflare behaviour, turn "Set up tag" back on (not advised: it fires tags before consent).

### X27. "SEO expert in Kerala" page, forms near the top, Thrissur links, llms.txt (release 2026-12-11.12)
- **What:** (1) `/locations/kerala/` is now the site's "SEO expert in Kerala" page: title "SEO Expert in Kerala | Freelance SEO Consultant from Thrissur", new meta description with the published fees, a "quick facts" box under the "In short" answer (who, from, based in, languages, working since 2015, fees, proof, Kerala city links), the free-review form moved from the bottom to just under the answer, the cost FAQ renamed "How much does an SEO expert cost in Kerala?" and a new FAQ "What does SEO service cost in Kerala, and what changes the price?" (FAQPage schema follows). The H1 stays "Freelance SEO expert in Kerala". (2) The hero "Get a free SEO review" button on every location and city page now jumps to the form on the same page (`#review-form`) instead of sending visitors to `/free-seo-review/`. (3) Thrissur page: a home-town paragraph with links to the Kerala page, the "how to choose an SEO expert in Kerala" guide, Kochi and Palakkad; its offer link also jumps to the on-page form. (4) Home page: the short free-review form (`form_location` `home`) right under the hero, the hero button jumps to it, and "Thrissur" and "Kerala" in the hero now link to those pages. (5) New `/llms.txt` written by the generator (owner facts, fees, proof, key pages).
- **Why:** Sree asked to go ahead with the Kerala page, fixes 1 to 3 and "Make it AEO, GEO friendly" (11 Dec). Evidence: GA4 last 28 days, paid visits land on `/locations/kerala/` (6 visitors, 5 stayed, 0 form starts) with the form about three quarters down; `/free-seo-review/` had 5 visitors and none stayed; Search Console shows "seo expert in kerala" at position 99 on this page. Decision: upgrade the existing Kerala page instead of a new `/seo-expert-kerala/` page, because the existing page already earns those impressions and a second page for the same search would compete with it (SEO-STRATEGY §14, no doorway pages).
- **When:** 11 Dec 2026, release 2026-12-11.12.
- **Where:** `scripts/generate_site.py` (Kerala location entry, `kerala_quick_facts`, `location_page`, `kerala_hero_review`, `state_city_page`, `home_page`, `write_llms_txt`), `public/assets/css/styles.css` (`.quick-facts`), regenerated `public/`.
- **How:** Only facts the site already states (since 2015, from Thrissur, based in Chennai, published fees, dated case study; no Kerala result claimed). WhatsApp was not added: a WhatsApp link puts the phone number in the page, which the site never does; the existing phone-reveal flow stays. `sameAs` is still empty because no verified profile URLs exist.
- **Evidence:** generator run, 56 indexable pages; `node --test` 21 of 21; `node --check` on `main.js`; one form and one `#review-form` id on the home, Kerala and Thrissur pages; Kerala schema graph has ProfessionalService, Person, Service and FAQPage. Regression gate failed only on intended items (Kerala title, meta, headings, schema, word count +11%; home headings, form, word count +18%; Thrissur +2.7%; the hero button link on location and city pages). Live check: see the PR.
- **Follow-up in the same PR:** the owner's LinkedIn profile, at the short address the owner set on 11 Dec (checked in the owner's own signed-in LinkedIn on 11 Dec: it shows the owner's edit controls) is now in `OWNER_PROFILES`, so `sameAs` appears on the Person and ProfessionalService nodes on every page; visible "LinkedIn" links on About, Contact (new "Also on" panel) and the Kerala quick facts; listed in `/llms.txt`. Every inline review form now has "Prefer WhatsApp or a call? Get my number", linking to the existing phone-reveal panel on `/contact/#phone`, so the number still never appears in the HTML.
- **Open:** Request indexing for the Kerala, Thrissur and home pages; Google Business Profile is the owner's to create and verify (eligibility needs a real address or service area). Re-check the "seo expert in kerala" position in Search Console in late December.

### X28. Tambaram page under Chennai (release 2026-12-12.1)
- **What:** New page `/locations/chennai/tambaram/`, title "Freelance SEO Expert in Tambaram, Chennai | Sreejith Digital", H1 "Freelance SEO expert in Tambaram". Order: hero (button jumps to the on-page form), "In short" answer, the short free-review form (`form_location` `city-tambaram`, same form and tracking as the city pages), four local sectors (export zone and IT units, colleges, clinics and hospitals, shops and local services), how people search (localities, the 12 Dec demand figures, transport), areas list, a three-step plan, service links (local SEO, technical SEO, Google Ads, website design), results (no Tambaram result claimed), pricing, five FAQs. Schema: Service with `areaServed` Tambaram (City, contained in Chengalpattu district, Tamil Nadu) plus Chromepet, Pallavaram, Selaiyur and Perungalathur, and FAQPage. Links: a "Home area" section on the Chennai page, a "Tambaram (Chennai)" entry in the Locations menu after Chennai, the locations ItemList, the sitemap (automatic), `/llms.txt` and `version.txt`. Tambaram added to the ProfessionalService `areaServed`.
- **Why:** Owner decision (Sree, 12 Dec): "dont bother still create pages we will see". The owner lives in Perungalathur, which is part of Tambaram City Municipal Corporation, so the page carries real local knowledge and passes the city-name test. It does not pass the §4 demand gate on its own: 12 Dec keyword checks showed close to zero monthly searches for "SEO company in Tambaram" (still in Google autocomplete) and about 20 for "digital marketing agency in Tambaram"; the map results were held by agencies with Tambaram addresses. One page only: no Chromepet or Pallavaram pages, because thin area pages would be doorway pages (§14).
- **When:** 12 Dec 2026, release 2026-12-12.1.
- **Where:** `scripts/generate_site.py` (`TAMBARAM`, `TAMBARAM_PATH`, `tambaram_place`, `tambaram_page`, Locations menu entry, `location_page` Chennai section, `business_node`, `locations_item_list`, `write_llms_txt`, `write_version_marker`, `main`), regenerated `public/`.
- **How:** Local facts taken from the Wikipedia pages for Tambaram, Tambaram City Municipal Corporation and the Kilambakkam bus terminus, read 12 Dec (corporation formed 2021 from Tambaram, Pallavaram, Pammal, Anakaputhur, Sembakkam and town panchayats including Perungalathur; Tambaram station one of the four main terminals; MEPZ on GST Road since 1984; Madras Christian College, MIT Chromepet, Vels; Kilambakkam terminus opened December 2023). Address stays area-level: the street address the owner offered is not on the site, only Perungalathur and the existing postal code in schema. No prices beyond the published fees, no reviews, no results, no ranking promise. Built on top of PR #74's branch because #74 regenerates every page.
- **Evidence:** generator run, 57 indexable pages (56 before); `node --test` 21 of 21; `node --check` on `main.js`; the new page has one form, one `#review-form`, no street address and no phone number; its schema graph has ProfessionalService, Person, WebSite, WebPage, BreadcrumbList (Home, Locations, Chennai, Tambaram), Service and FAQPage. Regression gate against PR #74's build failed only on intended items: the new menu link and the Tambaram `areaServed` entry on every page, the new sitemap entry, and the Chennai page section.
- **Open:** Owner merges PR #74, then this PR. After deploy: live check, request indexing for the Tambaram and Chennai pages, IndexNow ping. A Google Business Profile needs the full address and is the owner's to create (service-area business with the address hidden, per §4 line on GBP). Re-check Search Console for Tambaram queries in late January 2027.

### X29. Contact-form spam protection (release 2026-12-12.2)
- **What:** Every enquiry and free-review form now has a Cloudflare Turnstile check (the existing "sreejithdigital-contact" widget, managed, `interaction-only`, rendered when the visitor first touches the form) and the Worker scores each submission instead of the narrow 30 Nov vendor-pitch rule. Points for: hidden field filled, sent within 4 s of opening the page, no or failed human check, a domain that imitates this site's name (for example `search-sreejithdigital.com`), the site's own address in the message, messaging-app or short links, links to other sites, sales/pitch wording (SEO packages, search-index registration, "can I send you", price list, bulk messaging, contact-form ads and so on), and many forms from one network in an hour. **Blocked** (certain sign, clear pitch wording, or pitch wording plus bot behaviour): not emailed, sender still sees the thank-you page, copy kept 30 days in `CONTACT_KV` as `spam:<reference>`, `enquiry_blocked` log line. **Borderline** (score 3 or more): emailed with "[Possible spam]" in the subject, the score and reasons in the body, lead row status "Possible spam". **Test** (name or message contains "internal test"): emailed with "[TEST]", lead row status "Test". Only clean enquiries return `delivered: true`, so blocked, borderline and test submissions never fire `generate_lead`. Extra phrases can be added without code: JSON list in `CONTACT_KV` key `spam:phrases`. The 422 "vendor_pitch" message is gone (spammers learned from it). The phone form now shares the Turnstile loader and resets its own widget only.
- **Why:** Sree, 12 Dec: "ok fix it. block these type of attempts happening again in future . make a plan out of this info". Gmail showed 7 pitches through the form between 29 Nov and 9 Dec (4 from a lookalike domain, 3 SEO/bulk-messaging pitches), several after the 30 Nov filter, because that filter matched two exact phrases only.
- **When:** 12 Dec 2026, release 2026-12-12.2 (ASSET_VERSION bumped for main.js and styles.css).
- **Where:** `worker/index.js` (`assessSpam`, `verifyTurnstile`, `recentFormsFromNetwork`, `quarantine`, `isInternalTest`, `buildMessage`, `leadSheetRow`, `handleEnquiry`), `public/assets/js/main.js` (`loadTurnstile`, enquiry and phone forms), `scripts/generate_site.py` (`enquiry_form` Turnstile slot, privacy "Spam protection" section, versions), `public/assets/css/styles.css` (`.form-turnstile`), `tests/measurement.test.mjs` (7 new tests), `DEPLOYMENT.md`.
- **How:** No dashboard change: `TURNSTILE_SECRET` and `CONTACT_KV` were already bound. A visitor whose check fails to load is flagged, never dropped for that alone. The IP is never stored; the hourly count uses a SHA-256 of IP + hour, kept 2 hours. Rules are in a public repo, so spammers can read them; the private `spam:phrases` list is the place for new phrases.
- **Evidence:** `node --test tests/measurement.test.mjs` 28 of 28 (21 before + 7 new: all 5 real pitch types blocked, 4 real-style enquiries including "rank higher" and "send me a quote" delivered as leads, borderline flagged, test tagged, human check only counted when on, network limit, stored phrases). `node --check` on both scripts. Regression gate failed only on intended items: `/privacy/` new heading and +16% words, `main.js` changed.
- **Open:** After deploy, live check (spam blocked, real test delivered as [TEST]). Repo is public, so the owner may want to make it private. dotmiracle.in got matching protection in WordPress (outside this repo).

### X30. Real enquiries without the human check count as leads again (12 Dec)
- **What:** A missing Turnstile token now adds 1 point (was 3), so a plain enquiry sent without ticking the check scores below 3 and is delivered as a normal lead (`delivered: true`, `generate_lead` fires). Pitch wording (content 5 or more) with a missing or failed check is still blocked, lookalike domains are still blocked, and borderline pitches are still flagged. Updates the X29 line "A visitor whose check fails to load is flagged".
- **Why:** The live check after X29 (12 Dec, our own INTERNAL TEST sends) showed the check can appear as a "Verify you are human" box that a visitor may not tick; the form then sends without a token after 4 s. The plain test enquiry SD-20261212-IEOP0H arrived with "Spam check: score 3", so a real visitor's enquiry would have been "[Possible spam]" and not counted as a lead.
- **When:** 12 Dec 2026, PR #77. No asset change, so no release or ASSET_VERSION bump.
- **Where:** `worker/index.js` (`assessSpam`), `tests/measurement.test.mjs` (human check test).
- **How:** `noCheck` (missing or failed token) joins the bot-behaviour side of the block rule, so blocking still needs pitch wording. No dashboard change.
- **Evidence:** Live after X29: lookalike-domain spam SD-20261212-O3SYQ7 got the thank-you page and no email; borderline SD-20261212-IPLJTM emailed at score 6. After this change: `node --test tests/measurement.test.mjs` 28 of 28, with the human check on and no token all 4 real-style enquiries delivered and all real pitches blocked; 5 real-style enquiries score 1 to 2.
- **Open:** After merge, send one plain INTERNAL TEST enquiry on the live site and confirm the email has no "Spam check" line.

### X31. Sector pages: Kerala clinics, Kerala Ayurveda, Chennai builders (release 2026-12-12.3)
- **What:** Three new pages under Industries, each with its own audience, search table, FAQs and form: `/industries/dental-clinics-kerala/` ("SEO for dental and specialty clinics in Kerala"), `/industries/ayurveda-centres-kerala/` ("SEO for Ayurveda hospitals and wellness centres in Kerala") and `/industries/builders-interior-designers-chennai/` ("SEO for builders and interior designers in Chennai"). Order on each: hero (button jumps to the on-page form), "In short" answer, the short free-review form near the top (`form_location` `niche-clinics-kerala`, `niche-ayurveda-kerala`, `niche-builders-chennai`; same form, enquiry source and visit-story tracking as the city pages), a search-demand table with the 12 Dec Semrush figures, "where enquiries are lost" (the CX and funnel leaks for that sector), six "What I do" cards, what the free audit covers, fit and not-fit, honest proof note (no result in these sectors yet; links the MEP case study), pricing, six FAQs, related services and nearby city links, CTA. Schema: Service with `audience` and `areaServed` (Kerala and Kochi/Thrissur/Calicut, or Chennai and Tambaram) plus FAQPage. Links in: Industries menu, an Industries hub "Kerala and Chennai sector pages" block, the Kerala hub and the Kochi, Thrissur and Calicut pages (clinics and Ayurveda), the Chennai hub and Tambaram page (builders), the SEO consulting page (all three), sitemap (automatic), `/llms.txt` and `version.txt`. New `.niche-links` spacing rule in `styles.css`.
- **Why:** Sree, 12 Dec: "Build the niche pages", after the plan to target sectors with high local search demand and enquiry value. Standing asks applied: CX, conversion, funnel, dedicated landing pages and targeted keywords, not rankings alone; implementation live, no draft.
- **When:** 12 Dec 2026, release 2026-12-12.3 (ASSET_VERSION bumped for styles.css).
- **Where:** `scripts/generate_site.py` (`NICHES`, `NICHE_BY_SLUG`, `SEMRUSH_DATE`, `niche_page`, `niche_area_place`, `niche_cards`, `niche_cards_block`, `LABEL_LOOKUP`, Industries menu, `industries_hub`, `location_page`, `state_city_page`, `service_page`, `tambaram_page`, `write_llms_txt`, `write_version_marker`, `main`), `public/assets/css/styles.css`, regenerated `public/`.
- **How:** Search figures from the 12 Dec research doc (Semrush, India database, exact phrase), each table dated. Each page passes §14: real sector-specific content (clinic codes of ethics on self-promotion; the Drugs and Magic Remedies Act 1954 for Ayurveda cure claims; RERA 2016 and TNRERA for builder ads), no invented clients, reviews, results or prices beyond the published fees, no ranking promise, no phone number, no street address, no WhatsApp button. Separate `NICHES` list so the existing industry pages and home grid stay unchanged.
- **Evidence:** generator run, 60 indexable pages (57 before); `node --test tests/measurement.test.mjs` 28 of 28; each new page has one form, one `#review-form`, no `tel:` or WhatsApp link, title and meta description under limits, schema graph ProfessionalService, Person, WebSite, WebPage, BreadcrumbList, Service, FAQPage. Regression gate against main's build failed only on intended items: the three added pages, the new menu links on every page, sitemap, and the new sector blocks (headings and word count) on Industries, Kerala, Kochi, Thrissur, Calicut, Chennai, Tambaram (link line only) and SEO consulting. Live check: see the PR.
- **Open:** After deploy: live check, request indexing for the three pages, IndexNow. Re-check Search Console for clinic, Ayurveda and builder queries in late January 2027. A first published client result in any of these sectors should replace the proof note.

### X32. "Signal" visual identity across every template (release 2026-12-12.4)
- **What:** New look for the whole site in `public/assets/css/styles.css` only (no HTML, copy, schema, link, form or script change). Palette: backwater ink `#0F2A26` bands for the hero, page heroes, CTA panel and footer; cool paper `#F4F6F2` body; white cards with a 3px ink top rule that turns marigold on hover; marigold `#F0A61E` primary buttons with ink text and a darker edge; forest `#0B5A37` links and eyebrows. Fraunces 600 for headings at a larger scale (home H1 up to 6.4rem), sentence-case eyebrows, ink number tiles for steps and checklists, faint "results page" ruled lines and a forest glow behind dark heroes. The home hero results card gets marigold position badges and one entrance animation (rows rise in, 0.08 s apart), only when the visitor has not asked for reduced motion. Inline prose links are underlined and inline (fixes the old 44px tap-target gap inside sentences). Section spacing tightened to `clamp(48px, 6vw, 88px)`. Forced-colours fallback added.
- **Why:** Sree, 12 Dec: "Can you make the website Awards Grade design ? Its just plain text like editorial" and "make evrything live in production grade quality". The rank badge on dark ink is the idea the identity is built around: the site sells Google positions, so the visual signature is a results-page position.
- **When:** 12 Dec 2026, release 2026-12-12.4 (ASSET_VERSION bumped for styles.css).
- **Where:** `public/assets/css/styles.css` (new `:root` tokens and a "Signal layer" at the end of the file), `scripts/generate_site.py` (versions only), regenerated `public/` (version strings only), `docs/ux/2026-12-12-signal-redesign.md`.
- **How:** Previewed every template before merge by loading the branch stylesheet into the live pages in the owner's Chrome, desktop (1536px) and phone (390px frames): home, Kerala hub, free SEO review, case study, a guide, contact and a new sector page. Contrast measured for every text and background pair (all body text 6.7:1 or more; the lowest is the marigold button edge on paper at 3.9:1, a non-text boundary). No new fonts, images or scripts.
- **Evidence:** `python3 scripts/check_site_regression.py` against main's build: PASS (62 routes, 60 indexable; titles, metadata, headings, canonicals, JSON-LD, internal links, form controls, tracking scripts, sitemap, robots and word counts unchanged). `node --test tests/measurement.test.mjs` 28 of 28. Live check: see the PR.
- **Open:** Rollback = revert this PR's merge commit. Watch phone speed and Search Console for a week.

### X33. Graphics and data visuals (release 2026-12-12.5)
- **What:** Inline SVG and CSS graphics, no images or scripts. (1) A five-step "From a search to an enquiry you can trace" journey diagram (search, shortlist, your page, enquiry, traced) on the home page and the three sector pages under /industries/ (dental, Ayurveda, builders). It is an ordered list, so screen readers read the steps. (2) Demand bars inside each sector page's search-volume table, scaled to the largest row; the numbers, the "Semrush, 12 December 2026" source note and the table stay. (3) An audit-sheet illustration (decorative, `aria-hidden`) on the sector audit sections and the free SEO review page. (4) Case study: a "Google page 1, ten positions" ladder that marks the five recorded positions (1, 3, 4, 5, 8 on 6 November 2026, from `CLIENT_RANKINGS`), placed above the existing table, and a before/after panel (August 2026: 0 of 15 priority keywords in Search Console; 6 November 2026: 5 commercial terms on page 1) with a hidden text caption.
- **Why:** Sree, 12 Dec: "pls include graphics and visualizations".
- **When:** 12 Dec 2026, release 2026-12-12.5.
- **Where:** `scripts/generate_site.py` (helpers `graphic_icon`, `journey_graphic`, `demand_rows`, `rank_ladder`, `before_after_graphic`, `audit_graphic`; used in `home_page`, `niche_page`, `case_study_page`, `free_review_page`), "Graphics layer" at the end of `public/assets/css/styles.css`, regenerated `public/`.
- **How:** Every figure comes from data already on the site; nothing invented. Each data graphic carries its source and date. Phone layout turns the journey vertical and stacks the before/after panel. Forced-colours fallbacks; the ladder entrance animation runs only without reduced motion.
- **Evidence:** Regression gate against main's build: titles, metadata, H1/H2, canonicals, JSON-LD, internal links, forms, tracking, sitemap and robots unchanged. Word counts rise 5.0 to 5.4% on the home page, the case study and the three sector pages, from the graphic labels (intended; over the ±2% gate). Tests 28 of 28. Live check: see the PR.
- **Open:** Rollback = revert this PR's merge commit (X32 stays).

### X34. Free photos: page banners, card thumbnails and share images (release 2026-12-12.6)
- **What:** 14 free Unsplash photos, matched to page topics (Kerala backwater, Kochi fishing nets, Chennai Central, Bengaluru, Charminar, India Gate, Madurai temple, dental room, Ayurveda vessel, interiors, MEP ductwork, shipping boxes, analytics screen, desk). (1) A wide banner under the hero on 55 pages (not home, contact, free SEO review, privacy, terms, thank-you, 404). (2) 3:2 thumbnails on location, industry and sector cards (home, hubs, location and city pages). (3) Per-page share images (`og:image`, `twitter:image`, `og:image:alt`) at 1200 x 630; home and pages without a photo keep the default. (4) "Photo credits" section on /privacy/ and `docs/image-credits.md`.
- **Why:** Sree, 12 Dec: "use images banner , thumbnail , etc etc use free images".
- **When:** 12 Dec 2026, release 2026-12-12.6.
- **Where:** `scripts/generate_site.py` (`PHOTOS`, `PAGE_PHOTO`, `NO_PLATE`, `photo_for`, `photo_picture`, `page_plate`, `card_media`, `page_og_image`, `photo_credits_list`; `page_hero`, `card_grid`, `render_page`, `privacy_page`), "Photos" block at the end of `public/assets/css/styles.css`, `public/assets/img/photos/` (AVIF + WebP), `public/assets/img/og/` (JPEG), `docs/image-credits.md`.
- **How:** Each photo page checked for the Unsplash License; licence page read 12 Dec 2026. Self-hosted, no hotlinking. Banners: `<picture>` with AVIF and WebP at 640/1024/1500 w, `width`/`height` set, `fetchpriority="high"`, no preload. Thumbnails: 480/800 w, `loading="lazy"`, empty alt (decorative; the card title names the page). Real alt text on banners and share images. Two brand logos painted out of the dental photo; the Ayurveda crop shows the vessel only. No people shown as Sree, clients or reviewers.
- **Evidence:** Regression gate against main's build: titles, descriptions, H1/H2, canonicals, JSON-LD, internal links, forms, tracking, sitemap and robots unchanged; flagged only the intended share-image meta and the new /privacy/ credits section (+22% words, one new H2). Photo captions add 4 to 6 words per page (under 2%). Tests 28 of 28. Every image path in the HTML exists. Live check and PageSpeed: see the PR.
- **Open:** Rollback = revert this PR's merge commit (X32 and X33 stay).
- **Correction (12 Dec 2026, release 2026-12-12.7):** live check of X34 found the "Photo: … on Unsplash" caption under each banner was dark grey on the dark green hero, hard to read. The caption now uses the hero's own muted text colour (`--on-ink-muted`, the same as the hero lede). CSS only.

### X35. Kerala hub moves to freelance consultant searches; DotMiracle keeps "SEO expert in Kerala" (PR #83, release 2026-12-19.1)
- **What:** `/locations/kerala/` (same URL) retargeted. Title "SEO Expert in Kerala | Freelance SEO Consultant from Thrissur" → "SEO Freelancer in Kerala | Independent SEO Consultant". H1 "Freelance SEO expert in Kerala" → "Freelance SEO consultant in Kerala". New meta description (152 characters) leading with "SEO freelancer in Kerala". Lede, offer panel heading, "How it works" points, form intro, quick-facts heading, "In short" answer and city-section heading now speak to hiring one freelancer rather than an agency team. Five FAQ questions reworded from "SEO expert" to freelancer / freelance SEO consultant wording (answers kept; prices unchanged). Internal anchors pointing at the hub changed from "SEO expert in Kerala" to "freelance SEO consultant in Kerala" (Thrissur page) and "freelance SEO in Kerala" (clinic and Ayurveda pages); Locations menu blurb and `/llms.txt` line updated. The Service and WebPage schema pick up the new title and description automatically.
- **Why:** since 18 Dec both sites had a live "SEO expert in Kerala" page (dotmiracle.in `/seo-expert-kerala/` from ₹10,000 a month; this hub from ₹8,000), so the owner's two sites competed for one search. Owner, 19 Dec 2026 ("Go ahead"), approved the split: DotMiracle keeps "SEO expert in Kerala", sreejithdigital.com moves to freelance / independent consultant searches, matching the 11 Dec freelance positioning. Semrush India, 19 Dec 2026: "SEO freelancer in Kerala" 590/month (difficulty 14), "freelance SEO Kerala" 590 (7), "SEO freelancer Kerala" 590 (3), "freelance SEO expert in Kerala" 390 (36), "SEO expert in Kerala" 1,900 (19).
- **When:** 19 Dec 2026, PR #83, release 2026-12-19.1.
- **Where:** `scripts/generate_site.py` (`LOCATIONS` Kerala entry, `KERALA_HUB_ANSWER`, `kerala_quick_facts`, `location_page`, `state_city_page` Thrissur links, `niche_page` place links, `write_llms_txt`, `SITE_VERSION`), regenerated `public/`.
- **How:** copy edits only; no price, form, tracking, schema type, URL or layout change. The guide `/resources/choose-seo-expert-kerala/` and its links are left as they are (informational "how to choose" intent, not the commercial term). City pages unchanged. No link to dotmiracle.in added: whether this site should name DotMiracle is the owner's decision (the two sites also differ on start year, 2012 vs 2015, and starting price).
- **Evidence:** generator run, 60 indexable pages; `node --test tests/measurement.test.mjs` 28 of 28; `python3 scripts/check_site_regression.py` against main's build failed only on the intended items (Kerala hub title, meta, headings, schema); other pages changed by one menu blurb word (+0.06 to +0.17% words). "SEO expert in Kerala" now appears on the hub only as the guide link. Live check: see the PR.
- **Open:** IndexNow ping after deploy; request indexing for `/locations/kerala/` in Search Console (owner's browser). Owner to decide which starting price (₹8,000 here, ₹10,000 on DotMiracle) and SEO start year are right for each site. Re-check Search Console for freelancer queries in late January 2027.

### X36. Spam check learns the "Telegram Darymarket" pattern (PR pending)
- **What:** Three new signals in the Worker spam check: a messaging app (Telegram, WhatsApp, Skype) named in the name field (+4), a website field that is not a web address, ignoring "none"/"no website" style answers (+2), and a no-reply sender address (+3). With the existing messaging-link signal and missing human check, the 23 Dec spam now scores 10 and is blocked quietly and kept 30 days for review, instead of being emailed as "[Possible spam]" (it scored 4).
- **Why:** Sree, 24 Dec: asked how to make a "spam proof shield" so only genuine enquiry leads arrive. Latest case SD-20261223-1T200S (name "Telegram Darymarket", website "Darymarket", message "Message me on Telegram Darymarket") was flagged but still reached the inbox. Real traits that must not be penalised were kept in mind: personal Gmail, empty message, "Not sure yet" (SD-20261223-GAH8PW), so none of those score.
- **Edge-case pass (same PR, 24 Dec):** (1) the three new signals are "weak": they can flag, and only block when stacked with a missing/failed human check. (2) A buyer asking "What are your SEO packages? ... price list" is no longer blocked: questions about the owner's own services/fees subtract points. (3) A filled hidden field (browser autofill) now flags instead of blocking, unless pitch wording comes with it. (4) 7th to 14th form from one network in an hour is flagged; blocking starts at 15. (5) A pitch-like genuine question about one's own site's ranking, with no human check, is flagged not blocked; still blocked if the human check explicitly fails.
- **When:** 24 Dec 2026, not yet merged.
- **Where:** `worker/index.js` (`assessSpam`), `tests/measurement.test.mjs` (new test, new real-style enquiry with empty message and "Not sure yet").
- **How:** Rules only; no dashboard change. Flag and block thresholds unchanged. Pre-label spam of 1 and 9 Dec (SD-20261209-3K2T6C, -206V20, SD-20261201-6R4D5B) was not opened; the earlier rules already block the same traits in tests.
- **Evidence:** `node --check worker/index.js`; `node --test tests/measurement.test.mjs` 30 of 30.
- **Open:** No filter is perfect: a human typing spam by hand with a clean message can still pass. A wrongly blocked real enquiry is recoverable for 30 days in Workers KV (keys `spam:SD-...`, see DEPLOYMENT.md). Not verified live until merged and deployed.

### X37. New page: digital marketer in Calicut (release 2026-12-23.1)
- **What:** New page `/locations/kerala/calicut/digital-marketer/`, H1 "Digital marketer in Calicut", title "Digital Marketer in Calicut (Kozhikode) | Sreejith Digital". Sections: direct answer with fees, four-part scope (SEO and Maps, Google Ads, website fixes, tracking) linked to the service pages, an honest fit / not-fit list (no social media, no office, no guarantees), a four-step start, the Mindtech rankings table with its date, the free-review form, published pricing, eight FAQs with FAQPage schema, and links to the Calicut SEO page, Kerala hub, hire page and SEO cost guide. Service and FAQPage schema added. `/locations/kerala/calicut/` gets one link line to the new page; `llms.txt` and the sitemap list it.
- **Why:** competitor analysis (23 Dec 2026, `/mnt/project-files/competitor-jijojoseph/pages.csv`) showed jijojosephseo.in's `/digital-marketer-in-calicut/` as its top Calicut page (about 1,197 monthly visits, Ubersuggest India estimate) against about 304 for its `/seo-expert-calicut/`. Our Calicut page targets "SEO expert". Owner approved starting with Calicut ("Ok", 23 Dec 2026). The competitor page, read 23 Dec, shows no case study content, placeholder "0+" counters, no FAQs, no visible structured data, and Trivandrum headings on the Calicut page.
- **When:** 23 Dec 2026, release 2026-12-23.1 (pending merge).
- **Where:** `scripts/generate_site.py` (`CALICUT_DM`, `calicut_digital_marketer_page`, Calicut city page link, `PAGE_PHOTO`, `llms.txt`, `SITE_VERSION`), regenerated `public/`.
- **How:** one intent per page to avoid cannibalisation: the new page targets "digital marketer in Calicut" (hiring one person for search marketing); the Calicut city page keeps "freelance SEO expert in Calicut" and says so by link. The new page's title, H1 and description avoid "SEO expert". No invented results: proof is only the dated Mindtech data already on the site, and the page states there is no Calicut result yet. Prices are the published fees. Scope excludes social media, matching the site's SEO-and-ads scope.
- **Evidence:** generator run, 61 indexable pages (60 before); `python3 scripts/check_site_regression.py` against main's build failed only on intended items (new page, one added link on the Calicut page, sitemap, Kerala city inlink counts +1); title 58 characters, description 151, one H1, one form, no `tel:` link, schema graph includes Service and FAQPage. Search volume for "digital marketer in Calicut" was not independently checked. Not verified on the live site.
- **Open:** Owner to supply real numbers when available: a Calicut client result with dates (or a testimonial the client has agreed to publish), Google Business Profile or review counts, and a real photo. Check "digital marketer in Calicut" volume in Semrush. After deploy: request indexing, IndexNow, then track the query in Search Console from late January 2027. Decide whether to add the page to the Locations menu.

### X38. Bring service and industry pages up to the Calicut page standard (release 2026-12-24.1)
- **What:** (1) All nine service pages and all five industry pages now end with the short free-review form on the page (`form_location` `service-<slug>`, `industry-<slug>`), each with its own heading and text. (2) Published SEO plans now also show on Local SEO, Technical SEO, Content strategy and AI search optimisation. Website design and Analytics get a "How it is priced" block saying no monthly plan is published and a written quote follows the free review; no figure invented. (3) B2B and SaaS, Professional services, Ecommerce and Local multi-location get a "What proof exists today" note (no result in that sector yet; dated MEP case study linked; no guarantee), the approved price cards, and the form. (4) City, location, hire and sector pages already met the standard and were not touched.
- **Why:** Sree, 24 Dec 2026: "apply same rules everywhere", after the 23 Dec Calicut page (visible fees, dated proof, honest results, FAQs, form). Page search targets, titles and the Kerala split with DotMiracle are unchanged. No new city pages.
- **Where:** `scripts/generate_site.py` (`SEO_PRICED_SERVICES`, `UNPRICED_SERVICES`, `SERVICE_FORM_TEXT`, `unpriced_service_note`, `service_form`, `INDUSTRY_PROOF_NOTE`, `industry_closing`, `SITE_VERSION`), regenerated `public/`.
- **Evidence:** generator run, 61 indexable pages (unchanged); `node --test tests/measurement.test.mjs` 30 of 30; regression gate against main's build changed only the 9 service and 5 industry pages (headings, links, forms, word count up 30 to 80%, intended). Titles, descriptions, canonicals and schema unchanged. Not verified on the live site.
- **Open:** After deploy, live check one service and one industry form (send an INTERNAL TEST). Watch Search Console for the service pages; the extra copy is on the page only, no keyword change.

### X39. Mindtech Search Console averages added, Kerala proof line corrected (release 2026-12-24.2)
- **What:** The Mindtech case study gains a table of seven commercial terms with Google Search Console average positions for 24 Nov to 21 Dec 2026, labelled as four-week averages and kept apart from the one-day checks of 6 and 30 November. Brand searches are left out. The Kerala Kochi and Thrissur offer line now says the Chennai and Delhi results are for other cities, not Kerala searches, and that they averaged 9 to 11 (page 1 to 2) in Search Console.
- **Why:** Sree, 24 Dec 2026, asked for Mindtech's Google rankings as client proof. Check found Mindtech is Bengaluru-headquartered; its own site lists Kerala among project states but gives no Kerala origin, so no "Kerala-based" wording was added. No ranking query names a Kerala place.
- **When:** 24 Dec 2026, not yet merged. Stacked on PR 87 (same file).
- **Where:** `scripts/generate_site.py` (`SC_AVERAGES`, `search_console_block`, Kerala city offer line, `SITE_VERSION`), regenerated `public/`.
- **How:** Search Console data for sc-domain:mindtechsolutions.co.in via OpenSEO (first-party). Average positions rounded as reported.
- **Evidence:** generator run, 61 pages; `node --test tests/measurement.test.mjs` 30 of 30. Not verified: a live Google check today (rank tool out of credits).
- **Open:** Live Google check of the seven terms with date and location; owner to confirm Mindtech's Kerala origin before any Kerala claim; Search Console shows country, not state, so Kerala searches cannot be isolated.

### X40. Correction to X39: Chennai search named correctly (release 2026-12-24.3)
- **What:** The Kochi and Thrissur offer line had set "9 to 11" beside "MEP contractors in Chennai". The 9.2 Search Console average was measured for "MEP companies in Chennai", a different search. The line now names each search actually measured (9.2 "MEP companies in Chennai", 10.6 "MEP contractors in Delhi").
- **Why:** Review finding on PR 88, relayed 24 Dec 2026. Every term in the case-study table was re-checked against the Search Console figures and matches.
- **When:** 24 Dec 2026, not yet merged.
- **Where:** `scripts/generate_site.py` (Kerala city offer line, `SITE_VERSION`), regenerated `public/`.
- **Evidence:** generator run, 61 pages; `node --test tests/measurement.test.mjs` 30 of 30.
- **Open:** None for this wording; live Google check still pending.

### X41. Incomplete enquiries refused even when the hidden field is filled (PR pending)
- **What:** The name, email and consent checks in `handleEnquiry` no longer skip when the hidden `company_url` field is filled. An enquiry missing a name, with a malformed email or without consent is refused (422) every time. A filled hidden field with complete details still reaches the owner, marked "[Possible spam]".
- **Why:** Review finding on PR #86 (Codex), confirmed in the code: after #86 turned the hidden field into a flag, the old skip let incomplete enquiries be stored and emailed. Reported by the coordinator, 24 Dec.
- **When:** 24 Dec 2026, not yet merged.
- **Where:** `worker/index.js` (`handleEnquiry`), `tests/measurement.test.mjs`.
- **How:** Removed the skip; added a test with three bad variants and one valid autofill case.
- **Evidence:** `node --test tests/measurement.test.mjs`: `node --test` 31 of 31.
- **Open:** None.

### X41. Mindtech is a past client: wording changed to past tense (release 2026-12-26.1)
- **What:** Removed wording that presented Mindtech as a current client or the work as ongoing: case-study period no longer "(ongoing)"; Hyderabad page and status now "past project" and no longer say the work continues; Chennai, Bengaluru and Delhi NCR copy uses "a past client's"; the work-history entry reads "2026" and past tense; the home label is "Past client results". No result, date or position was changed.
- **Why:** Sree, 26 Dec 2026: Mindtech was a client, the project contract ended and they are no longer in touch. The earlier "ongoing" wording had been taken as true without asking. **Rule from now on:** before publishing client proof, check the client's status and permission recorded in this log, with the date confirmed by the owner.
- **Client status and permission (as of 26 Dec 2026):** Mindtech Solutions, past client, contract ended. Naming approved by phone earlier (owner confirmed); written permission never obtained; whether to keep the name, anonymise or remove the case study is an open owner decision. Exact end date not recorded.
- **When:** 26 Dec 2026, not yet merged.
- **Where:** `scripts/generate_site.py` (Bengaluru, Delhi NCR, Hyderabad, Chennai location copy, status labels, locations overview, case-study period and map-pack line, `EXPERIENCE`, home label, `SITE_VERSION`), regenerated `public/`.
- **Evidence:** generator run; `node --test tests/measurement.test.mjs`.
- **Open:** keep name / anonymise / remove; exact contract end date; Mindtech's Search Console access should no longer be used.

### X42. Kerala city pages and Calicut digital marketer page added to the Locations menu (release 2026-12-26.2)
- **What:** The Locations menu now lists the eight Kerala city pages as short sub-links under "Kerala", with "Digital marketer in Calicut" directly under Calicut. The Kerala page gains one sentence linking to the Calicut digital marketer page. No addresses, titles or redirects changed.
- **Why:** Site structure review, 24 Dec 2026: the Calicut digital marketer page had one inbound link (from the Calicut page) and no city page was in the menu. Sree approved the fix on 24 Dec.
- **When:** 24 Dec 2026, not yet merged.
- **Where:** `scripts/generate_site.py` (Locations menu, Kerala page, `SITE_VERSION`), `public/assets/css/styles.css` (`.nav-panel__sub`, `.nav-panel__link--sub`), regenerated `public/`.
- **How:** Sub-links reuse the existing menu list. On desktop with a mouse the Locations panel is wider and the cities sit in four columns, so the whole menu fits a 900-pixel-high screen without scrolling (745 px tall; it scrolls inside the panel on shorter screens). On phones the cities are two columns of 44-pixel tap targets. Redirect review done in the same pass (below).
- **Evidence:** generator run, 61 pages; every page now links to the Calicut digital marketer page through the menu. Redirect review of `public/_redirects` (50 rules): no loops, no chains inside the file, every target exists, no sitemap address redirects (checked for the current sitemap and for the 7 Dec 2026 commit), and no internal link points at a redirected address. So the code does not explain Google's 7 Dec "Redirect error". Not verified: live responses (no network from this session), the Cloudflare www redirect and HTTP-to-HTTPS rules, and the Search Console list of affected addresses.
- **Open:** Owner to send the Search Console "Redirect error" example addresses. Possible two-step redirects for old no-slash addresses such as `/locations/kochi` (Cloudflare adds the slash, then the rule redirects): to be checked live, not changed without Sree's approval. Compare the two Calicut pages' queries in Search Console in about four weeks.

### X43. Design pass on the shared components (PR #94, release 2026-12-26.3)
- **What:** The shared parts of all 63 generated routes were redesigned inside the existing Signal look. (1) One white card style became six layouts chosen by purpose: ruled panel, rows, service tiles with a small diagram, photo cards, one lead card with rows, and a stage line. (2) Prices lead their panel with a bar comparing the hours; figures unchanged. (3) The home page shows the before and after panel already used on the Mindtech case study. (4) The contact page puts the phone and WhatsApp panel first beside the form. (5) Decorative labels ("Service", "Industry", "Sector") and 01/02/03 numbers that did not mark a sequence were removed. (6) Faults fixed: the cookie box cut off "Save choices" on 360px phones; the main sentence on the thank-you and 404 pages was almost invisible (contrast 1.57 to 1); seven pages scrolled sideways on 320px phones; form text was under 16px, which makes iPhones zoom in; "Not a fit if" and "Common search friction" lists had ticks; the case study's closing button linked to itself; the hire and services comparison tables were cut off or squeezed on phones.
- **Why:** Sree, 26 Dec 2026: "/hallmark design". No Hallmark command is installed in the workspace, so it did not run; its published rules were read and used as a checklist. The request named no site, so it was taken as sreejithdigital.com, the last site discussed.
- **When:** 26 Dec 2026, 11:35 UTC, not yet merged.
- **Where:** `scripts/generate_site.py` (`card_layout`, `card_grid`, `card_media`, `SERVICE_DIAGRAMS`, `service_diagram`, `plan_cards`, `place_list`, case study and contact blocks, `SITE_VERSION`, `ASSET_VERSION`), `public/assets/css/styles.css`, `public/site.webmanifest`, regenerated `public/`, `docs/ux/2026-12-26-design-pass.md` with before and after pictures.
- **How:** Colours, fonts, photos and headings kept. The layout is picked from the content, so new lists follow without extra work. No new script, font, image, claim or figure. `main.js`, the Worker and the tests are untouched.
- **Evidence:** Home page at 390px wide: 21,159px before, 15,878px after (25% shorter). Local browser check of 63 pages at ten widths from 320 to 1440px: 0 sideways scroll, 0 text contrast failures, 0 small tap targets, 0 page errors (main's build: 8 and 2 for the first two). `node --test tests/measurement.test.mjs` 31 of 31. `scripts/check_site_regression.py` against main's build, with only the browser-bar colour aligned: titles, metadata, H1/H2, canonicals, schema, forms, scripts, sitemap and robots unchanged; it reports FAIL on two intended items, the removed self-link on the case study and 315 to 308 words on `/industries/` (2.22% against a 2% limit, seven repeated labels). The checks were run by the author of the change; no second reviewer.
- **Open:** Owner review and merge. Not verified: real phones, live speed (the stylesheet grew from 15.7 KB to 20.4 KB compressed) and any effect on enquiries. PRs #91, #92 and #93 touch the same files; whichever merges later needs `main` merged in and the pages regenerated. PR #92 would put two elements with `id="phone"` on the contact page, so "Get my number" links would jump to the wrong box; fix that before merging it.

### X44. Tamil Nadu: sharper existing pages and one new Trichy page (PR #95, release 2026-12-26.4)
- **What:** (1) Chennai: meta description now says "SEO services"; two new FAQs (which services, and what one consultant can and cannot do). (2) Coimbatore: "SEO freelancer" wording in the lede; new cost and "freelancer vs agency, with limits" FAQs. (3) Madurai and Salem: a scope FAQ ("do you run full digital marketing?") and a cost FAQ each. (4) Tamil Nadu hub: Trichy added to the intro, city list and FAQs; new FAQ "Which Tamil Nadu cities have their own page?". (5) New page `/locations/tamil-nadu/trichy/` ("Freelance SEO Expert in Trichy"): four sectors (engineering, colleges, hospitals, markets and temple visitors), two search paragraphs, ten localities, six FAQs, a three-step plan. Nearby-city links now include Trichy. No office, team, local client or local result is claimed anywhere.
- **Why:** Owner asked (26 Dec) to win Search enquiries across Tamil Nadu beyond Tambaram, as one individual with no offices, and approved the plan on a decision card the same day. Semrush India (26 Dec) monthly searches: Chennai "seo company" 2,900, "seo services" 720, "seo expert" 390, "seo freelancer" 210; Coimbatore "seo company" 1,600, "seo services" 590, "seo expert" 140; Madurai "seo company" 210; Trichy "seo company" 110; Erode 110; Salem 140; Tiruppur, Vellore, Tirunelveli, Hosur, Nagercoil about 0 to 30 or no data. These are Semrush estimates, not Google counts. Top-10 pages for Madurai, Trichy and Erode are almost all local agencies; Coimbatore "seo expert" includes freelancers, so a consultant can compete there.
- **Decision:** Improve five existing pages, add Trichy only; skip Erode, Tiruppur, Vellore, Tirunelveli, Hosur, Nagercoil and extra Tambaram variants (near-zero demand or agency-only results, and they would fail the city-name test). Madurai and Salem merge into the hub if they have no impressions after about 90 days. This supersedes the "pause new location pages until 27 Dec" call (§20 C4) for Trichy only; owner decided.
- **When:** 26 Dec 2026, merged after PRs 93, 91 and 94.
- **Where:** `scripts/generate_site.py` (`SITE_VERSION`, Chennai entry, Tamil Nadu hub entry, `STATE_CITIES["tamil-nadu"]`, `CITY_PLANS`), regenerated `public/`.
- **How:** Trichy local facts read from the Wikipedia page for Tiruchirappalli (BHEL, Ordnance Factory, Golden Rock railway workshop, NIT, IIM, Bharathidasan University, government medical college, Gandhi Market, Srirangam flower bazaar, Manachanallur rice mills, Srirangam and Rock Fort). Prices use the published fee constants only.
- **Evidence:** generator run, 62 indexable pages (61 before); `node --test` 31 of 31; Trichy page has one H1, self canonical, meta description 147 characters, in the sitemap, no `tel:` link. Regression gate against main flagged only the intended changes (Trichy added to the business area list on every page, sitemap, edited pages). Not verified: live Google or Search Console results; Search Console is not connected to the tools used here.
- **Open:** After merge and deploy: request indexing for the Trichy, Chennai and Coimbatore pages; re-check Search Console for city queries in late January 2027. PRs #91, #93 and #94 regenerate the same files, so whichever merges second needs a regenerate and conflict fix.

### X45. Calicut and Thrissur: fee and "no local office" stated in the description and short answer (release 2026-12-26.5)
- **What:** On `/locations/kerala/calicut/` and `/locations/kerala/thrissur/` the meta description now states "Monthly SEO from ₹8,000" and that you work directly with the person doing the work (the coordinator suggested keeping the description for the fee and a reason to choose, and the "no office" line on the page). The "In short" answer (also the entity answer in the page data) gains one sentence: monthly SEO starts at ₹8,000 for up to 8 hours and there is no office in that city. Both pages already had a fee FAQ and a "do you have an office" FAQ; those are unchanged. The Calicut digital marketer page already carried the fee in its description and answer, so it is unchanged. No experience claim was added or changed.
- **Why:** Research on 26 Dec 2026 (page 1 of Google India for the Kerala "seo expert" searches, read in the Claude desktop browser): a rival's Calicut page says "based in Calicut" while his home page says Kochi, and his pages show no price; Google's AI answer for Kerala quotes only freelancers who publish fees. Sree said "Go ahead" to preparing Calicut and Thrissur changes. Correction to the same research note: it suggested adding a fee FAQ to Calicut, but one already existed; the change here is moving the fee and the no-office statement into the snippet and the short answer.
- **Decision:** The Thrissur "30 local businesses" block is left out until its counts exist; no placeholder numbers are published. The rival is not named on any page. Years-of-experience wording is untouched until Sree confirms the year and kind of work (the site says "SEO since 2015", another source mentions 2012, Sree said 16 years).
- **When:** 26 Dec 2026, not yet merged.
- **Where:** `scripts/generate_site.py` (Calicut and Thrissur `description`, `city_answer`, `SITE_VERSION`), regenerated `public/locations/kerala/calicut/index.html` and `public/locations/kerala/thrissur/index.html`, `public/version.txt`.
- **How:** Fee read from the existing `SEO_STARTER_FEE` and `SEO_STARTER_HOURS` constants. The extra sentence applies to these two cities only.
- **Evidence:** generator run, 62 indexable pages; the diff of `public/` touches only these two pages, `version.txt` and the script cache tag on the contact and free review pages; both descriptions are under 160 characters. Not verified: whether Google shows the new snippet or ranks the pages higher; Search Console is not connected to the tools used here.
- **Open:** Owner review and merge. After deploy, request indexing for both pages and compare their queries in Search Console in late January 2027. Thrissur local-business counts to be added when the separate check is done.

### X46. Optional "What did you search to find me?" question on the enquiry forms (PR pending, release 2026-12-26.6)
- **What:** Both enquiry forms (contact and free review) get one optional text box, "What did you search to find me? (optional)". The answer appears in the enquiry email as "Searched for:". An empty box changes nothing. On the free review form it sits inside the existing "Add details (optional)" section so that form stays short. The privacy page now lists it among the details the forms ask for.
- **Why:** Google hides rare searches in Search Console, so with about 6 clicks the exact words buyers used are unknown. Sree asked (26 Dec 2026) for the three ways to learn them to be worked on; this is the first (ask the buyer). Search Console per-page checks and Bing Webmaster Tools are separate and not part of this PR.
- **When:** 26 Dec 2026, not yet merged.
- **Where:** `scripts/generate_site.py` (`enquiry_form`, privacy page text, `SITE_VERSION`, `ASSET_VERSION`), `worker/index.js` (`LIMITS`, `buildMessage`), `public/assets/js/main.js` (email fallback label, tracked field names), `tests/measurement.test.mjs`, regenerated `public/`.
- **How:** Field is `found_by`, up to 150 characters, never required. The spam check does not read it, so blank or odd wording cannot raise the score. It is not added to the lead sheet row, so the sheet's columns are unchanged.
- **Evidence:** `node --test tests/measurement.test.mjs` 32 of 32 (new test: words arrive in the email, blank is accepted, sales wording in this field alone is not flagged); `node --check` on the Worker and `main.js`; generator run, 62 indexable pages; contact page at 390px wide has no sideways scroll and the field is not required. Not verified: a real submission on the live site, or on a real phone.
- **Open:** Owner review and merge. After deploy, send one test enquiry and confirm the "Searched for" line. PR #92 also edits the forms and is on hold: it will need `main` merged in and the pages regenerated. Optional later: add a column to the lead sheet for this answer.

### X47. Five Chennai area pages and the missing internal links (PR #98, release 2026-12-29.1)
- **What:** (1) New pages under `/locations/chennai/`: `velachery`, `omr`, `porur`, `anna-nagar`, `ambattur`. Each is written for a different kind of buyer: households and local shops; software and B2B; clinics and housing; specialists, schools and showrooms; manufacturers and contractors. Each has its own table of buyer searches, local market notes, plan, FAQs and form (`form_location` `area-<slug>`). (2) Missing links added in the page body: home to Tambaram and SEO services; Local SEO and SEO services to Chennai and all six areas; SEO services to Kerala and Tamil Nadu; Tamil Nadu hub to Tambaram and the areas; Thrissur, Calicut and Kochi to local SEO, technical SEO and AI search. (3) SEO services is now the first service card on the home page. (4) The new pages are in the Locations menu, locations hub, sitemap, `llms.txt` and `version.txt`. (5) The services list on the Tambaram page was squeezed into a narrow column; fixed.
- **Why:** Sree asked on 29 Dec 2026 to "go ahead" with the missing links and to "suggest / add more locations" near Tambaram and in top Chennai areas with a good chance of SEO enquiries.
- **Decision:** This replaces the 12 Dec and 26 Dec calls to add no more Chennai area pages (X28, X44). Thirty areas were checked and five chosen. T. Nagar is the next candidate. Chromepet, Pallavaram, Selaiyur and Medavakkam stay on the Tambaram page. The Chennai page and a Tambaram FAQ said not to build a page per neighbourhood; both now say an area earns a page only when its customers need a different answer.
- **When:** 29 Dec 2026, not yet merged.
- **Where:** `scripts/generate_site.py` (`CHENNAI_AREAS`, `chennai_area_page`, `chennai_area_links`, `chennai_area_cards`, `home_page`, `service_page`, `location_page`, `locations_hub`, `state_city_page`, `tambaram_page`, `write_llms_txt`, `write_version_marker`), `SEO-STRATEGY.md` §4, regenerated `public/`.
- **How:** Demand: Semrush India, 29 Dec 2026, monthly searches: "digital marketing company in velachery" 40, "seo company in velachery" 20, "seo company in anna nagar" 20, "seo company in ambattur" 10, "seo company in tambaram" 0; Porur and OMR had no Semrush data, which is not the same as no demand. Search Console, 26 Sep to 26 Dec 2026: the Chennai page was already shown for "seo company in porur" (3 times), "seo in omr" (2) and "seo in pallavaram" (2). Google autocomplete suggests SEO or digital marketing searches for all five areas. Google India page one, read once per search on 29 Dec 2026 in the owner's desktop browser: dedicated area pages hold most places, and one freelancer's page ranks for Velachery. Local facts read on Wikipedia the same day.
- **Evidence:** 67 indexable pages (62 before); `node --test` 32 of 32; no broken internal links; no sideways scroll on 13 changed pages at 390 and 1280px; shared four-word phrases between any two of the new pages 20 to 23%, against 28 to 33% between Calicut, Kochi and Thrissur. `scripts/check_site_regression.py` reports FAIL on intended items: new routes, menu links on every page, and copy added to the pages above. Not verified: rankings, indexing or enquiries.
- **Open:** Owner review and merge. After deploy: live check and indexing requests for the five pages and Tambaram. Review in Search Console at the end of March 2027: merge any area page with no impressions back into the Chennai page.

### X48. Freelancer searches in Tamil Nadu and Kerala: six pages sharpened, Kochi digital marketer page added (PR #99, release 2026-12-29.2)
- **What:** (1) Titles and wording now include the freelancer phrase people type: Chennai, Coimbatore and Salem titles lead with "SEO Freelancer"; Trivandrum and Kannur titles and H1s say "Freelance SEO expert"; Kochi's intro and description say "SEO freelancer". Chennai, Kochi, Trivandrum, Kannur and Salem each get one new, different freelancer FAQ. (2) New page `/locations/kerala/kochi/digital-marketer/` ("Freelance digital marketer in Kochi"): first step by type of Kochi business, what to bring to the first call, a two-month plan, exclusions and five FAQs. (3) The link from every Kerala city page to the Kerala page now reads "SEO freelancer in Kerala". Kerala page, Kochi page, menu and `llms.txt` link the new page.
- **Why:** Sree asked on 29 Dec 2026 to target freelance and individual searches in the areas of Tamil Nadu and Kerala where they happen.
- **Decision:** Improve pages that exist rather than add more cities. One new page only. Kottayam: Semrush reports 0 a month for "seo expert in kottayam". Kasaragod and Wayanad: Google suggests such searches but no volume was found. Tambaram, Trichy and Kerala titles stay as they are because they already rank. Thrissur is untouched while its separate draft awaits Sree. This partly supersedes the X44 "SEO Services in Salem" title.
- **When:** 29 Dec 2026, not yet merged.
- **Where:** `scripts/generate_site.py` (`LOCATIONS`, `STATE_CITIES`, `state_city_page`, `KOCHI_DM`, `kochi_digital_marketer_page`, `write_llms_txt`, menu), `SEO-STRATEGY.md` §4, regenerated `public/`.
- **How:** Semrush India, 29 Dec 2026, monthly searches: "freelance digital marketer in kochi" 880, "seo freelancer in kerala" 590, "freelance seo expert in kerala" 390, "seo freelancer in chennai" 210, "freelance seo expert in kochi" 140, "seo freelancer in coimbatore" 110. Other cities returned no row, which means not measured. Google autocomplete, same day, suggests freelance SEO searches for Kochi, Calicut, Thrissur, Malappuram, Kannur, Palakkad, Trivandrum, Kottayam, Kasaragod, Chennai, Coimbatore and Salem. Google India page one, read once for eight of these searches in the desktop browser, is mostly individual freelancers. Before this change the Chennai, Kochi, Trivandrum, Kannur and Salem pages did not contain the word "freelancer" in their main content.
- **Evidence:** 68 indexable pages (67 before); `node --test` 32 of 32; no broken internal links or duplicate titles; no sideways scroll or page errors on eight pages at 390 and 1280px; the new page shares 13% of four-word phrases with the Calicut digital marketer page and 10% with the Kochi SEO page. Not verified: rankings, indexing or enquiries.
- **Open:** Owner review and merge. After deploy: request indexing for the new page and the six edited pages. Review in Search Console at the end of March 2027.

### X49. Service page H1s, subheadings and descriptions; links for the main searches (PR #100, release 2026-12-29.3)
- **What:** (1) H1s on eight service pages now say what the page offers instead of the bare service name: "Monthly SEO services for one website", "Technical SEO audits and implementation support", "Local SEO services for service-area and multi-location businesses", "AI search optimisation for AI Overviews, ChatGPT and Perplexity", "SEO content strategy: topic clusters, briefs and refreshes", "SEO analytics and reporting with GA4 and Search Console", "Google Ads management: search campaigns, tracking and landing pages", "SEO-ready website design: fast static sites". Titles, menu names, breadcrumbs, cards and Service schema names are unchanged. (2) The five main service pages (consulting, technical, local, AI search, SEO services) each get their own H2s for the covered, evidence, process, FAQ and related sections, and their own three labels under the H1; the other four keep the shared wording. The pricing heading is unchanged. (3) Search-result descriptions rewritten for seven service pages (145 to 155 characters, fees only as already published); the sentence under "What is covered" and the Service schema keep the old text. The Kerala guide's description is cut from 198 to 155 characters with the same "how to choose" angle. (4) Links for the main searches: the home hero keeps the words "freelance SEO consultant" but no longer links them to the hire page; "freelance SEO expert in India" links to the home page from the 12 guide bylines and from one sentence each on the hire page, About, the locations hub and the case study; the guide `choose-seo-consultant-india` links "independent SEO consultant in India" to the consulting page directly under its opening answer; the GEO and AEO guide links the AI search optimisation service in its closing paragraph and its service cards. (5) "Related services" on each service page is chosen for that page instead of the first three in menu order. (6) Seven service pages gain a guides block (guides, and sector pages where one fits); consulting keeps its existing block; website design has none.
- **Why:** Sree approved on 30 Dec 2026 IST ("start") a pull request for the parts of Fix Pack 1 that need no input from him, after the site audit by Perplexity Computer. Search Console, 27 Nov to 10 Dec against 11 to 29 Dec 2026 (read 30 Dec IST; the last two days are not final): the home page had 28 then 42 impressions, all for brand-like searches; "freelance seo expert india" showed the hire page (9 impressions, position 62.1); the guide `choose-seo-consultant-india` went from 2 to 154 impressions, mostly "seo consultant india" (76, position 76.0), while the consulting page had 4 in each period; URL Inspection on 30 Dec IST reported the AI search optimisation page as "Discovered - currently not indexed", never fetched. In the built site the home page had no in-content link with descriptive words (breadcrumb only), and the GEO and AEO guide did not link the AI service. All nine service pages shared four H2s and three hero labels.
- **Decision:** Titles and H1s set on 11, 19 and 29 Dec (X16 to X19, X35, X47, X48) stay as they are, and "SEO expert in Kerala" is not reintroduced on the Kerala hub. Item (4) reverses one link from X19 item 4 (home hero to the hire page) so that the site's own links name the home page, not the hire page, for "freelance SEO expert in India"; the home page still links the hire page from "How hiring me works" and the footer. Two hero labels differ from the Fix Pack draft to match published wording: "Up to 8, 10 or 12 hours a month" (draft: "Fixed monthly hours") and "Dated monthly update" (draft: "Written monthly update"). Not in this PR because they need Sree's input: new sections and FAQs for the service pages, AI page copy updates, merging the two local SEO guides.
- **When:** 29 Dec 2026, 23:00 UTC (30 Dec IST), not yet merged.
- **Where:** `scripts/generate_site.py` (`SITE_VERSION`, `page_heading` in `SERVICES`, new `SERVICE_META_DESCRIPTIONS`, `SERVICE_HEADINGS`, `SERVICE_HERO_LABELS`, `SERVICE_RELATED`, `SERVICE_GUIDES`, `RESOURCE_OPENING_LINKS` and `service_guide_cards`; `service_page`, `page_hero`, `home_page`, `about_page`, `locations_hub`, `resource_page`, `case_study_page`, `hire_page`, `RESOURCE_SERVICE_LINKS`, `RESOURCE_HIRE_LINKS`, the Kerala guide's description), `SEO-STRATEGY.md` §5, regenerated `public/` (26 pages, plus the release number on `/contact/`, `/free-seo-review/` and `version.txt`).
- **How:** Every new heading, label and description repeats a fact already on the page or in the published plans; no new claims, prices, clients or pages. `page_hero` now turns `[anchor](/path/)` in a lede into an internal link; ledes without one render as before, and no other page changed. No stylesheet or script change, so `ASSET_VERSION` stays. Rollback: revert this PR.
- **Evidence:** generator run, 68 indexable pages (unchanged); `node --test tests/measurement.test.mjs` 32 of 32; no broken internal links or anchors, one H1 per page, no duplicate titles, descriptions or element ids, and JSON-LD parses on all 70 routes; schema differences are limited to the WebPage description on the seven service pages and the WebPage and TechArticle descriptions on the Kerala guide. `scripts/check_site_regression.py` against main's build reports FAIL on 33 intended items across 11 routes: headings on the nine service pages, meta and schema on seven of them and on the Kerala guide, and word counts (+3.9% on the consultant guide, +4.6% to +18.1% on the seven pages with a guides block); Kerala city inlinks stay at 67. In-content links to the home page with descriptive words: 0 before, 16 after. Pages linking to each service from their main content, before and after: consulting 30 to 23, technical 26 to 22, local 34 to 28, AI search 11 to 11, SEO services 42 to 45, content strategy 14 to 18, analytics 19 to 24, Google Ads 37 to 39, website design 11 to 14; menu and footer links are unchanged. No sideways scroll or page errors on the nine service pages at 390 and 1280px; the two longest H1s wrap to five lines at 390px. Not verified: the live site, rankings, indexing or enquiries.
- **Open:** Owner review and merge. After deploy: live check; request indexing for the AI search optimisation page; close PR #74, which would retitle the Kerala hub against X35. Late January 2027 (the X16 check): see which page Google shows for "freelance seo expert india" and "seo consultant india", then keep or change the home and hire page split. If the consulting page loses ground, add it back to the related lists first. The sections and FAQs for the service pages wait for Sree's answers to the twelve inputs listed in Fix Pack 1.

### X50. Sections and FAQs on the five main service pages; AI search copy brought up to date (PR #101, release 2026-12-30.1)
- **What:** (1) New prose sections after the "what is covered" cards. Technical SEO, five: "When a technical audit is worth paying for", "Where the evidence comes from", "What the fix list looks like", "Redesigns, migrations and platform moves", "Working with your developers". SEO services, five: "Monthly SEO services or SEO consulting: which fits", "What a month includes", "What you need to provide", "How long results take", "What is not included". SEO consulting, three: "Who you will work with", "When hourly consulting is enough", "Consulting or the monthly programme". AI search, four: "How Google's AI answers choose their sources", "Two settings I check before anything else", "How AI visibility is measured", "What I do not sell". Local SEO, two new: "Who can have a Google Business Profile" and "Businesses with several locations"; its section "Local SEO in Kerala and other Indian cities" is renamed "How people search locally in India", and "Bengaluru or Bangalore" joins the spelling examples. (2) FAQs added: Technical SEO five (cost, fix or only report, access, help before a migration, whether fixes alone improve rankings); SEO services four (monthly cost, how long, what you keep, one website per plan); Local SEO two (cost, map results); AI search four (how to see AI Overview and AI Mode appearances, the Search Console exclusion setting, cost, whether to start here). FAQPage schema follows the visible FAQs. (3) AI search page: "(May 2026)" removed from the first FAQ; the "Answer-first content" card no longer says "40–60-word answers" and says Google's AI features need no special format; the llms.txt FAQ names SE Ranking's study and Google's statement that Search ignores the file. (4) `md_links()` now accepts `[label](https://...)`, so a section can link the document a statement rests on: seven outside links on the AI search page (Google's generative AI guide, the Search generative AI control, the Generative AI performance report, the Search Central post of 1 Dec 2026, OpenAI's and Perplexity's crawler documentation, SE Ranking's study) and one on Local SEO (Google's guidelines for representing your business). (5) `SEO-STRATEGY.md` §5 and §9 updated to match.
- **Why:** On 30 Dec 2026 at 08:02 UTC (13:32 IST) Sree asked Perplexity Computer to implement all four next steps that followed Fix Pack 1: merge PR #100, request indexing for the AI search page and confirm the Search generative AI setting, close PR #74, and move the new sections and FAQs forward. X49 had left the sections for his input. The audit of 30 Dec counted two FAQs each on Technical SEO and SEO services, three on AI search, and no long-form section on four of the five pages; the AI search page cited Google's guidance by an old month and a study without naming it.
- **Decision:** Only copy that repeats something already published on the site, or that rests on a document read on 30 Dec 2026, went in. Left out until Sree supplies the facts (Fix Pack 1, Part F): the platforms he has worked on, the example fix-list table and its source, how long an audit takes, one example month, minimum contract and notice, a position on link building, the rule for a second website, what he does on a client's Google Business Profile, a headshot and earlier roles, and who approves and publishes changes. Three draft lines were narrowed to fit the evidence: "What I do not sell" lists only positions the site already takes (no guaranteed mentions, no llms.txt packages, no self-ranking lists); the several-locations rule states Google's exception for departments and individual practitioners; the Insights query-group card is described as being switched on gradually. The split between consulting and the monthly programme follows two published lines (the SEO services "best for" text and the consulting FAQ "Who implements the recommendations?") and is Sree's to adjust. The two local SEO guides are not merged in this PR.
- **When:** 30 Dec 2026. X49 follow-up: PR #100 was squash-merged at 08:06:47 UTC as `f43930e` (GitHub shows Sree278; done by Perplexity Computer through the owner's signed-in CLI, on his instruction and under the release preference in `DEPLOYMENT.md`); Workers Builds succeeded at 08:07:31 UTC; PR #74 was closed at 08:07:56 UTC with a comment, its branch kept. Search Console steps: between 08:08 and 08:12 UTC. This PR: opened at 08:26 UTC. This entry is written before the merge, so the merge time and the live check of release 2026-12-30.1 belong to the next entry.
- **Where:** `scripts/generate_site.py` (`SITE_VERSION`, `md_links`, `sections` and `faq` in `SERVICES` for the five pages, one `included` card on the AI search page), `SEO-STRATEGY.md` §5 and §9, regenerated `public/` (five service pages, plus the release number on `/contact/`, `/free-seo-review/` and `version.txt`). Outside the repo: Search Console property `sc-domain:sreejithdigital.com` (URL Inspection and Settings), in Sree's signed-in browser.
- **How:** Read on 30 Dec 2026 before writing: Google's guide to its generative AI features (last updated 2 Dec 2026), the help pages for the Search generative AI control and the Generative AI performance report, the Search Central post of 1 Dec 2026, Google's guidelines for representing a business, OpenAI's and Perplexity's crawler documentation, and SE Ranking's llms.txt study. Fees use the existing constants. No stylesheet or script change, so `ASSET_VERSION` stays. Rollback: revert this PR.
- **Evidence:** X49 live check on 30 Dec after the build: `version.txt` reported `2026-12-29.3`, and the 28 changed pages returned 200 and matched the build once the tags Cloudflare adds to served HTML were removed. Search Console: "Request indexing" for `/services/ai-search-optimization/` answered "Indexing requested. URL was added to a priority crawl queue"; Settings > Search generative AI showed "Include my site's links and content in Search generative AI features (Default)" selected, and nothing was changed; the sitemap was last downloaded on 29 Dec 2026 at 05:45 UTC with 62 URLs, 0 errors and 0 warnings, and was not resubmitted. IndexNow for `f43930e`: 28 URLs, answered 200 at 08:22 UTC. This PR: generator run, 68 indexable pages (unchanged); `node --test tests/measurement.test.mjs` 32 of 32; no broken internal links or anchors, one H1 per page, no duplicate titles, descriptions or element ids, and JSON-LD parses on all 70 routes; `scripts/check_site_regression.py` against main's build reports FAIL on 14 intended items across 5 routes: headings on the five pages, FAQ schema on four, and word counts (AI search 1,105 to 1,719; SEO services 1,068 to 1,503; Technical SEO 934 to 1,582; Local SEO 1,775 to 2,103; SEO consulting 1,455 to 1,624); Kerala city inlinks stay at 67. FAQs per page: Technical SEO 2 to 7, SEO services 2 to 6, Local SEO 4 to 6, AI search 3 to 7, SEO consulting 8 (unchanged). Pages linking to the consulting page from their main content: 23 to 24. The sections, the AI search cards and the Technical SEO FAQ list were reviewed in screenshots at 390 and 1280 px. Each of the eight outside links returned its page when fetched on 30 Dec 2026.
- **Open:** After merge: production build and a live check of the five pages. Not verified: whether Google has fetched the AI search page since the request, and any effect on rankings, impressions or enquiries (re-inspect the page in a few days; review with the late January 2027 check from X49). Whether this property shows the Generative AI performance report or the Insights card yet: not checked. The sitemap copy in Search Console predates the six pages added on 29 Dec; Google re-reads it on its own, and it can be resubmitted. `scripts/indexnow.py --wait` compares a changed page byte for byte with the build, which never matches because Cloudflare adds tags to served HTML, so the job waits the full 15 minutes and then submits anyway (seen on `8953d8f` and `f43930e`); comparing `version.txt`, or removing the added tags first, would fix it. Owner inputs as listed under Decision.

### X51. Lead review: what limits enquiries; the forms ask for "Email", not "Business email" (PR #102, release 2026-12-30.2)
- **What:** (1) The email field on the enquiry forms is labelled "Email" instead of "Business email" on the 47 pages that carry a form. The fields, the required set, the checks and the Worker are unchanged. (2) A lead review, recorded under Evidence: where visitors come from, what the enquiries were, and what happened to them. (3) Outside the repo: a reply holding the three-point review the site promises was saved as an unsent draft in Sree's Gmail, on the thread of the one genuine enquiry (reference SD-20261223-GAH8PW). No personal details of the enquirer are recorded here. (4) The merge and live evidence for X50.
- **Why:** On 30 Dec 2026 at 12:56 UTC (18:26 IST) Sree told Perplexity Computer to do only what is good for the website in terms of getting more leads. This answered a question about the four older open PRs. The evidence was read first, to find what actually limits enquiries, before changing anything.
- **Decision:** The limit is how few people reach the site and what happens after an enquiry arrives, not the pages. In the periods below the site had 8 clicks from Google and 6 from Google Ads, and its one genuine enquiry did not receive the review the site promises. So one small page change was made and the rest is owner action. The label: the Worker has always accepted any email provider (W4), the one genuine enquiry came from a Gmail address, and unsolicited pitches arrive whatever the label says, so "Business email" can put off an owner who uses Gmail without filtering anyone out. Not changed: titles, H1s, body copy and internal links (the service pages changed on 29 and 30 Dec and Google has not fetched the new versions, so more wording changes now would blur the late January check); the form's fields; the phone gate (Sree's privacy decision); no new pages (C4). PRs #42, #50, #84 and #92 were left as they are, at Sree's instruction. Not done without Sree: sending the reply, paying for or editing the Google Ads campaign, signing in to Cloudflare or Bing Webmaster Tools.
- **When:** 30 Dec 2026. X50 follow-up: PR #101 was squash-merged at 08:27:27 UTC as `3951f69` (GitHub shows Sree278; done by Perplexity Computer through the owner's signed-in CLI, on his instruction and under the release preference in `DEPLOYMENT.md`); Workers Builds succeeded at 08:28:24 UTC; the IndexNow run for `3951f69` finished at 08:42:45 UTC; the sitemap was resubmitted in Search Console at 11:41:38 UTC after Sree asked for all changes to be live. Evidence for this entry was read between about 12:56 and 13:30 UTC. This entry is written before the merge, so the merge time and the live check of release 2026-12-30.2 belong to the next entry.
- **Where:** `scripts/generate_site.py` (`SITE_VERSION`; the email label in `enquiry_form`), `SEO-STRATEGY.md` §7 item 3, regenerated `public/` (47 pages with a form; `version.txt`; the release number on the script link of `/contact/` and `/free-seo-review/`). Outside the repo: one Gmail draft; read-only views of GA4, Google Ads, Search Console, and Google and Bing results in Sree's signed-in browser.
- **How:** Search Console and Gmail were read through their connectors; GA4 and Google Ads in Sree's browser, without changing anything. The enquirer's website was read in the same browser to write the review; each of its three points rests on something seen on 30 Dec 2026. No stylesheet or script change, so `ASSET_VERSION` stays. Rollback: revert this PR.
- **Evidence:**
  - X50 live: the session notes record `version.txt` reporting `2026-12-30.1` at 08:28:42 UTC with 8 routes checked, and all 73 URLs matching the build at 11:39:45 UTC without a cache bypass; neither check was re-run for this entry. Search Console at 13:27 UTC: sitemap last downloaded 30 Dec 11:41:38 UTC with 68 URLs, 0 errors and 0 warnings; URL Inspection on all 68 sitemap URLs: 67 "Submitted and indexed" and `/services/ai-search-optimization/` "Discovered - currently not indexed". Google's last fetch of four of the five pages changed in X50 predates the change: Technical SEO 26 Dec, SEO services 27 Dec, Local SEO 25 Dec, SEO consulting 13 Dec.
  - Search Console, 1 to 29 Dec 2026, fresh data included: 2,231 impressions, 8 clicks, average position 79.1. Clicks: home 4, `/locations/chennai/tambaram/` 3, `/locations/delhi-ncr/` 1.
  - GA4, 2 to 29 Dec 2026, visitors who accepted analytics only: 94 sessions from 70 users, 27 engaged sessions, no key event. By source: direct 62, Tag Assistant 13, Google Ads 10, Google organic 4, a release test 3, not set 2. By landing page: home 61, Kerala hub 14, free review 5.
  - Google Ads, account Sreejith Digital, read at about 13:05 UTC: one Search campaign, enabled, ₹130 a day, with the banner "Balance exhausted". 23 to 29 Dec: no impressions. All time: 48 impressions, 6 clicks, ₹456.03 spent (about ₹76 a click), no conversion. Search terms with clicks: "seo expert in kerala" 2, "seo company in kerala" 1, "seo company kerala" 1.
  - Inbox: 19 enquiry emails since launch: 9 internal tests (7 form tests, 2 phone reveals), 9 unsolicited pitches or spam, 1 genuine. The genuine one arrived on 23 Dec at 06:06 UTC through the free review form; first page `/services/technical-seo/`, campaign `chatgpt.com`, a Gmail address, no message. Sree replied at 06:50 UTC asking for the sender's role, main goal and a reply from a company address. The thread had no further message on 30 Dec.
  - Bing India, 30 Dec: a search for the domain name lists the home page under its current title and seven more pages (About, Locations, Chennai, Tamil Nadu, Kochi, free review, Bengaluru). `site:sreejithdigital.com` returned unrelated results, as on 29 Nov (T1), so it gives no count. Bing Webmaster Tools was signed out in the browser and was not read.
  - AI assistants: requests from the build sandbox that name OAI-SearchBot, ChatGPT-User, GPTBot, PerplexityBot, bingbot or Googlebot, or that use plain curl, get 403 with `cf-mitigated: challenge`; a Chrome user agent gets 200. That is expected for senders that are not the verified bots, so it is not conclusive. Perplexity Computer's own web search returned one page from the site, the home page as it read on 1 Dec, and its page fetcher failed on the live site. Cloudflare's bot settings and Security Events were not read, because the dashboard asked for a sign-in.
  - First screens at 390 by 844 pixels on the home page, the Kerala hub, Technical SEO, Tambaram and the free review page: the H1, the offer and the "Get a free SEO review" button are visible; the consent bar does not cover the form.
  - This PR: generator run, 68 indexable pages (unchanged); the label reads "Email" on 47 pages and "Business email" on none; `node --test tests/measurement.test.mjs` 32 of 32; no broken internal links or anchors, one H1 per page, no duplicate titles, descriptions or element ids, JSON-LD parses on all 70 routes; `scripts/check_site_regression.py` against main's build reports PASS, with the main copy one word shorter on each of the 47 pages.
- **Open:** After merge: production build and a live check. Owner: read the draft, then send or discard it; for later enquiries, send the review first and ask questions after. Owner: the Google Ads account has no balance, so either add funds and let a test reach about 100 clicks (about ₹7,600 at the average paid so far) or pause the campaign; 6 clicks say nothing about the landing page. Owner: the off-site kit in `SEO-STRATEGY.md` §20 (C3) and a business number (C6) are still open, and the 29 Nov baseline showed profiles, directories and map results holding page 1 for the city searches. To check with Sree's sign-in: Cloudflare AI Crawl Control and Security Events for OAI-SearchBot, ChatGPT-User and PerplexityBot. `public/assets/js/main.js` still names the field "Business email" in the fallback email it prepares when the Worker cannot be reached; change it with the next script release, which needs a new `ASSET_VERSION`. Not verified: any effect of the label on enquiries; at this volume it cannot be measured. Review dates stay: late January 2027 and end of March 2027.

### X52. Bot Fight Mode switched off: it was refusing Perplexity's readers (Cloudflare setting; PR #103, no release)
- **What:** (1) Cloudflare, Security > Settings > Bot traffic > Bot fight mode: on to off, for `sreejithdigital.com`. Nothing else was changed in Cloudflare. (2) `DEPLOYMENT.md` §3 and `SEO-STRATEGY.md` §9 now say that it stays off, and why. (3) The merge and live evidence for X51. No page, script or Worker change, so no release number.
- **Why:** X51 left open whether AI assistants can read the site; the one genuine enquiry so far arrived through ChatGPT. On 30 Dec 2026 Sree approved a read-only check at 13:36 UTC (19:06 IST: "Yes, sign in to Cloudflare in my browser and check the AI bot settings"), asked for the finding in plain language at 13:59 UTC, and approved the change at 14:01 UTC (19:31 IST: "ok" to "switch Bot Fight Mode off?").
- **Decision:** Switch it off, not work around it. Cloudflare's documentation (last updated 3 Aug 2026) says Bot Fight Mode cannot be bypassed or skipped with WAF custom rules or Page Rules, because it does not run on the Ruleset Engine; exceptions need the paid Super Bot Fight Mode. Cloudflare removed Perplexity from its verified bots in August 2025 (its blog post of 4 Aug 2025), so Bot Fight Mode treats PerplexityBot and Perplexity-User as unknown automation. The pages are public and static; the enquiry form keeps its own human check, honeypot, timing check and pitch filters; HTTP DDoS protection is always active. The alternative, not chosen and not tested: keep Bot Fight Mode on and add IP Access "Allow" entries for Perplexity's published addresses (21 for PerplexityBot and 10 for Perplexity-User on 30 Dec 2026); the same documentation says Bot Fight Mode does not trigger when an IP Access rule matches the request first.
- **When:** 30 Dec 2026. Read-only check from about 13:37 to 14:00 UTC. The switch: about 14:02 UTC, by Perplexity Computer in Sree's signed-in browser. X51 follow-up: PR #102 was squash-merged at 13:30:03 UTC as `d13d6d5` (GitHub shows Sree278; done by Perplexity Computer through the owner's signed-in CLI, on his instruction and under the release preference in `DEPLOYMENT.md`); Workers Builds succeeded at 13:32:13 UTC; the IndexNow run for `d13d6d5` finished at 13:45:25 UTC.
- **Where:** Cloudflare dashboard for the zone (Security > Settings; AI Crawl Control > Security; Security > Analytics > Events; Security rules; account Audit Logs). In the repo: `PROJECT-LOG.md`, `DEPLOYMENT.md` §3, `SEO-STRATEGY.md` §9.
- **How:** Everything was read in the dashboard first and nothing was saved until Sree approved. The "AI Crawler and Agent access policies" panel was opened and closed with Cancel. The switch was then clicked once; the settings page was reloaded to confirm it.
- **Evidence before the change:**
  - AI Crawl Control > Security, last 7 days, as allowed / unsuccessful: Googlebot 225 / 5, BingBot 126 / 4, ChatGPT-User 60 / 3, Baidu 44 / 0, Claude-User 32 / 2, GPTBot 21 / 4, PerplexityBot 0 / 16, Perplexity-User 0 / 12, OAI-SearchBot 0 / 4, ClaudeBot 0 / 3. No crawler had "Block" switched on. Part of every "unsuccessful" count is Perplexity Computer's own tests from the build sandbox, which named these bots (X51), and the Perplexity-User requests it caused by trying to read the site.
  - Security > Analytics > Events, last 24 hours: the 25 most recent events were all "Managed Challenge" by the service "Bot fight mode". Among them: `PerplexityBot/1.0` from three addresses in Perplexity's published list at 08:50, 10:04 and 13:08 UTC (for `/about/`, `/locations/chennai/tambaram/` and `/locations/chennai/`), and `Perplexity-User/1.0` from two published addresses at 13:01 and 13:28 UTC (for `/services/technical-seo/`). Fifteen of the 25 came from the build sandbox.
  - Settings: Bot fight mode on; AI Labyrinth off; Precursor "Monitor"; Browser integrity check on. AI Crawler and Agent access policies: Search, Training, Agents and the four personal agents all "Allow (do not block)"; Bot Preference Sync on. Security rules: 0 custom rules, 0 rate limiting rules.
  - Audit Logs: Bot Fight Mode was switched on from the dashboard on 6 Dec 2026 at 18:13:49 UTC (request `enable_js: true, fight_mode: true`). On 26 Dec at 11:53:39 UTC Bot Preference Sync was switched on, with `fight_mode` still true. Entry X13 of 6 Dec in this file recorded "Bot Fight Mode and AI Labyrinth off" from a check earlier that day; the switch-on at 18:13 UTC came after that check and was not recorded here.
- **Evidence after the change:** The settings page, reloaded, shows Bot fight mode off in both sections that list it; the other switches read as before (AI Labyrinth off, Browser integrity check on, Email Address Obfuscation on, Hotlink Protection on, Precursor "Monitor"). At 14:03:23 UTC from the build sandbox, plain curl and requests naming PerplexityBot, Perplexity-User and OAI-SearchBot each got 200 for `/services/technical-seo/`; at 13:28:32 UTC the same requests got 403 with `cf-mitigated: challenge`. Perplexity Computer's page reader then fetched the live page, uncached, and returned the current H1 "Technical SEO audits and implementation support"; at 13:28 UTC it had failed. The live `robots.txt` matched the build at 13:33 UTC, so Bot Preference Sync has not altered it.
- **X51 live evidence:** `version.txt` reported `2026-12-30.2` at 13:32:12 UTC. All 73 URLs returned 200 and matched the build at 13:33:37 UTC without a cache bypass (the home page still served the old label at 13:33:09 UTC and matched 14 seconds later). The label read "Email" on the six live pages spot-checked. An empty POST to `/api/enquiry` answered 422 `{"ok":false,"code":"invalid"}` at 13:33:50 UTC, so the Worker answers and validates; nothing was stored or sent.
- **Sign-in note:** The dashboard was already signed in when it was opened for the check. Audit Logs show a Google sign-in (SSO_LOGIN) at 13:04:46 UTC, when the sign-in page was open during the X51 evidence run. Perplexity Computer did not press the sign-in button and, by its session notes, stopped the browser at that page. Whether Google's automatic sign-in or Sree completed it: not verified.
- **Open:** Re-check AI Crawl Control in about a week: PerplexityBot and Perplexity-User should show allowed requests. Not verified: when PerplexityBot next fetches pages by itself, and whether Perplexity's index refreshes (on 30 Dec its search returned only the home page as it read on 1 Dec). OAI-SearchBot had no allowed request in the seven days and no genuine refused one was identified, so its access is not confirmed either way. The Audit Logs entry for this change had not appeared at about 14:06 UTC. With Bot Fight Mode off, watch the inbox for more form spam and Cloudflare's traffic for unwanted bots; if either becomes a problem, use the IP Access alternative under Decision instead of switching Bot Fight Mode back on alone. Owner items from X51 are unchanged.

### X53. Keep plan choices, simplify enquiries and connect service pages (PR #104, proposed release `2026-12-31.1`)

- **What** — All 47 enquiry forms accept domains and full web addresses, show inline errors and guard against double submission. Visitors returning with Back after a successful enquiry can send a new one. The six SEO and Google Ads plans carry through to Contact, the owner email and the existing lead sheet column. The comparison and text summary cover all nine services. Visible fees and structured offers share the published prices. The shorter header retains the full Locations menu. Home and nine city pages link to relevant services.
- **Why** — The browser could reject a bare domain, Contact lost the chosen plan and the comparison omitted Monthly SEO. Review also found that the cached form stayed disabled after confirmation and that the first draft removed direct header links to the two Kerala digital marketer pages. Sree approved the Kerala menu on 24 Dec in PR #91.
- **When** — 31 Dec 2026. Initial checks at 05:02 UTC. Follow-up at 07:26 UTC after merging main at `0096444` into the PR branch. The proposed release remains `2026-12-31.1`. PR #104 is pending owner review.
- **Where** — `scripts/generate_site.py`, generated files in `public/`, `public/assets/js/main.js`, `public/assets/css/styles.css`, `worker/index.js`, `tests/measurement.test.mjs` and `tests/enquiry-pages.test.mjs`.
- **How** — The browser and Worker normalise web addresses. A recognised plan link selects an editable service and budget. A conflicting choice clears the plan. Consent is still required. The form stays locked through successful navigation. A persisted `pageshow` after that success clears the sending state and status and re-enables the button. The Locations menu uses the existing city data and links. The merge retained the spam rules from PR #105 unchanged. X54 records that work separately.
- **Evidence** — Both regression tests failed on the original PR branch after the main merge and passed after the fixes. `python scripts/generate_site.py`, both `node --check` commands and `node --test tests/*.test.mjs` passed locally (43 tests). The 23 Locations links, labels, grouping and current-page attributes match main on all 70 HTML pages. Each header has 40 links, down from 60, including both Calicut and Kochi digital marketer pages. The 68 sitemap URLs, page titles, descriptions, H1s and canonicals are unchanged. From home, 55 pages take one link and 12 take two. No unresolved internal links or fragments were found.
- **Browser checks** — In local Chrome at 390 and 1366 px, Back restored a cached form with `pageshow.persisted` true, an enabled button and a clear status. Each of two double submissions sent one local request with a distinct reference. All six plan choices, consent, errors and confirmation passed at both widths. Both menus, keyboard focus, page width and both digital marketer links passed at 320, 390, 768, 1080 and 1366 px. Simulated delivery only. No production enquiry or email was sent.
- **Open** — Owner merge and production checks. Confirm `/version.txt`, the home, hire, Contact and service pages, `/sitemap.xml` and `/llms.txt` after deployment. Confirm delivery and the chosen plan on the next consented enquiry. Review genuine crawler requests after a week and compare qualified enquiries and form completion over the next 28 days against the prior period. Search indexing, AI citations and lead volume are unverified.

### X54. Spam filter: buyers who name a plan, a proposal, backlinks or a price list get through (Worker change; PR #105, no release number)
- **What:** Three of the pitch rules in `worker/index.js` ("offers SEO packages", "offers links or guest posts", "offers a price list") are now skipped when the message asks for one of those things. New `buyerAsks()`: a request ("I would like", "please send", "looking for", "how much is", "do you offer") must be in the same sentence as the plan, proposal, backlinks or price list, and nothing in the message may read as an offer ("our SEO plans", "we offer", "I can send you", "are you interested", "do you need"). All other rules, scores, block limits, the human check, the honeypot and the timing check are unchanged.
- **Why:** On 31 Dec Sree asked whether the site is ready for AI agents. A test of the filter on a copy of the Worker showed that buyers using the site's own words were treated as sellers: "I would like the Growth SEO plan at Rs 10,000 per month" was marked "[Possible spam]" and not counted as a lead, and a request for "backlinks services" and "an SEO proposal" without a completed human check was blocked while the sender saw the thank-you page. Sree then asked for the fix (07:09 UTC: "can you fix this ? you can make chat gpt work if needed").
- **Decision:** A narrow exception, not lower scores or a higher block limit, because those would also let the pitches through. Any sign of selling wins over any sign of asking.
- **When:** 31 Dec 2026, about 07:09 to 07:15 UTC. Not released.
- **Where:** `worker/index.js`, `tests/measurement.test.mjs`, `DEPLOYMENT.md` (Contact-form spam protection), this file. X53 is the entry in PR #104, which was open at the same time; that PR does not change the filter.
- **How:** Tests first: 18 buyer messages must be leads and 19 seller messages must not, each with the human check off and with it missing. On the old rules, with the human check missing, 15 of the 18 buyers were marked, 1 was blocked and 2 passed; now all 18 pass and all 19 sellers are still marked. A first version of the fix passed the first examples but let 6 of 9 newly written pitches through ("Do you need an SEO package? Please share your budget."), so the request was tied to the same sentence. A first pattern for "Rs." could be made very slow by a crafted message; "Rs." is now handled before matching, and crafted 6,000-character messages take under 1 ms.
- **Evidence:** `node --check worker/index.js` and `node --test tests/*.test.mjs`: 34 of 34 passed. In a trial merge with PR #104, 41 of 41 passed; only this log file conflicts. The earlier tests with the real pitches the site received still pass. The blocked list in Cloudflare (`spam:` in `CONTACT_KV`, read at about 07:10 UTC) held one item, our own test of 12 Dec, so no genuine enquiry was found blocked in the last 30 days.
- **Open:** Owner merge. The example messages were written for the test, not taken from real buyers. Wording outside them can still be misjudged in either direction: a marked buyer still reaches the inbox, and a pitch worded as a request would be counted as a lead. No live enquiry was sent.

### X55. Kerala guide links to the Kerala service page, and the first AI-answer baseline (PR #106, release 2026-12-31.2)
- **What:** The closing paragraph of `/resources/choose-seo-expert-kerala/` now links to `/locations/kerala/` ("SEO freelancer in Kerala") before the Thrissur, Kochi and Calicut pages. No title, description, H1 or other page wording changed. The first check of what AI assistants answer when a buyer looks for an SEO freelancer is also recorded here.
- **Why:** Sree asked for work that helps the site outrank competitors and bring enquiries, using Perplexity and ChatGPT on Sree's computer where useful. The 29 Dec structure check found that the Kerala guide did not link to the Kerala service page, so a reader ready to hire had no direct route to fees and scope for the state. The only genuine website enquiry so far (23 Dec) was tagged chatgpt.com, and nobody had yet checked what the assistants say.
- **Decision:** The link text keeps the keyword split of X35 ("SEO freelancer in Kerala", not "SEO expert in Kerala"). No further rewording before the late January 2027 review, so that the X49 and X50 changes can be measured.
- **When:** 31 Dec 2026. Assistants asked between 07:23 and 07:39 UTC. Page change prepared and checked by 07:42 UTC. Not released.
- **Where:** `scripts/generate_site.py` (`RESOURCE_HIRE_LINKS`, `SITE_VERSION`), generated `public/resources/choose-seo-expert-kerala/index.html`, `public/contact/index.html`, `public/free-seo-review/index.html`, `public/version.txt`, this file. Perplexity and ChatGPT desktop apps.
- **How:** Private or temporary chats without personalisation, one run per question, no mention of the site in the 11 neutral questions. Two further questions named the site: a side-by-side for a Chennai buyer with ₹10,000 a month (ChatGPT) and why a Chennai shortlist left the site out (Perplexity).
- **Evidence, neutral questions:** Named in 4 of 11. Perplexity 3 of 7: Kerala with prices, best in Kerala, and Thrissur; not Chennai (best), Chennai prices, India or Calicut. ChatGPT 1 of 4: Chennai, third of seven, described as best for transparent pricing; not Kerala (asked twice) or Thrissur. Where the site was missing, the names given often carried star ratings, some from as few as 3 to 10 reviews. Perplexity credited Google; ChatGPT did not say where its ratings came from.
- **Evidence, questions naming the site:** ChatGPT would contact the site first at that budget, with five doubts: one detailed case study, rankings shown without enquiry or revenue results, ₹10,000 buying up to 10 hours, no shown Google Maps success, and who makes the website changes. Perplexity opened the Chennai page and said it had found no outside evidence, while noting that it had not searched for the site by name elsewhere; it asked for a verified Google listing with client reviews, a rated marketplace or directory profile, a LinkedIn work history or a third-party mention.
- **Evidence, page change:** `python3 scripts/generate_site.py` produced 68 indexable pages; only the release number changed on Contact and Free SEO review. `node --test tests/*.test.mjs`: 43 of 43 passed.
- **X53 and X54 live evidence:** PR #105 was squash-merged at 07:19:55 UTC on 31 Dec (`0096444`) and Workers Builds succeeded at 07:20:48. PR #104 was squash-merged at 07:35:56 UTC (`0312d2d`) and Workers Builds succeeded at 07:37:28. Both were merged by Claude through GitHub after Sree chose "Publish it now" on a card for each. Checked live just after 07:37 UTC by the session that made those releases: all 68 sitemap pages answered 200, each header had the 23 Locations links, `version.txt` showed `2026-12-31.1`, `main.js` matched the build, the live Worker held the X54 filter, the plan field and the web address check, and `/contact/?plan=seo-growth` arrived with SEO Growth selected and accepted a domain without https. Sree accepted that the Industries menu leaves the header.
- **Open:** Owner merge, then a live check of the link. AI answers change from run to run, so 4 of 11 is a starting point, not a ranking; Gemini and Google's AI Overviews were not tested, and the claims assistants made about other providers were not verified. No live enquiry was sent after the X53 and X54 releases, so real email delivery is not verified. Whether the link moves the Kerala page is unknown until Search Console shows it.

### X56. First counted study of published SEO prices in Kerala, with a quote checker (PR #107, release 2026-12-31.3)
- **What:** New guide at `/resources/seo-cost-kerala/`, "SEO Cost in Kerala: 94 Published Prices, Compared". It counts the monthly SEO prices that 35 Kerala providers publish on their own websites, and lets a reader type a quote to see where it sits. It has a downloadable price table, a comparison with India, the counting rules and the free review form. The Kerala, Thrissur, Calicut and Kochi pages, the hire page, the Kerala guide and the India cost guide link to it, and `llms.txt` lists it. This entry also records the X55 live check.
- **Why:** Sree asked on 31 Dec for strategic SEO work to outrank competitors and get leads, not small fixes. In Search Console for 1 to 30 December the site had 8 clicks, and nearly all buyer searches stood at positions 70 to 100, so better wording alone is unlikely to be enough. The likely gap (an estimate) is trust: a young site with few links and mentions and no reviews. In the X55 baseline the site was named mostly where published prices decided the answer. Original figures give other sites a reason to link and give assistants something to quote.
- **Decision:** Kerala and not India, because two counted India surveys already exist and no counted Kerala study was found in the searches made. Provider names are not published; the page says so and invites corrections. Sree's own prices are left out of every figure and shown separately with that reason. The figures may be reused with credit and a link (CC BY 4.0). The title says "SEO cost in Kerala", which keeps the X35 keyword split. No existing title, description or H1 changed.
- **When:** 31 Dec 2026. Prices collected and checked by 08:00 UTC. Not released.
- **Where:** `scripts/generate_site.py`, `public/assets/data/kerala-seo-prices-2026-12.csv` (the only source for the figures on the page), `public/assets/js/quote-check.js`, `public/assets/css/styles.css`, `tests/kerala-prices.test.mjs`, `tests/enquiry-pages.test.mjs`, generated `public/`, this file. The version with provider names and source links is in the private project files, not in this public repository.
- **How:** Providers were found by web search. Each price was read by AI software and then matched against the text of its page. Counted: a monthly price in rupees for SEO on the provider's own site. Left out: market estimates, plans sold only as a bundle with social media, one-off audits, dollar prices, providers based outside Kerala, and one page whose copy dated from November 2025. Some pages were read from saved copies, the oldest from April 2026. A range counts at its low end; one two-month price is halved; one per-keyword price is multiplied by its five-keyword minimum. The generator computes every figure on the page from the CSV. The quote checker runs in the browser and sends and stores nothing.
- **Evidence, figures:** Cheapest plan: median ₹10,000, middle half ₹7,250 to ₹15,000, range ₹2,000 to ₹26,000. All 94 plans: median ₹15,000. Per keyword: median ₹1,000 across 54 plans from 21 providers. India comparison: N&D Co., 369 companies, ₹12,000 and ₹20,000, re-read on 31 Dec and used under its CC BY 4.0 licence. Without the off-page-only provider and the per-keyword provider the Kerala medians are ₹10,000 and ₹15,500.
- **Evidence, build:** generator run, 69 indexable pages (68 before); `node --test tests/*.test.mjs` 48 of 48; `node --check` on the new script. `scripts/check_site_regression.py` against main's build reports FAIL on 12 intended items: the new page, new links on eight pages, `/resources/` up 6.4% in words, the sitemap, and Kerala city inlinks 67 to 68. In Chromium at 390 and 1366 px: no sideways scroll, no console errors, the checker shows its error and its result, and the address does not change when it is used.
- **X55 live evidence:** PR #106 was squash-merged at 07:47:38 UTC on 31 Dec (`91b9492`) by Claude through GitHub after Sree chose "Publish it now" on a card. Workers Builds succeeded at 07:48:24. Fetched live just after: `version.txt` showed `2026-12-31.2`, the Kerala guide showed the new link to `/locations/kerala/`, and that page loaded with its fees.
- **Open:** Owner approval, then a live check. The count is not every provider in Kerala, and those who quote only on request may charge more or less. Not verified: rankings, indexing, links or enquiries from the page. The page needs sharing to earn links; nothing has been posted or sent to anyone. The `previews` setting still makes the pull request build check fail.

### X57. One set of rules for Claude, ChatGPT and Perplexity (PR #108, no release)
- **What:** New section "Working as one team" in `AGENTS.md`: a table of who leads and who checks each kind of job, four steps before starting, one handover note, and limits for every tool. The same rules, shortened, are now the instructions of a ChatGPT project and a new Perplexity project on the owner's computer. This entry also records the X56 live check.
- **Why:** Sree asked on 31 Dec for the work between the three desktop apps to be organised. The three already share this repository but had no rule for claiming a job. One result is open now: PR #84 (23 Dec) and PR #92 (24 Dec) build the same feature, confirming an enquirer's email, in two different ways. Neither is merged, and both now conflict with `main`. Site pull requests also tend to clash with each other, because each one regenerates the pages and adds to this log.
- **Decision:** `AGENTS.md` is the only rulebook. Codex and Perplexity Computer both read that file when they work in a repository folder, and Claude reads it through `CLAUDE.md`. An open pull request is the claim, so there is no separate job list to keep up to date. No coordinating agents were made: one session at a time can control the owner's screen, and each agent adds cost. Approval rules are unchanged.
- **When:** 31 Dec 2026, 08:34 to 08:41 UTC; approved at 08:40 UTC.
- **Where:** `AGENTS.md`, this file; project instructions in the ChatGPT and Perplexity desktop apps. No page, Worker or setting of the website changed.
- **How:** Read the open pull requests, branches, `AGENTS.md`, `DEPLOYMENT.md` and both apps' project settings (ChatGPT's instructions were empty; Perplexity had no project). Checked the instruction-file documentation of [Codex](https://developers.openai.com/codex/guides/agents-md) and [Perplexity Computer](https://github.com/perplexityai/perplexity/blob/main/docs/extend/instruction-files.md).
- **Evidence, one job passed through all three:** Question: should a visitor confirm their email before an enquiry reaches the owner? Perplexity (Deep Research, about 20 seconds) advised leaving the form as it is and ended with the handover note. ChatGPT, given that note, agreed that the evidence is indirect and proposed asking for the website, the purpose and a sales-pitch label instead. Claude opened the two measured sources: [Mailchimp, 2017](https://mailchimp.com/resources/why-single-opt-in-and-an-update-for-our-eu-customers/) (61% start but do not finish confirming a newsletter sign-up) and [ConversionTeam, 2026](https://www.conversionteam.com/case-studies/saas-audio-streaming-ab-testing-program) (27% left at one company's email check). Claude also found in `scripts/generate_site.py` and `worker/index.js` that the form already asks for the website, service and budget and already marks likely pitches. Advice to the owner: keep the form as it is.
- **X56 live evidence:** PR #107 was squash-merged at 08:23:08 UTC on 31 Dec (`695c9df`) by Claude through GitHub after Sree chose "Publish it now" on a card. Workers Builds succeeded at 08:23:59, and the IndexNow run for that commit finished successfully. Checked live just after: `version.txt` showed `2026-12-31.3`; the new page, the CSV and the sitemap entry loaded; the Kerala, Thrissur, hire and India cost pages linked to it; and the quote checker gave the right result for ₹18,000 and 10 keywords. Not fetched separately: the links on the Calicut and Kochi pages and `llms.txt`.
- **Owner decision:** At 08:40 UTC on 31 Dec Sree chose "Rules on, close both builds" on a card. The enquiry form keeps its human check and spam marking and gets no code step. PR #84 and PR #92 are closed unmerged; their branches stay, so either can be reopened.
- **Open:** Not tested: ChatGPT or Perplexity following the pull request rules on a website change. No study of a low-traffic service website was found, so the enquiry advice rests on indirect evidence.

### X58. Tamil Nadu city pages in the menu and footer, and a real change date per page in the sitemap (release 2027-01-02.1)
- **What:** (1) The Locations menu lists Coimbatore, Madurai, Salem and Trichy under Tamil Nadu, and the footer has a "Tamil Nadu SEO guides" row under the Kerala one. (2) `sitemap.xml` gives every page its own `lastmod` date. (3) On desktop the Locations panel is 540 px wide instead of 420 px, so the longer menu still fits a 900 px high screen. No page copy, title, address or form changed.
- **Why:** Sree asked on 29 Dec whether the site structure, hierarchy and sitemaps are good. The check found that each of these four pages was linked from six pages, while every Kerala city page was linked from every page; a live check that day had the Trichy page 3rd for "seo freelancer in trichy". The sitemap had no dates.
- **Decision:** An earlier entry removed shared sitemap dates because a date must be accurate for its page. This keeps that rule: a date moves only when the page's own title, description or main text changes, not when the menu, footer, forms or assets change. Two other fixes from the same check needed no work, because X49, X50 and X55 had already linked the guides to the selling pages and extended the AI search page. An image, video or news sitemap was not added: the site has 69 pages and publishes no video or news.
- **When:** 2 Jan 2027. Prepared after the coordinating Claude session passed on a go-ahead to prepare only. Sree has not approved the release. Not released.
- **Where:** `scripts/generate_site.py` (`render_locations_menu`, `render_footer`, `state_city_link_list`, `page_fingerprint`, `update_page_dates`, `write_sitemap`), new `scripts/page_dates.json`, `public/assets/css/styles.css`, `tests/enquiry-pages.test.mjs`, regenerated `public/`, this file.
- **How:** `page_dates.json` holds a date and a short hash of the text for each page. The starting dates were read from the history of `main`: the day (IST) of the commit that last changed each page's text. The generator compares the hash on each run and uses the release date when it differs. Commit `page_dates.json` with the pages.
- **Evidence:** generator run twice with identical output; 69 indexable pages (unchanged). Dates: 27 Nov 1 page, 12 Dec 1, 26 Dec 4, 30 Dec 13, 31 Dec 50; many of the 31 Dec dates come from small copy or button label changes in X53. `node --test tests/*.test.mjs`: 49 of 49, after the approved menu list in one test gained the four cities and a new test for the dates was added. No broken internal links; the four pages are linked from all 71 HTML files. `scripts/check_site_regression.py` against main's build reports FAIL on intended items only: the new footer heading on 71 routes, new links on 68 and the sitemap; main copy 0% changed. In Chromium at 390, 1080 and 1280 px: no sideways scroll, no script errors, 44 px tap targets on the phone; the panel scrolls inside itself on screens shorter than about 900 px.
- **Google index, 2 Jan 2027 (URL Inspection):** Velachery, OMR, Porur, Anna Nagar, Ambattur and the Kochi digital marketer page are now indexed. `/services/ai-search-optimization/` is not ("URL is unknown to Google"), although indexing was requested on 30 Dec (X50).
- **Open:** Owner approval, then a live check of the menu, footer and sitemap. Re-check the AI search page in mid January before doing anything more to it; do not repeat the request now. Not verified: any effect on rankings or enquiries.
