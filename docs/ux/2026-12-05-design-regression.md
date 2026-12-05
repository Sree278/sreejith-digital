# Generated site regression report

**PASS** · 55 → 55 HTML routes, 53 → 53 indexable.

Checks: titles, metadata, H1/H2, canonicals, parsed JSON-LD, internal link sets, form controls, tracking scripts, sitemap, robots and main copy word counts (±2%).

| Kerala city URL | Before inlinks | After inlinks |
| --- | ---: | ---: |
| /locations/kerala/calicut/ | 52 | 52 |
| /locations/kerala/kannur/ | 52 | 52 |
| /locations/kerala/kochi/ | 52 | 52 |
| /locations/kerala/kollam/ | 52 | 52 |
| /locations/kerala/malappuram/ | 52 | 52 |
| /locations/kerala/palakkad/ | 52 | 52 |
| /locations/kerala/thrissur/ | 52 | 52 |
| /locations/kerala/trivandrum/ | 52 | 52 |

## Main copy word count changes

| URL | Before | After | Difference |
| --- | ---: | ---: | ---: |
| / | 1319 | 1313 | -0.45% |

## Full tap target audit

Baseline is a fresh build of `origin/main` at `9b06846` after PR #56. The candidate is release `2026-12-05.5`. The original Direction B report above compares an earlier baseline.

Playwright Chromium swept all 55 generated routes at 390×844 and 1366×900. It inspected visible `a`, `button`, `input`, `select`, `textarea` and `summary` boxes and flagged either dimension below 44 CSS px. Each sweep included opened navigation, disclosures and optional measurement controls, plus the skip link when focused. Hidden controls and honeypots were excluded. Counts are distinct undersized elements per route; both widths yielded the same counts.

| Page type | Routes | Main baseline | Links sized | Checkboxes sized | Final with review spacing |
| --- | ---: | ---: | ---: | ---: | ---: |
| Home | 1 | 11 | 2 | 0 | 0 |
| Services | 10 | 99 | 20 | 0 | 0 |
| Industries | 6 | 65 | 12 | 0 | 0 |
| Locations | 18 | 206 | 36 | 0 | 0 |
| Resources | 11 | 172 | 22 | 0 | 0 |
| Case studies | 2 | 27 | 4 | 0 | 0 |
| Enquiry | 2 | 23 | 6 | 0 | 0 |
| Other | 5 | 47 | 10 | 0 | 0 |
| **Total at each width** | **55** | **650** | **112** | **0** | **0** |

Horizontal overflow affected zero routes at both widths in every checkpoint. Padding and gaps on the mobile review page kept its submit button in the first screen, with the bottom at y=832px against y=829px at baseline. The optional measurement prompt grew by 25px from the larger link and controls. Both optional checkboxes started off, pointer clicks near the edge and Space toggled them, rejection still closed the prompt, and the prompt cleared the Kochi dock.

The generator and 10 measurement tests passed at each implementation checkpoint. The unchanged regression gate passed against fresh main with zero word-count differences and 52 inlinks per Kerala city. Generated HTML changes consist of asset version references. CSS and release markers are the only other site changes.
