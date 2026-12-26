# Design pass (26 Dec 2026, release 2026-12-26.2)

**Asked by:** Sree, 26 Dec 2026: "/hallmark design". No Hallmark command is installed in the workspace, so it did not run. Its published rules were read and used as a checklist: no identical card grids, no decorative numbering, nothing invented, colours only from the site's own palette, checks at 320, 360, 375, 414 and 768px.

**Scope:** layout and styling of the shared parts, on every page. The "Signal" identity of 12 December stays: ink bands, cool paper, marigold for positions, Fraunces headings, photos and diagrams.

## Idea

What a card does decides how it looks. Before, a price, a service, a city, a proof step and a plain statement all sat in the same white box, so nothing stood out and phones stacked them one per screen.

| Layout | Used for | Where |
| --- | --- | --- |
| `sheet` | Text that links nowhere: one ruled panel, so it no longer looks clickable | What is covered, principles, local market |
| `index` | Links to pages without a picture: rows | Guides, cities |
| `tiles` | Services: a small diagram of the work beside the text | Home, services, related services |
| `photos` | Pages with a photo; a thumbnail row on phones | Markets, sectors |
| `lead` | One large card, the rest as rows | Industries, case studies |
| `stages` | A sequence on a line | Case study steps on the home page |

`card_layout()` in `scripts/generate_site.py` picks the layout from the content, so new lists follow without extra work. The whole card is the link.

## What changed for a visitor

- **Phone home page 25% shorter:** 21,159px to 15,878px at 390px wide (25.1 to 18.8 screens of 844px).
- **Prices lead their panel,** with a bar comparing the hours. The figures did not change.
- **The home page shows the case study result** (0 of 15 priority keywords in August 2026, 5 terms on page 1 on 6 November 2026) with the panel the case study page already had. No new claim.
- **Contact page:** the phone and WhatsApp panel comes first beside the form; the empty area under the form is gone.
- **Desktop menu** ends on the page's right edge.

## Faults found and fixed

- On 360px phones the cookie box cut off "Save choices".
- On the thank-you and 404 pages the main sentence was pale green on near-white (contrast 1.6 to 1). It now passes 4.5 to 1.
- Seven pages scrolled sideways on 320px phones, the case study also at 360px.
- Form text was 14.7px, which makes iPhones zoom in on tap. It is now 16px.
- The send button looked the same while an enquiry was being sent. It now dims as well as showing the existing "Sending…" line.
- "Not a fit if" and "Common search friction" lists had ticks, as if they were benefits.
- The case study's closing button linked to the case study itself.
- The comparison tables on the hire and services pages were cut off or squeezed on phones. They now stack, using the pattern the contractor page already had.

## Checks

- `scripts/check_site_regression.py` against main's build (with only the browser-bar colour aligned): titles, descriptions, H1/H2, canonicals, schema, forms, scripts, sitemap and robots unchanged. Two intended differences remain: the case study page no longer links to itself, and `/industries/` lost seven repeated labels ("Industry", "Sector"), 2.2% of its words against a 2% limit.
- `node --test tests/measurement.test.mjs`: 31 of 31. `main.js` is byte-identical.
- Local browser check of all 63 pages at 320, 360, 375, 414, 600, 768, 900, 1024, 1280 and 1440px: no sideways scroll, no cut-off text. Text contrast and tap sizes checked at 414 and 1280px: no failures.
- Keyboard: the focus ring surrounds the whole card. Reduced-motion and forced-colours rules kept.
- Stylesheet 15.7 KB to 20.4 KB compressed. Live speed not measured.
- Not verified: real iPhone and Android devices, and any effect on enquiries.

## Before and after

![Services on a phone](2026-12-26-design-pass/1-services-phone.jpg)
![Prices on a phone](2026-12-26-design-pass/2-prices-phone.jpg)
![Case study on the home page](2026-12-26-design-pass/3-case-study-computer.jpg)
![Cookie box on a small phone](2026-12-26-design-pass/4-cookie-box-small-phone.jpg)
![Thank-you page on a phone](2026-12-26-design-pass/5-thank-you-page-phone.jpg)
![Industries on the home page](2026-12-26-design-pass/6-industries-computer.jpg)

## Rollback

Revert the PR's merge commit; Cloudflare redeploys main.
