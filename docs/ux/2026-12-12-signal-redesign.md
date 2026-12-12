# Signal redesign (12 Dec 2026, release 2026-12-12.4)

**Asked by:** Sree, 12 Dec 2026: "Can you make the website Awards Grade design ? Its just plain text like editorial", then "make evrything live in production grade quality".

**Scope:** stylesheet only. Every URL, title, heading, paragraph, schema block, internal link, form field, tracking script, the spam guard and the privacy page are unchanged (regression gate PASS).

## Idea

The site sells Google positions, so its signature is a results-page position: marigold rank badges on deep backwater ink, used in the home hero results card and echoed in the step tiles. Everything else stays quiet: cool paper, white cards, one accent, one serif.

## Tokens

| Role | Value |
| --- | --- |
| Ink band (hero, page hero, CTA, footer) | `#0F2A26`, panel `#173832` |
| Paper (body) | `#F4F6F2`, soft `#EAF0EC` |
| Text / muted | `#13211E` / `#4B5A55` |
| Link and eyebrow | forest `#0B5A37` |
| Accent (primary button, badges, hover rule) | marigold `#F0A61E`, edge `#A86F00` |
| Text on ink / muted / accent | `#F4F6F2` / `#B9CAC2` / `#F6C35C` |
| Headings | Fraunces 600 (already self-hosted) |

## Contrast (WCAG 2.2)

| Pair | Ratio |
| --- | ---: |
| Text on paper | 15.3 |
| Muted on paper / white | 6.7 / 7.3 |
| Forest link on paper | 7.6 |
| Ink text on marigold button | 7.4 |
| Text on ink | 14.0 |
| Muted on ink / ink panel | 8.9 / 7.5 |
| Accent on ink / ink panel | 9.3 / 7.8 |
| Marigold button edge on paper (non-text) | 3.9 |

## Motion

One moment: the hero results rows rise in, 0.08 s apart, inside `prefers-reduced-motion: no-preference`. Hover: card top rule turns marigold, button arrow nudges. Nothing scroll-triggered.

## Fixes carried in

- Inline links inside sentences were `inline-flex` with a 44px minimum height, which broke lines. Prose links are now inline and underlined.
- Desktop nav no longer gets the mobile menu background; the dropdown chevron is a CSS chevron instead of a glyph.
- Forced-colours (Windows high contrast) fallback for buttons, cards and bands.

## Checked before merge

Owner's Chrome, branch stylesheet loaded into the live pages: desktop 1536px and phone 390px on home, Kerala hub, free SEO review, Mindtech case study, a Kerala guide, contact and the dental clinics sector page.

## Rollback

Revert the PR's merge commit; Cloudflare redeploys main.

## Graphics (release 2026-12-12.5)

- Journey diagram, five steps from search to a traced enquiry: home page and the dental, Ayurveda and builders sector pages. Ordered list markup, line icons in ink circles, last step marigold. Vertical on phones.
- Demand bars in the sector search-volume tables (Semrush, 12 December 2026), scaled to the largest row; numbers kept as text.
- Audit-sheet illustration (decorative) on sector audit sections and the free review page.
- Case study: page-one ladder of the five recorded positions (6 November 2026) and a before/after panel (August 2026 baseline vs 6 November 2026), each with a text equivalent.
- No images, no scripts, no new fonts. Rollback: revert the graphics PR's merge commit.
