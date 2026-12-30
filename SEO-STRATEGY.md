# SEO Growth Strategy — sreejithdigital.com (v2, 27 Nov 2026)

The single strategy document for this site. It replaces v1 (26 Nov 2026). Day-by-day changes are recorded in [`PROJECT-LOG.md`](PROJECT-LOG.md). The live measurement tracker is linked in the project log.

## 1. Positioning

**Who:** Sreejith, senior SEO consultant. Originally from Kerala, based in Chennai (south Chennai, GST Road), working with businesses across India.

**Promise:** SEO that produces enquiries, shown with **dated, verifiable results — including the misses** — instead of ranking promises.

**Proof engine:** the Mindtech Solutions case study (MEP contractor): from brand-only visibility (Aug 2026) to page 1 for five commercial terms (6 Nov 2026) and a national Google AI Overview citation (25 Nov 2026).

**Why this wins:** Chennai and Kerala SERPs are dominated by solo consultants with "No.1/Best" claims, self-answering FAQs and little verifiable proof (research, 27 Nov 2026). Few combine named, dated case studies, a clean person entity, honest AI-search advice and a working conversion path. That combination is the gap.

## 2. How to make Google "love" this site

Google rewards pages that are the most useful, trustworthy answer for a search. For a consultant site that means:

| Lever | What it means here | Status |
| --- | --- | --- |
| Helpful, people-first content | Every page answers a real buyer question; no page exists only to rank | Done for all 40 URLs; keep the rule for new pages |
| Experience (E-E-A-T) | First-hand work shown with dates, method and misses | Case study live; second case study by M5 |
| Clear entity | One person, one name, one description everywhere; Person + ProfessionalService schema | Schema live; LinkedIn and directories pending (owner) |
| Technical health | Crawlable static HTML, clean URLs, canonical host, fast pages | Done; verify CWV after launch |
| No spam patterns | No doorway city pages, no boilerplate keyword stuffing, no link schemes, no fake reviews | Fixed 27 Nov 2026 (section 3) |
| Earned trust signals | Reviews, directory profiles, mentions, links | Starts in M2 |
| Conversion + measurement | Working form, consent-based analytics, lead events | Built; needs owner configuration (M1) |

## 3. Doorway and spam fixes (27 Nov 2026)

| Problem | Evidence | Fix shipped |
| --- | --- | --- |
| Doorway city pages | 7 city pages shared one template; after removing city names they were **81–87% identical** | 5 project-based pages with unique local context, honest work status, city-specific FAQs → **41–56% similar**, and the overlap left is navigation and shared components |
| Cities with no substance | Mumbai, Pune: no clients, no local insight | 301 → `/locations/` |
| Thin Kochi page | One city, generic copy | Became one Kerala page (Kochi, Thiruvananthapuram, Kozhikode, Thrissur); 301 from `/locations/kochi/` |
| Boilerplate keyword stuffing | "SEO Expert & Consultant \| …" forced into every title, H1, meta, schema and first sentence — including Privacy and Terms | Removed. Every page has a unique, intent-matched title and a natural H1 |
| Home competing with city page | Home and Chennai page targeted the same intent | Home targets India; Chennai page owns Chennai |
| Unverifiable claims | — | Rule: every result has a date and method; misses are published |
| Self-serving review markup | — | None used; reviews will be quoted in HTML only |

**The city-name test (applies to this site and client sites):** swap the city name for another city. If the page is still true, it is a doorway page and does not go live. If the swap makes sentences false, it is a real city page.

## 4. Location policy — project-based targets

| Market | Page | Basis | Status label |
| --- | --- | --- | --- |
| Bengaluru | `/locations/bengaluru/` | Client #1, #3, #5, #8 (6 Nov 2026) | Client results |
| Delhi NCR | `/locations/delhi-ncr/` | Client #4 with one regional page | Client results |
| Hyderabad | `/locations/hyderabad/` | Active client page, not page 1 yet | In progress |
| Chennai | `/locations/chennai/` | Home base | Home base |
| Kerala | `/locations/kerala/` | Home state; NRI/visitor demand insight | Home state |
| Tamil Nadu | `/locations/tamil-nadu/` | Chennai home base in the same state; brief-supplied "SEO company" demand | Same state |

| Kerala cities (8) | `/locations/kerala/<city>/` — Kochi, Trivandrum, Calicut, Thrissur, Malappuram, Kannur, Kollam, Palakkad | Owner decision 27 Nov 2026; autocomplete demand gate | Home state — no local client result yet, said on each page |
| Tamil Nadu cities (3) | `/locations/tamil-nadu/<city>/` — Coimbatore, Madurai, Salem | Brief 27 Nov 2026; logged-out Google India page-1 snapshots, verified local facts and city-name gate | Same state — no local office, no local client result and no Tamil-language consulting claimed on each page |

| Chennai areas (6) | `/locations/chennai/<area>/` — Tambaram, Velachery, OMR, Porur, Anna Nagar, Ambattur | Owner request 29 Dec 2026; some demand signal plus a different type of buyer in each | Home city — no area office and no area client result, said on each page |
| Digital marketer (2) | `/locations/kerala/calicut/digital-marketer/`, `/locations/kerala/kochi/digital-marketer/` | "freelance digital marketer in kochi" 880 a month (Semrush India, 29 Dec 2026) | Home state — search work only, no social media, no local office |

**Changed 27 Nov 2026 (owner):** the proof gate is dropped, as it was for Mindtech on 15 Nov. What stays: the city-name test, honesty (no fake office, no borrowed results) and a **demand gate** — Google India autocomplete shows "seo expert in <city>" as a popular suggestion, or Keyword Planner shows 100+ searches a month. Towns get a page only on the same gate.

**Previously: add a new city only when** it has (1) real work or real local knowledge, (2) a local fact that is not the city name, (3) an honest line about where work was done, and (4) distinct demand in Search Console. Candidates: Coimbatore, Kochi (own page once Kerala has a Kochi client), Mumbai.

## 5. Site architecture

```text
/                                   National: "SEO expert in India" + proof + CTA
/about/                             Person entity home (ProfilePage → Person "Sreejith")
/case-studies/                      Work and results hub (+ work history)
  /case-studies/mindtech-solutions-mep-seo/
/services/  (9)                     seo-consulting, technical-seo, local-seo, ai-search-optimization,
                                    seo-services, content-strategy, analytics-reporting,
                                    google-ads-management, website-design
/industries/ (5)                    construction-mep-contractors (proven), b2b-saas,
                                    professional-services, ecommerce, local-multi-location
/locations/ (5)                     bengaluru, delhi-ncr, hyderabad, chennai, kerala
/resources/ (9)                     incl. location-pages-without-doorway-risk (new)
/free-seo-review/                   Lead magnet + form
/contact/                           General enquiry form (ContactPage)
/thank-you/                         noindex; conversion page (generate_lead)
/privacy/  /terms/
```

