# Direction B · Warm paper and serif

Owner approved Direction B on 5 December 2026. The redesign starts from the merged conversion journey at `b429122`. The aim is to make navigation, evidence and enquiries easier to read on mobile.

## 1. Template and component audit

| Template family | Existing components and needs |
| --- | --- |
| Shared page shell | Head metadata, canonical, schema and assets, skip link, brand, navigation and dropdowns, mobile menu, breadcrumbs, footer, Kerala city links, consent banner and fixed CTA. The dark chrome and bright accents set the tone across the site. |
| Home | Split hero, client snapshot with decorative chart, status and CTA, approach steps, case study, service/industry/location/resource cards, proof, FAQ and review CTA. The first page stacks several kinds of boxed content. |
| Services and industries | Index and detail templates, service cards, hero chips/aside, answer blocks, checklists, pricing, process, FAQ, related services and action panels. Service columns can use rules instead of card borders. |
| Locations | Locations index, state/market detail, city detail, city grids/inlinks, status tags, pricing, results, proof and FAQ. Preserve the Kerala first-screen action and mobile CTA handoff. |
| Resources and case studies | Index and article/detail layouts, byline, table of contents, prose, callouts, timeline, ranked results tables, case facts and related links. Give long reading sections paper and ink with unobtrusive rules. |
| About and utility pages | About, privacy, terms, 404 and thank-you share typography, information panels and CTA buttons. |
| Free review and contact | Form grid, labels, inputs, optional review disclosure, required consent, honeypot, status, supporting proof and contact/reveal controls. The review uses three visible text fields plus the required consent. |

Shared renderers include `render_page`, `render_header`, `render_nav`, `render_breadcrumbs`, `render_footer`, `page_hero`, `section_header`, `card_grid`, `service_cards`, `location_cards`, `state_city_cards`, `kerala_city_links`, `kerala_city_section`, `status_tag`, `answer_block`, `check_list`, `numbered_steps`, `dash_list`, `timeline_html`, `rankings_table`, `proof_strip`, `case_study_cards`, `pricing_section`, `location_pricing`, `faq_html`, `seo_guidance`, `cta_section`, `kerala_hero_review`, `enquiry_form`, `consent_banner` and `mobile_cta`.

## 2. Design system

Paper `#f6f1e7`, ink `#1a1a17` and accent `#0b5a37` anchor the palette. Tinted paper distinguishes sections, and higher contrast rules mark interactive borders. Fraunces is a self-hosted Latin variable WOFF2 (67,304 bytes) with a preload and `font-display: optional`. A slow first visit can use Georgia to avoid a late swap. Body copy uses Inter when installed, or the platform sans. The stylesheet defines fluid heading sizes, spacing steps, short corner radii and a restrained overlay shadow. Proof and service layouts start with one column and expand at wider sizes.

| Contrast pair | Measured ratio | Target |
| --- | ---: | ---: |
| Ink on paper | 15.49:1 | 4.5:1 |
| Muted text on tinted paper | 6.43:1 | 4.5:1 |
| Green on paper and paper on green CTA | 7.37:1 | 4.5:1 |
| Border on paper / tinted paper | 3.83:1 / 3.57:1 | 3:1 |
| Focus outline on control surface | 7.69:1 | 3:1 |

