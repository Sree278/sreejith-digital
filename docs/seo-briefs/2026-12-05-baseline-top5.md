# SEO baseline: top five implementation briefs

Prepared 5 December 2026. Scope for Arena implementation; this document does not change the site. Source inspection found that page generation and templates live in `scripts/generate_site.py`; generated HTML lives under `public/`.

## B1 — Kochi and Thrissur titles and headings

**Goal:** Keep high-intent city titles and H1s clear, distinct, and natural.

**Files/templates:** `scripts/generate_site.py` → `STATE_CITIES` records for `kochi` and `thrissur`; `state_city_page()`. Generated outputs: `public/locations/kerala/kochi/index.html` and `public/locations/kerala/thrissur/index.html`.

**Exact change:** Set Kochi title to `SEO Expert in Kochi (Ernakulam) | Sreejith Digital` and H1 to `SEO expert in Kochi`; set Thrissur title to `SEO Expert in Thrissur | Sreejith Digital` and H1 to `SEO expert in Thrissur`. Keep each meta description relevant to its city and at most 155 characters. Current source and generated pages already show these requested titles and H1s; verify and preserve them while reviewing descriptions for length and natural wording.

**Acceptance check:** Regeneration leaves both exact title/H1 pairs; both descriptions are unique, natural, and ≤155 characters; each page has one H1 and its canonical remains its own city URL.

## B2 — Strengthen internal links to Kerala cities

**Goal:** Make the eight city pages easier to discover from the home page, footer, and relevant service pages.

**Files/templates:** `scripts/generate_site.py` → `home_page()`, `render_footer()`, and `service_page()`; generated outputs: `public/index.html`, `public/services/local-seo/index.html`, `public/services/seo-consulting/index.html`, and the eight `public/locations/kerala/<city>/index.html` pages.

**Exact change:** Add a homepage section titled “SEO across Kerala” linking to the Kerala hub and all eight city URLs: `kochi`, `thrissur`, `calicut`, `trivandrum`, `kollam`, `malappuram`, `kannur`, `palakkad`. Add those eight city links to the footer. On Local SEO and SEO Consulting pages, add contextual links to `/locations/kerala/` and each of the eight city pages. Use readable city-name anchors and retain the existing one-page-per-intent approach.

**Acceptance check:** After generation, all requested links appear on the named pages, resolve to the correct canonical URLs, and have descriptive anchors; confirm each city page receives links from the homepage, footer, and both service pages.

## B3 — Consistent entity identity and profile links

**Goal:** Connect verified external profiles to the existing Person and ProfessionalService entities consistently sitewide.

**Files/templates:** `scripts/generate_site.py` → `OWNER_PROFILES`, `PERSON_ID`, `BUSINESS_ID`, `person_node()`, `business_node()`, and `base_schema()`; generated JSON-LD in all `public/**/index.html` pages.

**Exact change:** Retain one stable Person `@id` (`/about/#person`) and one stable business/ProfessionalService `@id` (`/#business`) throughout the site. Add a configurable list of profile URL fields for Google Business Profile (GBP), LinkedIn, Clutch, GoodFirms, DesignRush, Sortlist, ProvenExpert, and about.me. Keep each value empty until the profile is live and verified; filter empty values so no fake URL or blank `sameAs` entry reaches rendered JSON-LD. Apply the same verified `sameAs` array to Person and ProfessionalService.

**Acceptance check:** Parse JSON-LD from every generated page; verify exactly one consistent Person and business `@id`, matching cross-references, and identical `sameAs` values. Empty profile fields produce no empty strings or placeholder URLs.

**TODO — verify public profiles before adding URLs to `OWNER_PROFILES`:**

- [ ] Google Business Profile
- [ ] LinkedIn (the strategy notes contain a proposed slug, pending verification)
- [ ] Clutch
- [ ] GoodFirms
- [ ] DesignRush
- [ ] Sortlist
- [ ] ProvenExpert
- [ ] about.me

## B4 — Reusable, empty-safe testimonials

**Goal:** Support genuine first-party testimonials without empty UI or ineligible review markup.

**Files/templates:** Add `scripts/testimonials.json`; extend `scripts/generate_site.py` with data loading, a reusable testimonial renderer, and testimonial placement on suitable pages; generated outputs are the pages where testimonials are rendered.

**Exact change:** Define a small testimonial data shape for the reviewer’s approved name/attribution, exact approved text, and source/context. Default to an empty list. The reusable renderer returns no markup when there are no entries. Render only testimonials that are genuine, first-party, permissioned, and displayed verbatim with appropriate attribution. Add Review structured data only for genuine first-party testimonials matching visible content. Never add `aggregateRating` for Sreejith Digital’s own reviews.

**Acceptance check:** With an empty data file, generation succeeds and renders no testimonial section or review markup. With a valid approved sample, visible text and attribution match the data and Review JSON-LD; no `aggregateRating` is present.

## B5 — Add useful depth to thin industry and case-study pages

**Goal:** Expand five thin pages to 700–900 useful words each with distinct, evidence-led guidance and no doorway pages or keyword stuffing.

**Files/templates:** `scripts/generate_site.py` → `INDUSTRIES` records, `industry_page()`, `CASE_STUDIES`, and `case_studies_hub()`; generated outputs: `public/industries/b2b-saas/index.html`, `public/industries/ecommerce/index.html`, `public/industries/local-multi-location/index.html`, `public/industries/professional-services/index.html`, and `public/case-studies/index.html`. Current rendered main-content estimates are approximately 327, 311, 306, 310, and 256 words respectively; count visible main content after edits.

**Exact change:** Expand each page to 700–900 useful visible words using the outline below. Keep examples and recommendations specific to each audience, separate general guidance from verified client outcomes, and avoid repeated city/industry phrases or unsupported claims.

- **B2B SaaS:** buying committee and long evaluation journeys; intent-to-page map (product, use case, comparison, integration); technical foundations and crawl controls; content proof and product expertise; demo/conversion measurement; prioritized implementation checklist; suitable services and next step.
- **Ecommerce:** category/product architecture; faceted navigation, canonicals and index control; product data and original buying guidance; stock, duplicate and variant handling; product/category conversion measurement; practical prioritization by catalogue and resources; suitable services and next step.
- **Local multi-location:** real location eligibility and distinct service-area evidence; location-page information architecture; consistent business data and profile management; review and local proof practices; local landing-page measurement; safeguards against thin duplicate pages; rollout checklist and next step.
- **Professional services:** expertise and trust signals; service, sector, and problem-led page mapping; proof and case-study standards; technical/content foundations; enquiry journey and consent-aware measurement; practical implementation order; suitable services and next step.
- **Case-studies hub:** explain what qualifies as a case study and how dates/evidence are presented; summarize each published engagement and link to its detail; describe the method and measurement; distinguish outcomes from attribution; state known limits and work not yet achieved; add a useful decision guide for prospective clients and a next step. Do not pad the hub by repeating the full case study.

**Acceptance check:** Each page has 700–900 visible main-content words after excluding navigation, footer, and scripts; each keeps one H1, accurate metadata, and relevant internal links. Confirm every factual result is dated and supported, no city-swap doorway copy or repetitive keyword blocks were added, and no unsupported testimonial or ranking claim appears.