**Internal linking model**
- Home → case study, 6 services, 5 locations, 5 industries, 3 guides, free review.
- Every service page → answer block, evidence (case study), guides and sector pages where one fits (`SERVICE_GUIDES`), 3 related services chosen for that page (`SERVICE_RELATED`), free review.
- The five main service pages (consulting, technical, local, AI search, SEO services) also carry prose sections (`sections`) after the cards, with in-text links to the page a reader needs next (30 Dec 2026, X50). Outside links are allowed only to the document a statement rests on: Google, OpenAI or Perplexity documentation, or a named study. No link lists.
- Every location page → status aside, case study, 3 services + 1 industry, the other 4 locations.
- Every guide → 3 related services, 3 related guides, author (About) and the home page in the byline ("freelance SEO expert in India").
- No orphan pages; breadcrumbs everywhere; descriptive anchors only.
- Home page phrase (30 Dec 2026, X49): "freelance SEO expert in India" links to `/` from the guide bylines and from the hire page, About, the locations hub and the case study. The home page does not link that phrase, or "freelance SEO consultant", to another page.

**Structured data:** one `@graph` per page — ProfessionalService (`/#business`, founder → Person), Person (`/about/#person`), WebSite, WebPage/ProfilePage/CollectionPage/ContactPage, BreadcrumbList, plus Service, FAQPage (visible FAQs only), TechArticle/Article where relevant. No self-serving Review/AggregateRating.

## 6. Keyword → URL map (data-backed, 27 Nov 2026)

Sources: Google Keyword Planner (India, Nov 2025–Oct 2026, ranges), Google and Bing autosuggest (en-IN), Google Trends (India, 12 months), Ahrefs free keyword generator (difficulty, volume band), AnswerThePublic and LSIGraph (free tiers). KD = Ahrefs difficulty band; "—" = not shown free.