Buttons, menu controls, city links, FAQ and form disclosures use 44px or larger interaction areas. Form controls show a visible keyboard outline. Reduced motion limits transitions and disables smooth scrolling. The Fraunces licence is bundled alongside the font. [Fraunces project](https://github.com/undercasetype/Fraunces)

## 3. Template rebuild

The shared shell preloads the heading font for every generated page. Header, navigation, sections, cards, article/proof, pricing, footer, FAQ, form, consent and dock use the paper system. The services grids and existing Mindtech method block use rules. The home hero replaces the decorative chart with a compact two-column results table.

The form still starts immediately after its hero. Name, business email and website are visible alongside the required consent. The optional disclosure and its draft behaviour remain in place. The consent panel restyle gives Save and Reject equal prominence with both options off on first visit.

## 4. Intentional content differences

On the homepage only, the revised stat strip presents **5 commercial terms**, **~3 months** and **Verified 6 November 2026**. The new table shows the same five dated terms, markets and positions from `CLIENT_RANKINGS`. Mindtech's name identifies the table. The case study retains its copy and links. The social preview image was compressed at the same path and dimensions, making it the largest shipped image at 62,164 bytes. The deployment introduces no new external runtime requests.

## 5. Regression gate

`python scripts/check_site_regression.py <baseline-public> public --report docs/ux/2026-12-05-design-regression.md`

The gate checked 55 HTML routes including 53 indexable URLs. Title, metadata, H1/H2, canonical, JSON-LD, link sets, form controls, sitemap, robots and analytics scripts matched. Each Kerala city kept 52 inlinks from distinct indexable pages. The only word count difference was home, 1,319 → 1,313 words (−0.45%). The generator succeeded and all 10 measurement tests passed. [Full regression report](2026-12-05-design-regression.md)

## 6. Visual verification

The screenshots compare the generated `b429122` baseline with the candidate in Chromium at 390×844 and 1366×900. The mobile width sweep also covered all 55 HTML routes.

| Page | 390×844 | 1366×900 |
| --- | --- | --- |
| Home | [Before](design-overhaul/before-home-390.jpg) / [After](design-overhaul/after-home-390.jpg) | [Before](design-overhaul/before-home-1366.jpg) / [After](design-overhaul/after-home-1366.jpg) |
| Free review | [Before](design-overhaul/before-review-390.jpg) / [After](design-overhaul/after-review-390.jpg) | [Before](design-overhaul/before-review-1366.jpg) / [After](design-overhaul/after-review-1366.jpg) |
| SEO consulting | [Before](design-overhaul/before-service-390.jpg) / [After](design-overhaul/after-service-390.jpg) | [Before](design-overhaul/before-service-1366.jpg) / [After](design-overhaul/after-service-1366.jpg) |
| Kochi | [Before](design-overhaul/before-kochi-390.jpg) / [After](design-overhaul/after-kochi-390.jpg) | [Before](design-overhaul/before-kochi-1366.jpg) / [After](design-overhaul/after-kochi-1366.jpg) |
| Mindtech case study | [Before](design-overhaul/before-case-390.jpg) / [After](design-overhaul/after-case-390.jpg) | [Before](design-overhaul/before-case-1366.jpg) / [After](design-overhaul/after-case-1366.jpg) |

Additional evidence includes the [mobile results table](design-overhaul/after-home-proof-390.jpg), service columns at [390px](design-overhaul/after-service-columns-390.jpg) and [1366px](design-overhaul/after-service-columns-1366.jpg), and the [mobile dock and consent panel](design-overhaul/after-kochi-dock-390.jpg).

- No horizontal page overflow was detected. Every measured button, city link, disclosure and visible review input or consent label met 44×44 CSS px after the change.
- The free review form started at y=427px on mobile in both builds and at y=538→529px on desktop. Keyboard traversal and the native disclosure passed at both widths. Focus was visible on the form inputs.
- The optional prompt remained unchecked on both choices and rejected cleanly. On the sampled mobile pages it did not intersect the fixed button. The prompt still overlays page content when open, as in the baseline. The Kochi dock cleared the page scroll area.

### Throttled mobile lab run

Cold Chromium contexts at 390×844, 150ms latency, 1.6Mbps download and 4× CPU slowdown, serving the builds on loopback. These are single-run lab values. Production LCP, Safari and field Core Web Vitals remain unverified. CLS was 0 on all five routes in both builds.

| Page | Before LCP | After LCP |
| --- | ---: | ---: |
| Home | 1.76s | 1.88s |
| Free review | 1.10s | 1.55s |
| SEO consulting | 1.59s | 1.85s |
| Kochi | 1.72s | 1.93s |
| Mindtech case study | 1.41s | 1.85s |

## 7. Release marker

`ASSET_VERSION`, `SITE_VERSION` and the generated `/version.txt` use `2026-12-05.4`. The content gate passed again on the final generated output.

## 8. Review and rollback

The feature branch is `ux/2026-12-05-design-overhaul` from `origin/main` at `b429122`. Shared CSS affects every page family, so the release has a wider visual blast radius. After owner review and release, check the five live pages and monitor field performance. Roll back by reverting this PR as a unit. [PR #56](https://github.com/Sree278/sreejith-digital/pull/56)
