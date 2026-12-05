# Free SEO review conversion journey

5 December 2026. Focus on mobile visitors arriving from the Kerala ad and organic search. Intended outcome is more successfully submitted review enquiries. A layout check cannot establish a conversion lift.

## Research findings

- **F1 · Review form.** The research run at 390px put the form at y=1,712px. The hero and three benefit cards came before it. Name, business email, website and enquiry consent were required. The service and budget selects and 150px message field were visible by default. The budget note explained that ad spend was separate. In the implementation baseline the form started at y=1,659px.
- **F2 · Kerala landing page.** The mobile hero presented the Home state label twice and three chips before the in-flow action. The only first-screen review action was fixed at the bottom. Its button covered a 52px vertical section of the pricing paragraph in the baseline. The first-screen action had no adjacent case evidence.
- **F3 · Optional measurement.** Research saw the consent banner occupy about a third of the mobile screen and sit over journey content. This run measured a 204px panel on an 844px screen after scrolling, about 24% before counting the bottom whitespace and fixed action. The consent choices both started off.

## Implementation and browser measurements

Before is the live site with asset version `2026-12-05.2`. After is the generated branch served locally. Measurements are CSS pixels in Chromium at scroll position zero unless noted. A CTA counts as visible when the full button fits in the initial viewport, before the delayed consent prompt.

| Check | 390×844, before → after | 1366×900, before → after |
| --- | --- | --- |
| Review form top | 1,659 → 427 | 1,225 → 538 |
| Review submit button top / first screen | 2,503 / no → 779 / yes | 1,815 / no → 824 / yes |
| Kerala hub in-flow CTA | 953 / no → 465 / yes | 697 / yes → 573 / yes |
| Kochi hero in-flow CTA | Absent → 521 / yes | Absent → 506 / yes |
| Kerala fixed CTA at load | Visible → hidden | Hidden → hidden |
| Kerala fixed CTA over text | Pricing paragraph y=765–841 and button y=780–832 → scrolling content ends at y=768 and the dock starts at y=780 | Fixed CTA absent in both |
| Horizontal overflow | None → none | None → none |
| Enquiry consent label tap height | 39 → 44 minimum | 21 → 44 minimum |

All nine Kerala pages passed the after checks. Hero buttons were 50px tall and within the first screen at both widths. On mobile the 52px dock appeared after the hero CTA passed behind the header, reserved a separate strip below the scrolling content, and hid when another conversion section or the footer came into view. The form inputs, disclosure, consent label and submit control measured at least 44px. The moved case study link uses published Mindtech evidence from 6 November 2026.

On both widths, the original keyboard order was name, email, website, service, budget, message, consent, privacy link, submit. The collapsed form now skips the three optional fields and adds a focus stop for the disclosure after Website. Opening it with Enter restores service, budget and message to the tab order before consent. All seven fields kept labels, and a restored optional draft opened the disclosure.

The browser sent two test enquiries to the repository Worker handler on loopback, one with a restored message and one with the optional fields collapsed. The Worker used in-memory KV and a test email binding, returned `delivered: true`, and the browser reached the thank-you page with the matching reference each time. The generator produced 53 indexable pages and all ten measurement tests passed. Device Safari, real mail delivery, production tracking and conversion lift remain unverified.

## Screenshot paths

Playwright saved the screenshots under `C:/Users/Administrator/Documents/ChatGPT/ux-conversion-journey-evidence/`.

| View | 390×844 before / after | 1366×900 before / after |
| --- | --- | --- |
| Review form journey | `before-review-390.png` / `after-review-390.png` | `before-review-1366.png` / `after-review-1366.png` |
| Kerala hub | `before-kerala-390.png` / `after-kerala-390.png` | `before-kerala-1366.png` / `after-kerala-1366.png` |
| Kochi | `before-kochi-390.png` / `after-kochi-390.png` | `before-kochi-1366.png` / `after-kochi-1366.png` |
| Mobile prompt and dock after scroll | `before-kerala-consent-390.png` / `after-kerala-dock-390.png` | — |

## Consent banner proposal for a separate review

Try a compact prompt with one line: “Optional analytics and Google Ads measurement are off unless you turn them on.” Give **Reject optional** and **Save choices** the same size, contrast and prominence in the first layer. Put two separately labelled, unchecked boxes behind a keyboard-accessible **Choose** disclosure. Save applies only the explicit selections. Keep the privacy details and the footer control for changing or withdrawing a choice.

The short layer needs to name both purposes so the disclosure does not hide what visitors are choosing. Avoid treating closing the banner, scrolling, or saving with both boxes off as consent. Review the applicable rules before release, including purpose disclosure, ease of rejection and withdrawal, and visual parity. The EDPB task force report is a useful reference on these risks where EU rules apply. [EDPB cookie banner report](https://www.edpb.europa.eu/documents/task-force-report/report-of-the-work-undertaken-by-the-cookie-banner-taskforce_en)

The current consent banner copy, layout, defaults and actions ship as before. After release, review delivered review enquiries against comparable mobile traffic periods and separate paid from organic where consent and attribution permit.