| Page | Primary keyword (volume, KD) | Secondary keywords | Notes |
| --- | --- | --- | --- |
| `/` | seo expert in india (1k–10k) | seo services india (1k–10k) · seo consultant india (100–1k) · freelance seo expert india (10–100) | Bing en-IN ranks "seo expert in india" first; Trends +50% |
| `/locations/kerala/` | seo consultant in kerala | seo services for small businesses in kerala · seo expert in kerala | Small-business consulting offer. Track “seo expert in Kerala” as the broader ranking benchmark. |
| `/locations/kerala/kochi/` | seo expert in kochi (100–1k; Easy) | seo services / company / agency in kochi (100–1k each) · seo expert in ernakulam (10–100) | |
| `/locations/kerala/calicut/` | seo expert in calicut (100–1k; +900% 3-month) | seo company in calicut (100–1k) · seo expert in kozhikode (—) | |
| `/locations/kerala/calicut/digital-marketer/` | digital marketer in calicut (volume not yet checked; competitor's page gets about 1,197 visits a month, Ubersuggest, 23 Dec 2026) | digital marketing expert in calicut · digital marketer in kozhikode | Hiring-intent page; the row above keeps "seo expert". Do not use "SEO expert" in this page's title or H1 |
| `/locations/kerala/thrissur/` | seo expert in thrissur (100–1k; +900% 3-month) | — | Home town |
| `/locations/kerala/trivandrum/` | seo company in trivandrum (100–1k) | seo expert in trivandrum (10–100) | The "company" phrasing has more volume here |
| `/locations/kerala/{malappuram,kannur,palakkad}/` | seo expert in <city> (100–1k each) | — | |
| `/locations/kerala/kollam/` | seo expert in kollam (no Keyword Planner data; popular autosuggest) | — | Merge into the Kerala hub if it has no impressions after 90 days |
| `/locations/tamil-nadu/` | seo expert in tamil nadu / seo company in tamil nadu | seo services in tamil nadu · Chennai home-base link | State hub; links Chennai without moving its URL |
| `/locations/tamil-nadu/coimbatore/` | seo expert in coimbatore (brief-supplied Keyword Planner 100–1k, +900% 3-month) | seo company in coimbatore · seo services in coimbatore | Popular autosuggestions; textile, pump, IT park and hospital sectors |
| `/locations/tamil-nadu/madurai/` | seo company in madurai | seo services in madurai | Popular autosuggestion; §17 lists no Keyword Planner data for "seo expert in madurai" |
| `/locations/tamil-nadu/salem/` | seo company in salem / seo services in salem | seo expert in salem | Popular autosuggestions; steel, sago, handloom, mango and transport sectors |
| `/locations/chennai/` | seo expert in chennai (100–1k) | seo company in chennai (1k–10k) · seo services in chennai (100–1k; Easy) | Chennai tops Google autosuggest for both "seo services in" and "seo company in". Home base: a Google Business Profile is possible here |
| `/locations/bengaluru/` | seo expert in bangalore (100–1k; top bid ₹292) | seo company in bangalore (1k–10k) | |
| `/locations/hyderabad/` | seo expert in hyderabad (100–1k) | seo company in hyderabad (1k–10k) | Not in Google autosuggest |
| `/locations/delhi-ncr/` | seo expert in delhi (1k–10k; Trends +70%) | seo expert in noida / gurgaon (100–1k each) | |
| `/services/ai-search-optimization/` | ai seo expert (100–1k; Trends rising +60%) | ai seo expert in kerala (<100) | |
| `/resources/seo-cost-india/` | how much does seo cost in india (popular autosuggest) | seo cost for small business per month | PAA "How much does it cost to hire an SEO expert?" on every Kerala SERP |
| `/industries/ecommerce/` | ecommerce seo expert in kerala (<100) | — | LSIGraph AI prompt |
| `/industries/construction-mep-contractors/` | seo for mep contractors (L) | hvac contractor seo | Proof-backed quick win |

**Not targeted:** training intent ("seo expert course", "kaise bane", salary, interview questions — YouTube autosuggest) and "top 10 / no 1 seo expert" lists (self-ranking).

**Authority gap (Ahrefs free backlink checker, 27 Nov 2026):** nikhilsoman.in DR 55, 835 linking sites · jijojosephseo.in DR 32, 588 · digitalcommunicator.in DR 18, 285 · sreeharisk.in DR 0, 3 linking sites — yet it ranks #2 for "seo expert in kochi", with a Kochi Google Business Profile and 14 reviews · sreejithdigital.com DR 0, 0. Links aren't the only lever at this level; relevance, local proof and profiles carry the low-DR winners.

**South rollout shipped 27 Nov 2026:** Tamil Nadu hub plus Coimbatore, Madurai and Salem are live in the generator. The hub keeps Chennai at `/locations/chennai/`; each city has four verified sectors, two search-behaviour paragraphs, ten localities, five FAQs and three dated logged-out Google India page-1 observations. Trichy, Tirunelveli, Nagercoil, Mysuru, Mangaluru, Vizag and Vijayawada remain gated on demand and distinct local substance.

## 7. Conversion strategy

1. **One primary offer everywhere:** "Get a free SEO review" (header button, hero, every CTA band, sticky button on phones). Secondary: "See the case study".
2. **Proof before the ask:** dated rankings card in the home hero; evidence blocks on service, industry and location pages.
3. **Short, qualifying form:** name, email, website, service, monthly budget band, message (optional on the review form), DPDP consent. Honeypot + timing check against bots. The email label reads "Email" since 30 Dec 2026 (it read "Business email" before): the Worker has always accepted any provider, and the first genuine enquiry came from a Gmail address (log X51).
4. **Form never loses a lead:** posts to the Worker (`/api/enquiry` → email via Cloudflare Email Routing). If that is not configured or fails, it opens the visitor's email app with the enquiry and a reference pre-filled.
5. **Thank-you page with reference** (`/thank-you/?ref=SD-…`), noindex, fires `generate_lead` once per enquiry (only with analytics consent).
6. **Trust:** no guarantees, misses published, reply-time expectation ("usually within one business day"), privacy policy written for DPDP.
7. **Privacy preference respected:** no personal phone number. Optional later: a WhatsApp Business link on a separate business number.
8. **Events to track:** `form_start`, `generate_lead` (key event), outbound case-study clicks (optional).

## 8. Entity, E-E-A-T and off-page plan

**Entity (M1–M2)**
- Same name, photo, headline and one-line bio on the site, LinkedIn, Clutch, GoodFirms and author bios: "Sreejith — SEO consultant, Chennai".
- Add verified profile URLs to `OWNER_PROFILES` (feeds `sameAs`), a headshot to `OWNER_PHOTO`, and confirmed roles to `EXPERIENCE` in `scripts/generate_site.py`.
- Google Business Profile **only if** you meet Chennai clients in person (Google requires in-person contact). Then: service-area business, address hidden, business-only number, service areas within the Chennai region. If remote-only, skip it.

**Links and mentions that work for a solo consultant (M2 onward)**
- Directories with reviews: Clutch, GoodFirms, DesignRush (free), Sulekha, Justdial, LinkedIn company page.
- Journalist requests: Featured (free tier), Qwoted (free tier), #JournoRequest — 3 pitches a week.
- Client credit links with permission (brand anchor, e.g. the existing "Site by Sreejith" footer credit on mindtechsolutions.co.in).
- Original data asset (M4): e.g. "Core Web Vitals and schema on 50 Chennai SMB websites".
- Talks and posts with Chennai and Kerala business and startup communities; contractor trade media.

**Never:** PBNs, paid guest-post packages, link exchanges, expired-domain redirects, AI-spun guest posts, self-ranking "Top 10 SEO experts" lists, incentivised reviews.

## 9. AEO / GEO (AI search) plan

- Google's guidance (guide last updated 2 Dec 2026, read 30 Dec 2026): optimising for AI features is still SEO. No special files, markup, "chunking" or rewriting for AI is needed; Search ignores llms.txt; seeking inauthentic mentions is discouraged. A page must be indexed and able to show with a snippet, and the site must be included under Settings > Search generative AI in Search Console (this property: "Include", the default, read 30 Dec 2026). Effort goes to entity clarity, answer-first content written for readers and genuine third-party corroboration.
- Answer blocks (40–60 words) open every service page; FAQs are visible and marked up. The word count is a house rule for readers; public copy does not present it as an AI requirement (X50).
- Measurement in Search Console: the Generative AI performance report (clicks and impressions from AI Overviews and AI Mode; hidden until a property has enough impressions) and the Insights query-group card (rolling out gradually since 1 Dec 2026). Whether this property shows either yet: not checked.
- Crawl access: allow Googlebot, Bingbot, OAI-SearchBot, PerplexityBot; check Cloudflare AI Crawl Control (owner, M1). Checked 30 Dec 2026: the AI policies all read "Allow", but Bot Fight Mode had challenged PerplexityBot and Perplexity-User since 6 Dec; it was switched off the same day and stays off (X52).
- Get into the sources AI cites: third-party listicles, directories, review profiles.
- Baseline and monthly re-run of 15 fixed prompts in ChatGPT, Perplexity, Gemini, Copilot and Google AI Mode (logged in the tracker).
- llms.txt: optional, no measurable effect in current evidence (SE Ranking, nearly 300,000 domains: no link between the file and AI citations; Google Search ignores it). Not sold as a service.

## 10. Milestones and timeline

Targets are estimates for a domain registered on 26 Nov 2026, not guarantees.

| # | Milestone | Due | Exit criteria |
| --- | --- | --- | --- |
| M0 | Foundation fixed | 27 Nov 2026 | This release merged and deployed; `/version.txt` shows `2026-11-27.1` |
| M1 | Measurement live | 4 Dec 2026 | GSC Domain property + sitemap; Bing WMT; Email Routing + form endpoint delivering a test enquiry; GA4 + Clarity IDs live behind consent; AI crawler settings checked; www → apex redirect |
| M2 | Indexed + entity | 26 Dec 2026 | ≥ 90% of 40 URLs indexed; #1 for "sreejith digital"; LinkedIn aligned + `sameAs`; 4 directory profiles; case-study permission confirmed; AI-prompt baseline logged |
| M3 | First traction | 25 Jan 2027 | ≥ 200 non-brand impressions/month; first top-20 positions on industry/long-tail terms; 2 new guides; 3 reviews; first qualified enquiries |
| M4 | Authority start | 26 Feb 2027 | ≥ 10 relevant referring domains; ≥ 5 reviews; first page-1 niche term; Chennai and Kerala pages top 30; Google Ads test decision |
| M5 | Competitive | 27 May 2027 | Chennai page top 10 for a primary term (stretch); second case study; ≥ 1 AI mention in the 15-prompt set; ≥ 20 referring domains |
| M6 | Category position | 27 Nov 2027 | Top 5 for a primary Chennai or Kerala term (stretch); 3 case studies; steady flow of qualified enquiries each month |

## 11. Measurement (free tools only)

| KPI | Source | Cadence |
| --- | --- | --- |
| Indexed pages, exclusion reasons | GSC Pages report, Bing WMT | Weekly to M2, then monthly |
| Brand position and impressions | GSC (query contains "sreejith") | Monthly |
| Non-brand impressions, clicks, average position | GSC (brand filtered out) | Monthly |
| 20 tracked keywords | Manual Google India check (logged-out) + GSC | Monthly, same day |
| Qualified enquiries | GA4 `generate_lead` + inbox, qualified by hand | Monthly |
| Enquiry conversion rate | GA4 (leads ÷ sessions) | Monthly |
| AI mention rate + AI referrals | 15-prompt log; GA4 sources chatgpt.com, perplexity.ai, gemini.google.com, copilot.microsoft.com | Monthly |
| Referring domains | Ahrefs Webmaster Tools, GSC Links | Monthly |
| Reviews | Clutch, GoodFirms, LinkedIn, GBP (if eligible) | Monthly |
| Core Web Vitals, UX friction | PageSpeed Insights, Clarity | Monthly |

**Kerala consulting (29 Nov 2026):** Review the Kerala page weekly in Search Console using India and Web filters. Compare complete 28-day periods for the same pages and queries. Use the enquiry record to track qualified opportunities, paid one-off work and retainers. Keep the source marked unknown where attribution cannot be verified.

**Monthly routine (first working day):** export GSC queries → update tracker → run the 20-keyword check and 15 AI prompts → note what moved and why → one decision for the month → log it in `PROJECT-LOG.md`.

## 12. Content plan (next 90 days)

| When | Piece | Target URL / cluster |
| --- | --- | --- |
| Dec 2026 | How long SEO takes for a new website in India (with this site's own timeline) | Resources → AEO questions |
| Dec 2026 | SEO consultant vs agency in India | Resources → national consultant |
| Jan 2027 | SEO for MEP and HVAC contractors: service × city pages that rank | Industry cluster |
| Jan 2027 | Does llms.txt work? What the evidence says | AI search cluster |
| Feb 2027 | Original data: Core Web Vitals + schema on 50 Chennai SMB sites | Link-earning asset |
| Feb 2027 | `/pricing/` with "from" prices (once set) | Pricing cluster |

## 13. Owner inputs needed

- [ ] Confirm public name **"Sreejith"** (add a surname if preferred)
- [ ] LinkedIn and other profile URLs → `OWNER_PROFILES` (owner has none to share yet, 28 Nov 2026)
- [ ] Headshot → `OWNER_PHOTO` (not available yet, 28 Nov 2026)
- [ ] Work history (employers, roles, years) → `EXPERIENCE`
- [x] Languages you consult in → `OWNER_LANGUAGES` (English, Malayalam — 27 Nov 2026)
- [x] Area address Perungalathur, Chennai 600063 (no street published); phone shown only after email + mobile check; hours 9am–6pm IST; SEO since 2015 (28 Nov 2026)
- [x] Home town: Thrissur; based in Chennai; meets Kerala clients in person when travelling (27 Nov 2026)
- [x] Client permission to publish the Mindtech case study with name and rankings (client approved by phone; owner confirmed 28 Nov 2026 — keep a written note or email from the client on file)
- [ ] Keep the free review offer and the "usually within one business day" reply promise?
- [ ] Do you meet Chennai clients in person? (decides Google Business Profile eligibility)
- [ ] "From" prices for a `/pricing/` page
- [ ] GA4 and Clarity IDs; Email Routing + Worker binding (see `DEPLOYMENT.md`)
- [ ] Decide DotMiracle's role (recommended: websites/maintenance studio, not a second SEO-consulting site)

## 14. Guardrails

- No ranking guarantees; no invented clients, numbers, reviews or offices.
- No city page that fails the city-name test.
- No boilerplate keyword patterns in titles or headings.
- No analytics before consent; update the privacy policy before adding any new processor.
- One canonical host: `https://sreejithdigital.com` (no `www`, no hyphen).
- Never publish the same guide on sreejithdigital.com and DotMiracle.

## 15. Kerala competitor analysis (27 Nov 2026)

**Method:** Google India results for "seo expert in" + kerala, kochi, calicut, trivandrum, thrissur, captured in the in-app browser (logged out, results localised to each city by Google). Competitor sites were then read with the web-fetch tool, because the in-app browser refused them. Schema could not be confirmed from page text. One snapshot; no traffic or backlink data (free tools only).

**Top 3 overall (page 1 or AI Overview in most Kerala-city queries)**

| # | Competitor | Appears for | Why it leads | Weakness to exploit |
| --- | --- | --- | --- | --- |
| 1 | Jijo Joseph — jijojosephseo.in | Kerala, Kochi, Calicut, Trivandrum | Exact-match title/H1 "SEO Expert in Kerala"; ~20 city pages (Kerala districts, 6 metros, UAE, London, Sydney); 8 named case studies; 14+ yrs, 12,000+ students, YouTube/Malayalam audience; GTM, entity map page | Same template across cities; inconsistent stats; unverified "No.1"; no prices |
| 2 | Nikhil Soman — nikhilsoman.in | Kochi (AI Overview), Kerala, Calicut, Trivandrum | One ~2,000-word page per city; published prices ₹10k/13k/18k; local FAQs; GBP/Maps + AI-search angle; web-dev pages feed internal links | UAE case study on the Calicut page; testimonials not local; plan names inconsistent |
| 3 | Prasad Karthik — digitalcommunicator.in | Kerala, Trivandrum | Prices ₹15k/30k/50k; metric-led case studies; journalism story | No city pages; duplicated sections, typos; anonymised proof |

Runners-up: Sreehari SK (Kochi, Kerala), Dilshad Mirsha (Kerala, Calicut), Sanoop Balan (Kochi).

**Top 3 per Kerala location (organic order on the day; local pack in brackets)**

| Location | 1 | 2 | 3 |
| --- | --- | --- | --- |
| Kerala | Jijo Joseph | Amitha Mohan (Kottayam) | Prasad Karthik |
| Kochi | Jijo Joseph | Sreehari SK | Sanoop Balan (pack: Digital Nishad, SEO Engineer) |
| Calicut | Junaid KK | Jijo Joseph | Nikhil Soman (pack: Kiran Johnson) |
| Trivandrum | Abhishek SK | Nikhil Soman | Krishnapriya R R |
| Thrissur | Nishad Ismail | Antony Benny | Nexxa Corporates (agency) |

**Other locations the leaders target (from their sitemaps/pages, not verified rankings):** Jijo — India, Chennai, Mumbai, Bangalore, Delhi, Hyderabad, Kasaragod, Kannur, Kottayam, Malappuram, Palakkad, Kollam, UAE, Dubai, Abu Dhabi, London, Sydney. Nikhil — Kerala, Kochi, Trivandrum, Kannur, Bangalore, India, UAE. Prasad — Kerala, Trivandrum, India, UAE.

**Common patterns:** `/seo-expert-in-[city]/` flat URLs; personal-name domains; exact-match title + H1; pricing on city pages (two of three); WhatsApp + free-audit CTA; AEO/GEO as the 2026 differentiator; Gulf/UAE as the second market; Malayalam content (Jijo). Shared gaps: no confirmed JSON-LD, duplicated copy, unverifiable superlatives, case studies that are not local, neighbourhoods named but not linked.

**How we outperform (consistent with sections 3–4)**
1. Do not copy the 20-city spray. It fails our city-name test. Go deep on `/locations/kerala/` and add a Kochi page only once a Kochi client or real local evidence exists.
2. Proof they lack: named, dated Mindtech case study with method; publish misses as well as wins; no superlatives.
3. Publish price ranges between Nikhil's and Prasad's bands.
4. Ship Person, ProfessionalService and FAQPage JSON-LD (none confirmed on any competitor).
5. Add Malayalam FAQs and an AEO/GEO section; interlink Kerala neighbourhoods to real sections.
6. Realistic: Kerala local-pack positions (80+ reviews) are out of reach for a Chennai-based new domain. Aim for organic and AI-answer visibility first; Thrissur and long-tail "SEO for [industry] in Kerala" are the softest targets.
7. Track "seo expert in kerala/kochi/calicut/trivandrum/thrissur" weekly in Search Console from M1.

## 16. Mindtech playbook applied to this site (27 Nov 2026)

Source: Mindtech repo docs (`LOCAL-SEO-PLAN`, `PAGE-MAP-SEO`, `COMPETITOR-TEARDOWN`, `GEO-AI-OVERVIEW…`, `ONPAGE-SEO-RECOVERY`, `SEO-INDEXATION-AUDIT`) and the published case study. Results there: five page-1 terms in about three months from a brand-only baseline (#1 retail fit-out Bengaluru, #3 MEP Bengaluru, #4 MEP Delhi NCR, #5 fire Bengaluru, #8 HVAC Bengaluru, 6 Nov 2026) and an AI Overview citation for "MEP contractors in India" (25 Nov 2026).

| # | Mindtech tactic | Status here |
| --- | --- | --- |
| 1 | Record indexation and keyword baseline before changing anything | Baseline in tracker; Search Console not yet connected — **owner, M1** |
| 2 | Titles, descriptions and H1s aligned to buyer phrasing | **Done today:** home and five location pages now use "SEO expert in …" (the phrase Google autocomplete shows) |
| 3 | One page per intent; home claims India, each city claims its city | Done |
| 4 | City-name test; thin pages merged or redirected | Done (§3); no new city pages |
| 5 | Proof beside the claim, mirrored in structured data | Mindtech case study linked from every page; Article, Service, FAQPage JSON-LD live |
| 6 | Visible FAQs with matching FAQPage markup (the AI Overview text mirrored FAQ and schema wording) | Done on home, services, locations |
| 7 | Consent-based GA4 and Clarity, reference on every enquiry | Built; needs IDs — **owner, M1** |
| 8 | Publish misses, dated results | Done |
| 9 | Third-party corroboration started in week one (Mindtech's stated regret) | **Ledger below — none submitted yet** |
| 10 | Google Business Profile facts gathered in week one | Waiting on one answer: do you meet Chennai clients in person? |
| 11 | Reviewed releases with checks and rollback | Generator build plus checks; deploy via Wrangler |

**Differences that matter.** Mindtech's SERPs were thinner (keyword-stuffed single pages) and it brought a decade of real projects, ISO certification and 100+ store references. "SEO expert in Kerala" has established freelancers with years of content, reviews and student audiences (see §15). The tactics transfer; the speed may not. Judge progress against dated Search Console data, not against Mindtech's three months.

**Off-page ledger (free listings; all owner actions — accounts need your login)**

| Platform | Why | Status | Date |
| --- | --- | --- | --- |
| LinkedIn profile + company page | Feeds `sameAs`; AI sources cite it | Not started | — |
| Clutch | Review profile for agencies and consultants | Not started | — |
| GoodFirms | Same | Not started | — |
| DesignRush | Free listing | Not started | — |
| Sulekha, Justdial | Indian local directories (NAP consistency) | Not started | — |
| Kompass India | Mindtech's AI Overview cited it as a source | Not started | — |
| Bing Webmaster Tools + Google Search Console | Indexing; feeds ChatGPT search | Not started | — |

After each profile goes live: record the URL and date here, match name, role and one-line bio exactly, then add the URL to `OWNER_PROFILES`.


## 17. Location hierarchy and keyword data (27 Nov 2026)

**Hierarchy:** India (home page) → Locations hub (ItemList of every location page) → state/region (Kerala, Tamil Nadu, Delhi NCR) or metro (Chennai, Bengaluru, Hyderabad) → city (`/locations/kerala/<city>/` or `/locations/tamil-nadu/<city>/`) → town only on demand. Breadcrumbs and `BreadcrumbList` follow the same path; `Service.areaServed` nests City → District → State → Country with Wikipedia `sameAs` for disambiguation. The Tamil Nadu hub now has three city pages; Karnataka still waits for two qualifying city pages.

**Keyword Planner (India, Nov 2025–Oct 2026, ranges — no active ad spend; plan saved as a draft in the DotMiracle Ads account)**

| Band | Keywords |
| --- | --- |
| 1k–10k | seo expert in kerala · seo expert in india · seo expert in delhi · seo company in kerala (+900% YoY) · seo services india · seo company in chennai / bangalore / hyderabad · digital marketing agency in kochi |
| 100–1k | seo expert in kochi, calicut (+900% 3-month), thrissur (+900%), malappuram, kannur, palakkad (+900%), chennai, bangalore, hyderabad, mumbai, kolkata, noida, gurgaon, chandigarh, coimbatore · best / freelance seo expert in kerala · seo services in kerala, kochi, chennai · seo company in kochi, calicut, trivandrum · seo agency in kochi · seo consultant india · ai seo expert |
| 10–100 | seo expert in trivandrum, ernakulam · seo consultant in kerala · freelance seo expert india |
| No data | seo expert in kollam, kottayam, kozhikode, thiruvananthapuram, madurai |

Top-of-page bids (high range) show commercial value: Bengaluru ₹292, Mumbai ₹340, Kerala ₹162, Kochi ₹142.

**Autocomplete (popular suggestions):** Kerala — kerala, kochi, calicut, thrissur, trivandrum, kannur, kollam, malappuram, palakkad. South — chennai, bangalore (coimbatore, madurai, trichy, vizag, vijayawada only as minor suggestions). North — delhi, noida, gurgaon, mumbai, kolkata, chandigarh, mohali, varanasi. "seo expert in hyderabad" was not suggested, but Keyword Planner shows 100–1k.

**People also ask, on every Kerala results page:** "How much does it cost to hire an SEO expert?" and "Who is the best SEO expert in Kerala?" Both are now answered on the Kerala page without self-ranking.

**Tools:** Google Keyword Planner, Google autocomplete, Google results pages (in-app browser), LSIGraph and AnswerThePublic (free tiers, via Chrome), Search Console and Bing once connected.

**AnswerThePublic (free report, 27 Nov 2026):** "seo expert in kerala", 1.9K searches a month, CPC US$2.14. Top ideas: freelance / best / top / top 10 / best freelance SEO expert in Kerala. The rest is behind the free daily limit.

**LSIGraph target prompts (what people ask AI):** best SEO expert in Kerala for small businesses · which Kerala SEO expert can improve local Google rankings · what to look for when hiring an SEO expert in Kerala · how much an SEO expert in Kerala charges · which SEO consultant in Kerala is best for ecommerce. All five are now answered in the Kerala page FAQs. Its free brand check (ChatGPT, Gemini, AI Mode, AI Overviews) should be run for "Sreejith Digital" once the site is live and indexed, as an AI-visibility baseline.

**Rollout order (each page must pass the city-name and demand gates)**
1. Done: Kerala hub + 8 cities; home and metros retitled "SEO expert in …".
2. Done: Tamil Nadu hub + Coimbatore, Madurai and Salem on 27 Nov 2026. Trichy, Mysuru, Mangaluru, Vizag and Vijayawada remain gated on demand and distinct local substance.
3. Then North: split Noida and Gurugram out of Delhi NCR only with distinct content; Mumbai, Kolkata, Chandigarh.
4. Measure: Search Console impressions per city page each week from M1; a page with no impressions after 90 days is merged back into its hub.

**Honest limits:** No page can be made "competition-proof". The moat is what competitors lack and can't copy quickly: named, dated proof, consistent entity data, real local substance per city, and third-party profiles (ledger in §16). Google stopped showing FAQ rich results on 7 May 2026; keep FAQs for visitors, not as a promise of an expanded search result or AI citation. [Google Search updates](https://developers.google.com/search/updates). Breadcrumb markup remains supported for desktop results; mobile results no longer show breadcrumbs. Self-controlled business reviews are ineligible for review stars. llms.txt is skipped, consistent with the AI-search service page (no measured effect).

## 18. Competing with Jijo Joseph (28 Nov 2026)

**Snapshot (web-fetch of jijojosephseo.in and its sitemaps; no traffic or backlink data, free tools only).**
- Size: about 26 pages (17 location pages incl. 6 metros, 8 Kerala districts, UAE/UK/Australia; 3 case studies) plus 36 posts, 21 of them updated 14–21 Nov 2026. Posts cluster on backlinks, GBP/Maps, entity SEO, AI SEO tools and Malayalam SEO.
- Authority signals: since 2012, 300+ projects, 12,000+ students, YouTube and LinkedIn audiences, 21 Google reviews (4.6), Clutch/Trustpilot badges, Entity Map page.
- Weak points: repeated stats that disagree (two subscriber, follower and view counts), self-applied "No.1", flat city pages, no confirmed schema in page text.
- He is not first everywhere: on 27 Nov he led Kerala and Kochi, but Calicut, Trivandrum and Thrissur went to others (section 15).

**Where to compete, in order**
1. Winnable now (new domain): "seo for [industry] in kerala/india", "seo company/services in chennai", Tamil Nadu cities, "AI search / GEO consultant india", "seo consultant vs agency" and pricing queries. He has no industry-specific pages.
2. 3–6 months: "seo expert in india", Thrissur, Trivandrum, Calicut, once there are reviews, citations and a few referring domains.
3. Not now: "seo expert in kerala" and "seo expert in kochi". Treat as a 9–12 month target; his audience-driven backlinks and review count are the gap.

**Actions**
- Build 5 industry-in-Kerala/India pages backed by real work (MEP/construction first, from Mindtech).
- Publish a dated, evidence-led "SEO pricing in India/Kerala" page and an "SEO consultant vs agency" page (his posts do not cover either).
- Earn the first 10 reviews (Google Business Profile as a service-area business in Chennai, Clutch, GoodFirms, LinkedIn recommendations).
- Get 10–20 genuine referring domains: Mindtech and client mentions, Kerala/Chennai business directories, guest posts, podcast and community answers.
- Add Malayalam FAQs on the Kerala pages; keep stats consistent everywhere.
- Weekly Search Console tracking of the 20 target queries against the live top 10; compare against his URL for each.
- Do not copy his 17-city template: it fails the city-name test (section 3).

## 19. Evidence-led competitive programme (28 Nov 2026)

This section supersedes conflicting assumptions in sections 15–18. The previous Kerala result table records a single 27 Nov snapshot, not a current or universal ranking. Positions differ by query, location, device and time. Google's ranking reasons and competitor traffic, backlink quality and conversion rates are not visible to us. Do not treat competitor claims as independently verified facts or promise first place on a schedule.

**Google snapshot, 28 Nov 2026:** For “seo consultant in india”, a desktop Google Search with English and India parameters, from a signed-in browser reporting results not personalised and an IP location of Chennai, displayed an AI Overview and local pack above the web results. The first three web listings were MysticDigi, Jijo Joseph and Varun Surana, in that order. This is one observation, not a universal or permanent position. The AI Overview cited MysticDigi; that does not establish why it ranked or which factors caused its placement.

**Search Console baseline, 28 Nov 2026:** The domain property's Web performance report (default three-month selection, last update three hours before inspection) showed 0 clicks and 0 impressions; its chart displayed data for 26 Nov only. The page indexing report said data was being processed. This early, incomplete baseline cannot establish index coverage, demand or SEO performance. Recheck after reporting has accumulated complete data.

| Comparison | Directly observable on competitor page | Customer need to address here | Hypothesis, not proven ranking cause |
| --- | --- | --- | --- |
| [Jijo Joseph](https://jijojosephseo.in/) — Kerala consultant | Identifies the consultant and publishes named project examples with keywords, dates and claimed outcomes; also describes training and video experience. These are the competitor's claims. | Show who leads the work, actual work performed, evidence dates and limitations, with client permission. | Specific first-hand examples and a recognizable presence may help visitors judge credibility; their effect on this position is unknown. |
| [MysticDigi consulting](https://mysticdigi.com/seo-consultant-india.php) — India consultant | A dedicated consulting page explains when to hire a consultant, advisory versus execution, audit deliverables and indicative pricing. Those prices belong to the competitor, not Sreejith Digital. | Help buyers understand fit, deliverables, responsibilities, reporting and how a quote is determined. | Addressing the buyer's decision questions may make the page more useful; ranking causation is unproven. |
| [MysticDigi expert page](https://mysticdigi.com/seo-expert-india.php) — India expert | Discusses how to evaluate an expert and says its scope and price vary by engagement. | Give practical selection criteria and realistic expectations without a position guarantee. | Clear intent and useful evaluation criteria are hypotheses to test, not a ranking formula. |

### Priorities and delivery gates

1. **Baseline and quality first (week 1).** Export Search Console Search results by page, query, country and device for the latest complete period and record dates; separately inspect indexing and sitemap status. Record organic enquiries and consent limitations alongside Search Console clicks and impressions. No baseline is assumed until retrieved. Inventory the national service, industry and location pages for distinct buyer value and real-world evidence; hold new city and industry pages until this review is complete. Google's [doorway policy](https://developers.google.com/search/docs/essentials/spam-policies) is the gate, not a word-count or similarity threshold.
2. **Make priority pages useful (weeks 1–4).** Improve the existing SEO consulting page and the existing construction/MEP page around the actual work, what a client receives, the consultation process, scope and decision criteria. Use only verified facts; link to relevant evidence and an appropriate enquiry route. Improve the existing case study only with permission and auditable dates, methods, outcomes and limitations. Do not manufacture case studies, prices, credentials or reviews.
3. **Build reputation (weeks 2–12).** Claim or improve accurate professional profiles and pursue genuine client feedback and relevant editorial mentions when possible. No purchased links, reviews or fixed backlink quota. Google Business Profile is conditional on Google's current eligibility rules and the owner's real customer-contact arrangement.
4. **Learn and iterate (every 4 weeks).** Compare equal-length complete periods for the same pages, India, search type and devices. Track impressions, clicks, CTR, average position, indexed status and qualified enquiries; annotate release dates and seasonality. Diagnose query intent and improve pages with enough data before creating new URLs. Position is an average and query data can be incomplete; low counts are not proof of success or failure. See [Google's performance-data guide](https://developers.google.com/webmaster-tools/v1/how-tos/all-your-data) and [Search Console and Analytics guidance](https://developers.google.com/search/docs/monitor-debug/google-analytics-search-console).

### Immediate content and metadata decisions

- The homepage already targets “SEO expert in India”, while the consulting page targets “SEO consultant in India”. Preserve those distinct intents; do not add repetitions or rewrite the homepage title without query and click-through evidence.
- On the consulting page, explain when an advisory engagement fits, what an audit and prioritised roadmap include, who implements recommendations, and how progress is reported. Link the existing permitted, dated case study as an example without implying the same results for every client. Treat this as a usefulness improvement, not proof of the competitor's ranking factors.
- Do not describe ₹10,000–₹50,000 as a typical India-wide retainer on the basis of a limited Kerala sample or an AI summary. Present only sourced, clearly bounded figures or explain that a quote depends on the agreed scope.
- Do not promise general ranking timelines for Kochi or any other location based on a case from a different market. Evaluate each existing location page for distinct useful information and factual freshness; do not infer a policy violation merely from a shared template or low early impressions.
- Use actual per-page publication and significant-update dates where verified; omit unsupported dates rather than copying one date to all articles, visible bylines, Open Graph metadata and structured data. Google says dates should describe real publication or significant updates: [publication date guidance](https://developers.google.com/search/docs/appearance/publication-dates).
- Keep existing accurate structured data and test eligible features; do not add schema merely to increase its quantity. Google does not guarantee a rich result even for valid markup. Verify the stated business days before presenting assumed hours as fact. The Rich Results Test remains a pending check, not a completed validation.

**Release and review rules.** Every public change should be checked for factual accuracy, mobile usability, crawlability and broken links, documented in the project log, and verified on the production domain after deployment. Review results after sufficient data accumulates; no assumed 3-, 6- or 12-month ranking deadlines. Follow Google's [people-first content guidance](https://developers.google.com/search/docs/fundamentals/creating-helpful-content): publish original, accurate material that solves a real buyer problem, not pages created solely to capture near-identical searches. Structured data should reflect visible content; it is not evidence of an AI citation or a ranking guarantee. The previously stated review and referring-domain counts are activity ideas, not rankings requirements or purchase targets.

## 20. Lead review: evidence, calls and experiments (29 Nov 2026)

Written by Claude as SEO lead at the owner's request: make the call, test it in the real world and keep learning until the site brings more of the right clients. It does not change the guardrails in section 14. Where it conflicts with the content plan in section 12, this section wins until the 27 Dec 2026 review.

### Baseline, day 3

Method: Google India (`gl=in`, `hl=en`, `pws=0`, 10 results) and Bing India in the owner's signed-in built-in browser, Chennai IP, 29 Nov 2026 about 09:15–09:40 UTC; Google Search Console and Bing Webmaster Tools read the same hour. Positions are one observation, not a fixed ranking.

| Check | Result |
| --- | --- |
| Google index | Search Console HTTPS report: 41 indexed URLs (breadcrumbs valid on 42). URL Inspection: `/services/seo-consulting/` "URL is on Google". The page indexing report was still processing |
| Google performance (data to 27 Nov) | 0 clicks; 3 impressions on each of 10 pages at average position 1, consistent with `site:` checks; no organic query data yet |
| Bing index | 0 pages: `site:sreejithdigital.com` returns unrelated results. URL Inspection for `/`: "Discovered but not crawled", discovered 27 Nov. Sitemap last read 27 Nov with 36 URLs (53 today). IndexNow report: nothing received |
| "sreejith digital" (Google) | #1 `/locations/chennai/`, #2 `/`, #4 `/about/`. The AI Overview describes other people named Sreejith (an Instagram page "Sreejith DigitalX", a banker), not this practice |
| "sreejith digital seo" (Bing) | Not in the top 10; other Sreejiths' sites and LinkedIn profiles fill it |
| "seo expert in kerala" | Not in the top 9. Page 1: Jijo Joseph #1, a LinkedIn profile #4, two "top SEO" listicles, a map pack and an AI Overview |
| "seo consultant in chennai" | Not in the top 9. Page 1: Jijo Joseph's Chennai page #1, Upwork #2, a LinkedIn profile #5, the Semrush agency directory #6, a map pack, and an AI Overview that lists a local agency with 184 reviews |
| "seo for mep contractors" | Not in the top 8. Only 8 results, all agency service pages or blogs (judged from their titles and URLs). AI Overview present |
| "seo for construction companies in india" | Not in the top 9. Agency pages, two listicles, LinkedIn Pulse, the Semrush directory. AI Overview present |
| "seo for hvac companies india" | Not in the top 9. Nine agency HVAC pages |
| "seo for construction companies" | Not in the top 9. Global blogs; the AI Overview cites a LinkedIn article |

### What the evidence says

1. **Google indexing is not the bottleneck.** About 41 of 53 URLs were indexed within three days of launch.
2. **Bing is the gap, and it matters for AI answers.** No page is in Bing, and Bing's index feeds ChatGPT search and Copilot. Cloudflare Crawler Hints sent no IndexNow pings for this Worker-served site.
3. **Core city terms are won off-site.** Page 1 for "seo expert in kerala" and "seo consultant in chennai" holds LinkedIn profiles, directories, listicles and a map pack. This site has no profiles, reviews or referring domains yet. More pages will not close that gap.
4. **The brand entity is unclaimed.** Google's AI Overview for the brand name describes other people.
5. **The niche with proof is thin.** Contractor-SEO results are agency service pages and blogs, judged from their titles and URLs. It is also the one market where this site has a dated, named result to show.

### Calls (decided 29 Nov 2026)

| # | Call | Who | Status |
| --- | --- | --- | --- |
| C1 | Submit every deploy to IndexNow (`scripts/indexnow.py` + GitHub Action) | Claude | In the 29 Nov PR |
| C2 | Make `/industries/construction-mep-contractors/` the flagship niche page: answer block, dated rankings and misses, buyer table, deliverables, fit / not a fit, pricing, six FAQs, Service + FAQPage schema | Claude | In the 29 Nov PR |
| C3 | Off-site before more on-site: LinkedIn → business number → Google Business Profile (if eligible) → Clutch, GoodFirms, DesignRush → Mindtech credit link; then add profile URLs to `OWNER_PROFILES` (`sameAs`) | Owner, kit below | Open |
| C4 | Pause new location and industry pages until the 27 Dec review; improve existing pages from Search Console data instead | Claude (owner can override) | Adopted |
| C5 | Make the GitHub repository private: it publishes this strategy, competitor research and the contact-form spam rules, which conflicts with the rule that no internal strategy is exposed | Owner decision | Recommended |
| C6 | A business phone / WhatsApp number for the Business Profile and directories; the personal number stays gated | Owner decision | Recommended |
| — | Not pursued: Semrush Agency Partners (listing needs the paid Lead Generation Solution, $90/month); Upwork (a freelance marketplace, against the positioning) | — | Rejected |

### Experiments and check dates

Thresholds decide the next move; they are not promises.

| # | Hypothesis | Change | Measure | Check | Threshold |
| --- | --- | --- | --- | --- | --- |
| E1 | Bing has not crawled because it received no IndexNow pings and sees no links | C1, Mindtech credit link | Bing URL Inspection for `/`, the contractor page and the case study; Bing `site:` count | 3 Dec, 10 Dec | ≥ 20 pages in Bing by 10 Dec |
| E2 | A proof-led niche page reaches the top 20 sooner than city pages do | C2 | Positions for the three contractor queries above; Search Console impressions for queries with mep, hvac, contractor, construction or fit-out | 13 Dec, 27 Dec, 24 Jan | Contractor-query impressions by 13 Dec; top 20 for one contractor query by 27 Dec |
| E3 | Off-site profiles claim the brand | C3 | Google AI Overview for "sreejith digital"; Bing "sreejith digital seo" | 27 Dec, 24 Jan | The AI Overview describes this practice; brand in Bing's top 3 |
| E4 | City terms move with authority, not page count | C4 | Search Console impressions and position for Kerala and Chennai queries | 27 Dec | Resume, consolidate or hold city pages |
| North star | The right clients | All | Qualified enquiries by landing page (GA4 `generate_lead` + inbox), share from contractors | Monthly | First qualified contractor enquiry by 31 Jan 2027 |

Avoid `site:` searches on Google between checks: each one adds impressions to every listed page in Search Console.

### Owner kit (ready to paste)

**1. LinkedIn profile (first; it ranks on both core results pages)**
- Custom URL: `linkedin.com/in/sreejith-cu-seo-consultant`
- Headline: `SEO Consultant, Chennai | SEO expert for Kerala and pan-India businesses | Multi-city SEO for MEP, HVAC & fit-out contractors | Technical, local and AI search | Sreejith Digital`
- Location: Chennai. Photo: a real headshot (the same one goes on the About page as `OWNER_PHOTO`).
- About:

  > I help Indian businesses get found on Google and in AI answers, and turn that visibility into enquiries.
  >
  > I've worked in SEO since 2015. I'm from Thrissur, Kerala, based in Chennai, and I consult in English and Malayalam.
  >
  > What I do: SEO strategy and consulting for in-house teams · technical SEO audits · local SEO and multi-city service pages that pass Google's doorway rules · AI search optimisation (Google AI Overviews, ChatGPT, Perplexity) · Google Ads management and privacy-safe lead tracking.
  >
  > Recent work: Mindtech Solutions, an MEP, HVAC and fit-out contractor, went from brand-only Google visibility in August 2026 to page 1 for five commercial terms on 6 November 2026, including #1 for retail fit-out contractor in Bengaluru. On 25 November 2026 Google's AI Overview cited it for "MEP contractors in India". The case study, with what hasn't moved yet: sreejithdigital.com/case-studies/
  >
  > How I work: dated results, misses included. No ranking guarantees, no doorway pages, no bought links.
  >
  > Free SEO review — send your website and goal, get the three changes I'd make first: sreejithdigital.com/free-seo-review/

- Experience: "SEO Consultant · Sreejith Digital · Chennai · Nov 2026–present" (leave the employment-type field empty), then earlier roles since 2015. Add Mindtech under **Projects**, not as an employer.
- Featured: the case study, the contractor page, the free review. Services section: SEO, SEM, digital marketing.
- Optional: a "Sreejith Digital" company page with the same description.

**2. Business number (before the profile and directories).** A second SIM with WhatsApp Business. The site keeps the personal number gated.

**3. Google Business Profile — only if you meet Chennai clients in person** (Google requires in-person contact; the Chennai page already says a meeting is easy to arrange).
- Name: `Sreejith Digital` (no keywords in the name). Categories: Internet marketing service; secondary Marketing consultant (or the closest Google offers).
- Service-area business: enter Perungalathur, Chennai 600063 for verification, then hide the address. Service areas: Chennai and nearby districts only (Kerala is too far for one profile).
- Hours: Mon–Fri 9:00–18:00 (confirm the days). Phone: the business number.
- Website: `https://sreejithdigital.com/locations/chennai/?utm_source=google&utm_medium=organic&utm_campaign=gbp`
- Description:

  > Sreejith Digital is the SEO practice of Sreejith, an SEO consultant based in Perungalathur, Chennai, working in SEO since 2015. I help businesses in Chennai and across India get found on Google and in AI answers: technical SEO audits, local SEO, multi-city service pages, AI search optimisation and Google Ads management. Recent work: an MEP and fit-out contractor reached page 1 of Google for five commercial terms within about three months. Results are reported with dates, including what hasn't moved yet. No ranking guarantees. Consultations in English and Malayalam. Start with a free SEO review: the three changes I'd make first.

- Then ask Mindtech for the first genuine review (no incentives).

**4. Free directory profiles** (skip every paid upgrade): Clutch, GoodFirms, DesignRush. Same name, description, logo and website on each.

**5. Mindtech credit link.** With Mindtech's OK, make the existing "Site by Sreejith" credit a link to `https://sreejithdigital.com/case-studies/mindtech-solutions-mep-seo/` (brand anchor only). It would be the site's first referring domain and a crawl path for Bing. Keep a written copy of Mindtech's permission to be named.

**6. Send the profile URLs to Claude** to add to `OWNER_PROFILES` (`sameAs`) and the About page.

### Open question: pricing

Published plans run ₹8,000–₹12,000 a month for one website, up to 12 hours. A multi-city contractor programme like Mindtech's (seven services across four cities) may need more time than the top plan includes. Should a scoped "multi-city programme" be quoted separately? No new price is published without owner approval.
