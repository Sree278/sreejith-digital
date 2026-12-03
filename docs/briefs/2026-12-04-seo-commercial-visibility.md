# Commercial SEO visibility: competitor review and implementation

**Prepared:** 4 December 2026
**Scope:** Commercial searches for an SEO consultant or SEO expert across sectors and India, with balanced consideration of North and South tier 1/2 cities and Kerala statewide.
**Status:** PR #48 merged; release `2026-12-04.1` is live and the page was verified.

## Search intent and page assignment

| Intent | Primary URL | Role |
| --- | --- | --- |
| SEO expert in India | `/` | Broad consultant identity, dated work, and paths into services and location pages. |
| SEO consultant in India | `/services/seo-consulting/` | Commercial service offer, scope, pricing, proof, and enquiry path. |
| City-specific consultant/expert searches | Existing location pages | Accurate local relevance and evidence; expand only where demand and distinct substance support a page. |

The homepage and consulting service page keep separate intents. Google describes helpful content as being made for people, and titles/snippets should describe the page accurately. The implementation strengthens the consultant service page instead of repeating keywords across every URL. See [Google's people-first content guidance](https://developers.google.com/search/docs/fundamentals/creating-helpful-content), [title-link guidance](https://developers.google.com/search/docs/appearance/title-link), and [snippet guidance](https://developers.google.com/search/docs/appearance/snippet).

## Competitor sample

This is a public-page sample, not a controlled Google rank tracker. Search results vary by query, location, device and time. A listed provider's claims are not independently audited here. “Opportunity” means a visible positioning or buyer-journey difference, not a judgement about service quality.

| Provider / market | Observable strength | Gap or opening for Sreejith Digital |
| --- | --- | --- |
| [Ram Lakhan, Delhi NCR](https://seowithram.com/) | Strong solo-specialist framing, named client examples, cross-city coverage, 28-day site metrics, and a clear free-audit CTA. Figures are provider-published. | His page focuses on B2B SaaS, D2C and service brands and publishes a higher retainer range. Sreejith can make scope and current plan pricing easy for owner-led firms and smaller teams to assess. |
| [Shailendra Kadulkar, India](https://shailendrakadulkar.com/) | Established enterprise positioning, service/city specialisms, direct access, case examples and extensive experience claims. | The site is clearly framed for enterprise decision-makers. Sreejith can explain an accessible, directly delivered offer without imitating enterprise language or unsupported scale claims. |
| [Girdhari Singh Rajpurohit, Jaipur](https://thegirdharisingh.com/jaipur/seo-expert/) | Clear Jaipur base, named consultant, personal delivery, and a direct call booking path. | The wider navigation spans SEO, AI, reputation, social and lead-generation offers. A focused SEO-consulting path can reduce choice friction. |
| [Prashanth S. Murthy, Bengaluru](https://prashanthsmurthy.com/) | Prominent local intent, public work examples, technical capability and direct contact. | The page presents freelance projects, audits and full-time opportunities together; this may blur the buyer path. Sreejith can keep the enquiry route explicitly for business SEO work. |
| [Jijo Joseph, Kerala](https://jijojosephseo.in/) | Strong Kerala entity signals, visible services, case studies, educational/community presence and a direct booking route. | No defensible service-quality weakness was established from the page. Compete through Sreejith's dated client evidence, transparent scope, pricing and direct delivery; do not claim superiority on longevity or audience size. |
| [Antony Benny, Thrissur](https://antonybennyseo.in/seo-expert-in-thrissur.html) | Strong local base, personal contact, qualifications, local examples and Malayalam/English relevance. | No material weakness was established from the page. Sreejith can distinguish his remote India-wide consulting, published pricing and dated case-study method without claiming a local result he has not documented. |
| [Sooryadas PS, Kochi](https://seo.sooryadas.com/) | Broad service coverage, direct contact, detailed project examples and large performance claims. | The “100K→1M impressions in 7 days” headline is not self-explanatory without its baseline and method in the page summary. Sreejith's opportunity is to make dates, methods and limitations easy to verify; this does not establish that the claim is false. |

## Implementation

- Reframed the consulting page for business owners, independent professionals and in-house teams across sectors; removed the requirement that a buyer already have developers or writers.
- Made the H1 match the commercial page intent: “SEO consultant in India.” The homepage remains the “SEO expert in India” landing page.
- Rewrote the meta description to state the audit, roadmap, practical support and verified entry price of ₹8,000/month.
- Rewrote the answer-first copy around available evidence, technical/content/local/authority priorities, qualified enquiries and no ranking guarantee.
- Added a visible FAQ answer for cross-sector fit and contextual links to the existing consultant-selection and consultant-vs-agency guides.
- Preserved the existing dated Mindtech case study as one MEP example, not proof of outcomes in every sector.
- Did not add templated city × sector pages, fabricated reviews, unverified profiles, paid links or “best/no. 1” claims.

## Release and verification record

- Source: `scripts/generate_site.py`.
- Generated output: `public/services/seo-consulting/index.html` and shared navigation snippets in `public/`.
- Build result: `python scripts/generate_site.py` generated 53 indexable pages; `git diff --check` passed; the target page's canonical, metadata, intent H1, internal links, and JSON-LD were checked locally.
- PR: [#48](https://github.com/Sree278/sreejith-digital/pull/48), merged at 19:19:41 UTC on 3 December 2026; production version `2026-12-04.1`.
- Cloudflare Production deployment: commit `15589b21ab18564229e86f0bf3146699354f078c`, version ID `e56c0880`, Ready with 100% traffic at 19:23:35 UTC.
- Live checks: `/version.txt` and `/services/seo-consulting/` returned HTTP 200; version file reports `2026-12-04.1` and 53 indexable pages. Confirmed live title, canonical URL, commercial H1, cross-sector copy/FAQ, ₹8,000 starting price, both buyer-guide links and Mindtech case-study proof.
- GitHub Actions run [47183764884](https://github.com/Sree278/sreejith-digital/actions/runs/47183764884) confirmed the changed build was live, submitted 53 URLs, and received HTTP 200 from IndexNow. This confirms endpoint acceptance only, not crawling, indexing or ranking.
- Search Console was manually reviewed on 4 Dec. Its selected 28-day report showed 280 impressions, 0 clicks, 0% CTR and average position 78.6; the chart showed dates only from 26 Nov through 1 Dec. Leading visible queries included “seo consultant in kerala” (9 impressions), “seo expert in kerala” (8) and “seo expert in thrissur” (9), all with 0 clicks. This is an incomplete recent baseline and predates meaningful post-release measurement; no ranking gain or qualified-enquiry outcome is attributed to the release.

## Remaining evidence work

1. After a complete Search Console window is available, compare home and consultant-page queries/CTR and confirm indexing/canonical status; the 4 Dec view is only a partial baseline.
2. Review qualified enquiries and client outcomes; no impressions-only success claim.
3. Strengthen independent entity evidence using accurate owner-approved professional profiles, genuine reviews and client-authorized mentions. Do not publish a client link or profile on another party's behalf without permission.
4. Select any future local-page or paid-market test from current demand and lead evidence, giving North/South tier 1/2 cities equal research attention and Kerala statewide coverage.
