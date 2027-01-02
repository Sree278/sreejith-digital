#!/usr/bin/env python3
"""Generate the static HTML website for sreejithdigital.com.

The generated files are committed to public/, which is the static asset
directory used by both Cloudflare Workers static assets and Cloudflare Pages.
Run this script from anywhere to regenerate every page and the sitemap:

    python3 scripts/generate_site.py
"""

from __future__ import annotations

import csv
import hashlib
import json
import math
import re
from html import escape, unescape
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SITE_ROOT = REPO_ROOT / "public"
PAGE_DATES_FILE = REPO_ROOT / "scripts" / "page_dates.json"
BASE_URL = "https://sreejithdigital.com"
SITE_NAME = "Sreejith Digital"
CONTACT_EMAIL = "hello@sreejithdigital.com"
LAST_UPDATED = "2026-11-27"
PRIVACY_UPDATED = "2026-12-12"
SITE_UPDATED = "2027-01-02"
SITE_VERSION = "2027-01-02.1"
ASSET_VERSION = "2027-01-02.1"  # Update when the shared stylesheet or script changes.
SEO_STARTER_FEE = "₹8,000"
SEO_STARTER_HOURS = 8
SEO_HOURLY_FEE = "₹1,000"
DEFAULT_DESCRIPTION = (
    "SEO expert in India, based in Chennai. SEO services for technical, "
    "local and AI search — with dated client results, not ranking promises."
)
HOME_TITLE = "Freelance SEO Expert in India | Sreejith Digital"
HOME_DESCRIPTION = (
    "Freelance SEO expert and independent consultant in India, based in Chennai. "
    "Technical, local and AI search SEO, with dated results, not ranking promises."
)

# ---------------------------------------------------------------------------
# Owner / entity details. Only confirmed facts go here; optional lists render
# nothing while they are empty, so no placeholder ever reaches a live page.
# ---------------------------------------------------------------------------
OWNER_NAME = "Sreejith"  # first name only — privacy preference (29 Nov 2026)
OWNER_JOB_TITLE = "SEO consultant"
OWNER_BASE_CITY = "Chennai"
OWNER_SEO_SINCE = 2015
WORKING_HOURS = ("09:00", "18:00")  # IST, Monday to Friday (days assumed; confirm with owner)
OWNER_LOCALITY = "Perungalathur"
OWNER_POSTAL_CODE = "600063"  # area-level address only: no street or flat is published
TURNSTILE_SITE_KEY = "0x4AAAAAAGW5sEQeVXFwtYXI"  # Cloudflare Turnstile site key (public). Leave empty until the owner creates one.
OWNER_ORIGIN = "Thrissur, Kerala"  # owner-confirmed home town, 27 Nov 2026
OWNER_PHOTO = ""  # e.g. "/assets/img/sreejith.jpg" once a real headshot is added
OWNER_PROFILES: dict[str, str] = {
    # Fill only with verified public profiles. See the B3 checklist in docs/seo-briefs/.
    "Google Business Profile": "",
    "LinkedIn": "https://www.linkedin.com/in/freelance-seo-consultant-india/",  # owner's own profile, checked 11 Dec 2026
    "Clutch": "",
    "GoodFirms": "",
    "DesignRush": "",
    "Sortlist": "",
    "ProvenExpert": "",
    "about.me": "",
}
OWNER_LANGUAGES: list[str] = ["English", "Malayalam"]  # owner-confirmed 27 Nov 2026
OWNER_KNOWS_ABOUT = [
    "Search engine optimization",
    "Technical SEO",
    "Local SEO",
    "Structured data",
    "Generative engine optimization",
    "Answer engine optimization",
    "Multi-location SEO",
    "Web analytics",
]

# Work history, newest first. Add employers and projects only once confirmed.
EXPERIENCE: list[dict] = [
    {
        "period": "2026",
        "role": "SEO, website and release lead",
        "org": "Mindtech Solutions — MEP, HVAC and fit-out contractor",
        "summary": (
            "Ran search strategy, the website, privacy-safe lead tracking and "
            "production releases for a contractor working across India. Results "
            "include page-1 Google positions in Bengaluru and Delhi NCR and a "
            "national Google AI Overview citation."
        ),
        "href": "/case-studies/mindtech-solutions-mep-seo/",
    },
]

# Google Consent Mode v2, advanced mode: GTM loads on every visit with analytics
# and ads consent "denied" until the visitor opts in (consent banner). While
# denied, the GA4 tag sends cookieless pings only; Clarity, Google Ads and the
# engagement tags still require consent inside GTM.
# Google Tag Manager is the single loader: GA4 (G-EP5M7JTRXK), Microsoft Clarity
# (zkbxk7xkbk) and future Google Ads conversion tags live in the GTM container.
# Leave GA4_MEASUREMENT_ID and CLARITY_PROJECT_ID empty while GTM is set, or
# those tools would load twice.
GTM_CONTAINER_ID = "GTM-K4MJL3SM"
GA4_MEASUREMENT_ID = ""  # direct-load fallback only, e.g. "G-XXXXXXXXXX"
CLARITY_PROJECT_ID = ""  # direct-load fallback only, e.g. "abcd1234ef"

# Enquiries POST here (Cloudflare Worker in worker/index.js). If the endpoint is
# not configured yet, main.js falls back to preparing an email instead.
ENQUIRY_ENDPOINT = "/api/enquiry"

OG_IMAGE = "/assets/img/og-image.png"

# Free photos (Unsplash Licence: free for commercial use, no permission needed;
# licence read 12 Dec 2026). Files are self-hosted under /assets/img/photos/
# (AVIF + WebP at several widths) and /assets/img/og/ (1200x630 JPEG).
# Credits: docs/image-credits.md and the privacy page.
PHOTO_DIR = "/assets/img/photos"
PHOTOS: dict[str, dict[str, str]] = {
    "kerala": {"alt": "Kettuvallam houseboat on a palm-lined Kerala backwater", "by": "pavi_thra_", "id": "29ezCWtMtnM"},
    "kochi": {"alt": "Chinese fishing nets on the Kochi waterfront at dusk", "by": "gaurav kumar", "id": "33Z4FsBTiAY"},
    "chennai": {"alt": "Chennai Central railway station with auto-rickshaws in front", "by": "Ahamed Sameel", "id": "8T7urQLgX6g"},
    "bengaluru": {"alt": "Aerial view of Bengaluru with green trees and the city skyline", "by": "Mahadev Ittina", "id": "vJ94Yh36524"},
    "hyderabad": {"alt": "The Charminar in Hyderabad seen from below against the sky", "by": "Its me Pravin", "id": "V82L12ZcBLM"},
    "delhi": {"alt": "India Gate in New Delhi under a pink evening sky", "by": "shalender kumar", "id": "XjKaPInYVCM"},
    "tamilnadu": {"alt": "Painted gopuram of the Meenakshi Amman Temple in Madurai, Tamil Nadu", "by": "Priya Singh", "id": "euPcmfnuOe8"},
    "dental": {"alt": "Bright dental clinic treatment room with a patient chair", "by": "Benyamin Bohlouli", "id": "e7MJLM5VGjY"},
    "ayurveda": {"alt": "Brass dhara vessel used for Ayurvedic shirodhara treatment", "by": "Charanjeet Dhiman", "id": "kvf5kfVMqng"},
    "interiors": {"alt": "Modern living room interior with a grey sofa and shelving", "by": "Prydumano Design", "id": "vIbxvHj9m9g"},
    "mep": {"alt": "Insulated ductwork and pipes running through a building", "by": "Compagnons", "id": "yZmHFF-g-W0"},
    "ecommerce": {"alt": "Pile of cardboard shipping boxes sealed with blue tape", "by": "Rohit Choudhari", "id": "qO2ztAz5g7A"},
    "analytics": {"alt": "Website analytics charts on a laptop screen", "by": "Luke Chesser", "id": "JKUTrJ4vK00"},
    "desk": {"alt": "Open notebook, pen and pencils on a wooden desk", "by": "Clay Banks", "id": "n9AaeihA9HI"},
}
PAGE_PHOTO: dict[str, str] = {
    "/about/": "desk",
    "/contact/": "desk",
    "/hire-freelance-seo-consultant/": "desk",
    "/free-seo-review/": "analytics",
    "/services/": "analytics",
    "/services/seo-consulting/": "desk",
    "/services/seo-services/": "analytics",
    "/services/technical-seo/": "analytics",
    "/services/analytics-reporting/": "analytics",
    "/services/ai-search-optimization/": "analytics",
    "/services/google-ads-management/": "analytics",
    "/services/content-strategy/": "desk",
    "/services/local-seo/": "chennai",
    "/services/website-design/": "interiors",
    "/industries/": "mep",
    "/industries/construction-mep-contractors/": "mep",
    "/industries/ecommerce/": "ecommerce",
    "/industries/b2b-saas/": "analytics",
    "/industries/professional-services/": "desk",
    "/industries/local-multi-location/": "chennai",
    "/industries/dental-clinics-kerala/": "dental",
    "/industries/ayurveda-centres-kerala/": "ayurveda",
    "/industries/builders-interior-designers-chennai/": "interiors",
    "/case-studies/": "mep",
    "/case-studies/mindtech-solutions-mep-seo/": "mep",
    "/locations/": "bengaluru",
    "/locations/chennai/": "chennai",
    "/locations/chennai/tambaram/": "chennai",
    "/locations/chennai/velachery/": "chennai",
    "/locations/chennai/omr/": "analytics",
    "/locations/chennai/porur/": "chennai",
    "/locations/chennai/anna-nagar/": "chennai",
    "/locations/chennai/ambattur/": "mep",
    "/locations/bengaluru/": "bengaluru",
    "/locations/hyderabad/": "hyderabad",
    "/locations/delhi-ncr/": "delhi",
    "/locations/kerala/": "kerala",
    "/locations/kerala/kochi/": "kochi",
    "/locations/kerala/calicut/digital-marketer/": "kerala",
    "/locations/kerala/kochi/digital-marketer/": "kerala",
    "/locations/tamil-nadu/": "tamilnadu",
    "/resources/": "desk",
    "/resources/technical-seo-audit-checklist/": "analytics",
    "/resources/practical-seo-measurement/": "analytics",
    "/resources/geo-aeo-what-to-expect/": "analytics",
    "/resources/seo-vs-google-ads-india/": "analytics",
    "/resources/seo-cost-india/": "desk",
    "/resources/seo-cost-kerala/": "analytics",
    "/resources/seo-consultant-vs-agency-india/": "desk",
    "/resources/choose-seo-consultant-india/": "desk",
    "/resources/choosing-seo-keywords-that-convert/": "desk",
    "/resources/choose-seo-expert-kerala/": "kerala",
    "/resources/local-seo-foundation-checklist/": "chennai",
    "/resources/local-seo-indian-businesses/": "chennai",
    "/resources/location-pages-without-doorway-risk/": "bengaluru",
}


def photo_for(path: str | None) -> str | None:
    """The photo a page uses for its banner, card thumbnail and share image."""
    if not path:
        return None
    if path in PAGE_PHOTO:
        return PAGE_PHOTO[path]
    parts = path.strip("/").split("/")
    if len(parts) == 3 and parts[0] == "locations" and parts[1] == "kerala":
        return "kerala"
    if len(parts) == 3 and parts[0] == "locations" and parts[1] == "tamil-nadu":
        return "tamilnadu"
    return None


def photo_picture(key: str, *, kind: str, sizes: str, alt: str, eager: bool = False) -> str:
    """A <picture> with AVIF and WebP at several widths; width/height reserve the space."""
    if kind == "banner":
        widths, height_ratio, stem = (640, 1024, 1500), 773 / 1500, f"{PHOTO_DIR}/{key}"
    else:
        widths, height_ratio, stem = (480, 800), 2 / 3, f"{PHOTO_DIR}/{key}-thumb"

    def srcset(ext: str) -> str:
        return ", ".join(f"{stem}-{w}.{ext} {w}w" for w in widths)

    width = widths[-1]
    height = round(width * height_ratio)
    loading = ' fetchpriority="high"' if eager else ' loading="lazy"'
    return (
        f'<picture><source type="image/avif" srcset="{srcset("avif")}" sizes="{sizes}">'
        f'<source type="image/webp" srcset="{srcset("webp")}" sizes="{sizes}">'
        f'<img src="{stem}-{widths[1]}.webp" width="{width}" height="{height}" '
        f'alt="{e(alt)}" decoding="async"{loading}></picture>'
    )


# Pages whose form sits right under the hero: no banner, so the form stays in view
# (they keep their share image).
NO_PLATE = {"/contact/", "/free-seo-review/"}


def page_plate(path: str) -> str:
    """Wide photo banner under a page hero (the page's LCP image)."""
    key = photo_for(path)
    if not key or path in NO_PLATE:
        return ""
    photo = PHOTOS[key]
    picture = photo_picture(
        key,
        kind="banner",
        sizes="(min-width: 1240px) 1200px, calc(100vw - 40px)",
        alt=photo["alt"],
        eager=True,
    )
    return (
        f'<figure class="page-plate">{picture}'
        f'<figcaption>Photo: {e(photo["by"])} on Unsplash</figcaption></figure>'
    )


# On phones a photo card is a row with a small thumbnail, so the browser can
# take the small file. Only the lead card keeps a full-width photo there.
CARD_PHOTO_SIZES = "(max-width: 640px) 112px, (min-width: 1000px) 390px, 45vw"
LEAD_PHOTO_SIZES = "(max-width: 900px) calc(100vw - 40px), 640px"


def card_media(href: str | None, sizes: str = CARD_PHOTO_SIZES) -> str:
    """Thumbnail for a card that links to a page with a photo."""
    key = photo_for(href)
    if not key:
        return ""
    picture = photo_picture(key, kind="thumb", sizes=sizes, alt="")
    return f'<div class="card__media">{picture}</div>'


def photo_credits_list() -> str:
    items = "".join(
        f'<li>{e(photo["alt"])}: photo by {e(photo["by"])}, '
        f'<a href="https://unsplash.com/photos/{e(photo["id"])}">on Unsplash</a></li>'
        for photo in PHOTOS.values()
    )
    return f'<ul class="photo-credits">{items}</ul>'


def page_og_image(path: str) -> tuple[str, str] | None:
    key = photo_for(path)
    if not key:
        return None
    return f"/assets/img/og/{key}.jpg", PHOTOS[key]["alt"]
PERSON_ID = BASE_URL + "/about/#person"
BUSINESS_ID = BASE_URL + "/#business"
WEBSITE_ID = BASE_URL + "/#website"
CASE_STUDY_URL = "/case-studies/mindtech-solutions-mep-seo/"
HIRE_URL = "/hire-freelance-seo-consultant/"
RESULTS_DATE = "6 November 2026"
AI_CITATION_DATE = "25 November 2026"

# Dated, publicly observable Google positions for the client (Google India).
CLIENT_RANKINGS = [
    {"term": "Retail fit-out contractor", "city": "Bengaluru", "position": 1},
    {"term": "MEP contractor", "city": "Bengaluru", "position": 3},
    {"term": "MEP contractor", "city": "Delhi NCR", "position": 4},
    {"term": "Fire protection contractor", "city": "Bengaluru", "position": 5},
    {"term": "HVAC contractor", "city": "Bengaluru", "position": 8},
]
NOVEMBER_MEP_CHECK = (
    "On 30 November 2026, a Google India check from Kerala showed Mindtech’s city pages at #7 for "
    "“MEP contractors in Chennai” and “MEP contractors in Delhi”, and #5 for “MEP contractors in Delhi NCR”. "
    "For “MEP contractors in Hyderabad”, the page was absent on the first check and #7 on the second. "
    "These positions count organic web results, excluding ads and Maps."
)
# Google Search Console averages for the client's own property, 24 Nov to 21 Dec 2026.
# Averages over four weeks, not one-day checks, so they are not compared with the 6 November snapshot.
SC_WINDOW = "24 November to 21 December 2026"
SC_AVERAGES = [
    ("MEP company in Bangalore", "3.9"),
    ("MEP companies in Bangalore", "5.2"),
    ("MEP companies in Hyderabad", "6.5"),
    ("Fire fighting contractors in Bangalore", "8.9"),
    ("MEP companies in Chennai", "9.2"),
    ("MEP contractors in Delhi", "10.6"),
    ("HVAC contractors in Hyderabad", "11.4"),
]
SC_NOTE = (
    f"Google Search Console average positions for Mindtech’s own site, {SC_WINDOW}. "
    "An average over four weeks, so it is not the same measure as the one-day checks above. "
    "Positions near 10 move between page 1 and page 2."
)


def search_console_block() -> str:
    rows = "".join(
        f'<tr><td>{e(term)}</td><td class="num">{pos}</td></tr>' for term, pos in SC_AVERAGES
    )
    return f'''<h3>Search Console averages, {e(SC_WINDOW)}</h3>
      <div class="table-wrap">
        <table class="data-table">
          <caption class="visually-hidden">{e(SC_NOTE)}</caption>
          <thead><tr><th scope="col">Search term</th><th scope="col" class="num">Average position</th></tr></thead>
          <tbody>{rows}</tbody>
        </table>
      </div>
      <p class="table-note">{e(SC_NOTE)} Searches for the company’s own name are left out because they show brand awareness, not new buyers.</p>'''


CLIENT_NOT_YET = [
    "Electrical contractor (Bengaluru)",
    "AC / HVAC AMC (Bengaluru)",
    "Building automation / BMS (Bengaluru)",
    "MEP contractor (Hyderabad)",
    "MEP contractor (Chennai)",
    "Google map pack (any city)",
]


def e(value: object) -> str:
    return escape(str(value), quote=True)


SERVICES = [
    {
        "slug": "seo-services",
        "name": "SEO Services",
        "short": "A connected organic growth programme, from diagnosis to delivery.",
        "page_heading": "Monthly SEO services for one website",
        "description": "End-to-end SEO services that connect technical health, search intent, content, and measurement.",
        "intro": (
            "A complete organic search programme for teams that want one clear "
            "roadmap instead of disconnected audits and one-off fixes."
        ),
        "audience": "Growing teams that need strategy and hands-on execution in one engagement.",
        "sections": [
            (
                "Monthly SEO services or SEO consulting: which fits",
                [
                    "Choose the monthly programme if you want the work done as well as planned: I find the problems, set the order, make or brief the changes and report every month.",
                    "Choose [SEO consulting](/services/seo-consulting/) if your own team will do most of the work and you need direction: an audit, a roadmap, a second opinion or a review before launch. Any hands-on work is written into the scope first.",
                ],
            ),
            (
                "What a month includes",
                [
                    f"Each plan is a set number of hours on one website: up to {SEO_STARTER_HOURS} on Starter, 10 on Growth and 12 on Advanced. The hours go to the top items on the roadmap we agreed, and a dated update each month says what was done, what changed and what comes next.",
                    "Work outside the plan is quoted separately before it starts.",
                ],
            ),
            (
                "What you need to provide",
                [
                    "Read-only access to Google Search Console and Google Analytics is usually enough to start. I never ask for your passwords, and you keep ownership of every account.",
                    "The work, and who makes each change, is agreed before we start. If your developers or writers publish the changes, I brief them and check the result.",
                ],
            ),
            (
                "How long results take",
                [
                    "Expect first movement in two to four months; competitive terms take longer.",
                    f"In the [published case study]({CASE_STUDY_URL}), an MEP contractor went from brand-only visibility at the August 2026 baseline to page 1 for five commercial terms on {RESULTS_DATE}. The same page lists what had not moved. It is one result, not a promise.",
                ],
            ),
            (
                "What is not included",
                [
                    "Ranking or lead guarantees: I do not give them. Advertising spend: ad budget and billing stay with you. Google Ads management: it has [its own plans](/services/google-ads-management/). Anything outside the agreed hours is quoted separately before it starts.",
                ],
            ),
        ],
        "included": [
            ("Search demand map", "Map priority topics to intent, funnel stage, and the pages that should own them."),
            ("Technical foundation", "Resolve crawl, indexation, page experience, and site architecture friction."),
            ("On-page improvement", "Refine titles, headings, internal links, and conversion paths on priority pages."),
            ("Content roadmap", "Turn gaps and opportunities into briefs your team can actually publish against."),
            ("Measurement", "Define meaningful conversions and report what changed, why, and what comes next."),
        ],
        "deliverables": [
            "Prioritised 90-day roadmap",
            "Technical findings log with owners and impact",
            "Keyword-to-URL map and content briefs",
            "Monthly performance commentary",
        ],
        "process": [
            ("Discover", "Understand the business model, audience, current data, and constraints."),
            ("Diagnose", "Review technical health, search visibility, content, competitors, and analytics."),
            ("Prioritise", "Agree on a small set of high-confidence actions with clear ownership."),
            ("Improve", "Implement, QA, measure, and refine the roadmap in regular cycles."),
        ],
        "faq": [
            ("Do you guarantee rankings?", "No ethical consultant can guarantee a specific ranking. The work focuses on durable improvements, clear priorities, and measurable business outcomes."),
            ("Can you work with our in-house team?", "Yes. Engagements can be hands-on, advisory, or a mix of both depending on your execution capacity."),
            ("How much do SEO services cost per month in India?", f"My plans for one website are {SEO_STARTER_FEE} a month for up to {SEO_STARTER_HOURS} hours, ₹10,000 for up to 10 and ₹12,000 for up to 12. A monthly update is included. One-off work is {SEO_HOURLY_FEE} an hour, and anything outside the plan is quoted first."),
            ("How long does SEO take to work?", "Expect first movement in two to four months. Competitive terms take longer, and I do not guarantee rankings."),
            ("What do I keep if we stop?", "Everything written for you: the roadmap, the findings log, the keyword-to-URL map and the content briefs. Your Search Console, Analytics and other accounts stay in your ownership throughout."),
            ("Do the plans cover more than one website?", "No. One website is included in each SEO plan."),
        ],
    },
    {
        "slug": "seo-consulting",
        "name": "SEO Consulting",
        "short": "Practical SEO advice and hands-on support for business owners and teams.",
        "page_heading": "Independent SEO consultant in India",
        "description": "Independent SEO consultant in India: one senior consultant, no agency layers. Evidence-led audit, prioritised roadmap and hands-on help. From ₹8,000 a month.",
        "intro": (
            "I work as an independent SEO consultant: you deal with me directly, "
            "not an account manager. I help business owners and teams understand what "
            "is limiting search visibility, which improvements matter first, and how "
            "to turn search into relevant enquiries—with support matched to your capacity."
        ),
        "audience": "Business owners, independent professionals and in-house teams across sectors who need a clear, evidence-led SEO plan and practical support matched to their capacity.",
        "sections": [
            (
                "Who you will work with",
                [
                    "I'm Sreejith. I have worked on SEO since 2015. I'm from Thrissur in Kerala, based in Chennai, and I work in English or Malayalam. You deal with me from the first review to the monthly report; there is no account manager and no junior team. Read [more about me and how I work](/about/).",
                ],
            ),
            (
                "When hourly consulting is enough",
                [
                    f"A single question does not need a monthly plan. At {SEO_HOURLY_FEE} an hour, jobs that fit hourly work include an audit before you hire anyone, a second opinion on a plan you have been given, a migration review and a working session with your in-house team.",
                ],
            ),
            (
                "Consulting or the monthly programme",
                [
                    "Consulting suits a team that will do most of the work itself and needs direction and review. If you want the work done as well as planned, the [monthly SEO programme](/services/seo-services/) is the better fit: the same person, with the hours spent on making or briefing the changes and a dated update every month.",
                ],
            ),
        ],
        "included": [
            ("Strategy sessions", "Working sessions that turn ambiguous goals into a focused search plan."),
            ("Objective audit", "Review search performance, crawl and indexing issues, priority pages, and content gaps using the data available."),
            ("Migration guidance", "Risk reviews and launch checklists for redesigns, replatforms, and domain changes."),
            ("Stakeholder alignment", "Explain recommendations and trade-offs so marketing, engineering and leadership can agree on ownership and priorities."),
            ("Quality assurance", "Review implementations before they reach production."),
        ],
        "deliverables": [
            "Written assessment with findings, evidence and recommended actions",
            "Prioritised roadmap with proposed owners and dependencies",
            "Decision log and implementation checklist",
            "Performance commentary and next actions, as agreed in scope",
        ],
        "process": [
            ("Align", "Clarify commercial goals, team structure, and the decisions that need support."),
            ("Review", "Inspect data, site architecture, content, and current ways of working."),
            ("Recommend", "Present options with trade-offs rather than a generic best-practice list."),
            ("Support", "Review agreed changes, answer implementation questions and discuss performance and next actions at the agreed cadence."),
        ],
        "faq": [
            ("Are you a freelance SEO consultant or an agency?", "I'm an independent SEO consultant, not an agency. You work with me directly, from the first review to the monthly report, and the scope is SEO: audit, technical fixes, content, local SEO and reporting. If you want ads, social media and design run together under one roof, an agency may suit you better."),
            ("Is this a retainer?", "It can be. Advisory support is usually most useful as a recurring monthly or quarterly engagement."),
            ("Will you write every brief?", "The scope is flexible. Some teams want strategy only; others want briefs and implementation review too."),
            ("Who implements the recommendations?", "That is agreed before work starts. Your developers or writers can implement the recommendations while I provide direction and review; any hands-on work is specified in the scope."),
            ("Do you work with businesses across sectors?", "Yes. The work starts with your business goals, customers, website and available search evidence—not a sector template. I scope recommendations around the opportunity and the delivery capacity you have."),
            ("What will an audit or roadmap show?", "An assessment can list the issue, supporting evidence, impact, recommended action and priority. A roadmap adds proposed ownership and dependencies, so your team can decide what to do first."),
            ("How much does an SEO consultant cost in India?", "My monthly SEO plans for one website start at ₹8,000 for up to 8 hours. One-off SEO support is ₹1,000 per hour. The work and who implements it are agreed in advance; extra work is quoted separately."),
            ("SEO consultant or SEO agency: which should I choose?", "Choose an agency if you need ads, social media, design and SEO delivered by one team. Choose a consultant if you want one accountable specialist to set the strategy, review the work and report results. The guide on consultant versus agency in India sets out the questions to ask either one."),
        ],
    },
    {
        "slug": "local-seo",
        "name": "Local SEO",
        "short": "Make location-led searches easier to find, trust, and convert.",
        "page_heading": "Local SEO services for service-area and multi-location businesses",
        "description": "Local SEO for service-area businesses and multi-location teams, including profiles, pages, and reputation signals.",
        "intro": (
            "Build a consistent local presence across search results, map surfaces, "
            "business profiles, and well-structured location pages."
        ),
        "audience": "Businesses that serve defined cities, regions, or a network of physical locations.",
        "sections": [
            (
                "What local SEO covers",
                [
                    "Local SEO makes a business easy to find, check and contact for searches tied to a place. For a shop, clinic or office that people visit, that starts with a complete Google Business Profile. For a service-area business, it means pages that describe each service in each city you really serve, and proof that you operate there.",
                    "It is a different job from national SEO. Map results lean on profile accuracy, reviews and distance, while organic results lean on useful pages. Most local work fixes the basics first, then adds pages and trust signals where real demand exists.",
                ],
            ),
            (
                "Who can have a Google Business Profile",
                [
                    "Google offers a Business Profile to a business that has a location customers can visit, or that travels to customers where they are. If you serve customers at their place and not yours, the profile is set up as a service-area business: one profile, a defined service area and the address hidden.",
                    "A rented mailing address that you do not work from does not qualify. I check the profile against [Google's guidelines for representing your business](https://support.google.com/business/answer/3038177?hl=en) and list what to correct, because a profile that breaks them can be suspended.",
                ],
            ),
            (
                "What I check first",
                [
                    "I start with the facts every other signal depends on: the business name as it appears on the signboard, the primary and secondary categories, services, hours, phone number and website link on the profile, and whether the same details appear on your site and on the listings that matter in your market.",
                    "Then I look at the website itself: whether each service has its own page, whether city pages exist for places you serve, and whether titles, headings and structured data say the same thing as the profile. Review volume, recency and your replies come next, with a process that stays inside each platform's rules. You get a prioritised list, not a long audit nobody reads.",
                ],
            ),
            (
                "City pages that are not doorway pages",
                [
                    "A city page is worth publishing only if it stops being true when you swap in another city's name. If a page would still read correctly after that swap, it is a template, and Google can treat a set of them as doorway pages. A useful one names the local industries, the neighbourhoods you serve, how customers there search and what you can really offer in that place.",
                    "For businesses with several locations I plan the page set before anyone writes a word: which cities earn a page, which share one, and which get none yet. Read the longer guide on [location pages without doorway risk](/resources/location-pages-without-doorway-risk/), or see how a finished city page looks in my [Kerala city guides](/locations/kerala/).",
                ],
            ),
            (
                "Businesses with several locations",
                [
                    "Google's Business Profile guidelines give a business one profile for each real location; the exceptions are departments and individual practitioners such as doctors and lawyers, who may have their own. A service business with more than one base is allowed a profile for each only when each has its own staff and its own service area.",
                    "I apply the same test to pages: a real location gets its own page with its own detail, and locations that share one team share one page. For how this works across a network of branches, see [SEO for local and multi-location businesses](/industries/local-multi-location/).",
                ],
            ),
            (
                "How people search locally in India",
                [
                    "Indian local search has its own habits: people search in English, in a regional language such as Tamil or Malayalam, or in a mix; city names have more than one spelling (Bengaluru or Bangalore, Trivandrum or Thiruvananthapuram, Calicut or Kozhikode); and many buyers search from the Gulf for services back home. I write for the name your customers type, and keep the official name in your address and profile.",
                    "I work remotely from Chennai and I am from Thrissur. For examples of how this applies to a city, see [Thrissur](/locations/kerala/thrissur/), [Calicut](/locations/kerala/calicut/) and [Trivandrum](/locations/kerala/trivandrum/). I do not claim an office in any of them.",
                ],
            ),
            (
                "How progress is measured",
                [
                    "Local results are reported by location, not as one blended number: profile views and actions such as calls and direction requests, Search Console clicks and impressions for each city and service page, and enquiries that your team confirms came through search. Each report carries dates and says what changed, what did not and what I would do next.",
                    "I do not promise rankings. Profile fixes can show quickly; competitive map and organic positions usually take months, and the baseline tells us what is realistic for your market.",
                ],
            ),
        ],
        "included": [
            ("Profile review", "Improve category, service, content, and conversion details on business profiles."),
            ("Location architecture", "Design useful city and service-area pages instead of thin duplicated templates."),
            ("Consistency checks", "Review name, address, phone, and citation consistency across priority listings."),
            ("Review workflow", "Create a practical, policy-aware process for earning and responding to reviews."),
            ("Local structured data", "Add appropriate schema and verify key business information."),
        ],
        "deliverables": [
            "Location page blueprint",
            "Business profile action list",
            "Citation and consistency audit",
            "Review request workflow",
        ],
        "process": [
            ("Map", "Catalogue locations, service areas, profiles, and current local visibility."),
            ("Standardise", "Fix the business data and page structure that everything else depends on."),
            ("Build", "Create genuinely useful local pages and supporting trust signals."),
            ("Maintain", "Set a light cadence for profile updates, reviews, and location performance."),
        ],
        "faq": [
            ("Do you need a physical office in each city?", "No. Service-area businesses can build useful location relevance without pretending to have offices they do not operate."),
            ("Can one page target every city?", "Usually not. Distinct, genuinely useful pages perform better than a single page with a list of swapped city names."),
            ("Are you a local SEO company or an independent consultant?", "I'm an independent SEO consultant, not an agency. You work with me directly, and the scope is local SEO services: profiles, location pages, citations, reviews and reporting. If you also need ads, design and social media run together, an agency may fit better."),
            ("How long does local SEO take to show results?", "Profile and consistency fixes can show within weeks. Competitive map and organic positions usually take months, depending on competition and how established the business already is. The baseline review sets out what is realistic before you commit."),
            ("How much do local SEO services cost in India?", f"Monthly SEO plans for one website start at {SEO_STARTER_FEE} for up to {SEO_STARTER_HOURS} hours, and one-off work is {SEO_HOURLY_FEE} an hour. The plan and the work in it are agreed in writing first."),
            ("Can you get my business into the map results?", "I cannot promise it. Map results lean on profile accuracy, reviews and how close you are to the searcher, and the last of those is outside anyone's control. In my published case study the client reached page 1 of the organic results in two cities, and the map pack is listed there among the results that had not reached page 1."),
        ],
    },
    {
        "slug": "google-ads-management",
        "name": "Google Ads Management",
        "short": "Capture existing demand without wasting spend on unclear intent.",
        "page_heading": "Google Ads management: search campaigns, tracking and landing pages",
        "description": "Google Ads management focused on account structure, conversion quality, landing pages, and useful reporting.",
        "intro": (
            "Paid search works best when it is connected to a clear offer, reliable "
            "conversion data, and what you are learning from organic search."
        ),
        "audience": "Teams that need immediate demand capture or a cleaner, more accountable paid search account.",
        "included": [
            ("Account structure", "Organise campaigns around intent, margin, geography, and manageable budgets."),
            ("Query management", "Use search-term evidence to refine keywords, negatives, and match types."),
            ("Creative testing", "Write and test ads that match the promise on the landing page."),
            ("Conversion tracking", "Separate meaningful enquiries from low-value form fills and accidental clicks."),
            ("Landing page feedback", "Recommend changes to message match, page speed, and conversion friction."),
        ],
        "deliverables": [
            "Account build or cleanup plan",
            "Keyword and negative-keyword framework",
            "Conversion measurement checklist",
            "Monthly budget and performance commentary",
        ],
        "process": [
            ("Audit", "Review current campaigns, conversion data, landing pages, and wasted spend."),
            ("Rebuild", "Create a structure that makes intent and budget decisions easy to understand."),
            ("Launch", "Validate tracking, ads, targeting, and landing page experience."),
            ("Optimise", "Use clean query and conversion evidence to refine the account."),
        ],
        "faq": [
            ("Do you manage ad spend?", "Budget ownership and billing stay with the client. Recommendations and management cover the account configuration and optimisation."),
            ("Can paid and SEO share insights?", "Yes. Query data, conversion language, and landing page learning are useful across both channels."),
        ],
    },
    {
        "slug": "website-design",
        "name": "Website Design",
        "short": "Fast, clear websites designed around search intent and action.",
        "page_heading": "SEO-ready website design: fast static sites",
        "description": "SEO-aware website design and static front-end builds with clear information architecture and conversion paths.",
        "intro": (
            "A website should make the next step obvious, load quickly, and give "
            "both people and search engines a clean structure to understand."
        ),
        "audience": "Teams planning a new site, a redesign, or a lightweight static marketing site.",
        "included": [
            ("Information architecture", "Define a page structure that reflects services, audiences, and search demand."),
            ("Wireframes", "Plan hierarchy, proof, calls to action, and content before visual polish."),
            ("Responsive interface", "Build accessible layouts that work across desktop, tablet, and mobile."),
            ("Static implementation", "Ship fast HTML, CSS, and minimal JavaScript with no unnecessary dependencies."),
            ("Launch readiness", "Check metadata, redirects, canonical tags, analytics hooks, and Core Web Vitals basics."),
        ],
        "deliverables": [
            "Sitemap and page hierarchy",
            "Responsive design system",
            "Production-ready static HTML/CSS",
            "Pre-launch SEO and QA checklist",
        ],
        "process": [
            ("Define", "Agree on audiences, offers, pages, and the action each page should encourage."),
            ("Design", "Create a visual language and layout system around clarity and speed."),
            ("Build", "Implement accessible, responsive static templates."),
            ("Launch", "Verify redirects, metadata, forms, performance, and indexing."),
        ],
        "faq": [
            ("Do you work with a CMS?", "The static build can be handed off for CMS integration, or used as the design and front-end specification."),
            ("Will a redesign hurt SEO?", "It can. A redirect map, content inventory, and launch QA reduce that risk substantially."),
        ],
    },
    {
        "slug": "technical-seo",
        "name": "Technical SEO",
        "short": "Remove the crawl, indexing, and performance friction holding pages back.",
        "page_heading": "Technical SEO audits and implementation support",
        "description": "Technical SEO audits and implementation guidance for crawlability, indexation, speed, schema, and migrations.",
        "intro": (
            "Strong content cannot compensate for a site that search engines struggle "
            "to crawl, render, understand, or confidently index."
        ),
        "audience": "Large sites, complex templates, JavaScript-heavy pages, and teams preparing a migration.",
        "sections": [
            (
                "When a technical audit is worth paying for",
                [
                    "A technical audit earns its fee when something is stopping good pages from being found. The usual signs are pages listed as “Crawled – currently not indexed” or “Discovered – currently not indexed” in Search Console, traffic that fell after a redesign or a move to a new platform, several addresses showing the same content, and pages whose text only appears after JavaScript runs.",
                    "If your site is small, indexed and quick, an audit is probably not the first thing to buy. Clearer service pages and proof usually matter more, and the [free review](/free-seo-review/) will say so.",
                ],
            ),
            (
                "Where the evidence comes from",
                [
                    "I start with what Google itself reports: the Page indexing report, Crawl stats and URL Inspection in Search Console. Then I crawl the site to map internal links, status codes, redirects, canonical tags, robots rules and sitemaps, and compare the two views.",
                    "Every finding is reproduced by hand before it goes on the list. A tool can raise hundreds of warnings that come from one template; the job is to find that one cause, say how much it matters and write the fix once.",
                ],
            ),
            (
                "What the fix list looks like",
                [
                    "Each item has the same parts: the issue, the evidence for it, the pages or template it affects, how severe it is, the recommended fix, who owns it and the acceptance criteria that show the fix worked. Items are ranked, so your developers know what to ship first.",
                    "After a release I retest each item and check that Search Console shows the change we expected. An item is closed when the evidence says so, not when the ticket is marked done.",
                ],
            ),
            (
                "Redesigns, migrations and platform moves",
                [
                    "A redesign, a new content management system or a domain change is when rankings are most at risk: old addresses go unredirected, content is dropped, or a new template hides text and links from crawlers.",
                    "Before launch I prepare a redirect map, a content inventory and a launch checklist, and review the staging site. After launch I check redirects, indexing and Search Console errors, and list what still needs fixing.",
                ],
            ),
            (
                "Working with your developers",
                [
                    "Findings are written as tickets a developer can act on: what is wrong, where, what the fix is and how to tell that it worked. Who makes the changes is agreed before work starts, and I review them before and after they go live.",
                    "If your team will do the work and you want direction and review only, that is [SEO consulting](/services/seo-consulting/), by the hour or by the month.",
                ],
            ),
        ],
        "included": [
            ("Crawl review", "Analyse crawl paths, internal links, robots directives, sitemaps, and status codes."),
            ("Indexation", "Find duplication, parameter issues, canonical conflicts, and thin template pages."),
            ("Rendering", "Check whether important content and links are available to search engines."),
            ("Performance", "Prioritise page speed and Core Web Vitals fixes with practical engineering notes."),
            ("Structured data", "Review schema coverage, validity, and whether it matches visible page content."),
        ],
        "deliverables": [
            "Technical issue register with severity and owner",
            "Crawl and indexation findings",
            "Template-level recommendations",
            "Migration risk and launch checklist",
        ],
        "process": [
            ("Collect", "Gather crawl data, Search Console evidence, analytics, templates, and architecture notes."),
            ("Validate", "Reproduce issues and separate symptoms from root causes."),
            ("Specify", "Write implementation-ready recommendations with acceptance criteria."),
            ("Verify", "Retest after release and confirm the expected change in search-engine signals."),
        ],
        "faq": [
            ("Is an automated audit enough?", "Automated tools are useful for evidence, but prioritisation and root-cause analysis still need human review."),
            ("Can you work with developers?", "Yes. Findings can be written as implementation-ready tickets for engineering teams."),
            ("How much does a technical SEO audit cost in India?", f"One-off technical work is {SEO_HOURLY_FEE} an hour, and monthly SEO plans for one website start at {SEO_STARTER_FEE} for up to {SEO_STARTER_HOURS} hours. The hours depend on the size of the site and how it is built, so I confirm them in writing after the free review. Extra work is quoted separately."),
            ("Do you fix the issues or only report them?", "That is agreed before work starts. Your developers can make the changes while I write the tickets, answer questions and check the result, or the hands-on work can be part of my scope. Either way it is written down first."),
            ("What access do you need for a technical audit?", "Read-only access to Google Search Console and Google Analytics is usually enough to start. I never ask for your passwords, and you keep ownership of every account."),
            ("Can you help before a migration or redesign?", "Yes. I prepare the redirect map, content inventory and launch checklist, review the staging site, and check redirects and indexing after launch."),
            ("Will technical fixes alone improve my rankings?", "They remove what holds good pages back. They do not replace useful content or a site's reputation. In the published case study, technical work was the foundation of a wider programme. I do not guarantee positions."),
        ],
    },
    {
        "slug": "content-strategy",
        "name": "Content Strategy",
        "short": "Turn search demand into an editorial system your team can maintain.",
        "page_heading": "SEO content strategy: topic clusters, briefs and refreshes",
        "description": "Search-led content strategy covering topic clusters, intent mapping, briefs, internal links, and content refreshes.",
        "intro": (
            "Publishing more is rarely the answer. A useful content strategy makes "
            "each page's job, audience, and connection to the wider site explicit."
        ),
        "audience": "Content and marketing teams that need a defensible publishing plan rather than a list of keywords.",
        "included": [
            ("Content audit", "Decide what to keep, improve, consolidate, or remove."),
            ("Topic clusters", "Group related demand around clear pillar and supporting pages."),
            ("Intent mapping", "Match pages to research, comparison, decision, and support intent."),
            ("Editorial briefs", "Give writers search evidence, structure, questions, and internal-link targets."),
            ("Refresh cycle", "Set a practical cadence for updating pages that already earn visibility."),
        ],
        "deliverables": [
            "Content inventory with actions",
            "Topic cluster and keyword-to-URL map",
            "Reusable brief template",
            "Quarterly publishing and refresh plan",
        ],
        "process": [
            ("Inventory", "Understand what exists, what performs, and what creates overlap."),
            ("Model", "Define clusters, page roles, and the internal links that connect them."),
            ("Brief", "Convert research into clear instructions for writers and designers."),
            ("Review", "Measure outcomes and refresh rather than endlessly adding new pages."),
        ],
        "faq": [
            ("Do you write the content?", "Writing can be included, but many teams use the strategy and briefs with their own writers."),
            ("How many articles should we publish?", "The right cadence depends on quality, capacity, and the opportunity. A maintainable plan beats an aggressive one."),
        ],
    },
    {
        "slug": "analytics-reporting",
        "name": "Analytics & Reporting",
        "short": "Connect search work to decisions, conversions, and commercial outcomes.",
        "page_heading": "SEO analytics and reporting with GA4 and Search Console",
        "description": "Analytics and reporting setup for SEO, including conversion definitions, dashboards, and decision-focused commentary.",
        "intro": (
            "Reporting should explain what changed and what to do next—not bury the "
            "team in screenshots, vanity metrics, and unexplained charts."
        ),
        "audience": "Teams that need trustworthy numbers and a shared view of what organic search contributes.",
        "included": [
            ("Measurement model", "Define primary conversions, supporting events, and the questions reports should answer."),
            ("Tracking review", "Check analytics, Search Console, tag behaviour, and conversion quality."),
            ("Dashboard design", "Build a concise view of visibility, engagement, conversions, and work completed."),
            ("Attribution context", "Document what the data can and cannot prove."),
            ("Monthly commentary", "Turn movement into decisions, owners, and next actions."),
        ],
        "deliverables": [
            "Measurement definitions document",
            "Tracking QA checklist",
            "Decision-focused dashboard",
            "Monthly insight and action notes",
        ],
        "process": [
            ("Define", "Agree on business outcomes and the evidence needed to evaluate them."),
            ("Instrument", "Validate events, conversions, and source data."),
            ("Visualise", "Create a compact dashboard with consistent definitions."),
            ("Interpret", "Add context and recommendations, not just automated charts."),
        ],
        "faq": [
            ("Which dashboard tool do you use?", "The setup can work with widely used analytics products. The measurement model matters more than the specific tool."),
            ("Can SEO revenue be attributed exactly?", "Rarely. Good reporting combines reliable conversion data with honest context about assisted journeys and external factors."),
        ],
    },
]

SERVICES.append(
    {
        "slug": "ai-search-optimization",
        "name": "AI Search Optimisation (AEO & GEO)",
        "short": "Be the business AI Overviews, ChatGPT and Perplexity can find, understand and cite.",
        "page_heading": "AI search optimisation for AI Overviews, ChatGPT and Perplexity",
        "description": "AI search optimisation for Google AI Overviews, AI Mode, ChatGPT and Perplexity: entity clarity, answer-first content, crawl access and citations.",
        "intro": (
            "AI answers are built from the same web search engines already index. The work "
            "is making your business easy to identify, easy to quote and present in the "
            "sources AI systems trust."
        ),
        "audience": "Businesses with sound SEO basics that want to appear in AI Overviews and assistant answers for their category.",
        "sections": [
            (
                "How Google’s AI answers choose their sources",
                [
                    "Google’s AI Overviews and AI Mode draw on the same index and ranking systems as ordinary Search. To be eligible, a page must be indexed and able to show in Search with a snippet. Google also runs several related searches behind one question, which is why a page that covers the obvious follow-up questions can be linked too. All of this is in [Google’s guide to its generative AI features](https://developers.google.com/search/docs/appearance/ai-features), which also warns that publishing a page for every variation of a question, in order to manipulate results, breaks its spam policy.",
                    "ChatGPT and Perplexity run their own search crawlers. [OpenAI’s crawler documentation](https://developers.openai.com/api/docs/bots) says a site that blocks OAI-SearchBot will not be shown in ChatGPT search answers, and keeps that crawler separate from GPTBot, the one used for training, so you can allow search and still refuse training. [Perplexity’s crawler documentation](https://docs.perplexity.ai/guides/bots) recommends allowing PerplexityBot in robots.txt and in any firewall, and says it is not used to collect content for AI models.",
                ],
            ),
            (
                "Two settings I check before anything else",
                [
                    "First, Search Console has a control under Settings > Search generative AI. A site must be included there to be eligible for AI Overviews and AI Mode. Included is the default, so the check is simply that nobody has changed it. [Google’s help page on the control](https://support.google.com/webmasters/answer/16908024?hl=en) explains what excluding a site does.",
                    "Second, crawl access. I confirm that robots.txt and your CDN’s bot settings are not blocking the search bots that AI answers rely on: Googlebot, Bingbot, OAI-SearchBot and PerplexityBot.",
                ],
            ),
            (
                "How AI visibility is measured",
                [
                    "Search Console has a [Generative AI performance report](https://support.google.com/webmasters/answer/16984139) with clicks and impressions from AI Overviews and AI Mode. Its Insights report is gaining a card that groups the searches behind those appearances; Google [announced it in December 2026](https://developers.google.com/search/blog/2026/12/search-generative-ai-insights) and is switching it on gradually. I pair both with AI referrals in your analytics and a fixed set of prompts re-run each month.",
                    "A small site may not see the report at first. Google says that usually means the site has not had enough impressions in these features yet.",
                ],
            ),
            (
                "What I do not sell",
                [
                    "Guaranteed mentions or citations. Packages built around an llms.txt file. ‘Top 10’ lists that rank myself first.",
                    "Google’s guide lists llms.txt files, breaking content into small chunks and rewriting pages just for AI among the things you do not need to do, and says that seeking inauthentic mentions “isn’t as helpful as it might seem”. [SE Ranking’s study of nearly 300,000 domains](https://seranking.com/blog/llms-txt/) found no link between having an llms.txt file and being cited by AI systems.",
                ],
            ),
        ],
        "included": [
            ("Entity clarity", "One consistent name, description and set of profiles, with Organization or Person structured data that matches the visible page."),
            ("Answer-first content", "Direct answers to the questions buyers ask, followed by detail, tables and visible FAQs. Written for readers: Google says its AI features need no special format."),
            ("Crawl access", "Confirm search and citation bots (Googlebot, Bingbot, OAI-SearchBot, PerplexityBot) are not blocked by robots.txt or CDN bot settings."),
            ("Citation sources", "Earn listings where AI answers draw from — credible directories, industry lists and review profiles — without self-ranking ‘top 10’ pages."),
            ("Measurement", "Track AI Overview and AI Mode appearances in Search Console, AI referrals in analytics and a fixed monthly prompt set."),
        ],
        "deliverables": [
            "AI visibility baseline (prompt set + Search Console)",
            "Entity and structured-data fix list",
            "Citation-source target list",
            "Monthly AI visibility log",
        ],
        "process": [
            ("Baseline", "Record how AI answers describe you and your competitors today, with dates."),
            ("Clarify", "Fix entity details, schema and on-page answers so your business is unambiguous."),
            ("Corroborate", "Earn mentions in the third-party sources those answers actually cite."),
            ("Measure", "Re-run the same prompts monthly and track AI referrals and Search Console data."),
        ],
        "faq": [
            ("Is AI search optimisation different from SEO?", "Mostly not. Google’s own guidance says optimising for its generative AI features is still SEO and needs no special files or markup. What changes is emphasis: entity clarity and third-party corroboration matter more."),
            ("Does an llms.txt file help?", "There is no measurable evidence that it does. SE Ranking’s study of nearly 300,000 domains found no link between having an llms.txt file and being cited by AI systems, and Google says its Search ignores these files. It is harmless, but it is not where results come from."),
            ("Can you guarantee an AI Overview citation?", f"No. What I can show is a client cited in Google’s AI Overview for “MEP contractors in India” alongside national firms ({AI_CITATION_DATE}), and the method behind it."),
            ("How do I know if my site appears in AI Overviews or AI Mode?", "Search Console’s Generative AI performance report shows clicks and impressions from both. If the report is missing, the site may not have had enough impressions in these features yet, or it may have been excluded in the settings."),
            ("Could my site be excluded from AI Overviews without my knowing?", "Check Settings > Search generative AI in Search Console. Included is the default. If it says excluded, your pages cannot appear in AI Overviews or AI Mode."),
            ("How much does AI search optimisation cost?", f"It is covered by the SEO plans for one website, from {SEO_STARTER_FEE} a month for up to {SEO_STARTER_HOURS} hours, or {SEO_HOURLY_FEE} an hour for one-off work."),
            ("Should I start with AI search optimisation if my SEO is weak?", "No. A page has to be indexed and useful before any AI answer can cite it, so the basics come first."),
        ],
    }
)

SERVICE_ORDER = [
    "seo-consulting",
    "technical-seo",
    "local-seo",
    "ai-search-optimization",
    "seo-services",
    "content-strategy",
    "analytics-reporting",
    "google-ads-management",
    "website-design",
]
SERVICES.sort(key=lambda item: SERVICE_ORDER.index(item["slug"]))

# Answer-first block shown at the top of each service page (40–60 words).
SERVICE_ANSWERS = {
    "seo-services": "SEO services cover the whole programme: fixing what stops Google crawling and trusting your site, giving each page one clear search intent, improving content and internal links, and measuring enquiries rather than traffic. Expect first movement in two to four months; competitive terms take longer.",
    "seo-consulting": "An independent SEO consultant in India helps business owners and teams improve search visibility and attract relevant enquiries. I review your website and available Search Console data, prioritise technical, content, local and authority work, then provide a roadmap or implementation support matched to your capacity. Plans start at ₹8,000 per month; rankings are not guaranteed.",
    "local-seo": "Local SEO makes a business easy to find for searches in a specific place: a complete Google Business Profile if you meet customers in person, one genuinely useful page per real service area, consistent business details across listings, and a steady flow of honest reviews.",
    "technical-seo": "Technical SEO removes the reasons Google can’t crawl, render or confidently index your pages: broken internal links, duplicate URLs, wrong canonicals, slow templates, blocked resources and schema that doesn’t match the page. The output is a ranked fix list your developers can ship and verify.",
    "ai-search-optimization": "AI search optimisation helps Google AI Overviews, AI Mode, ChatGPT and Perplexity identify your business and cite it. Google says it is still SEO; the emphasis shifts to an unambiguous entity, direct answers on your pages, open crawl access for search bots and mentions in the sources AI answers draw on.",
    "content-strategy": "Content strategy decides which pages should exist, what each one is for and how they link together, then turns that into briefs your team can publish. The goal is fewer, stronger pages that each own a clear search intent, refreshed on a schedule instead of endlessly added to.",
    "analytics-reporting": "SEO reporting should answer three questions: what changed, why, and what to do next. That needs Search Console and analytics set up properly, enquiries tracked as conversions with consent, and a short monthly note — not an export of forty charts.",
    "google-ads-management": "Google Ads management captures demand that already exists while SEO builds: tightly themed search campaigns, negative keywords that filter out job-seekers and course-buyers, landing pages that match the ad, and conversion tracking that counts real enquiries. Budget and billing stay with you.",
    "website-design": "An SEO-ready website is built around the pages buyers need, not a template: a clear hierarchy, fast static pages, structured data, redirects planned before launch and a contact path that actually reaches you. Launch is the cheapest moment to get SEO right.",
}

# Services that can point to the published case study as evidence.
SERVICE_PROOF = {
    "seo-services": "The full programme — technical fixes, money-page rewrites, proof and tracking — took an MEP contractor from brand-only visibility to page 1 for five commercial terms.",
    "technical-seo": "Indexation checks, schema that mirrors visible text and validated releases were the foundation of an MEP contractor’s move to page 1.",
    "local-seo": "One page per service intent and city, each passing a city-name test, put an MEP contractor on page 1 in Bengaluru and Delhi NCR.",
    "ai-search-optimization": "An MEP contractor was cited in Google’s AI Overview for “MEP contractors in India”, listed alongside national firms.",
    "seo-consulting": "Strategy, prioritisation and release review for an MEP contractor’s multi-city programme, documented decision by decision.",
    "analytics-reporting": "Consent-based GA4 and Clarity, a reference on every enquiry and source fields — verified end to end with controlled test enquiries.",
    "website-design": "The client site behind the case study: a design system, structured data across the site and releases with automated checks and rollback.",
}

# Search-result description for a service page, when it should say more than the
# sentence under "What is covered". That sentence and the Service schema keep
# the service's "description"; a page not listed here uses it for both.
SERVICE_META_DESCRIPTIONS = {
    "seo-services": f"Monthly SEO services in India for one website: technical fixes, on-page work, content briefs and reporting from one consultant. Plans from {SEO_STARTER_FEE} a month.",
    "technical-seo": f"Technical SEO audits for Indian websites: crawling, indexing, speed, schema and migrations, written as fixes your developers can ship. {SEO_HOURLY_FEE} an hour.",
    "local-seo": f"Local SEO services in India for service-area and multi-location businesses: Google Business Profile, city pages, listings and reviews. From {SEO_STARTER_FEE} a month.",
    "content-strategy": f"SEO content strategy: a content audit, topic clusters, briefs your writers can use and a refresh plan for one website. Plans from {SEO_STARTER_FEE} a month.",
    "analytics-reporting": "SEO analytics and reporting: GA4 and Search Console set up properly, enquiries tracked with consent, and a short monthly note on what changed and why.",
    "google-ads-management": "Google Ads management in India for search campaigns: account structure, negative keywords, conversion tracking and landing pages. From ₹20,000 a month.",
    "website-design": "SEO-ready website design: fast static sites with a clear page structure, structured data and redirects planned before launch. Quoted in writing first.",
}

# Section headings written for one page: covered, evidence, process, faq, related.
# A page or a key that is missing keeps the shared wording in service_page().
SERVICE_HEADINGS = {
    "seo-consulting": {
        "covered": "What SEO consulting covers",
        "evidence": "Consulting work in a published case study",
        "process": "How a consulting engagement runs",
        "faq": "Questions about hiring a consultant",
        "related": "Services I can deliver as well as advise on",
    },
    "technical-seo": {
        "covered": "What a technical SEO audit covers",
        "evidence": "Technical work behind a published result",
        "process": "From crawl data to a verified fix",
        "faq": "Questions about technical audits",
        "related": "Services that pair with technical SEO",
    },
    "local-seo": {
        "covered": "Profiles, pages, listings and reviews: what the work includes",
        "evidence": "Local pages in a published case study",
        "process": "How a local SEO engagement runs",
        "faq": "Questions about local SEO",
        "related": "Services that pair with local SEO",
    },
    "ai-search-optimization": {
        "covered": "What AI search optimisation covers",
        "evidence": "A dated AI Overview citation",
        "process": "From baseline to monthly re-check",
        "faq": "Questions about AI search",
        "related": "Services that support AI visibility",
    },
    "seo-services": {
        "covered": "What the monthly programme includes",
        "evidence": "The full programme in a published case study",
        "process": "How the programme runs",
        "faq": "Questions about monthly SEO",
        "related": "Services inside and beside the programme",
    },
}

# The three labels under the H1. Each repeats a fact already on the page.
# Pages not listed keep the shared three.
SERVICE_HERO_LABELS = {
    "seo-consulting": ["One consultant, not an agency", "Hourly or monthly", "Written scope first"],
    "technical-seo": ["Crawling and indexing", "Speed and Core Web Vitals", "Schema and migrations"],
    "local-seo": ["Google Business Profile", "City and service-area pages", "Listings and reviews"],
    "ai-search-optimization": ["Google AI Overviews and AI Mode", "ChatGPT and Perplexity", "No guaranteed mentions"],
    "seo-services": ["One website per plan", "Up to 8, 10 or 12 hours a month", "Dated monthly update"],
}

# The three services under "Related services" on each service page. Chosen per
# page so the supporting services are linked too, not only the first three in the menu.
SERVICE_RELATED = {
    "seo-consulting": ["seo-services", "technical-seo", "content-strategy"],
    "technical-seo": ["website-design", "ai-search-optimization", "analytics-reporting"],
    "local-seo": ["google-ads-management", "website-design", "seo-services"],
    "ai-search-optimization": ["technical-seo", "content-strategy", "local-seo"],
    "seo-services": ["seo-consulting", "content-strategy", "analytics-reporting"],
    "content-strategy": ["seo-services", "ai-search-optimization", "analytics-reporting"],
    "analytics-reporting": ["seo-services", "google-ads-management", "technical-seo"],
    "google-ads-management": ["analytics-reporting", "local-seo", "website-design"],
    "website-design": ["technical-seo", "content-strategy", "analytics-reporting"],
}

# Guides and sector pages that go deeper on a service: heading, optional intro,
# guide slugs (/resources/) and sector slugs (/industries/). The consulting page
# keeps its own block in service_page(); a service not listed here shows none.
SERVICE_GUIDES = {
    "technical-seo": {
        "title": "The audit checklist, and technical SEO by sector",
        "text": "The guide sets out the audit step by step. The sector pages show how the priorities change for online shops and for B2B and SaaS sites.",
        "guides": ["technical-seo-audit-checklist"],
        "sectors": ["ecommerce", "b2b-saas"],
    },
    "local-seo": {
        "title": "Local SEO guides and sector pages",
        "text": "Two guides on the foundations and on city pages, then local SEO as it applies to businesses with several locations, clinics, Ayurveda centres and builders.",
        "guides": ["local-seo-foundation-checklist", "location-pages-without-doorway-risk"],
        "sectors": ["local-multi-location", "dental-clinics-kerala", "ayurveda-centres-kerala", "builders-interior-designers-chennai"],
    },
    "ai-search-optimization": {
        "title": "What GEO and AEO can and cannot do",
        "text": "A guide for small businesses in India, and the sector page for contractors, the sector of the client cited in Google’s AI Overview.",
        "guides": ["geo-aeo-what-to-expect"],
        "sectors": ["construction-mep-contractors"],
    },
    "seo-services": {
        "title": "Guides on cost, keywords, ads and measurement",
        "text": "Four guides for the questions that come up before a monthly programme starts, and the sector page for contractors, the case-study client’s sector.",
        "guides": ["seo-cost-india", "choosing-seo-keywords-that-convert", "seo-vs-google-ads-india", "practical-seo-measurement"],
        "sectors": ["construction-mep-contractors"],
    },
    "content-strategy": {
        "title": "Choosing keywords before you brief a writer",
        "guides": ["choosing-seo-keywords-that-convert"],
        "sectors": [],
    },
    "analytics-reporting": {
        "title": "The measurement setup, step by step",
        "guides": ["practical-seo-measurement"],
        "sectors": [],
    },
    "google-ads-management": {
        "title": "SEO or Google Ads first?",
        "guides": ["seo-vs-google-ads-india"],
        "sectors": [],
    },
}

INDUSTRIES = [
    {
        "slug": "b2b-saas",
        "name": "B2B & SaaS",
        "short": "Search programmes for long buying cycles and considered decisions.",
        "description": "SEO and content architecture for B2B and SaaS teams with multiple stakeholders and long evaluation cycles.",
        "intro": "Help buyers move from problem awareness to confident evaluation without relying on a single demo page.",
        "challenges": [
            "Product, feature, comparison, and problem-led queries often compete for the same URLs.",
            "Multiple stakeholders need different proof before a sales conversation starts.",
            "Content teams can publish frequently without a clear cluster or internal-link model.",
            "Attribution is rarely linear, so reporting needs more than last-click conversions.",
        ],
        "approach": [
            ("Map the buying committee", "Separate the questions asked by practitioners, managers, and budget owners."),
            ("Structure the site", "Give product, solution, comparison, and educational pages distinct jobs."),
            ("Build useful proof", "Connect claims to documentation, implementation detail, and realistic use cases."),
        ],
        "services": ["content-strategy", "technical-seo", "analytics-reporting"],
    },
    {
        "slug": "professional-services",
        "name": "Professional Services",
        "short": "Build trust and qualified enquiries around expertise-led searches.",
        "description": "Search strategy for consultants, agencies, legal, finance, and other expertise-led professional service firms.",
        "intro": "Make expertise visible, specific, and easy to verify before a prospective client makes contact.",
        "challenges": [
            "Generic service pages make different firms look interchangeable.",
            "Expertise often lives in people’s heads instead of structured, useful pages.",
            "Local and national intent can conflict without a deliberate page hierarchy.",
            "Enquiry forms frequently lack the context needed to qualify a lead.",
        ],
        "approach": [
            ("Clarify the offer", "Define services, outcomes, and fit in plain language."),
            ("Show the thinking", "Build resource pages around the questions clients ask before hiring."),
            ("Remove friction", "Align calls to action, forms, and measurement with qualified enquiries."),
        ],
        "services": ["seo-services", "local-seo", "website-design"],
    },
    {
        "slug": "ecommerce",
        "name": "Ecommerce",
        "short": "Cleaner category architecture and product discovery across large catalogues.",
        "description": "Technical and category-led SEO for ecommerce sites with filters, variants, and constantly changing inventory.",
        "intro": "Make the right categories discoverable while keeping crawl demand and duplicate pages under control.",
        "challenges": [
            "Faceted navigation can generate large numbers of low-value crawlable URLs.",
            "Category, product, and editorial content often overlap in search results.",
            "Out-of-stock and discontinued products need deliberate handling.",
            "Product data changes faster than manually maintained SEO guidance.",
        ],
        "approach": [
            ("Control templates", "Set indexation, canonical, and internal-link rules at template level."),
            ("Prioritise categories", "Map commercial demand to the category pages that can genuinely serve it."),
            ("Connect content", "Use buying guides and helpful editorial pages to support product discovery."),
        ],
        "services": ["technical-seo", "content-strategy", "analytics-reporting"],
    },
    {
        "slug": "local-multi-location",
        "name": "Local & Multi-location",
        "short": "Consistent local visibility without thin, duplicated city pages.",
        "description": "Local search architecture for service-area businesses and organisations with several locations.",
        "intro": "Give every legitimate location a useful page and a consistent set of trust signals.",
        "challenges": [
            "Location pages are often duplicates with only the city name changed.",
            "Business profiles, citations, and site data drift out of sync.",
            "Teams struggle to maintain reviews and local content across locations.",
            "Reporting rarely separates location-level performance from national visibility.",
        ],
        "approach": [
            ("Design the hierarchy", "Connect a location hub, individual locations, and relevant service pages."),
            ("Standardise data", "Create one source of truth for business information and profile details."),
            ("Add local substance", "Include genuinely location-specific services, proof, and next steps."),
        ],
        "services": ["local-seo", "website-design", "analytics-reporting"],
    },
]

INDUSTRY_GUIDES = {
    "b2b-saas": {
        "sections": [
            ("Help the whole buying team compare", [
                "I work with B2B software and service teams that sell through demos, trials or conversations with sales. The person searching may be an operator trying to replace a spreadsheet. The manager wants to understand the rollout, and the person approving the purchase may need to see what is included and how support works. I use sales questions and product documentation to understand what each person needs before they can recommend the product.",
                "A common problem is giving the feature page, use case and comparison article the same promise. Searchers land on pages that only partly answer the question, then have to piece together pricing, requirements and examples. Another problem is publishing for broad topics without giving a reader a direct route to the product that solves the problem. I look at the searches and the pages together before deciding what to rewrite or combine.",
            ]),
            ("Map search intent to the product", [
                "I match queries to the page that can answer them. A product page explains what the software does. A use case shows a workflow, including who sets it up and where it stops. An integration page states prerequisites, supported actions and limitations. A comparison page needs a dated, factual basis that a buyer can check. I look for places to link documentation, setup guides and help articles from the pages that make the claims.",
                "In the technical audit I check which pages search engines can discover and index, including important content loaded by JavaScript. I compare documentation, marketing and product URLs for overlap, then trace the links a first-time buyer can actually follow. For measurement I check whether a visitor can move from a relevant landing page to the demo or trial, and whether the team can distinguish a successful submission from a button click.",
            ]),
            ("What I hand over to product and marketing", [
                "You get a query-to-page map, a technical backlog with owners and dependencies, and briefs that identify the product facts and examples each page needs. I include a conversion measurement plan so marketing knows which actions to report and sales can review whether enquiries fit the offer. Where consent or CRM access limits what we can measure, I record the gap in the baseline.",
            ]),
        ],
        "plan_title": "A first quarter for a long buying cycle",
        "plan": [
            ("Days 1–30: listen to sales and map the site", "I review search data, the crawl and recurring sales questions. We choose a product area with a clear buyer and enough product evidence to improve the relevant pages."),
            ("Days 31–60: make the evaluation path coherent", "I brief updates to the priority product or use-case pages and their supporting docs. I check the internal routes, technical changes and demo or trial flow as they ship."),
            ("Days 61–90: review the queries and lead fit", "I compare landing pages and query groups with the baseline. If buyers find the product but fail to take the next step, I check the page and offer before expanding the topic list."),
        ],
        "faqs": [
            ("Should every feature have a search landing page?", "I create a separate page when the feature answers a distinct buyer question and there is enough real product detail to support it. Otherwise I include it where the buyer is already evaluating the product."),
            ("What if documentation gets most organic visits?", "I check which pages answer setup or troubleshooting questions and which ones help prospective customers evaluate the product. Useful links from the docs can help buyers reach the right product or integration page."),
            ("How do I tell whether SEO brought suitable demo requests?", "Where tracking and sales data allow it, I look at landing pages and confirmed demo submissions, then ask sales to check fit. I keep later pipeline stages separate because buyers may return through other channels."),
            ("Can I improve a comparison page without a large content team?", "Start with a comparison your sales team already explains. I use a short decision table and check the facts against public documentation. Someone needs to own updates when products or plans change."),
        ],
    },
    "ecommerce": {
        "sections": [
            ("Which catalogue problems I can help with", [
                "I work with online stores that have useful products and a catalogue customers find hard to navigate. That can mean a retailer adding brands every week, a manufacturer selling directly, or a store preparing to move platforms. I start by asking which categories matter commercially, which items are reliably available and what customers need to compare before they can buy.",
                "The first problem I often look for is a store selling a clear range while search engines find endless versions of the same listing. Size, colour, sort order and tracking parameters can create overlapping URLs. The opposite problem also happens: important products sit behind a search box or a filter that normal links never reach. Product descriptions copied from suppliers give a buyer little reason to choose your page.",
            ]),
            ("Trace the path from category to checkout", [
                "I sample categories, products, filters, variants and sold-out listings, then trace how customers and crawlers reach them. I check internal links, status codes, canonical tags and sitemap entries together. A category should have a clear place in the store hierarchy and a sensible set of links to its products. Before recommending crawl restrictions I make sure useful listings and product pages have a separate path to discovery.",
                "I also compare the product page with the inventory feed and product markup. Price, availability and variant information should agree across the places a shopper sees them. Practical buying guidance can cover dimensions, fit, compatibility, delivery restrictions or the difference between similar models. I test the journey on mobile, including what happens when a variant is unavailable or the customer cannot get delivery.",
            ]),
            ("The handover for merchandising and development", [
                "I provide a category priority map, URL rules for filters and variants, and an inventory policy for temporary stock gaps and discontinued items. The developer gets examples to check before rollout, while merchandising gets guidance for category copy and product facts. The reporting plan separates discovery and progression through the shop from confirmed orders, using consented data where available.",
            ]),
        ],
        "plan_title": "Start with a catalogue segment you can maintain",
        "plan": [
            ("Days 1–30: sample the templates", "I record search visibility and how the store handles common catalogue states. We select a category where demand, stock and capacity make it possible to act on the findings."),
            ("Days 31–60: release on a small set of URLs", "I check navigation, filter behaviour, canonical signals and product data on the pilot. I compare rendered pages before and after release and test whether buyers can still select variants and check out."),
            ("Days 61–90: decide where to roll out", "I look at the category and product landing pages, catalogue coverage and available order data. If the rules work on the pilot, we extend them to similar categories and handle exceptions in the next batch."),
        ],
        "faqs": [
            ("Which filtered pages should stay discoverable in search?", "I look for a lasting assortment and a clear shopping intent, such as a useful material or compatibility grouping. A temporary sort order or a combination with almost no stock rarely needs its own landing page."),
            ("Do I need a separate landing page for every variant?", "I check whether the variant is meaningfully different for searchers and whether a shared product page can explain the choice. I then align URLs, canonicals and product data with how the catalogue actually works."),
            ("What should I do when a product sells out?", "If it will return, I normally keep the page useful with accurate availability and relevant alternatives. For retired products I check for a genuine replacement before recommending a redirect or removal."),
            ("Should category pages have buying guides?", "Yes, where they answer a real shopping question. A short explanation of fit, materials or compatibility can help people narrow the list, and a separate guide can cover decisions that need more detail."),
        ],
    },
    "local-multi-location": {
        "sections": [
            ("Start with where the work actually happens", [
                "I help businesses with genuine branches, practices that take appointments in several places, and teams that travel to customers across a service area. I ask where a customer can visit, where the team can reliably travel and who handles the enquiry in each market. The answers shape the site and any work on public business profiles. A town in the coverage area does not automatically need its own page.",
                "Location pages often start as copies with the town name changed. A customer learns nothing about availability, appointment options or coverage, and may call the wrong branch. Other problems include old opening hours, a moved branch that still appears in directories, and service-area pages that imply a physical office. I look for discrepancies before recommending extra pages or listings.",
            ]),
            ("Audit the route from search to the right team", [
                "I create a register of confirmed locations, services, hours and enquiry routes. I compare that with live pages and existing business profiles, then check eligibility before proposing a new profile. For a location page I look for details that are helpful there, such as directions, appointment arrangements, available services and locally relevant proof you have permission to share. If the facts fit better on a regional hub or a service page, I consolidate the information there.",
                "I connect the hub, location pages and the services each team actually offers. I test a few typical journeys on mobile, from finding the relevant area to requesting an appointment or a quote. I also check how the team asks real customers for feedback and keeps hours and coverage current. Each location needs someone who can approve changes when its details change.",
            ]),
            ("What your locations get to keep", [
                "I hand over the location register, a map of which pages cover which services and areas, and a fix list for incorrect or duplicated entries. I include briefs for pages that have enough local substance and a simple maintenance checklist. Reporting separates landing-page enquiries from available profile actions. When those sources cannot identify a booked job, I flag that limitation and use the branch's own records where appropriate.",
            ]),
        ],
        "plan_title": "Fix one local journey before rolling out to the network",
        "plan": [
            ("Days 1–30: reconcile records", "I audit branch information, page coverage and enquiry routing with the people who manage each location. We agree which markets have the evidence and capacity for changes."),
            ("Days 31–60: improve a priority location", "I update the relevant page and links, then check its directions or coverage details, enquiry route and public profile information where applicable. I resolve conflicting details before expanding."),
            ("Days 61–90: compare locations and extend carefully", "I review search visibility and genuine enquiries by landing page or service area where data permits. We reuse the maintenance process across locations while writing each new page around its own facts."),
        ],
        "faqs": [
            ("Should a service-area business make a page for every town?", "I would start with the areas where you can document real coverage and a distinct customer need. If towns share the same service and details, a useful regional page can cover them together."),
            ("Can I create a Google Business Profile for each area I serve?", "I check the current eligibility rules against how and where staff serve customers. A service area by itself is not a branch, so I avoid creating extra profiles just to cover additional towns."),
            ("What should a branch page include?", "Include services available at that branch, hours, directions or appointment details and a direct route to the right team. Add relevant photos or approved local work if they help someone decide where to go."),
            ("How do I handle reviews across locations?", "Ask actual customers for honest feedback about the location that served them. Give each location a person to monitor and respond to reviews, and keep customer details out of public replies."),
        ],
    },
    "professional-services": {
        "sections": [
            ("Make it easier for a client to decide if you fit", [
                "I work with professional firms that sell judgement and specialist time. A legal, finance or advisory firm may get enquiries after prospects compare experience, discretion and how an engagement works. An agency or consultant may need to explain where the scope ends and when a different specialist would be a better fit. I start by asking what a suitable client brings to the first conversation and what usually makes an enquiry unsuitable.",
                "The problem is often a service page that could belong to any firm. It lists capabilities without explaining when a client should call, who would handle the work, what the service covers or what to prepare. Firms can also have several pages competing for the same enquiry, detailed advice with no review owner, or a contact form that asks for sensitive information before the prospect knows what happens to it.",
            ]),
            ("Audit the offer and the evidence beside it", [
                "I map the services you sell, the sectors where you have relevant experience and the problems clients actually describe. Each priority page gets one job. A service page explains the scope and process, a sector page addresses a genuine difference in the work, and a guide answers a decision a buyer can make before speaking to you. I work with the person responsible for the service to check what the page can substantiate.",
                "I check crawl and indexing issues, internal links and the route from the page to an enquiry. Then I look at the claims, the qualifications that support them and who reviews advice when it changes. For confidential work, proof can come from a permitted description of the method or an example of a deliverable. I agree how to record qualified enquiries without collecting case details unnecessarily or treating every form interaction as a lead.",
            ]),
            ("What I leave with the people who own the work", [
                "You get a service and intent map, a list of technical and content changes, and a brief for each priority page. I specify who should approve claims or sensitive advice and what evidence should accompany the copy. I also provide enquiry form recommendations and a reporting outline the team can use to distinguish relevant enquiries, follow-up conversations and engagements.",
            ]),
        ],
        "plan_title": "A first quarter with time for expert review",
        "plan": [
            ("Days 1–30: agree the service and lead definition", "I review existing pages, search data and common intake questions. We agree what a suitable enquiry looks like and choose a service where the firm can approve useful copy and evidence."),
            ("Days 31–60: publish one clear path from question to enquiry", "I brief the service page and its supporting guidance, then work through expert review and technical checks. I test the route to contact and check what can be measured after consent."),
            ("Days 61–90: review enquiry quality with the firm", "I compare what visitors searched for with the enquiries the team can classify. If the wrong work is coming in, I refine the scope, fit and next-step wording before suggesting more pages."),
        ],
        "faqs": [
            ("Can I show evidence without identifying clients?", "Yes. Use approved descriptions of the problem, method and deliverable where confidentiality permits. If disclosure is restricted, I would show how your process works and use public credentials you can substantiate."),
            ("Should each partner get a profile page?", "I recommend a profile when it helps a client choose the right person and the firm can keep it accurate. Explain responsibilities, verified credentials and who reviews guidance in that practice."),
            ("Should advisory content go through internal review?", "Yes. I agree who can approve advice and how the firm will update it when rules or services change. Search work does not substitute for the firm's professional judgement or review obligations."),
            ("What do I ask for on the first enquiry form?", "Ask which service the prospect needs, for a short description and for a way to reply. Move confidential documents and sensitive details to your approved intake process."),
        ],
    },
}

INDUSTRIES.insert(
    0,
    {
        "slug": "construction-mep-contractors",
        "name": "Construction & MEP Contractors",
        "short": "Multi-city service pages, project proof and approvals content for contractors.",
        "description": "SEO for MEP, HVAC, fire protection, electrical and fit-out contractors: service and city architecture, project proof, approvals content and enquiry tracking.",
        "intro": "Contractors win on proof and coverage. Search should show which services you deliver, in which cities, with which projects behind them — without a stack of copy-paste city pages.",
        "challenges": [
            "Every service × city combination looks like a page to build, and most of them turn into near-duplicates.",
            "Project proof sits in brochures and WhatsApp groups instead of on the pages buyers read.",
            "Buyers worry about approvals — fire NOCs, electrical inspectorate sign-off, load sanctions — but contractor sites rarely explain them.",
            "Enquiries arrive by phone and email with no record of which page or search produced them.",
        ],
        "approach": [
            ("Build only distinct pages", "Apply the city-name test: if swapping the city name leaves the page true, it is not ready to publish."),
            ("Put proof beside claims", "Approved project cards, certifications and video on the page that makes the claim, with matching structured data."),
            ("Track real enquiries", "Consent-based analytics, a reference on every enquiry and source fields, so you know which pages produce RFQs."),
        ],
        "services": ["local-seo", "technical-seo", "ai-search-optimization"],
        "proof": True,
        # Flagship niche page (29 Nov 2026): the only vertical with published proof.
        # Every fact here comes from the Mindtech case study or the approved plans.
        "flagship": {
            "meta_description": "SEO for MEP, HVAC, fire, electrical and fit-out contractors in India — with a dated client result: page 1 for five commercial terms in about three months.",
            "hero_meta": ["MEP · HVAC · fire · electrical · fit-out", "Published case study", "Plans and prices shown"],
            "constraints_intro": "Contractor websites tend to lose buyers in the same four places. Each one is fixable without publishing more thin pages.",
            "answer": (
                "SEO for a contractor means appearing when developers, main contractors, facility managers and brands "
                "search for your service in a city you work in, and showing them the projects and approvals they check "
                "before shortlisting. For one MEP contractor, this approach reached page 1 of Google for five commercial "
                "terms within about three months."
            ),
            "buyers": [
                ("Developers and builders", "An MEP or HVAC contractor in the city of their next project", "Completed projects of a similar size and type"),
                ("Main and civil contractors", "Specialist packages such as fire fighting, electrical or BMS", "Approvals experience, certifications and capacity"),
                ("Facility and property managers", "HVAC AMC and fire-system maintenance partners", "Coverage of their sites and how service calls are handled"),
                ("Retail and office brands", "Fit-out contractors in each city they are opening in", "Similar store or office fit-outs and their timelines"),
                ("Architects and MEP consultants", "Contractors to recommend to their clients", "The services each firm actually delivers, with proof"),
            ],
            "work": [
                ("A service × city plan", "One page for each service in each city where there is search demand and real proof, plus a list of combinations held back until there is. For the case-study client: seven services planned across four cities."),
                ("Project proof beside every claim", "Approved project cards, certifications and video on the page that makes the claim, with matching structured data."),
                ("Answers to approval questions", "Plain explanations of fire NOCs, electrical inspectorate sign-off and load sanctions: the questions buyers raise before they trust a contractor."),
                ("Google Business Profile for real offices", "A profile for each office where you meet customers, with services, photos and reviews, so you can compete in the map results."),
                ("Enquiry tracking that names the page", "A reference on every enquiry plus source and landing-page fields, so you can see which pages produce RFQs. Analytics load only after consent."),
                ("Corroboration for AI answers", "Profiles in the directories and industry lists that AI Overviews cite, started alongside the on-page work rather than after it."),
            ],
            "fit": [
                "You deliver MEP, HVAC, fire, electrical, BMS or fit-out work and can show approved projects.",
                "You serve defined cities, or want to add one where you can prove work.",
                "You want private-sector enquiries from developers, main contractors, facility managers or brands.",
                "Someone on your team can approve project details and photos each month.",
            ],
            "not_fit": [
                "Most of your work comes through government e-tenders: those are won on procurement portals, not in Google search.",
                "You need enquiries next week. Google Ads is faster for that, and I manage it too.",
                "You want a ranking guarantee. Nobody can honestly give one.",
            ],
            "faqs": [
                ("How long does SEO take for a contractor?", "For the MEP contractor in the case study, the first page-1 positions came about three months after the August 2026 baseline. That is one client’s timeline, not a promise: it depends on your market, your current site and how quickly project proof can be approved. The free review gives an honest view for your cities."),
                ("Do we need a page for every service in every city?", "No. A city page earns its place only when it says something true about your work there: projects, local approvals, teams or clients. Google treats near-identical city pages as doorway pages, so a combination without real proof is held back or merged until it has some."),
                ("Can SEO bring RFQs from developers and main contractors?", "It puts your services in front of private-sector buyers when they search by service and city, and gives them the proof they check before they call. Enquiry tracking then shows which page produced each RFQ. Public-sector tenders are different: they are published and won on e-procurement portals."),
                ("Most of our work comes from referrals. Why invest in SEO?", "Referred buyers still check you before they shortlist. When they search your company name, your service or your city, they should find the projects, certifications and services that back up the recommendation. SEO also reaches buyers in cities where nobody has referred you yet."),
                ("What does SEO for a contractor cost?", "Monthly SEO plans start at ₹8,000 for one website, with more hours and wider scope on the higher plans; one-off work is ₹1,000 an hour. A site with many services and cities usually needs more hours. You get a written quote after the free review."),
                ("Do you work with contractors outside Chennai?", "Yes. The case-study client works across Bengaluru, Hyderabad, Chennai and Delhi NCR. I’m based in Chennai and work with contractors across India remotely. In Chennai, and in Kerala when I travel there, we can also meet in person."),
            ],
            "cta": (
                "Want more RFQs from the cities you work in?",
                "Send your website, your services and the cities you want. You’ll get the three changes I’d make first and a straight answer on whether SEO or Google Ads should come first.",
            ),
        },
    },
)

# Sector landing pages for Kerala and Chennai (owner decision, 12 Dec 2026: "Build the niche pages").
# Search figures: Semrush keyword overview, India database, exact phrase, pulled 12 Dec 2026
# (doc "Who needs SEO most in Kerala and Chennai"). No client result exists in these sectors yet,
# and each page says so. No prices beyond the published fees, no reviews, no phone number.
SEMRUSH_DATE = "12 December 2026"
NICHES = [
    {
        "slug": "dental-clinics-kerala",
        "name": "Dental & Specialty Clinics, Kerala",
        "crumb": "Dental & specialty clinics in Kerala",
        "short": "Map results, treatment pages and booking tracking for clinics in Kochi, Thrissur and Calicut.",
        "title": "SEO for Dental Clinics in Kerala | Kochi, Thrissur, Calicut",
        "h1": "SEO for dental and specialty clinics in Kerala",
        "description": "SEO for dental, eye, skin and hair clinics in Kochi, Thrissur and Calicut: Google profile, treatment pages, genuine reviews and booking tracking.",
        "eyebrow": "Industry · Kerala clinics",
        "lede": "Patients in Kochi, Thrissur and Calicut choose a clinic from the map results, its reviews and one treatment page. I help dental, eye, skin and hair clinics show up there and turn that visit into a booked appointment.",
        "hero_meta": ["Dental · eye · skin · hair", "Kochi · Thrissur · Calicut", "Calls in Malayalam or English"],
        "answer": (
            "SEO for a clinic in Kerala means appearing in Google’s map and organic results when a patient searches "
            "for a treatment and a town, such as “dental clinic in Kochi” or “root canal near me”, and then making "
            "the appointment easy to book. The work is a complete Google Business Profile, one useful page for each "
            "treatment you offer often, a steady flow of genuine reviews, and tracking that shows which page produced "
            f"each call or booking. Monthly SEO starts at {SEO_STARTER_FEE}."
        ),
        "form_title": "Run a clinic in Kerala? Send your website",
        "form_text": "Tell me your town and the treatments you want more patients for. You’ll get the three changes I’d make first, in writing.",
        "audience_label": "patients",
        "search_title": "What patients in Kerala search for",
        "search_intro": "Patients search for a treatment or a clinic type with their town, then compare the clinics they see.",
        "searches": [
            ("Dental clinic, Kochi", "2,900"),
            ("Dental clinic, Thrissur", "1,900"),
            ("Dental clinic, Calicut", "1,900"),
            ("Eye hospital, Kochi", "1,900"),
            ("Skin clinic, Thrissur", "720"),
            ("Hair transplant, Kochi", "720"),
        ],
        "search_note": "Advertiser competition on these searches ranged from low to medium (0.07 to 0.61 on Semrush’s 0 to 1 scale), so fewer clinics are paying to sit above the map and organic results.",
        "leaks_intro": "Most clinics lose patients in the same few places, and each one can be fixed without publishing thin pages.",
        "leaks": [
            "The Google Business Profile has the wrong main category, old hours or no treatment list, so the clinic misses map results for treatments it does offer.",
            "One “Services” page lists every treatment in a line, so no page answers a patient’s questions about root canals, aligners or implants.",
            "Reviews arrive in bursts or not at all, and nobody replies to them.",
            "Calling is the only way to book, calls are missed at lunch, and nobody knows which calls came from Google.",
        ],
        "work": [
            ("Google Business Profile", "The right main and extra categories, every treatment listed, real photos of the clinic and team, accurate hours, and replies to every review."),
            ("A page for each main treatment", "What the treatment is, who it suits, how many visits it takes, what recovery looks like, the doctor who does it, and how to book."),
            ("A genuine reviews routine", "A simple link your front desk sends after each visit, to every patient, not only happy ones. Bought or filtered reviews break Google’s rules."),
            ("A short path to an appointment", "A booking form near the top of each page, tap-to-call and a tracked WhatsApp link, tested on a phone."),
            ("Tracking that names the page", "Every enquiry records the page, the source and a reference, so you can see which treatments and searches bring patients."),
            ("Answers AI search can quote", "Plain answers to the questions patients ask, doctor qualifications on the page, and structured data for the clinic, its doctors and its FAQs."),
        ],
        "audit": [
            "Your Google Business Profile: main category, treatments, photos, hours, review count and replies, beside the three clinics above you in the map.",
            "Your three main treatments: whether each has its own page, and what a patient can’t find on it.",
            "Booking on a phone: how fast the page loads and how many taps it takes to book.",
            "The searches you already appear for, and the treatment searches you miss.",
            "Your clinic name, address and phone number on Google, Practo, Justdial and your site: whether they match.",
        ],
        "fit": [
            "You run a dental, eye, skin, hair or physiotherapy clinic in Kochi, Thrissur, Calicut or another Kerala town.",
            "Your doctors can check treatment pages before they go live.",
            "You want more booked appointments, not only more visitors.",
            "Someone at the front desk can ask patients for reviews.",
        ],
        "not_fit": [
            "You want bought reviews, or reviews only from happy patients. Both break Google’s rules.",
            "You need patients this week. Google Ads is faster for that, and I manage it too.",
            "You want “best clinic” claims or promised results on your site.",
        ],
        "proof": "I don’t have a published clinic result yet. My published case study is an MEP contractor whose pages reached Google India page 1 for five commercial terms ({date}). The method carries over: one page for each service people search for, proof beside every claim, and tracking that names the page behind each enquiry.",
        "faqs": [
            ("How do patients in Kerala find a dental clinic on Google?", f"Most search for a treatment or “dental clinic” with their town, or add “near me”, then choose from the map results, the reviews and one or two clinic websites. In Semrush’s India data for {SEMRUSH_DATE}, “dental clinic” with Kochi was searched about 2,900 times a month, and with Thrissur or Calicut about 1,900 times each."),
            ("How long does SEO take for a clinic?", "Fixes to your Google Business Profile can show in the map results within weeks. New treatment pages usually take two to four months to settle in the organic results. It depends on your town, your competitors and how complete your profile is, so the free audit gives an honest view for your clinic. Nobody can guarantee a position."),
            ("Can a clinic promote itself online and still follow the professional codes?", "Yes, if the pages inform rather than advertise. India’s medical and dental codes of ethics limit self-promotion by doctors and dentists, so I keep pages factual: the treatment, the doctor’s qualifications, what to expect and how to book. No “best clinic” claims, no promised results, and patient stories only with written consent."),
            ("Should each treatment have its own page?", "Yes, for treatments patients search for and you offer often, such as root canal treatment, implants, aligners, cataract surgery or acne treatment. Each page answers the questions patients ask before they book. Treatments you rarely offer can stay on your main services page."),
            ("Do you work with clinics outside Kochi?", f"Yes. I’m from {OWNER_ORIGIN.split(',')[0]} and based in {OWNER_BASE_CITY}. I work remotely with clinics across Kerala, in Malayalam or English, and we can meet in person when I travel there."),
            ("What does SEO for a clinic cost?", f"Monthly SEO for one website starts at {SEO_STARTER_FEE} for up to {SEO_STARTER_HOURS} hours, and one-off work is {SEO_HOURLY_FEE} an hour. A clinic with several branches or many treatments usually needs more hours. You get a written quote after the free audit."),
        ],
        "services": ["local-seo", "website-design", "analytics-reporting"],
        "audience": "Dental, eye, skin, hair and other specialty clinics",
        "area": "kerala",
        "cities": ["kochi", "thrissur", "calicut"],
        "form_location": "niche-clinics-kerala",
        "cta": ("Want more booked appointments from Google?", "Send your website and the treatments you want to grow. You’ll get the three changes I’d make first, in writing."),
    },
    {
        "slug": "ayurveda-centres-kerala",
        "name": "Ayurveda Hospitals & Centres, Kerala",
        "crumb": "Ayurveda hospitals and centres in Kerala",
        "short": "Condition, therapy and package pages with an enquiry path for Indian, NRI and overseas visitors.",
        "title": "SEO for Ayurveda Hospitals & Wellness Centres in Kerala",
        "h1": "SEO for Ayurveda hospitals and wellness centres in Kerala",
        "description": "SEO for Ayurveda hospitals and wellness centres in Kerala: condition, therapy and package pages, with an enquiry path for Indian, NRI and overseas guests.",
        "eyebrow": "Industry · Kerala Ayurveda",
        "lede": "People planning Ayurveda treatment in Kerala research for weeks: the condition, the therapy, the centre, the doctors and the stay. I help Ayurveda hospitals and centres answer those questions clearly and turn them into enquiries.",
        "hero_meta": ["Hospitals · centres · wellness resorts", "Indian, NRI and overseas visitors", "No cure claims"],
        "answer": (
            "SEO for an Ayurveda centre in Kerala means appearing when people search for Ayurveda treatment in Kerala, "
            "a therapy such as panchakarma, or Ayurveda for a condition like back pain, and then giving them what they "
            "need before they enquire: what the treatment involves, how long it takes, who the doctors are, what the "
            "stay is like and the price range. The work covers condition, therapy and package pages, an enquiry path "
            f"that suits visitors from India and abroad, and tracking from first visit to enquiry. Monthly SEO starts at {SEO_STARTER_FEE}."
        ),
        "form_title": "Run an Ayurveda centre in Kerala? Send your website",
        "form_text": "Tell me the treatments you offer and where your guests come from. You’ll get the three changes I’d make first, in writing.",
        "audience_label": "guests",
        "search_title": "What people planning Ayurveda treatment search for",
        "search_intro": "Searches start broad, with Kerala and Ayurveda, then narrow to a condition, a therapy or a kind of stay.",
        "searches": [
            ("Ayurvedic hospital in Kerala", "4,400"),
            ("Ayurveda treatment in Kerala", "3,600"),
            ("Ayurveda for back pain", "1,600"),
            ("Ayurveda resort", "720"),
            ("Panchakarma", "590"),
        ],
        "search_note": "Advertiser competition on these searches ranged from 0.14 to 0.68 on Semrush’s 0 to 1 scale, and the condition and therapy searches had the fewest advertisers.",
        "leaks_intro": "Ayurveda centres tend to lose careful buyers in the same places, long before anyone sends an enquiry.",
        "leaks": [
            "Therapy pages give the Sanskrit or Malayalam name without explaining what happens, how many days it takes or who it suits.",
            "Package pages hide the length and the price range, so visitors leave to compare centres that show them.",
            "Overseas and NRI visitors can’t find how to get there from the airport, what a day looks like, the food or how to book.",
            "Enquiries arrive by email, WhatsApp and travel sites, with no record of which page or country they came from.",
        ],
        "work": [
            ("Condition pages", "Pages for the conditions people search for with Ayurveda, such as back pain or joint pain: how your doctors assess each guest, the usual therapies and how long a course takes. No cure claims."),
            ("Therapy and package pages", "Panchakarma and your other therapies explained in plain words, with the package lengths you offer, what is included and a price range if you publish one."),
            ("Doctors and credentials", "Doctor profiles with qualifications, and any accreditation the hospital holds, on the pages where guests decide."),
            ("An enquiry path for every guest", "A short form that asks for dates, condition and country, tested on a phone, with a clear reply time and a follow-up email."),
            ("Plan-your-stay answers", "Travel from Kochi or Calicut airport, a typical day, food, what to bring and how booking works, for guests from India and abroad."),
            ("Tracking by page and country", "Every enquiry records the page, the source and a reference, so you can see which conditions, therapies and countries bring guests."),
        ],
        "audit": [
            "Your three main therapy or condition pages: what a first-time visitor can’t find, such as length, price range, doctors or a typical day.",
            "The searches you already appear for, and the condition and therapy searches you miss.",
            "Your enquiry path on a phone, for a visitor in Kerala and one abroad.",
            "Your Google Business Profile and reviews, beside the centres above you in the map.",
            "Claims on your site that may break advertising rules or put off careful buyers.",
        ],
        "fit": [
            "You run an Ayurveda hospital, treatment centre or wellness resort in Kerala with qualified doctors.",
            "You offer residential or outpatient treatments with set lengths.",
            "You want direct enquiries from India, NRIs or overseas visitors.",
            "Your team can reply to enquiries within a day.",
        ],
        "not_fit": [
            "You want pages that promise to cure a disease. I won’t write them.",
            "Most bookings come through tour operators and you don’t want direct enquiries.",
            "You need bookings for next month. Ads and travel platforms are faster.",
        ],
        "proof": "I don’t have a published Ayurveda client result yet. My published case study is an MEP contractor whose pages reached Google India page 1 for five commercial terms ({date}). The method carries over: one page for each question people search for, proof beside every claim, and tracking that names the page behind each enquiry.",
        "faqs": [
            ("How do people search for Ayurveda treatment in Kerala?", f"Many start broad. In Semrush’s India data for {SEMRUSH_DATE}, “Ayurvedic hospital in Kerala” was searched about 4,400 times a month and “Ayurveda treatment in Kerala” about 3,600 times. Others search for a condition, such as Ayurveda for back pain (about 1,600), or a therapy, such as panchakarma (about 590). A centre needs pages for each of those steps."),
            ("Can an Ayurveda website say a treatment cures a disease?", "It shouldn’t. India’s Drugs and Magic Remedies (Objectionable Advertisements) Act, 1954 restricts advertising that claims a remedy cures listed conditions, and careful buyers distrust such claims anyway. I write what the treatment involves, how your doctors assess each guest and how long a course usually takes."),
            ("Do we need separate pages for overseas guests?", "Usually not. One plan-your-stay page and clear answers are enough for most centres: how to get there from the airport, what a day of treatment looks like, food and how to book. A version in another language is worth it only when you already get many enquiries from that country."),
            ("How long does SEO take for an Ayurveda centre?", "Fixes to your Google Business Profile and existing pages can show within weeks. New condition and therapy pages usually take two to four months to settle in the results. Guests also research for weeks before they enquire, so I judge the work on enquiries over a season, not a single month."),
            ("Do you work with centres across Kerala?", f"Yes. I’m from {OWNER_ORIGIN.split(',')[0]} and based in {OWNER_BASE_CITY}. I work remotely with centres anywhere in Kerala, in Malayalam or English, and we can meet in person when I travel there."),
            ("What does SEO for an Ayurveda centre cost?", f"Monthly SEO for one website starts at {SEO_STARTER_FEE} for up to {SEO_STARTER_HOURS} hours, and one-off work is {SEO_HOURLY_FEE} an hour. A hospital with many therapies or several languages usually needs more hours. You get a written quote after the free audit."),
        ],
        "services": ["content-strategy", "local-seo", "analytics-reporting"],
        "audience": "Ayurveda hospitals, treatment centres and wellness resorts",
        "area": "kerala",
        "cities": ["thrissur", "kochi", "calicut"],
        "form_location": "niche-ayurveda-kerala",
        "cta": ("Want more direct enquiries for your treatments?", "Send your website and the therapies you want to grow. You’ll get the three changes I’d make first, in writing."),
    },
    {
        "slug": "builders-interior-designers-chennai",
        "name": "Builders & Interior Designers, Chennai",
        "crumb": "Builders and interior designers in Chennai",
        "short": "Project, locality and portfolio pages with lead tracking beside your ads, for south Chennai and GST Road.",
        "title": "SEO for Builders & Interior Designers in Chennai",
        "h1": "SEO for builders and interior designers in Chennai",
        "description": "SEO for builders and interior designers in Chennai, Tambaram and GST Road: project, locality and portfolio pages, with lead tracking beside your ads.",
        "eyebrow": "Industry · Chennai real estate",
        "lede": "Home buyers in Chennai search by locality, BHK and budget, and many builders pay for every one of those clicks. I help builders and interior designers in south Chennai earn the same enquiries from organic results, so each lead costs less.",
        "hero_meta": ["Builders · developers · interior designers", "Tambaram · GST Road · south Chennai", "Runs beside your ads"],
        "answer": (
            "SEO for a builder or interior designer in Chennai means ranking project, locality and portfolio pages for "
            "searches such as flats in Tambaram, villas on GST Road or interior designers in Chennai, then turning those "
            "visits into site-visit or consultation requests. It runs beside your Google Ads rather than replacing them, "
            "and every enquiry records the page and source behind it, so you can compare the cost per lead of both. "
            f"Monthly SEO starts at {SEO_STARTER_FEE}."
        ),
        "form_title": "Builder or interior designer in Chennai? Send your website",
        "form_text": "Tell me your projects or the kind of homes you design, and the areas you sell in. You’ll get the three changes I’d make first, in writing.",
        "audience_label": "buyers",
        "search_title": "What home buyers in Chennai search for",
        "search_intro": "Buyers search for a property type with a city or locality, then narrow by BHK, budget and builder.",
        "searches": [
            ("Flats for sale, Chennai", "8,100"),
            ("Plots for sale, Chennai", "3,600"),
            ("Interior designers, Chennai", "2,900"),
            ("Builders, Chennai", "2,400"),
            ("Flats in Tambaram", "480"),
        ],
        "search_note": "These searches are crowded with ads: advertiser competition ranged from 0.46 to 0.69 on Semrush’s 0 to 1 scale, and clicks in this group cost up to US$1.27 each. Every enquiry that comes from organic results instead saves that cost.",
        "leaks_intro": "Builders and designers often pay for leads that a better website could earn, for the same few reasons.",
        "leaks": [
            "Each project has one brochure-style page with no locality detail, so it can’t rank for the areas buyers search.",
            "Ad landing pages are temporary or hidden from Google, so the money spent on clicks builds nothing that lasts.",
            "Leads from portals, ads and the website land in different places, and nobody knows which source turns into site visits.",
            "The RERA number, possession date and floor plans are missing or hard to find, so careful buyers move on. For designers, the portfolio is a photo gallery with no home type, area or budget.",
        ],
        "work": [
            ("Project pages that rank", "For each live project: locality, RERA registration number, approvals, floor plans, possession date, price range if you publish one, and the schools, stations and roads nearby."),
            ("Locality pages with substance", "Pages for the areas you build or design in, such as Tambaram, Perungalathur, Vandalur, Guduvanchery or Chromepet, only where you have projects or work to show."),
            ("Portfolio pages for designers", "Work grouped by home type and budget, such as 2BHK apartments, villas or kitchens, with real photos, the brief and the area."),
            ("A lead path to site visits", "A site-visit or consultation form near the top, tap-to-call and a tracked WhatsApp link, tested on a phone."),
            ("Tracking beside your ads", "Every lead records its page, source and a reference, so organic and paid leads can be compared on cost per lead and site visits."),
            ("Google Business Profile", "A complete profile for your sales office or design studio, with photos of real projects and replies to reviews."),
        ],
        "audit": [
            "Your main project or service pages: what a buyer comparing localities can’t find on them.",
            "The searches you already appear for, and the locality and BHK searches you miss.",
            "Your ad landing pages: whether any of them could also earn organic visits.",
            "Your lead path on a phone, and whether each lead records where it came from.",
            "Your Google Business Profile for the sales office or studio, beside competitors in the map.",
        ],
        "fit": [
            "You build or sell homes or plots, or design interiors, in Chennai, especially south Chennai and along GST Road.",
            "You already spend on ads or property portals and want a lower cost per lead.",
            "You can share RERA, approval and project details for the pages.",
            "Someone follows up leads within a day.",
        ],
        "not_fit": [
            "You are selling one project that must close in weeks. Ads and portals are faster.",
            "You want to promote a project before its RERA registration. The law doesn’t allow it.",
            "You want guaranteed rankings. Nobody can honestly promise them.",
        ],
        "proof": "I don’t have a published real estate result yet. My published case study is an MEP contractor, close to construction, whose pages reached Google India page 1 for five commercial terms ({date}). The method carries over: one page for each service and city people search for, proof beside every claim, and tracking that names the page behind each enquiry.",
        "faqs": [
            ("Can SEO lower our cost per lead if we already run Google Ads?", f"It can, over time. Ads stop when you stop paying, while a project or locality page that ranks keeps bringing enquiries. In Semrush’s India data for {SEMRUSH_DATE}, property searches in Chennai had high advertiser competition and clicks costing up to US$1.27, so every organic enquiry saves that cost. I track both, so you can compare cost per lead side by side."),
            ("Should each project have its own page?", "Yes. Each live project needs a page with its locality, RERA registration number, floor plans, approvals, possession date and what is nearby. When a project sells out, its page can point to your next project in the same area instead of disappearing."),
            ("What must a builder’s website show under RERA?", "Under the Real Estate (Regulation and Development) Act, 2016, advertisements for a registered project must show its registration number and the regulator’s website address, and a project that needs registration can’t be advertised before it is registered. In Tamil Nadu the regulator is TNRERA. I make sure every project page shows the number."),
            ("Do interior designers need a different approach?", "Yes. Interior designers win on portfolio and locality: pages for the kinds of homes you design, such as 2BHK apartments, villas or kitchens, and the areas you work in, with real project photos, the brief and a budget band. Client reviews on Google matter as much as rankings."),
            ("Do you meet builders in person?", f"Yes, in south Chennai. I live in {OWNER_LOCALITY}, near Tambaram, so meetings in Tambaram, Chromepet, Pallavaram or along GST Road are easy when a project needs one."),
            ("What does SEO for a builder cost?", f"Monthly SEO for one website starts at {SEO_STARTER_FEE} for up to {SEO_STARTER_HOURS} hours, and one-off work is {SEO_HOURLY_FEE} an hour. A builder with many projects or localities usually needs more hours. You get a written quote after the free audit."),
        ],
        "services": ["local-seo", "google-ads-management", "website-design"],
        "audience": "Builders, property developers and interior designers",
        "area": "chennai",
        "cities": [],
        "form_location": "niche-builders-chennai",
        "cta": ("Want leads that cost less than your ads?", "Send your website and the projects or areas you want to grow. You’ll get the three changes I’d make first, in writing."),
    },
]
NICHE_BY_SLUG = {item["slug"]: item for item in NICHES}


LOCATIONS = [
    {
        "slug": "bengaluru",
        "name": "Bengaluru",
        "status": "Client results",
        "status_key": "results",
        "title": "Freelance SEO Expert in Bengaluru (Bangalore) | Sreejith Digital",
        "description": "Freelance SEO consultant with page-1 client results in Bengaluru: an MEP contractor reached #1, #3, #5 and #8 on Google for commercial terms (Nov 2026).",
        "h1": "Freelance SEO expert in Bengaluru",
        "lede": "Bengaluru is where a past client’s results were strongest. An MEP contractor’s Bengaluru pages reached Google’s first page for four commercial terms within about three months of the recorded baseline. I'm an independent SEO consultant, not an agency.",
        "short": "Where a past client’s results were strongest: four page-1 positions, including #1.",
        "delivery": "Remote delivery from Chennai",
        "results_city": "Bengaluru",
        "context_heading": "What Bengaluru search rewards",
        "context": [
            "Bengaluru is India’s largest technology and startup market and one of its largest office markets. Commercial searches here are crowded with capable competitors, so generic service pages rarely win; specific proof does.",
            "Spelling matters more than people expect. Buyers search both “Bangalore” and “Bengaluru”. The client pages below use “Bangalore” in their titles because that is how most of their buyers search — your own Search Console queries should make that call for your business, not a guess.",
            "B2B buyers in the city research longer and compare vendors side by side, so a page has to carry its evidence — projects, certifications, process — right next to each claim.",
        ],
        "work_heading": "Work connected to Bengaluru",
        "work": [
            "The positions below belong to Mindtech Solutions, an MEP, HVAC and fit-out contractor whose Bengaluru projects are its strongest proof. The method — one page per service intent, approved project proof beside each claim, contextual internal links and structured data that mirrors the visible page — is written up step by step in the case study.",
            "Not on page 1 yet in the same check: electrical, AC AMC and building-automation (BMS) terms. Those are the next pages to strengthen, and they will be reported here when they move.",
        ],
        "engage_heading": "Working with Bengaluru teams",
        "engage": [
            "Remote-first delivery with scheduled calls and shared documents",
            "Audits start from what already earns impressions in Search Console",
            "Release-ready recommendations your developers can ship",
        ],
        "faqs": [
            ("Should my pages say Bangalore or Bengaluru?", "Use both naturally: the official name and the one many buyers still type. Let your Search Console queries decide which one leads in the title. For the client in the case study, “Bangalore” leads because that is how their buyers search."),
            ("How did the client reach page 1 that quickly?", "No shortcuts: technical foundations first, one page per service intent, approved project proof next to the claims, contextual internal links and careful releases. The full sequence, with dates, is in the case study."),
            ("Do you have an office in Bengaluru?", "No. I’m based in Chennai and work with Bengaluru businesses remotely. I won’t list a local address I don’t operate — it is a trust risk and a Google Business Profile risk."),
            ("Are you a freelance SEO consultant or an agency in Bengaluru?", "I'm an independent SEO consultant, not an agency. You work with me directly, and the scope is SEO services: audit, technical fixes, content, local SEO and reporting. If you want ads, social media and design run together, an agency may suit you better."),
            ("How much does a freelance SEO expert cost in Bangalore?", f"One-off consulting is {SEO_HOURLY_FEE} per hour. Monthly SEO for one website starts at {SEO_STARTER_FEE} for up to {SEO_STARTER_HOURS} hours. Larger plans give more time and wider scope, and the work is agreed before we begin."),
        ],
        "services": ["local-seo", "technical-seo", "seo-consulting"],
        "industries": ["construction-mep-contractors", "b2b-saas"],
    },
    {
        "slug": "delhi-ncr",
        "name": "Delhi NCR",
        "status": "Client results",
        "status_key": "results",
        "title": "Freelance SEO Expert in Delhi NCR — Delhi, Gurugram, Noida",
        "description": "Freelance SEO expert for Delhi NCR: one regional plan for Delhi, Gurugram and Noida. A client MEP page reached #4 on Google for its main NCR term (Nov 2026).",
        "h1": "Freelance SEO expert in Delhi NCR",
        "lede": "Delhi NCR is a region, not a city: Delhi, Gurugram and Noida sit in three different states. A past client’s Delhi NCR page reached #4 on Google for its main term with one regional page — not three thin city pages. I’m an independent SEO consultant, not an agency.",
        "short": "One regional page, #4 on Google for a past client’s main NCR term.",
        "delivery": "Remote delivery from Chennai",
        "results_city": "Delhi NCR",
        "context_heading": "Why NCR needs a regional plan",
        "context": [
            "NCR spans the National Capital Territory of Delhi; Gurugram and Faridabad in Haryana; and Noida, Greater Noida and Ghaziabad in Uttar Pradesh. Registrations, approvals and even useful local directories differ by state.",
            "Search behaviour splits the same way. People type “Delhi NCR”, “Delhi”, “Gurgaon” or “Gurugram”, and “Noida” — and the old name Gurgaon is still searched widely years after the 2016 rename. A regional page should acknowledge each one, naturally.",
            "Corporate headquarters cluster in Gurugram, IT and media in Noida, and government and trade in Delhi, so the same service can have very different buyers across the region.",
        ],
        "work_heading": "Work connected to Delhi NCR",
        "work": [
            "The #4 position came from Mindtech Solutions’ Delhi NCR page: one regional page covering Delhi, Gurugram and Noida. The client has no published Delhi project yet, and the page says so plainly. It ranks on clarity, structure and proof from other cities — not on invented local claims.",
            "That is the approach I recommend for most businesses targeting NCR: start with one strong regional page and split a city out only when its own demand and its own content justify it.",
        ],
        "engage_heading": "Working with NCR businesses",
        "engage": [
            "One regional page first, city pages only when earned",
            "Query reports split by Delhi, Gurugram/Gurgaon and Noida",
            "Remote delivery with scheduled calls",
        ],
        "faqs": [
            ("Are you a freelance SEO consultant or an agency in Delhi NCR?", "I'm an independent SEO consultant, not an agency. You work with me directly, and the scope is SEO services: audit, technical fixes, content, local SEO and reporting. If you want ads, social media and design run together, an agency may suit you better."),
            ("How much does a freelance SEO expert cost in Delhi NCR?", f"One-off consulting is {SEO_HOURLY_FEE} per hour. Monthly SEO for one website starts at {SEO_STARTER_FEE} for up to {SEO_STARTER_HOURS} hours. Larger plans give more time and wider scope, and the work is agreed before we begin."),
            ("One NCR page, or separate Delhi, Gurugram and Noida pages?", "Start with one regional page. Split a city out only when it has its own demand in Search Console, content that would be false for the other cities, and proof to show. Three near-identical pages is the classic doorway pattern."),
            ("Gurgaon or Gurugram?", "Use both naturally: the official name and the one people still type. Your own query data should decide which leads in the title."),
            ("Do I need a Delhi office to rank in NCR?", "No. You need to be honest about where you work and useful to people searching there. A fake local address puts your Google Business Profile and your credibility at risk."),
        ],
        "services": ["local-seo", "seo-consulting", "content-strategy"],
        "industries": ["construction-mep-contractors", "professional-services"],
    },
    {
        "slug": "hyderabad",
        "name": "Hyderabad",
        "status": "Past project",
        "status_key": "progress",
        "title": "Freelance SEO Expert in Hyderabad | Sreejith Digital",
        "description": "Freelance SEO expert for Hyderabad and Secunderabad businesses: technical SEO, B2B search and honest, dated reporting from an independent consultant.",
        "h1": "Freelance SEO expert in Hyderabad",
        "lede": "Hyderabad was part of a past client project: a dedicated page built on the client’s Telangana projects. On 30 November 2026 it appeared on page one for “MEP contractors in Hyderabad” on one of two Google India checks from Kerala. I’m an independent SEO consultant, not an agency.",
        "short": "Dated search results for a contractor serving Telangana.",
        "delivery": "Remote delivery from Chennai",
        "results_city": "",
        "context_heading": "How Hyderabad searches",
        "context": [
            "Hyderabad’s commercial searches cluster around a few strong sectors: the HITEC City–Gachibowli technology corridor, pharmaceuticals and life sciences around Genome Valley, and fast-growing residential and commercial real estate.",
            "People search by twin city and by area — Hyderabad or Secunderabad, then Gachibowli, Madhapur, Kondapur or Kukatpally. For most businesses one strong Hyderabad page with clear area coverage beats a page for every locality.",
            "Telangana and Andhra Pradesh have had separate administrations since 2014, so content about approvals, regulations or “AP & Telangana” coverage has to be precise about which state it means.",
        ],
        "work_heading": "Work connected to Hyderabad",
        "work": [
            f"A past MEP-contractor client’s Hyderabad page covered its projects across Telangana. In the {RESULTS_DATE} check it had not reached page 1.",
            "The project has ended, so this position is not being updated; it stays here as the last dated check.",
        ],
        "engage_heading": "Working with Hyderabad teams",
        "engage": [
            "Remote-first delivery with scheduled calls",
            "One city page with area coverage before any locality pages",
            "Dated progress reporting, including what hasn’t moved yet",
        ],
        "faqs": [
            ("Are you a freelance SEO consultant or an agency in Hyderabad?", "I'm an independent SEO consultant, not an agency. You work with me directly, and the scope is SEO services: audit, technical fixes, content, local SEO and reporting. If you want ads, social media and design run together, an agency may suit you better."),
            ("How much does a freelance SEO expert cost in Hyderabad?", f"One-off consulting is {SEO_HOURLY_FEE} per hour. Monthly SEO for one website starts at {SEO_STARTER_FEE} for up to {SEO_STARTER_HOURS} hours. Larger plans give more time and wider scope, and the work is agreed before we begin."),
            ("Why list a city where results aren’t in yet?", "Because it is true and it is useful. You can see the method working in other cities and judge the Hyderabad stage honestly."),
            ("Should I target Hyderabad and Secunderabad separately?", "Usually not. Cover both on one strong page unless Search Console shows separate demand and you have genuinely different things to say about each."),
            ("Is Telugu content worth creating?", "For commercial B2B services, English still dominates search. For consumer and local services it can help — check your query data before translating anything."),
        ],
        "services": ["technical-seo", "local-seo", "content-strategy"],
        "industries": ["construction-mep-contractors", "b2b-saas"],
    },
    {
        "slug": "chennai",
        "name": "Chennai",
        "status": "Home base",
        "status_key": "home",
        "title": "SEO Freelancer in Chennai | Freelance SEO Expert",
        "description": f"SEO freelancer in Chennai for local, B2B and manufacturing firms. You work with me directly, not an agency team. {SEO_HOURLY_FEE}/hour or from {SEO_STARTER_FEE}/month.",
        "h1": "Freelance SEO expert in Chennai",
        "lede": "I’m an SEO freelancer based in south Chennai, on the GST Road side of the city. Chennai clients get the same method as everyone else — plus a consultant in the same city.",
        "short": "My home base, with meetings possible when a project needs one.",
        "delivery": "Based in Chennai",
        "results_city": "",
        "context_heading": "How Chennai searches differ",
        "context": [
            "Chennai is not one market. Automotive and electronics manufacturing along the Sriperumbudur–Oragadam belt, IT and services along OMR, hospitals and colleges, and thousands of family-run trading and service firms all search — and buy — differently.",
            "Manufacturers and industrial suppliers usually need B2B pages that answer a buyer’s specification questions. Clinics, schools and local services need Google Business Profile work and one strong location page. Treating them the same way is the most common Chennai SEO mistake I see.",
            "Buyers here often search by area — Velachery, Anna Nagar, T. Nagar, OMR, Tambaram. For most service businesses that calls for one strong Chennai page and well-chosen service areas on the business profile, not a page for every neighbourhood. An area earns its own page only when its customers need a different answer.",
        ],
        "work_heading": "Work connected to Chennai",
        "work": [
            f"Chennai was one of the cities in a past MEP-contractor client’s programme; its Chennai page was built around the client’s logistics and fulfilment-centre work in the city. In the {RESULTS_DATE} check it was not yet on Google’s first page — Bengaluru is where that client’s results were strongest.",
            "I publish the misses as well as the wins. It is the only way a results page means anything.",
        ],
        "engage_heading": "Working together in Chennai",
        "engage": [
            "Same city and the same working day",
            "Meetings in person when a project genuinely needs one",
            "Close to Tambaram, Perungalathur, Vandalur and Guduvanchery on GST Road",
        ],
        "faqs": [
            ("Should I hire an SEO company in Chennai or a freelance SEO expert?", "Chennai has many SEO companies, and an agency suits you if you want ads, social media, design and SEO handled by one team. A dedicated expert suits you if you want one accountable specialist leading the strategy and the hands-on SEO services. I’m based in south Chennai, and I lead the work myself."),
            ("How much does a freelance SEO expert cost in Chennai?", f"One-off consulting is {SEO_HOURLY_FEE} per hour. Monthly SEO for one website starts at {SEO_STARTER_FEE} for up to {SEO_STARTER_HOURS} hours. Larger plans give more time and wider scope, and the work is agreed before we begin."),
            ("How do I choose an SEO freelancer in Chennai?", "Ask three things before you pay: which page ranked and on what date, who will do the work, and what is included each month in writing. Then ask what didn’t work. My own dated wins and misses are in the published case study, so you can start by checking me."),
            ("Do you meet Chennai clients in person?", "Most work happens remotely because it is faster, but I’m based in Chennai, so a meeting is easy to arrange when a workshop, a site walk-through or a kick-off would help."),
            ("What SEO services do you offer in Chennai?", "An SEO audit, technical SEO fixes, a written plan for your key pages, local SEO and Google Business Profile advice, content direction, and monthly reporting tied to enquiries. I can also manage Google Ads and advise on website changes. Ask for the written scope first so you know which parts I do myself and which your web developer does."),
            ("What can one SEO consultant do that a company can’t, and what can’t one person do?", "One person means you speak to the specialist doing the work, with no hand-offs to a junior. The limit is capacity: I work with a small number of clients at a time, and I don’t run large content teams, social media or print and TV campaigns. If you need those, an agency may suit you better, and I will say so."),
            ("Does my Chennai business need a Google Business Profile?", "If you meet customers in person — at your premises or theirs — yes, and it is usually the fastest local win. If you only work online, Google’s guidelines make you ineligible, so the effort goes into your website and directories instead."),
            ("Should my site have Tamil pages?", "Not by default. Commercial service searches in Chennai are still mostly in English or Romanised Tamil, so check your Search Console queries first. Google’s AI Mode has supported Tamil since October 2025, so conversational Tamil questions are worth watching."),
        ],
        "services": ["local-seo", "technical-seo", "seo-consulting"],
        "industries": ["construction-mep-contractors", "professional-services"],
    },
    {
        "slug": "kerala",
        "name": "Kerala",
        "status": "Home state",
        "status_key": "home",
        "title": "SEO Freelancer in Kerala | Independent SEO Consultant",
        "description": f"SEO freelancer in Kerala: hire {OWNER_NAME}, an independent consultant from Thrissur, not an agency. Malayalam or English. {SEO_HOURLY_FEE}/hour or from {SEO_STARTER_FEE}/month.",
        "h1": "Freelance SEO consultant in Kerala",
        "lede": "Hire one SEO freelancer, not an agency team. I’m an independent SEO consultant from Thrissur, based in Chennai, and I do the audit, the plan and the hands-on fixes myself, with calls in Malayalam or English.",
        "short": "Where I’m from: freelance SEO across Kerala, with pages for eight cities.",
        "delivery": "Remote delivery from Chennai",
        "results_city": "",
        "context_heading": "What makes Kerala search different",
        "context": [
            "Many Kerala businesses sell to people who are not in Kerala when they search: Malayalis in the Gulf looking at property, jewellery or schools back home, and domestic and foreign travellers planning stays and Ayurveda treatments weeks ahead. Targeting only “near me” searches misses that demand.",
            "That changes the work. Pages need to answer questions asked from abroad — prices, documents, visits — business details must stay consistent across every profile, and reporting should separate in-state enquiries from NRI and visitor enquiries.",
            "Healthcare, education, hospitality and real estate dominate commercial searches in the state, alongside exporters of spices, seafood and coir, and the IT parks in Thiruvananthapuram, Kochi and Kozhikode.",
        ],
        "work_heading": "Work connected to Kerala",
        "work": [
            "I don’t have a published Kerala client result yet, and I won’t invent one.",
            "What a Kerala business gets is the same method behind the results in my case study, from someone who understands the state’s businesses and its diaspora. When there is a Kerala result, it will be dated and shown here.",
        ],
        "engage_heading": "Working with a freelance SEO consultant",
        "engage": [
            "You deal with me directly, from audit to release; nothing is passed to a junior",
            "Calls in Malayalam or English; meetings in Kerala when I travel",
            "Reporting that separates in-state, NRI and visitor enquiries",
        ],
        "faqs": [
            ("How do I find a good SEO freelancer in Kerala?", "There is no official ranking, and lists in AI answers are assembled from websites and profiles, not verified results. Judge any freelancer — including me — by dated results you can check: the page that ranked, the date it was recorded and what didn’t work. Then ask who will do the work and get a written plan before you pay."),
            (
                "How much does a freelance SEO consultant cost in Kerala?",
                f"My one-off SEO support is {SEO_HOURLY_FEE} per hour. Monthly plans for one website start at "
                f"{SEO_STARTER_FEE} for up to {SEO_STARTER_HOURS} hours, including a progress update. "
                "We agree the work and who will implement it before starting.",
            ),
            (
                "What changes the price of freelance SEO in Kerala?",
                "The price depends on how much work your site needs, not on the city: the number of pages and services, "
                "how strong the competing sites are, whether you need a Google Business Profile set up, and whether you or "
                "the freelancer makes the changes. Ask for a written scope and a fixed hourly or monthly fee before you pay. "
                f"Mine are published: {SEO_HOURLY_FEE} per hour, or from {SEO_STARTER_FEE} a month for up to {SEO_STARTER_HOURS} hours.",
            ),
            ("Should I hire an SEO company in Kerala or a freelancer?", "An agency suits you if you need many services at once — ads, social media, design and SEO — handled by a team. A freelance SEO consultant suits you if you want one accountable specialist leading the strategy and the hands-on work. That is how I work: you deal with me directly, from audit to release."),
            ("What should I check before hiring an SEO freelancer in Kerala?", "Dated results you can check — the search term, the page that ranked and the date — a written plan before any work starts, clarity on who does the work, honest timelines without ranking guarantees, and reporting tied to enquiries. Be wary of unverified “No. 1” claims and of Google Maps listings with keywords stuffed into the business name, which Google’s guidelines prohibit."),
            ("Can you improve my local Google rankings in Kerala?", "Local rankings depend mostly on your Google Business Profile, your reviews, your relevance and how close you are to the searcher. I fix the profile, build pages for the places you really serve and clean up listings elsewhere, then report Maps and organic positions separately. Nobody can promise a position; reviews from real customers matter most in the map pack."),
            ("Do you work with ecommerce businesses in Kerala?", "Yes. Kerala stores selling spices, handloom, Ayurveda products, snacks or jewellery usually need national rather than local SEO: category and product pages that can rank across India, product structured data, and fixing the crawl waste that filters and duplicate product URLs create."),
            ("Can I hire you as a remote SEO freelancer from Kerala?", "Yes. Kerala clients work with me the same way Chennai and Bengaluru clients do — shared documents, scheduled calls in Malayalam or English and a written roadmap. I’m from Thrissur and based in Chennai, and I can meet in person when I travel to Kerala."),
            ("Should a Kerala business target NRI searches?", "If NRIs are a real share of your customers — common in real estate, jewellery, education and healthcare — yes. That usually means pages that answer questions asked from abroad and reporting by country, not a separate website."),
            ("Do you have pages for individual Kerala cities?", "Yes — Kochi, Trivandrum, Calicut, Thrissur, Malappuram, Kannur, Kollam and Palakkad. Each covers that city’s main industries, how its customers search and how I would start. If your town isn’t listed, I still work with you; the approach is the same anywhere in Kerala."),
        ],
        "services": ["local-seo", "content-strategy", "seo-consulting"],
        "industries": ["professional-services", "local-multi-location"],
    },
    {
        "slug": "tamil-nadu",
        "name": "Tamil Nadu",
        "status": "Same state",
        "status_key": "home",
        "title": "SEO Expert in Tamil Nadu | Sreejith Digital",
        "description": "SEO expert for Tamil Nadu businesses, based in Chennai: manufacturers, exporters, hospitals, colleges and hotels, with dated reporting tied to enquiries.",
        "h1": "SEO expert in Tamil Nadu",
        "lede": "I’m based in Chennai, in Tamil Nadu, and work with businesses across the state — from Coimbatore manufacturers, Trichy engineering and education firms and Madurai hotels to Salem exporters. You work with me directly, from the first audit to the monthly report.",
        "short": "Based in Chennai: SEO for businesses across Tamil Nadu.",
        "delivery": "Based in Chennai, same state",
        "results_city": "",
        "context_heading": "What Tamil Nadu businesses need from search",
        "context": [
            "Tamil Nadu searchers use both “SEO expert” and “SEO company” phrasing. A state hub should make the difference clear: an agency can coordinate ads, design and social, while a dedicated consultant gives one accountable specialist for strategy and technical SEO.",
            "Buyers search differently across the state: Coimbatore’s industrial buyers compare specifications, Trichy’s buyers range from engineering suppliers to colleges and temple visitors, Madurai’s visitors plan trips around the temple, and Salem’s customers search for a product before a place. The pages that win answer those questions directly.",
            "Chennai businesses have their own page with what I offer locally, including in-person meetings. Elsewhere in Tamil Nadu I work remotely, with meetings when I travel.",
        ],
        "work_heading": "Work connected to Tamil Nadu",
        "work": [
            "My published case study is from Bengaluru, where an MEP contractor reached page-one commercial positions on Google India and was cited in Google’s AI Overview for a sector query. I don’t have a published Tamil Nadu city result yet; when I do, it will appear on that city’s page with dates.",
            "The approach is the same in every state: a written baseline, one page for each thing buyers search for, proof next to each claim, clean internal links and reporting tied to enquiries.",
        ],
        "engage_heading": "Working with Tamil Nadu teams",
        "engage": [
            "Calls in English or Malayalam",
            "Based in Chennai, same state; meetings when travelling",
            "Reporting tied to enquiries, not just rankings",
        ],
        "faqs": [
            ("Should I hire an SEO company in Tamil Nadu or a dedicated expert?", "A company fits if you want ads, design, social media and SEO coordinated by one team. A dedicated expert fits if you want one accountable specialist leading the strategy, technical audit and reporting. I’m based in Chennai and lead every engagement myself."),
            ("Do you have an office outside Chennai in Tamil Nadu?", "No. I’m based in Chennai and can meet in person when travelling in the same state, but I don’t list offices in other cities. A fake address is a trust risk and a Google Business Profile risk."),
            ("Do you have published client results from Coimbatore, Trichy, Madurai or Salem?", "No. I don’t have a published local client result from those cities, and I won’t invent one. The dated case study on this site is from other markets, with both wins and misses written up."),
            ("Can we work in Tamil?", "I consult in English or Malayalam. If your customers search in Tamil, Tamil pages should be written by a native Tamil writer; I plan the pages, brief the writer and check the SEO."),
            ("Which Tamil Nadu cities have their own page?", "Chennai (with Tambaram, Velachery, OMR, Porur, Anna Nagar and Ambattur), Coimbatore, Trichy, Madurai and Salem. Other towns are covered by this page: I work with businesses across the state remotely, and the approach is the same."),
            ("Do you have separate pages for every Tamil Nadu city?", "No. Chennai has its own home-base page. A separate city page is added only when there is real local substance, distinct demand and copy that would become false if the city name were swapped."),
        ],
        "services": ["local-seo", "technical-seo", "seo-consulting"],
        "industries": ["professional-services", "local-multi-location"],
    },
]

LOCATION_STATUS_NOTE = {
    "results": "Client results",
    "progress": "Past project",
    "home": "Home ground",
}

# ---------------------------------------------------------------------------
# Place hierarchy: Country > State > District > City.
# Wikipedia URLs disambiguate each place for search engines and AI systems.
# ---------------------------------------------------------------------------
WIKI = "https://en.wikipedia.org/wiki/"
COUNTRY_PLACE = {"@type": "Country", "name": "India", "sameAs": WIKI + "India"}
STATE_PLACES = {
    "Kerala": {"@type": "State", "name": "Kerala", "sameAs": WIKI + "Kerala", "containedInPlace": COUNTRY_PLACE},
    "Tamil Nadu": {"@type": "State", "name": "Tamil Nadu", "sameAs": WIKI + "Tamil_Nadu", "containedInPlace": COUNTRY_PLACE},
    "Karnataka": {"@type": "State", "name": "Karnataka", "sameAs": WIKI + "Karnataka", "containedInPlace": COUNTRY_PLACE},
    "Telangana": {"@type": "State", "name": "Telangana", "sameAs": WIKI + "Telangana", "containedInPlace": COUNTRY_PLACE},
}
# Places for the top-level location pages (used in Service.areaServed).
LOCATION_PLACES = {
    "bengaluru": {"@type": "City", "name": "Bengaluru", "alternateName": "Bangalore", "sameAs": WIKI + "Bengaluru", "containedInPlace": STATE_PLACES["Karnataka"]},
    "delhi-ncr": {"@type": "Place", "name": "Delhi NCR", "alternateName": ["National Capital Region", "Delhi", "Gurugram", "Noida"], "sameAs": WIKI + "National_Capital_Region_(India)", "containedInPlace": COUNTRY_PLACE},
    "hyderabad": {"@type": "City", "name": "Hyderabad", "sameAs": WIKI + "Hyderabad", "containedInPlace": STATE_PLACES["Telangana"]},
    "chennai": {"@type": "City", "name": "Chennai", "alternateName": "Madras", "sameAs": WIKI + "Chennai", "containedInPlace": STATE_PLACES["Tamil Nadu"]},
    "kerala": STATE_PLACES["Kerala"],
    "tamil-nadu": STATE_PLACES["Tamil Nadu"],
}


# Kerala city pages. Gate: Google India autocomplete shows "seo expert in <city>"
# as a popular suggestion (checked 27 Nov 2026). Each page must pass the
# city-name test: swap the city name and the page becomes false.
STATE_CITIES = {
    "kerala": [
    {
        "slug": "kochi",
        "name": "Kochi",
        "crumb": "Kochi",
        "alt_names": ["Cochin", "Ernakulam"],
        "wiki": "Kochi",
        "district": "Ernakulam",
        "title": "Freelance SEO Expert in Kochi (Ernakulam) | Sreejith Digital",
        "description": "Freelance SEO expert for Kochi and Ernakulam: one SEO freelancer for Kakkanad firms, contractors and service businesses. Ask for a free written review.",
        "h1": "Freelance SEO expert in Kochi",
        "lede": "If you run an MEP or fit-out business in Kalamassery, I can help buyers find the trades you handle, see your completed projects and request a quote. For a Kakkanad technology firm, I start with a technical audit of the service pages prospective clients use to shortlist suppliers. I'm an independent SEO freelancer, not an agency.",
        "short": "Kerala’s commercial centre: Infopark, the port, retail and tourism.",
        "economy_heading": "What Kochi businesses need from search",
        "economy": [
            ("IT and startups", "Infopark in Kakkanad and the startup campus at Kalamassery are full of firms whose buyers are in Bengaluru, the Gulf or abroad. They rarely need “Kochi” in their keywords; they need pages built around what those buyers search."),
            ("Port, logistics and exports", "Cochin Port, the Vallarpadam container terminal and the Spices Board and MPEDA head offices make Kochi an export city. Overseas buyers search by product, grade and certification, so specification pages matter more than a home page."),
            ("Retail and real estate", "From Edappally to Kakkanad, apartment projects and large stores compete for the same local searches. Project pages with registration details, and answers for NRI buyers, convert better than generic listings."),
            ("Tourism and healthcare", "Fort Kochi and Mattancherry stays compete with booking platforms, and large hospitals draw patients from across Kerala and the Gulf. Both win with their own detailed pages and a well-kept Google profile."),
        ],
        "search": [
            "Customers use three names for the same place: Kochi, Cochin and Ernakulam. A page should lead with the one your customers use — your Search Console queries will tell you — and mention the others naturally, not repeat all three in every heading.",
            "For local services, the locality often carries more intent than the city: “Kakkanad”, “Edappally” or “Vyttila” searches come from people ready to visit. Those belong in service pages and in your Google Business Profile service areas.",
        ],
        "areas": ["Kakkanad", "Edappally", "Vyttila", "Palarivattom", "Kaloor", "MG Road", "Fort Kochi", "Kalamassery", "Aluva", "Tripunithura"],
        "faqs": [
            ("Should my Kochi business target “Kochi”, “Cochin” or “Ernakulam”?", "All three are searched. Lead with the name your customers use (check your Search Console queries), mention the others once where it reads naturally, and use locality names like Kakkanad or Edappally where you actually serve. Don’t build a separate page for each name; that is duplication."),
            ("Should I choose an SEO company or a freelance SEO expert for my Kochi business?", "If you want ads, social media, design and SEO run by one team, an agency fits. If you want one accountable person doing the strategy and hands-on SEO, an expert fits. I lead every engagement myself and work with Kochi businesses remotely."),
            ("How much does a freelance SEO expert cost in Kochi?", f"One-off consulting is {SEO_HOURLY_FEE} per hour. Monthly SEO for one website starts at {SEO_STARTER_FEE} for up to {SEO_STARTER_HOURS} hours. Larger plans give more time and wider scope, and the work is agreed before we begin."),
            ("What does an SEO freelancer in Kochi do that a full-time hire doesn’t?", "A freelancer gives you a specialist for the hours you need, without a salary or training time. That suits a firm that needs an audit, a set of better service pages and steady monthly work. If you need someone in the office every day running many channels, a full-time hire fits better."),
            ("Can an Infopark company rank outside Kerala?", "Yes, and that is usually the right goal. Product and service firms in Kochi rarely need the city in their keywords. They need pages built around what buyers in Bengaluru, the Gulf or overseas type, plus proof those buyers trust."),
            ("How long does SEO take for a Kochi business?", "There is no reliable fixed timeline: the site's starting point, competition, indexing and how quickly changes are implemented all matter. In my published case study, five commercial terms reached page 1 in about three months in other markets; that is one dated result, not a forecast for Kochi."),
            ("Do you have an office in Kochi?", "No. I’m from Thrissur and based in Chennai. I work with Kochi businesses remotely, in Malayalam or English, and can meet in person when I travel to Kerala. I won’t list an address I don’t have."),
        ],
        "nearby": ["thrissur", "trivandrum", "calicut"],
    },
    {
        "slug": "trivandrum",
        "name": "Thiruvananthapuram",
        "crumb": "Trivandrum",
        "query_name": "Trivandrum",
        "alt_names": ["Trivandrum", "TVM"],
        "wiki": "Thiruvananthapuram",
        "district": "Thiruvananthapuram",
        "title": "Freelance SEO Expert in Trivandrum | Sreejith Digital",
        "description": "Freelance SEO for Trivandrum: Technopark firms, hospitals, coaching institutes and Kovalam and Varkala stays. Remote, with dated results, no promises.",
        "h1": "Freelance SEO expert in Trivandrum",
        "lede": "Buyers in Thiruvananthapuram compare carefully: students choosing institutes, patients choosing hospitals, Technopark firms choosing vendors. I help Trivandrum businesses earn that trust in search, with clear service pages, credentials beside every claim and Google profiles that match. I'm an independent SEO freelancer, not an agency.",
        "short": "The capital: Technopark, healthcare, coaching and coastal tourism.",
        "economy_heading": "SEO services Trivandrum businesses need from search",
        "economy": [
            ("Technopark firms", "Technopark in Kazhakkoottam, one of India’s first IT parks, houses companies that sell to clients worldwide. Their search work is national and international B2B content, not local listings."),
            ("Healthcare and medical travel", "The city’s large hospitals and specialist centres draw patients from across south Kerala and abroad. Google holds health pages to a higher standard, so doctor credentials, reviewed content and honest claims come first."),
            ("Coaching and education", "As the state capital, Trivandrum has a deep market for civil-service, entrance and professional coaching. Demand is seasonal, so course pages with fees, schedules and results need to be live months before admissions open."),
            ("Coastal tourism and the new port", "Kovalam, Varkala and Poovar stays compete with booking platforms for direct bookings, and the Vizhinjam seaport, commissioned in 2025 and now handling export-import cargo, adds a logistics market in the south of the district."),
        ],
        "search": [
            "People type “Trivandrum”, “Thiruvananthapuram” and “TVM” for the same city. Your titles should use the name your customers type — usually Trivandrum — with the official name in your address, body copy and business profile.",
            "Locality matters: Kazhakkoottam for Technopark-area services, Pattom, Kowdiar and Vazhuthacaud for central offices and clinics. Patients and parents often search the locality plus the specialty, not the city name.",
        ],
        "areas": ["Kazhakkoottam", "Technopark", "Pattom", "Kowdiar", "Vazhuthacaud", "Thampanoor", "Kesavadasapuram", "Peroorkada", "Kovalam", "Varkala"],
        "faqs": [
            ("Trivandrum or Thiruvananthapuram — which should my website use?", "Use “Trivandrum” in titles if that is what your customers type (check Search Console), and the official name in your address, body copy and structured data. Search engines understand both refer to the same city; your job is to match the words buyers use."),
            ("Do hospitals and clinics in Trivandrum need a different approach?", "Yes. Health pages are held to a higher standard. Show who wrote and reviewed each page, list doctors’ qualifications, avoid outcome promises, and keep department and doctor pages consistent with your Google Business Profile."),
            ("Is an SEO company in Trivandrum better than a dedicated SEO expert?", "It depends on what you need. Agencies bundle SEO with ads, social media and design; a dedicated expert gives you one specialist who owns the strategy and leads the work. Ask either for dated results and who will actually work on your site."),
            ("How much does an SEO freelancer cost in Trivandrum?", f"One-off help is {SEO_HOURLY_FEE} per hour, and monthly SEO for one website starts at {SEO_STARTER_FEE} for up to {SEO_STARTER_HOURS} hours. A coaching centre or clinic often starts with one audit before the busy season, then decides whether monthly work is worth it."),
            ("When should a coaching centre start SEO?", "At least three to four months before admissions open. Course pages need time to be crawled and ranked, and results pages from earlier batches need dates and specifics to be believed."),
            ("Are you an SEO company or an agency in Trivandrum?", "I'm an independent SEO consultant, not an agency. You deal directly with the person doing the work, and the scope is SEO services: audit, technical fixes, content, local SEO and reporting. If you want ads, social media and design run together, an agency may suit you better."),
            ("Do you have an office in Trivandrum?", "No. I’m from Thrissur and based in Chennai. I work with Trivandrum businesses remotely, in Malayalam or English, and can meet in person when I travel to Kerala. I won’t list an address I don’t have."),
        ],
        "nearby": ["kollam", "kochi", "thrissur"],
    },
    {
        "slug": "calicut",
        "name": "Kozhikode",
        "crumb": "Calicut",
        "query_name": "Calicut",
        "alt_names": ["Calicut"],
        "wiki": "Kozhikode",
        "district": "Kozhikode",
        "title": "Freelance SEO Expert in Calicut (Kozhikode) | Sreejith Digital",
        "description": "Freelance SEO expert for Calicut (Kozhikode) businesses. Monthly SEO from ₹8,000, and you work directly with the person doing the work. Dated, honest reporting.",
        "h1": "Freelance SEO expert in Calicut",
        "lede": "Calicut businesses often sell to two audiences at once: customers in Kozhikode and Malayalis working in the Gulf. I help Kozhikode hospitals, traders, food brands and Cyberpark firms rank for both — on Google Maps locally and in search further afield — with dated reporting. I'm an independent SEO consultant, not an agency.",
        "short": "Trade, food, hospitals and Cyberpark — with a large Gulf audience.",
        "economy_heading": "SEO services Calicut businesses need from search",
        "economy": [
            ("Trade and retail", "SM Street, the wholesale markets and the textile and timber trade still run largely on reputation and referrals. A complete Google Business Profile, category pages and WhatsApp-friendly enquiry paths turn that reputation into searches."),
            ("Hospitals", "Kozhikode’s private hospitals serve the whole of north Kerala and families in the Gulf who arrange treatment for relatives. Doctor and department pages, and booking that works across time zones, are what those searchers need."),
            ("Food brands", "Kozhikode’s halwa, banana chips and biryani have a following far beyond the city — and the city is a UNESCO City of Literature. Brands that ship need product pages that can rank nationally, not just a listing on a marketplace."),
            ("Education and IT", "IIM Kozhikode, NIT Calicut and the Cyberpark campuses bring B2B firms and training providers whose buyers are outside Kerala. Their search work is national content, not local listings."),
            ("Ecommerce and online sellers", "Calicut food brands, textile and timber traders and Gulf-facing shops that sell online need category and product pages that can rank on their own, with clear delivery, returns and pricing, not only a marketplace listing. The work is page structure, product data and reviews, measured by orders and enquiries."),
            ("AI search and answer engines", "Buyers now ask Google's AI Overviews and chat assistants for suppliers, hospitals and services. Pages that answer the question first, state facts consistently and stay open to search crawlers give those systems something accurate to use. Nothing guarantees a mention, so I track and date what appears."),
        ],
        "search": [
            "In English searches, people type “Calicut” far more often than “Kozhikode”. Titles and headings should use the name customers type; your address and Google Business Profile should use the official name, Kozhikode.",
            "Gulf-based customers search on Gulf time and in English or Manglish. Pages that answer remote questions — price, delivery, appointments, documents — capture demand that “near me” targeting misses.",
        ],
        "areas": ["Mavoor Road", "Palayam", "Nadakkavu", "Eranhipalam", "West Hill", "Feroke", "Ramanattukara", "Vadakara", "Koyilandy", "Thamarassery"],
        "faqs": [
            ("Should my site say Calicut or Kozhikode?", "Both, in different places. Searchers mostly type “Calicut”, so use it in titles and headings where it reads naturally. Use “Kozhikode” in your address, Google Business Profile and structured data, which follow the official name."),
            ("Most of my customers’ decision-makers are in the Gulf. Can SEO reach them?", "Yes. Build pages that answer questions asked from abroad, make enquiry and payment easy across time zones, and report enquiries by country so you can see what the Gulf audience is worth."),
            ("Do I need an SEO company in Calicut, or will one freelance expert do?", "For SEO alone, one experienced freelance expert is usually enough for a Calicut business, and you deal directly with the person doing the work. If you also need ads, social media and design run together, a company with a team may suit you better."),
            ("Does a Calicut shop need a Google Business Profile?", "If customers visit you or you visit them, yes — it is usually the fastest local win. Keep the name exactly as it appears on your signboard; adding keywords to the name breaks Google’s guidelines and can get the profile suspended."),
            ("Are you a freelance SEO consultant or an agency in Calicut?", "I'm an independent SEO consultant, not an agency. You work with me directly, and the scope is SEO services: audit, technical fixes, content, local SEO and reporting. If you want ads, social media and design run together, a company with a team may suit you better."),
            ("How much does a freelance SEO expert cost in Calicut?", f"One-off consulting is {SEO_HOURLY_FEE} per hour. Monthly SEO for one website starts at {SEO_STARTER_FEE} for up to {SEO_STARTER_HOURS} hours. Larger plans give more time and wider scope, and the work is agreed before we begin."),
            ("Do you do ecommerce SEO for Calicut sellers?", "Yes, for stores and brands that sell online: category and product page structure, product data, speed, reviews and enquiry paths, measured by orders or enquiries and not rankings alone. Results depend on the catalogue, the competition and how established the site is, so I report on dated evidence and make no promises."),
            ("Can SEO help my Calicut business appear in AI answers?", "It can improve the odds, but nobody can guarantee a mention. The work is practical: put the direct answer at the top of key pages, keep business facts consistent across your site and Google profile, mark up pages correctly and make sure search crawlers are not blocked. I track which questions you appear for and report it by date."),
            ("Do you have an office in Calicut?", "No. I’m from Thrissur and based in Chennai. I work with Calicut businesses remotely, in Malayalam or English, and can meet in person when I travel to Kerala. I won’t list an address I don’t have."),
        ],
        "nearby": ["malappuram", "kannur", "thrissur"],
    },
    {
        "slug": "thrissur",
        "name": "Thrissur",
        "crumb": "Thrissur",
        "alt_names": ["Trichur"],
        "wiki": "Thrissur",
        "district": "Thrissur",
        "title": "Freelance SEO Expert in Thrissur | Sreejith Digital",
        "description": "Freelance SEO expert from Thrissur. Monthly SEO from ₹8,000, and you work directly with the person doing the work, in Malayalam or English.",
        "h1": "Freelance SEO expert in Thrissur",
        "lede": "Thrissur is my home town — and home to some of India’s best-known jewellery and banking brands, so local businesses compete with big names and big budgets. I help Thrissur firms win where size doesn’t decide: specific product and service pages, Google Maps and the trust signals buyers check. I'm an independent SEO consultant, not an agency.",
        "status_label": "Home town",
        "short": "My home town: jewellery, banking, hospitals and temple towns.",
        "economy_heading": "SEO services Thrissur businesses need from search",
        "economy": [
            ("Gold and jewellery", "Thrissur is a jewellery-making centre and the headquarters of national chains. A smaller jeweller won’t outrank them for “jewellery”, but can win specific searches — bridal sets, temple jewellery, a landmark — with detailed product pages and hallmark information."),
            ("Banking and finance", "South Indian Bank, CSB Bank, Dhanlaxmi Bank, ESAF Small Finance Bank and KSFE are all headquartered in Thrissur, alongside many gold-loan and chit-fund firms. Financial pages are held to a higher standard: clear terms, regulator details and consistent branch information."),
            ("Temple towns and festivals", "Guruvayur weddings and Thrissur Pooram create sharp, predictable search peaks for hotels, halls, caterers and photographers. Pages need to be live and ranking before the season, not during it."),
            ("Healthcare and institutions", "Medical colleges, hospitals and institutions like Kerala Kalamandalam draw people from across central Kerala. Department pages and accurate profiles matter more than a long home page."),
        ],
        "search": [
            "Thrissur searchers lean heavily on Google Maps: “gold loan near me”, “jewellery shop near me” and hospital searches are decided in the map pack, where reviews and an accurate profile carry unusual weight.",
            "Searches spread across the district’s towns — Guruvayur, Chalakudy, Irinjalakuda, Kunnamkulam, Kodungallur — so a business serving them should cover each town where it really operates, not only the city.",
        ],
        "areas": ["Swaraj Round", "Punkunnam", "Ayyanthole", "Poonkunnam", "Guruvayur", "Kunnamkulam", "Irinjalakuda", "Chalakudy", "Kodungallur", "Wadakkanchery"],
        "faqs": [
            ("Can a small Thrissur jeweller compete with the national chains?", "Not for “jewellery”, but yes for specific searches: product types, bridal collections, hallmark questions and your locality. Detailed product pages, real photos and a strong Google profile can beat a chain’s generic page."),
            ("How can a freelance SEO expert help my Thrissur business?", "I start with a written baseline, identify technical and content priorities, and report progress in plain language. I work remotely from Chennai in Malayalam or English, and Thrissur is my home town."),
            ("Is SEO different for banks and finance companies?", "Yes. Google treats financial pages as high-stakes, so they need clear terms, named authors or reviewers, regulator details and consistent branch information. Every claim should be checked by compliance before it goes live."),
            ("When should Guruvayur hotels and wedding services start?", "Several months before the main wedding dates. Pages need time to rank, and the useful ones answer specific questions — packages, capacity, distance from the temple — rather than describing the town."),
            ("Are you a freelance SEO consultant or an agency in Thrissur?", "I'm an independent SEO consultant, not an agency. You deal directly with the person doing the work, and the scope is SEO services: audit, technical fixes, content, local SEO and reporting. If you want ads, social media and design run together under one roof, an agency may suit you better."),
            ("How much does a freelance SEO expert cost in Thrissur?", f"One-off consulting is {SEO_HOURLY_FEE} per hour. Monthly SEO for one website starts at {SEO_STARTER_FEE} for up to {SEO_STARTER_HOURS} hours. Larger plans give more time and wider scope, and the work is agreed before we begin."),
            ("Do you have an office in Thrissur?", "No office — Thrissur is my home town. I’m now based in Chennai, work with Thrissur businesses remotely in Malayalam or English, and meet in person when I’m back in Kerala. I won’t list an address I don’t have."),
        ],
        "nearby": ["kochi", "palakkad", "malappuram"],
    },
    {
        "slug": "malappuram",
        "name": "Malappuram",
        "crumb": "Malappuram",
        "alt_names": [],
        "wiki": "Malappuram",
        "district": "Malappuram",
        "title": "Freelance SEO Expert in Malappuram | Sreejith Digital",
        "description": "Freelance SEO expert for Malappuram businesses: education, Ayurveda, hospitals and trade, with customers at home and in the Gulf. Dated reporting.",
        "h1": "Freelance SEO expert in Malappuram",
        "lede": "Kerala’s migration surveys have repeatedly found more emigrants from Malappuram than from any other district, so many customers here search from Dubai, Riyadh or Doha. I help Malappuram institutes, hospitals, Ayurveda brands and traders reach both the family at home and the earner abroad.",
        "short": "Education, Ayurveda, hospitals and a large Gulf audience.",
        "economy_heading": "What Malappuram businesses need from search",
        "economy": [
            ("Ayurveda", "Kottakkal, home to the Arya Vaidya Sala since 1902, anchors a cluster of Ayurveda hospitals, clinics and product makers. Treatment pages need to answer international enquiries; product pages need to rank nationally."),
            ("Education", "The University of Calicut sits in Malappuram district, and colleges, schools and job-oriented course providers compete for the same students. Course pages with fees, intakes and outcomes win over brochure-style pages."),
            ("Hospitals", "Perinthalmanna is known as a hospital town, and patients travel from neighbouring districts. Department and doctor pages, plus profiles that match, help those patients choose before they travel."),
            ("Trade, property and construction", "Gulf earnings fund much of the district’s construction and property market, and the international airport at Karipur is in the district. Buyers abroad need clear project details and remote-friendly enquiry paths."),
        ],
        "search": [
            "Many decisions are made by family members in the Gulf, on Gulf time. Pages should answer what a remote decision-maker asks — fees, documents, timelines — and enquiry forms should work well on a phone.",
            "Searches spread across the district’s towns rather than centring on Malappuram town: Manjeri, Tirur, Perinthalmanna, Kottakkal and Kondotty all have their own demand.",
        ],
        "areas": ["Malappuram town", "Manjeri", "Tirur", "Perinthalmanna", "Kottakkal", "Kondotty", "Nilambur", "Ponnani", "Valanchery", "Tirurangadi"],
        "faqs": [
            ("Are you a freelance SEO consultant or an agency in Malappuram?", "I'm an independent SEO consultant, not an agency. You work with me directly, and the scope is SEO services: audit, technical fixes, content, local SEO and reporting. If you want ads, social media and design run together, a company with a team may suit you better."),
            ("How much does a freelance SEO expert cost in Malappuram?", f"One-off consulting is {SEO_HOURLY_FEE} per hour. Monthly SEO for one website starts at {SEO_STARTER_FEE} for up to {SEO_STARTER_HOURS} hours. Larger plans give more time and wider scope, and the work is agreed before we begin."),
            ("My customers’ families decide from the Gulf. What should the website do?", "Answer their questions without a phone call: prices or fee ranges, documents, timelines and how payment works from abroad. Then track enquiries by country, so you can see how much of your business the Gulf audience drives."),
            ("Is Malayalam content worth it in Malappuram?", "Check your Search Console queries first. If people search in Malayalam or Manglish for your services, a few well-written Malayalam pages can work; translating the whole site rarely pays off."),
            ("Do you work with businesses in Tirur, Manjeri and Perinthalmanna?", "Yes. I work with businesses anywhere in Malappuram district, remotely. If you serve several towns, your site should cover each one where you genuinely operate, with details that are specific to that town."),
            ("Do you have an office in Malappuram?", "No. I’m from Thrissur and based in Chennai. I work with Malappuram businesses remotely, in Malayalam or English, and can meet in person when I travel to Kerala. I won’t list an address I don’t have."),
        ],
        "nearby": ["calicut", "palakkad", "thrissur"],
    },
    {
        "slug": "kannur",
        "name": "Kannur",
        "crumb": "Kannur",
        "alt_names": ["Cannanore"],
        "wiki": "Kannur",
        "district": "Kannur",
        "title": "Freelance SEO Expert in Kannur | Sreejith Digital",
        "description": "Freelance SEO for Kannur: handloom makers, homestays, hospitals and institutes, from Thalassery to Payyanur. Remote from Chennai, with dated, honest reporting.",
        "h1": "Freelance SEO expert in Kannur",
        "lede": "Kannur’s handlooms already sell far beyond Kerala, and its international airport has opened the district to more visitors. I help Kannur makers, homestays, hospitals and institutes turn that reach into search visibility, from Thalassery to Payyanur. I’m an independent SEO freelancer, so you deal with me and not an account manager.",
        "short": "Handloom, Theyyam-season tourism, hospitals and education.",
        "economy_heading": "What Kannur businesses need from search",
        "economy": [
            ("Handloom and home furnishings", "Kannur’s woven home furnishings are exported worldwide, but many weavers and cooperatives depend on buyers who already know them. Product pages with materials, sizes and care details can reach retail and trade buyers directly."),
            ("Theyyam season and beaches", "Visitors plan trips around the Theyyam season and beaches like Muzhappilangad. Homestays that publish useful, dated guides before the season can win bookings directly instead of paying platform commissions."),
            ("Hospitals and education", "The medical college at Pariyaram, Kannur University and private hospitals serve north Kerala. Accurate department, course and doctor pages matter more than a long home page."),
            ("Gulf-linked trade and property", "Like much of north Kerala, Kannur has a large Gulf diaspora, which shapes demand for property, gold and construction. Pages need to answer buyers who are not in Kannur when they search."),
        ],
        "search": [
            "Kannur district searches spread across several towns — Thalassery, Payyanur, Taliparamba and Mattannur near the airport — and many people search the town, not the district.",
            "Tourism searches are strongly seasonal and timed around festivals. Content published after the season starts is usually too late to rank for it.",
        ],
        "areas": ["Kannur town", "Thalassery", "Payyanur", "Taliparamba", "Mattannur", "Iritty", "Kuthuparamba", "Payyambalam", "Azhikode", "Chirakkal"],
        "faqs": [
            ("Can a Kannur handloom unit sell online through search?", "Yes, if the product pages do the selling: real photos, materials, sizes, care instructions, wholesale terms and shipping details. Marketplaces help with reach; your own site builds the brand and the margin."),
            ("When should homestays publish Theyyam content?", "Well before the season — a guide that is live by early autumn has time to rank. Keep it factual and dated, and link it to the rooms and booking page."),
            ("Is an SEO freelancer enough for a small Kannur business?", f"Usually, yes. A homestay, weaver or clinic tends to need a complete Google profile and a few strong pages, which is work for one person. Monthly SEO starts at {SEO_STARTER_FEE} for up to {SEO_STARTER_HOURS} hours, and one-off help is {SEO_HOURLY_FEE} per hour. If you also need video and daily social posts, look for a team."),
            ("Do you cover Thalassery, Payyanur and Taliparamba?", "Yes. I work with businesses anywhere in Kannur district, remotely. If you serve several towns, each needs proper coverage on your site, not a copied page."),
            ("Do you have an office in Kannur?", "No. I’m from Thrissur and based in Chennai. I work with Kannur businesses remotely, in Malayalam or English, and can meet in person when I travel to Kerala. I won’t list an address I don’t have."),
        ],
        "nearby": ["calicut", "malappuram", "thrissur"],
    },
    {
        "slug": "kollam",
        "name": "Kollam",
        "crumb": "Kollam",
        "alt_names": ["Quilon"],
        "wiki": "Kollam",
        "district": "Kollam",
        "title": "SEO Expert in Kollam | Sreejith Digital",
        "description": "SEO for Kollam businesses: cashew exporters, hospitals, institutes and Ashtamudi backwater stays. Remote from Chennai, with dated, honest reporting.",
        "h1": "SEO expert in Kollam",
        "lede": "Kollam is known as India’s cashew capital, and many of its firms sell to buyers who never search for “Kollam”. I help Kollam exporters, hospitals, institutes and backwater stays get found by the people who actually buy from them.",
        "short": "Cashew exports, backwaters, minerals and education.",
        "economy_heading": "What Kollam businesses need from search",
        "economy": [
            ("Cashew processing and export", "The Cashew Export Promotion Council of India is headquartered in Kollam, and processors here sell to buyers across India and overseas. Those buyers search by grade, certification and packing — so specification pages beat a company profile."),
            ("Backwater tourism", "Ashtamudi Lake and the Kollam–Alappuzha backwater route bring visitors who plan weeks ahead. Resorts and homestays win direct bookings with detailed pages on routes, timings and what is included."),
            ("Minerals and industry", "The mineral-sands industry at Chavara and industrial units around Kundara sell B2B, often nationally. Their buyers want technical detail and evidence, not local listings."),
            ("Education and healthcare", "Engineering colleges, the Amritapuri campus and the district’s hospitals draw students and patients from across south Kerala. Course and department pages need facts, fees and dates."),
        ],
        "search": [
            "Exporters’ buyers rarely type a city at all; they search the product. For them, Kollam belongs in the company story and the structured data, while titles carry the product and grade.",
            "Local searches spread across Karunagappally, Kottarakkara and Punalur, so district businesses should cover the towns they genuinely serve.",
        ],
        "areas": ["Chinnakada", "Kollam town", "Karunagappally", "Kottarakkara", "Punalur", "Paravur", "Chavara", "Kundara", "Kadappakada", "Ashtamudi"],
        "faqs": [
            ("We export cashews. Should our website mention Kollam at all?", "Yes, in your story, address and structured data — it is part of your credibility. But your titles should carry what buyers search: the product, grade and certification. Kollam is rarely in an importer’s query."),
            ("Can a backwater homestay rank against booking platforms?", "For specific searches, yes: routes, houseboat timings, Ashtamudi activities and questions a guest asks before booking. A well-kept Google profile and your own detailed pages can win direct bookings."),
            ("Is very cheap SEO worth it?", "Check what is included. Very low monthly fees usually cover reports and a few posts, not technical fixes or content. Ask for the specific pages that will change and how results will be measured."),
            ("Do you have an office in Kollam?", "No. I’m from Thrissur and based in Chennai. I work with Kollam businesses remotely, in Malayalam or English, and can meet in person when I travel to Kerala. I won’t list an address I don’t have."),
        ],
        "nearby": ["trivandrum", "kochi", "thrissur"],
    },
    {
        "slug": "palakkad",
        "name": "Palakkad",
        "crumb": "Palakkad",
        "alt_names": ["Palghat"],
        "wiki": "Palakkad",
        "district": "Palakkad",
        "title": "Freelance SEO Expert in Palakkad | Sreejith Digital",
        "description": "Freelance SEO expert for Palakkad businesses: Kanjikode manufacturers, agri brands, hospitals and institutes, with Coimbatore next door.",
        "h1": "Freelance SEO expert in Palakkad",
        "lede": "Palakkad sits on the Palakkad Gap, the main road and rail route between Kerala and Tamil Nadu, and its businesses often sell into Coimbatore as much as Kochi. I help Palakkad manufacturers, agri brands, hospitals and institutes rank across that corridor.",
        "short": "Manufacturing, agri brands and the Coimbatore corridor.",
        "economy_heading": "What Palakkad businesses need from search",
        "economy": [
            ("Manufacturing at Kanjikode", "The Kanjikode industrial area hosts public-sector and private manufacturers that sell to buyers across south India. B2B buyers search by product and specification, so technical pages and downloadable data sheets matter."),
            ("Rice and agri brands", "Palakkad is known as Kerala’s rice bowl, and Palakkadan Matta rice carries a geographical indication. Brands that pack and ship need product pages that rank nationally and explain origin and quality."),
            ("Education", "IIT Palakkad and the district’s colleges and coaching centres draw students from both sides of the border. Course pages with fees, intakes and outcomes win over brochures."),
            ("Healthcare and Ayurveda", "Hospitals and Ayurveda centres serve patients from Palakkad and western Tamil Nadu. Pages need to answer both audiences clearly."),
        ],
        "search": [
            "Palakkad’s market runs across a state border. Many customers are in Coimbatore, Pollachi or Tiruppur, so service pages should name the areas you really serve on both sides.",
            "Parts of the district are bilingual, and some searches are in Tamil as well as Malayalam and English. Check Search Console before adding language pages; build them only where real queries exist.",
        ],
        "areas": ["Palakkad town", "Kanjikode", "Ottapalam", "Shoranur", "Chittur", "Mannarkkad", "Alathur", "Pattambi", "Kalpathy", "Walayar"],
        "faqs": [
            ("Are you a freelance SEO consultant or an agency in Palakkad?", "I'm an independent SEO consultant, not an agency. You work with me directly, and the scope is SEO services: audit, technical fixes, content, local SEO and reporting. If you want ads, social media and design run together, a company with a team may suit you better."),
            ("How much does a freelance SEO expert cost in Palakkad?", f"One-off consulting is {SEO_HOURLY_FEE} per hour. Monthly SEO for one website starts at {SEO_STARTER_FEE} for up to {SEO_STARTER_HOURS} hours. Larger plans give more time and wider scope, and the work is agreed before we begin."),
            ("Should a Palakkad manufacturer target Coimbatore too?", "If you sell there, yes. Name the areas you really supply on your service and product pages, and make sure the specifications Coimbatore buyers compare are on the page, not only in a brochure."),
            ("Is Tamil content useful in Palakkad?", "Sometimes. Parts of the district are bilingual and some buyers search in Tamil. Check your Search Console queries first and add Tamil pages only where people are searching that way."),
            ("Can a rice or agri brand sell online through search?", "Yes, with proper product pages: origin, variety, packing sizes, shipping and certifications. Product structured data helps search engines understand prices and availability."),
            ("Do you have an office in Palakkad?", "No. I’m from Thrissur and based in Chennai. I work with Palakkad businesses remotely, in Malayalam or English, and can meet in person when I travel to Kerala. I won’t list an address I don’t have."),
        ],
        "nearby": ["thrissur", "malappuram", "kochi"],
    },
    ],
    "tamil-nadu": [{'slug': 'coimbatore',
          'name': 'Coimbatore',
          'crumb': 'Coimbatore',
          'alt_names': ['Kovai'],
          'wiki': 'Coimbatore',
          'district': 'Coimbatore',
          'status_label': 'Same state',
          'title': 'SEO Freelancer in Coimbatore | Freelance SEO Expert',
          'description': 'SEO freelancer in Coimbatore for textile, pump, foundry, IT park and hospital firms: pages '
                         'that answer buyers’ checks and reporting tied to enquiries.',
          'h1': 'Freelance SEO expert in Coimbatore',
          'lede': 'Coimbatore’s buyers range from textile-mill procurement teams and pump exporters to TIDEL Park '
                  'software firms and hospital departments. As an independent SEO freelancer, I help those businesses '
                  'build pages around the questions their buyers actually ask, from Chennai in the same state.',
          'short': 'Textile mills, pumps, IT parks and hospitals in the Kovai market.',
          'economy_heading': 'What Coimbatore businesses need from search',
          'economy': [('Textiles and knitwear',
                       'Coimbatore has large and small textile mills, textile research institutes and a nearby '
                       'Tiruppur knitwear export cluster. Spinning mills and machinery suppliers need specification '
                       'pages for buyers, while garment exporters need category and certification detail rather than '
                       'a generic city page.'),
                      ('Pumps, motors and foundries',
                       'The district is known for pump and motor manufacturing, foundries and engineering goods. '
                       'Industrial suppliers are often compared on capacity, materials, standards and delivery '
                       'areas, so product and service pages should answer those checks before asking for an '
                       'enquiry.'),
                      ('IT parks and B2B services',
                       'TIDEL Park and other IT parks support software and B2B teams whose customers may be in '
                       'Chennai, Bengaluru or overseas. Their search work is usually national or export-led: '
                       'solution pages, comparison content and proof, not a stack of locality pages.'),
                      ('Hospitals and healthcare',
                       'Government and private hospitals serve patients from the district and nearby towns. '
                       'Department pages, doctor credentials, appointment routes and accurate profile information '
                       'matter more than broad claims, especially for treatment-related searches.')],
          'search': ['Coimbatore searchers often use two names for the same place: Coimbatore and Kovai. Lead with '
                     'the name your customers use in Search Console, mention the other once where it reads '
                     'naturally, and do not build a separate page for each name.',
                     'Locality intent is strong around Gandhipuram, Peelamedu, Singanallur and Saravanampatti. For a '
                     'clinic or showroom, those belong in service areas and profile details; for an exporter selling '
                     'outside Tamil Nadu, they usually should not lead the page at all.'],
          'areas': ['Gandhipuram',
                    'RS Puram',
                    'Tatabad',
                    'Race Course',
                    'Peelamedu',
                    'Singanallur',
                    'Saravanampatti',
                    'Kalapatti',
                    'Ganapathy',
                    'Saibaba Colony'],
          'faqs': [('Should I hire an SEO company in Coimbatore or a freelance SEO expert?',
                    'If a textile machinery exporter needs a new website, ads, social media and SEO coordinated by '
                    'one team, a company can fit. If a pump manufacturer wants one person to audit specification '
                    'pages, fix indexation and report enquiries, a freelance SEO expert fits. I lead the work '
                    'from Chennai.'),
                   ('Can a TIDEL Park software firm target buyers outside Coimbatore?',
                    'Yes, and that is usually the right goal. Buyers in Chennai, Bengaluru or overseas rarely search '
                    'for a Coimbatore address; they search for the problem, integration, pricing model or proof. '
                    'Build solution pages around those queries and keep the city as context.'),
                   ('How much does an SEO freelancer cost in Coimbatore?',
                    f'The fee depends on the work, not the city. One-off consulting is {SEO_HOURLY_FEE} per hour, and monthly SEO for one website starts at {SEO_STARTER_FEE} for up to {SEO_STARTER_HOURS} hours. A written scope comes first, so you know what you are paying for.'),
                   ('What can a freelance SEO expert do that a Coimbatore agency can’t, and the reverse?',
                    'You work directly with the person doing the audit and the fixes, with no hand-offs. The limit is capacity: I am one person, so I take a small number of clients and do not run large content, social media or print teams. If you need all of those at once, a company may fit better.'),
                   ('Do you have an office in Coimbatore?',
                    'No. I am based in Chennai, in the same state. I work with Coimbatore businesses remotely, in English '
                    'or Malayalam, and can meet in person when I travel. I won’t list an address I don’t have.'),
                   ('Should my Coimbatore pages use Kovai as well?',
                    'Only if your customers search that way. Use the name they already type, mention the other once '
                    'where it reads naturally, and keep one page rather than separate Coimbatore and Kovai pages. '
                    'Your Search Console data shows which name leads.'),
                   ('Can the website content be in Tamil?',
                    'Yes, where your customers search in Tamil. I consult in English or Malayalam; Tamil pages should '
                    'be written by a native Tamil writer. I plan the pages, brief the writer and check the SEO.')],
          'nearby': ['madurai', 'salem', 'trichy'],
          'answer': 'Sreejith is an SEO consultant based in Chennai who works with Coimbatore textile '
                    'mills, pump and motor exporters, TIDEL Park teams and hospital departments remotely, in English '
                    'or Malayalam. His published work took an MEP contractor to page 1 on Google India for '
                    'commercial terms; that case study is from Bengaluru.'},
         {'slug': 'madurai',
          'name': 'Madurai',
          'crumb': 'Madurai',
          'wiki': 'Madurai',
          'district': 'Madurai',
          'status_label': 'Same state',
          'title': 'SEO Services in Madurai | Sreejith Digital',
          'description': 'SEO services in Madurai for hotels and guides near the temple, textile units, eye care and '
                         'colleges: pages built around what visitors, students and buyers ask.',
          'h1': 'SEO services in Madurai',
          'lede': 'Madurai’s search demand is shaped by visitors planning a temple trip, families comparing colleges '
                  'and hospitals, and textile buyers checking product detail. I help those organisations separate '
                  'visitor, local and admission enquiries instead of chasing one generic city keyword.',
          'short': 'Temple tourism, textiles, eye care and colleges around the Vaigai city.',
          'economy_heading': 'What Madurai businesses need from search',
          'economy': [('Temple and visitor economy',
                       'The Meenakshi Sundareswarar Temple is the landmark around which the city’s visitor economy '
                       'is organised. Hotels, guides and retailers need pages that answer dates, routes, check-in, '
                       'accessibility and nearby areas before the booking question.'),
                      ('Textiles and readymade garments',
                       'The district’s industries include cotton textiles, hosiery, silk weaving and integrated '
                       'textile parks. Exporters and retailers need product, fabric, sizing and wholesale pages; a '
                       'location-only page rarely answers a buyer’s comparison.'),
                      ('Eye care and medical travel',
                       'Aravind Eye Hospital began in Madurai and remains the headquarters of its eye-care system. '
                       'Clinic and department pages need reviewed medical information, practitioner credentials and '
                       'clear appointment paths, not broad promotional copy.'),
                      ('Education and institutions',
                       'Madurai Kamaraj University, medical and arts colleges, and training institutes draw students '
                       'from beyond the district. Course pages need fees, dates, eligibility and outcome '
                       'information, with enquiries separated from local service calls.')],
          'search': ['Madurai queries split by intent: temple visitors ask about timings, routes and stays; students '
                     'ask about courses, fees and eligibility; textile buyers ask about fabric, minimum order and '
                     'dispatch. One page cannot serve all three well, so each needs its own.',
                     'Area names such as Anna Nagar, KK Nagar, Goripalayam, SS Colony and Thiruparankundram often '
                     'come from people nearby and ready to visit. They belong in your Google profile’s service areas and '
                     'your contact page; a separate page for an area makes sense only when you have something specific to say about it.'],
          'areas': ['Anna Nagar',
                    'KK Nagar',
                    'Tallakulam',
                    'Goripalayam',
                    'Simmakkal',
                    'Arapalayam',
                    'SS Colony',
                    'Thiruparankundram',
                    'Alagar Kovil Road',
                    'Vilangudi'],
          'faqs': [('Should I hire an SEO company in Madurai or a dedicated expert?',
                    'A company suits a hotel group that wants design, paid campaigns, social content and SEO '
                    'coordinated together. A dedicated expert suits a textile exporter or college that wants one '
                    'accountable specialist for structure, technical fixes and reporting. I lead every engagement '
                    'from Chennai.'),
                   ('Can a hotel near Meenakshi Temple rank for visitor searches?',
                    'Yes, but the page has to answer the visitor’s actual questions: distance and route to the '
                    'temple, check-in times, parking, family rooms and festival dates. A page that only repeats the '
                    'city name rarely beats a useful itinerary or stay page.'),
                   ('Do you have an office in Madurai?',
                    'No. I am based in Chennai, in the same state. I work with Madurai businesses remotely, in English '
                    'or Malayalam, and can meet in person when I travel. I won’t list an address I don’t have.'),
                   ('How should a college or hospital structure its Madurai pages?',
                    'Give each course, department or treatment its own evidence-backed page, then connect it to one '
                    'clear Madurai hub. Medical and education pages need reviewed facts, dates and credentials; '
                    'reporting should separate admission, appointment and general enquiries.'),
                   ('Can the website content be in Tamil?',
                    'Yes, where your customers search in Tamil. I consult in English or Malayalam; Tamil pages should '
                    'be written by a native Tamil writer. I plan the pages, brief the writer and check the SEO.'),
                   ('Do you run full digital marketing for Madurai businesses?',
                    'My work is SEO, Google Ads management and website changes. I do not run social media, video or print campaigns. If you need all of those from one team, a digital marketing agency in Madurai may fit better, and I will tell you so after the first call.'),
                   ('How much does an SEO consultant cost for a Madurai business?',
                    f'The fee depends on the work, not the city. One-off consulting is {SEO_HOURLY_FEE} per hour, and monthly SEO for one website starts at {SEO_STARTER_FEE} for up to {SEO_STARTER_HOURS} hours. A written scope comes first.')],
          'nearby': ['coimbatore', 'trichy', 'salem'],
          'answer': 'Sreejith is an SEO consultant based in Chennai who works with Madurai visitor, '
                    'textile, eye-care and education organisations remotely, in English or Malayalam. He builds '
                    'separate paths for temple visitors, students, patients and trade buyers, each with its own '
                    'enquiry route and reporting.'},
         {'slug': 'salem',
          'name': 'Salem',
          'crumb': 'Salem',
          'wiki': 'Salem,_Tamil_Nadu',
          'district': 'Salem',
          'status_label': 'Same state',
          'title': 'SEO Freelancer & SEO Services in Salem | Sreejith Digital',
          'description': 'SEO freelancer in Salem for steel, sago, handloom, mango and transport businesses: SEO '
                         'services from one person, with product pages and enquiry reporting.',
          'h1': 'SEO freelancer in Salem',
          'lede': 'Salem is a manufacturing and distribution city: steel, sago, handloom, mangoes and road–rail '
                  'links all shape what buyers search. I’m an SEO freelancer, and I help Salem firms turn those supply-chain details into '
                  'specification pages, service areas and enquiry reporting that a generic city template cannot '
                  'provide.',
          'short': 'Steel, sago, handloom, mango and transport searches in the Steel City.',
          'economy_heading': 'What Salem businesses need from search',
          'economy': [('Steel and minerals',
                       'The Salem Steel Plant and local magnesite, bauxite and iron-ore deposits support metal, '
                       'refractory and engineering suppliers. Their buyers compare grades, dimensions, tolerances '
                       'and delivery regions, so specification pages and downloadable data sheets matter more than '
                       'broad location copy.'),
                      ('Sago, starch and mangoes',
                       'Salem is known for sago and for Malgova mangoes; Sagoserve and GI-tag material document the '
                       'district’s tapioca and produce economy. Food brands need origin, pack size, season, shipping '
                       'and certification pages, with enquiries split by wholesale and retail.'),
                      ('Handloom and textiles',
                       'The district’s handloom industry produces silk and cotton sarees and dhoties alongside '
                       'spinning and garment units. Weavers and retailers need fabric, weave, care and dispatch '
                       'detail, plus product structured data where inventory and prices are reliable.'),
                      ('Transport and logistics',
                       'Salem Junction, national highways and bus routes make the city a transit point for South '
                       'India. Logistics and service firms need clear coverage pages, depot information and contact '
                       'routes; a map pack alone will not answer an out-of-state buyer’s question.')],
          'search': ['Salem queries often combine a product with a place: sago manufacturer, steel sheet supplier, '
                     'handloom saree, mango wholesale or transport service. The strongest pages answer the product '
                     'question first, then name the areas actually served.',
                     'Local names such as Fairlands, Suramangalam, Hasthampatti, Ammapet and Omalur Road matter for '
                     'service businesses and profiles. For a steel or sago exporter, buyer location and shipping '
                     'terms usually matter more, so reporting should separate Salem enquiries from other districts.'],
          'areas': ['Fairlands',
                    'Suramangalam',
                    'Hasthampatti',
                    'Ammapet',
                    'Alagapuram',
                    'Arisipalayam',
                    'Nethimedu',
                    'Kondalampatti',
                    'Chinna Thirupathi',
                    'Swarnapuri'],
          'faqs': [('What should I give an SEO freelancer before work starts in Salem?',
                    'Your product list with grades or varieties, the districts and states you deliver to, minimum '
                    'order sizes, and access to Search Console and your Google Business Profile. With those I can '
                    'tell you which pages are missing. I work remotely from Chennai, in English or Malayalam.'),
                   ('Should I hire an SEO company in Salem or a dedicated expert?',
                    'A company fits a textile retailer that wants website design, paid ads, social media and SEO run '
                    'by one team. A dedicated expert fits a sago exporter or steel supplier that wants one person '
                    'to fix product-page architecture, indexation and enquiry tracking. I lead the work from '
                    'Chennai.'),
                   ('Can a Salem sago or mango brand rank outside the district?',
                    'Yes, if the page answers the buyer’s commercial checks: origin, variety, pack sizes, season, '
                    'minimum order, shipping and certification. Buyers in other states rarely search only for Salem; '
                    'they search for the product and then check the supplier.'),
                   ('Do you have an office in Salem?',
                    'No. I am based in Chennai, in the same state. I work with Salem businesses remotely, in English '
                    'or Malayalam, and can meet in person when I travel. I won’t list an address I don’t have.'),
                   ('Should a Salem logistics firm create a page for every route?',
                    'Only when each route has real demand and distinct content. Start with one clear coverage page, '
                    'name the corridors you actually serve, add depot and contact detail, then split routes out once '
                    'Search Console shows separate queries and you have something true to say about each.'),
                   ('Can the website content be in Tamil?',
                    'Yes, where your customers search in Tamil. I consult in English or Malayalam; Tamil pages should '
                    'be written by a native Tamil writer. I plan the pages, brief the writer and check the SEO.'),
                   ('Do you run full digital marketing for Salem businesses?',
                    'My work is SEO, Google Ads management and website changes. I do not run social media, video or print campaigns. If you need all of those from one team, a digital marketing agency in Salem may fit better, and I will tell you so after the first call.'),
                   ('How much does an SEO consultant cost for a Salem business?',
                    f'The fee depends on the work, not the city. One-off consulting is {SEO_HOURLY_FEE} per hour, and monthly SEO for one website starts at {SEO_STARTER_FEE} for up to {SEO_STARTER_HOURS} hours. A written scope comes first.')],
          'nearby': ['coimbatore', 'trichy', 'madurai'],
          'answer': 'Sreejith is an SEO consultant based in Chennai who works with Salem steel, sago, '
                    'handloom, mango and transport businesses remotely in English or Malayalam. Product '
                    'specifications, delivery regions and coverage pages do most of the selling for Salem firms, and he '
                    'reports enquiries from Salem and other districts separately.'},
         {'slug': 'trichy',
          'name': 'Tiruchirappalli',
          'query_name': 'Trichy',
          'crumb': 'Trichy',
          'alt_names': ['Trichy'],
          'wiki': 'Tiruchirappalli',
          'district': 'Tiruchirappalli',
          'status_label': 'Same state',
          'title': 'Freelance SEO Expert in Trichy | Sreejith Digital',
          'description': 'Freelance SEO expert in Trichy for engineering suppliers, colleges, hospitals and traders: '
                         'pages that answer buyers’ checks and enquiry reporting.',
          'h1': 'Freelance SEO expert in Trichy',
          'lede': 'Trichy (Tiruchirappalli) mixes heavy engineering, big colleges and hospitals, wholesale markets and '
                  'the temple visitors who come to Srirangam and the Rock Fort. Each buys search differently. As an '
                  'independent SEO consultant based in Chennai, I help these businesses build pages around what their '
                  'own buyers check first.',
          'short': 'Engineering suppliers, colleges, hospitals, markets and temple visitors in the Cauvery city.',
          'economy_heading': 'What Trichy businesses need from search',
          'economy': [('Engineering and fabrication',
                       'BHEL, the Ordnance Factory and the Golden Rock railway workshop anchor an energy-equipment and '
                       'fabrication base. Suppliers and job-shop owners are compared on capability, materials, '
                       'standards and delivery, so specification pages and project photographs matter more than a '
                       'general city page.'),
                      ('Colleges and universities',
                       'NIT Tiruchirappalli, IIM Tiruchirappalli, Bharathidasan University and several large arts '
                       'colleges bring students from across the state. Admission, hostel, course and fee pages need '
                       'to be correct and current, because families compare institutions before they apply.'),
                      ('Hospitals and clinics',
                       'The city has a government medical college and private hospitals that draw patients from '
                       'nearby districts. Department pages, doctor details and appointment routes should match the '
                       'hospital’s Google profile, since patients often search by treatment before they pick a name.'),
                      ('Markets, rice and temple visitors',
                       'Gandhi Market, the Srirangam flower bazaar and the Ponni rice mills at Manachanallur support '
                       'traders and exporters, while Srirangam, the Rock Fort and Samayapuram bring visitors who plan '
                       'stays and travel in advance. Traders need product and origin pages; hotels and guides need '
                       'route, timing and booking detail.')],
          'search': ['Trichy buyers use two names, Trichy and Tiruchirappalli, for the same place. Lead with the one '
                     'your customers type in Search Console, mention the other once where it reads naturally, and '
                     'keep one page rather than two.',
                     'Local names such as Srirangam, Thillai Nagar, Cantonment, Woraiyur and Golden Rock matter for '
                     'clinics, shops and hotels. For an engineering supplier selling to other states, buyer '
                     'location and product specification usually matter more, so enquiries from Trichy and from '
                     'outside the district should be reported separately.'],
          'areas': ['Srirangam',
                    'Thillai Nagar',
                    'Cantonment',
                    'Woraiyur',
                    'Golden Rock',
                    'Thiruverumbur',
                    'K.K. Nagar',
                    'Khajamalai',
                    'Ariyamangalam',
                    'Thiruvanaikaval'],
          'faqs': [('Should I hire an SEO company in Trichy or a freelance SEO expert?',
                    'If a Trichy firm needs website design, ads, social media and SEO run by one team, a company can '
                    'fit. If an engineering supplier or a clinic wants one person to audit its pages, fix indexing '
                    'and report enquiries, a freelance SEO expert fits. I lead the work myself, from Chennai.'),
                   ('Do you have an office in Trichy?',
                    'No. I am based in Chennai, in the same state. I work with Trichy businesses remotely, in English '
                    'or Malayalam, and can meet in person when I travel. I won’t list an address I don’t have.'),
                   ('Do you have published client results from Trichy?',
                    'No. My published case study is from another city, and I won’t present it as a Trichy result. '
                    'When I have one here, it will be dated on this page.'),
                   ('Can a Trichy engineering supplier get enquiries from outside the district?',
                    'Yes, if the page answers the buyer’s checks: capability, materials, standards, drawings you can '
                    'share and delivery regions. Buyers in other states search for the part or process first and the '
                    'city second, so build around the product and keep Trichy as context.'),
                   ('Can the website content be in Tamil?',
                    'Yes, where your customers search in Tamil. I consult in English or Malayalam; Tamil pages should '
                    'be written by a native Tamil writer. I plan the pages, brief the writer and check the SEO.'),
                   ('How much does an SEO consultant cost for a Trichy business?',
                    f'The fee depends on the work, not the city. One-off consulting is {SEO_HOURLY_FEE} per hour, and monthly SEO for one website starts at {SEO_STARTER_FEE} for up to {SEO_STARTER_HOURS} hours. A written scope comes first.')],
          'nearby': ['madurai', 'salem', 'coimbatore'],
          'answer': 'Sreejith is an SEO consultant based in Chennai who works with Trichy engineering suppliers, '
                    'colleges, hospitals, traders and visitor businesses remotely, in English or Malayalam. He has no '
                    'Trichy office and no published Trichy result yet.'}],
}

# How I would start, per city: three steps written for that city's buyers.
CITY_PLANS = {
    "kochi": [
        ("Find the buyer, not just the city", "For an Infopark firm or an exporter, I map what buyers in Bengaluru, the Gulf or overseas actually type. For a retailer or clinic, it is the Kakkanad, Edappally and Vyttila searches that bring visits. Every page gets one clear job."),
        ("Build the pages that sell", "Specification pages for exporters, project pages with registration details for builders, and room and route pages for Fort Kochi stays — each answering what a buyer checks before they enquire."),
        ("Prove it in enquiries", "A Google Business Profile that matches your site, tracking that separates Kochi, NRI and export enquiries, and a monthly report on which pages brought them in."),
    ],
    "trivandrum": [
        ("Put proof beside every claim", "Doctor credentials, dated course results and vendor case studies go next to the claims they support, because Trivandrum buyers compare carefully before they call."),
        ("Be live before demand peaks", "Admission pages ready months before intake, and Kovalam and Varkala stay pages before the season, so they are already ranking when people start planning."),
        ("Keep every listing consistent", "Department, branch and clinic details identical on your site and your Google profile, with enquiries reported by locality, such as Kazhakkoottam or Pattom."),
    ],
    "calicut": [
        ("Serve both audiences", "Separate paths for customers in Kozhikode and for families and buyers in the Gulf: local service pages and Google Maps for one, clear remote answers for the other."),
        ("Turn reputation into searches", "A complete Google profile for trading and retail businesses, category pages for wholesalers, and product pages that let Kozhikode food brands sell across India."),
        ("Make enquiring easy from anywhere", "WhatsApp and form enquiries that work across time zones, tracked by country, so you can see what the Gulf audience is worth to you."),
    ],
    "thrissur": [
        ("Pick the searches size doesn’t win", "Bridal sets, temple jewellery, gold-loan terms in your area: specific searches where a local firm with better pages can beat a national chain’s generic one."),
        ("Win on Google Maps", "An accurate Google profile, a steady flow of genuine reviews and proper pages for the towns you really serve, from Guruvayur to Chalakudy."),
        ("Be ready before the season", "Wedding and Pooram pages live months ahead, and monthly reporting that shows which pages and towns bring enquiries."),
    ],
    "malappuram": [
        ("Answer the family abroad", "Fees, documents, timelines and paying from abroad answered on the page, so a decision-maker in Dubai or Riyadh can choose without a phone call."),
        ("Cover the towns you serve", "Proper coverage of Manjeri, Tirur, Perinthalmanna or Kottakkal where you genuinely operate, and Ayurveda and hospital pages built for patients who travel."),
        ("Measure by country and town", "Enquiries tracked by country and town, so you can see how much business comes from the Gulf and which towns are growing."),
    ],
    "kannur": [
        ("Let the products sell", "Handloom product pages with materials, sizes, care instructions and trade terms that reach retail and wholesale buyers beyond Kerala."),
        ("Publish before the season", "Theyyam and beach guides for homestays, live by early autumn and linked to rooms and booking, to win bookings without platform commission."),
        ("Cover the whole district", "Accurate pages and profiles for Thalassery, Payyanur, Taliparamba or Mattannur where you operate, with enquiries reported by town."),
    ],
    "kollam": [
        ("Lead with the product", "For cashew and mineral firms, pages built around grade, certification and packing — what importers and industrial buyers actually type."),
        ("Win direct bookings", "Ashtamudi and backwater stay pages with routes, timings and what is included, plus a well-kept Google profile, so guests book with you rather than a platform."),
        ("Know what each page earns", "Enquiries split into export, tourism and local, with a monthly report on what each page brought in."),
    ],
    "palakkad": [
        ("Sell across the Palakkad Gap", "Service and product pages that name the areas you really supply on both sides of the border, from Kanjikode to Coimbatore, Pollachi and Tiruppur."),
        ("Put the specifications online", "Technical pages and data sheets for Kanjikode manufacturers, and origin-led product pages for Matta rice and agri brands that ship across India."),
        ("Track both markets", "Enquiries reported separately for Kerala and Tamil Nadu, so you can see which side of the border is growing."),
    ],
    "coimbatore": [
        ("Answer the buyer’s checks", "Capacity, materials, standards and delivery areas on pump, motor and foundry pages; specification and certification detail for textile and knitwear exporters."),
        ("Go where the buyers are", "Solution and comparison pages for TIDEL Park firms selling to Chennai, Bengaluru or overseas, instead of locality pages they don’t need."),
        ("Report real enquiries", "Enquiries reported by product line and region, so you invest in the pages that bring orders."),
    ],
    "madurai": [
        ("One page for each visitor question", "Stay, route and festival-date pages for hotels and guides near the Meenakshi Temple, built around what visitors ask before they book."),
        ("Give each audience its own path", "Course pages for colleges, department pages for eye care and hospitals, and fabric and wholesale pages for textile units, each with its own enquiry route."),
        ("Report by intent", "Visitor, admission, appointment and trade enquiries tracked separately, so you know which pages are working."),
    ],
    "trichy": [
        ("Show what you can make and prove it", "Capability pages for fabrication and engineering suppliers: materials, standards, tolerances, photographs of finished work and the regions you deliver to."),
        ("Keep every admission and appointment page current", "Course, fee and hostel pages for colleges, and department and doctor pages for hospitals, matching the Google profile so families see the same facts everywhere."),
        ("Report by who is asking", "Enquiries split into local, outside-district and visitor, so you can see which pages bring orders, admissions or bookings."),
    ],
    "salem": [
        ("Product first, place second", "Pages for sago, steel grades, handloom sarees or Malgova mangoes that answer the buyer’s checks: grade, pack size, season, minimum order and shipping."),
        ("Show where you deliver", "Coverage pages for logistics and service firms that name real routes, depots and contacts, plus local areas such as Fairlands and Suramangalam for local services."),
        ("Separate local and outside orders", "Enquiries reported for Salem and for other districts and states, so you can see where growth comes from."),
    ],
}

KERALA_CITIES = STATE_CITIES["kerala"]
STATE_CITY_STATE_NAMES = {
    "kerala": "Kerala",
    "tamil-nadu": "Tamil Nadu",
}
STATE_CITY_BY_SLUG = {
    state_slug: {city["slug"]: city for city in cities}
    for state_slug, cities in STATE_CITIES.items()
}
KERALA_CITY_BY_SLUG = STATE_CITY_BY_SLUG["kerala"]


def city_place(city: dict, state_slug: str = "kerala") -> dict:
    """Country > State > District > City, for Service.areaServed."""
    place = {
        "@type": "City",
        "name": city["name"],
        "sameAs": WIKI + city["wiki"],
        "containedInPlace": {
            "@type": "AdministrativeArea",
            "name": f'{city["district"]} district',
            "sameAs": WIKI + f'{city["district"]}_district',
            "containedInPlace": STATE_PLACES[STATE_CITY_STATE_NAMES[state_slug]],
        },
    }
    if city.get("alt_names"):
        place["alternateName"] = city["alt_names"]
    return place


def city_label(city: dict) -> str:
    """The name searchers use, e.g. Calicut rather than Kozhikode."""
    return city.get("query_name", city["name"])

RESOURCES = [
    {
        "slug": "technical-seo-audit-checklist",
        "name": "A Technical SEO Audit Checklist That Leads to Action",
        "short": "A practical sequence for turning crawl findings into implementation-ready work.",
        "description": "A technical SEO audit checklist covering crawlability, indexation, rendering, performance, structured data, and verification.",
        "category": "Technical SEO",
        "reading": "8 min read",
        "intro": "A useful technical audit is not a folder of exports. It is a prioritised set of decisions with evidence, owners, and acceptance criteria.",
        "sections": [
            {
                "heading": "Start with the business question",
                "paragraphs": [
                    "Before opening a crawler, define what the site needs search engines to do: discover important pages, understand the offers, and index the right version of each template. This prevents a long list of low-impact warnings from becoming the roadmap.",
                    "Write down the primary conversions, the templates that support them, and any recent releases or migrations. Those details usually explain more than a generic health score.",
                ],
                "bullets": [],
            },
            {
                "heading": "Check crawlability and indexation together",
                "paragraphs": [
                    "Crawlability asks whether search engines can reach a page. Indexation asks whether the page deserves to be selected as the canonical result. Review them together so you do not fix one while worsening the other.",
                ],
                "bullets": [
                    "Compare sitemap URLs with indexable internal links and important templates.",
                    "Review robots directives, status codes, redirect chains, and canonical tags as a group.",
                    "Look for parameter URLs, faceted navigation, and near-duplicate templates creating competing versions.",
                    "Confirm that important content is present in the rendered page, not hidden behind an unnecessary interaction.",
                ],
            },
            {
                "heading": "Turn findings into engineering-ready work",
                "paragraphs": [
                    "Every recommendation should include the affected template, the evidence, the expected effect, a severity, and a way to verify the fix. That format makes trade-offs visible and avoids a cycle of repeated audits.",
                ],
                "bullets": [
                    "Group root-cause fixes separately from one-off URL corrections.",
                    "Add acceptance criteria that can be checked after release.",
                    "Record the date of implementation so later changes in search data can be interpreted.",
                ],
            },
            {
                "heading": "Verify after release",
                "paragraphs": [
                    "An audit is only complete when the expected change is confirmed. Recrawl affected templates, inspect rendered output, validate structured data, and watch coverage and performance signals over a sensible window.",
                ],
                "bullets": [],
                "callout": "Prioritise fixes that unlock important templates. A small number of root-cause changes usually beats a long tail of cosmetic warnings.",
            },
        ],
    },
    {
        "slug": "choosing-seo-keywords-that-convert",
        "name": "Choosing SEO Keywords That Actually Convert",
        "short": "Move from search volume to intent, business fit, and a clear page owner.",
        "description": "A framework for selecting SEO keywords based on commercial fit, intent, SERP evidence, and the page that should own the query.",
        "category": "Strategy",
        "reading": "7 min read",
        "intro": "High search volume is not a strategy. A keyword is useful only when the intent, your offer, and the page designed to serve it line up.",
        "sections": [
            {
                "heading": "Begin with the decision, not the phrase",
                "paragraphs": [
                    "List the decisions a prospective customer makes: understanding a problem, comparing approaches, evaluating providers, and taking action. Keywords are simply one visible expression of those decisions.",
                    "For each decision, ask what evidence would make the next step easier. That question leads to a better page than a spreadsheet sorted by volume.",
                ],
                "bullets": [],
            },
            {
                "heading": "Read the search results as evidence",
                "paragraphs": [
                    "The current results show what search engines believe the intent to be. Note the page types, the depth of information, the commercial signals, and the questions that competitors leave unanswered.",
                ],
                "bullets": [
                    "Are results dominated by product pages, guides, directories, comparisons, or local listings?",
                    "Do pages answer the query directly or force the visitor to assemble the answer?",
                    "Is there a clear gap in proof, implementation detail, or pricing context?",
                    "Can your business credibly satisfy the intent behind the query?",
                ],
            },
            {
                "heading": "Assign one primary owner",
                "paragraphs": [
                    "Keyword cannibalisation is usually an architecture problem. For each priority intent, choose one primary URL and define the supporting pages that link to it. This gives internal links, briefs, and reporting a stable reference point.",
                ],
                "bullets": [
                    "Map each keyword cluster to a single primary page.",
                    "Give supporting pages a distinct question or angle.",
                    "Use descriptive internal links to reinforce the hierarchy.",
                ],
            },
            {
                "heading": "Score opportunity honestly",
                "paragraphs": [
                    "Combine search evidence with business value, current capability, and effort. A lower-volume query with clear purchase intent and a weak set of results may be a better first move than a broad head term.",
                ],
                "bullets": [],
                "callout": "A keyword-to-URL map is the simplest way to expose overlap. If two pages need the same primary keyword, the site architecture needs a decision.",
            },
        ],
    },
    {
        "slug": "local-seo-foundation-checklist",
        "name": "The Local SEO Foundation Checklist",
        "short": "The data, profile, page, and reputation basics that make local visibility durable.",
        "description": "A local SEO checklist covering business profiles, consistent data, useful location pages, reviews, structured data, and measurement.",
        "category": "Local SEO",
        "reading": "6 min read",
        "intro": "Local SEO is built on consistency and usefulness. The goal is not to publish dozens of near-identical city pages, but to make every legitimate location easy to verify and choose.",
        "sections": [
            {
                "heading": "Create one source of truth",
                "paragraphs": [
                    "Document the accurate business name, address, phone number, opening hours, service areas, categories, and profile URLs. Use that source everywhere so updates do not drift across platforms.",
                ],
                "bullets": [
                    "Use the same core business details on the site and priority listings.",
                    "Choose primary categories carefully; do not add every loosely related category.",
                    "Keep a record of profile ownership and update dates.",
                ],
            },
            {
                "heading": "Build location pages with real substance",
                "paragraphs": [
                    "A useful location page explains what is available in that area, who the team serves, and what the visitor should do next. Swapping a city name in the same paragraph does not create local relevance.",
                ],
                "bullets": [
                    "Include genuinely area-specific services, availability, or context.",
                    "Link to relevant service and industry pages.",
                    "Add clear contact and conversion actions.",
                    "Avoid claiming a physical presence that does not exist.",
                ],
            },
            {
                "heading": "Earn trust with a repeatable process",
                "paragraphs": [
                    "Reviews work best when the request is part of normal customer service, not a one-off campaign. Ask consistently, follow platform policies, and respond in a way that is useful to future readers.",
                ],
                "bullets": [
                    "Make the review request easy to find after a completed service.",
                    "Never gate or incentivise reviews in ways that violate platform rules.",
                    "Use responses to add context, not defensiveness.",
                ],
            },
            {
                "heading": "Measure local actions",
                "paragraphs": [
                    "Track actions that reflect local intent: qualified enquiries, calls, direction requests, profile interactions, and location-page conversions. Keep branded demand visible so it does not mask non-branded growth.",
                ],
                "bullets": [],
                "callout": "Treat the location hub as architecture, not decoration. It should help people and search engines understand how every service area fits together.",
            },
        ],
    },
    {
        "slug": "practical-seo-measurement",
        "name": "A Practical SEO Measurement Setup",
        "short": "Define conversions, build a compact dashboard, and report decisions instead of noise.",
        "description": "A practical guide to SEO measurement: conversion definitions, tracking QA, dashboards, attribution context, and monthly decision notes.",
        "category": "Measurement",
        "reading": "7 min read",
        "intro": "SEO reporting becomes useful when the team agrees on what a good outcome looks like and which evidence can be trusted.",
        "sections": [
            {
                "heading": "Define outcomes before metrics",
                "paragraphs": [
                    "Start with the business action: a qualified enquiry, a trial, a purchase, or another meaningful event. Then choose supporting metrics that explain movement toward that action.",
                    "Separate primary conversions from helpful but weaker signals. A newsletter signup and a sales-qualified enquiry should not carry the same weight.",
                ],
                "bullets": [],
            },
            {
                "heading": "Validate the data",
                "paragraphs": [
                    "Before interpreting a trend, confirm that tracking fires once, values are consistent, internal traffic is filtered appropriately, and recent site changes have not broken events.",
                ],
                "bullets": [
                    "Test key forms and calls to action end to end.",
                    "Check that conversions are attributed to the right page or journey where possible.",
                    "Keep a release log so sudden changes can be explained.",
                    "Use Search Console for search-query context, not as a complete conversion model.",
                ],
            },
            {
                "heading": "Design one decision-focused view",
                "paragraphs": [
                    "A dashboard should help someone choose the next action. Keep definitions visible, use consistent date comparisons, and avoid charts that nobody uses to make a decision.",
                ],
                "bullets": [
                    "Show primary conversions next to qualified organic sessions or visits.",
                    "Include work completed, not just outcomes, so activity and impact can be read together.",
                    "Annotate releases, migrations, seasonality, and major algorithm updates.",
                ],
            },
            {
                "heading": "Report the interpretation",
                "paragraphs": [
                    "Numbers do not speak for themselves. Each reporting cycle should state what changed, the most plausible explanation, confidence level, and the decision that follows.",
                ],
                "bullets": [],
                "callout": "Be explicit about attribution limits. Honest context builds more trust than a precise-looking chart based on uncertain data.",
            },
        ],
    },
    {
        "slug": "seo-cost-india",
        "name": "SEO Cost in India: A Practical Pricing Guide for 2026",
        "short": "Understand pricing models, scope variables and the questions to ask before comparing quotes.",
        "description": "Understand SEO cost in India: compare audits, consulting and ongoing programmes, what changes the scope, and the questions to ask before choosing a quote.",
        "category": "SEO Strategy",
        "reading": "7 min read",
        "intro": "SEO quotes are difficult to compare because two proposals with the same monthly fee can describe completely different work. Start by comparing scope, evidence and ownership.",
        "sections": [
            {
                "heading": "Start with the engagement model",
                "paragraphs": [
                    "A one-time audit, an advisory retainer, a technical implementation project and a full organic growth programme solve different problems. Asking for a single SEO price before defining the model usually produces an unreliable comparison.",
                ],
                "bullets": [
                    "Audit: a bounded review that ends with prioritised findings and recommendations.",
                    "Consulting: recurring strategy, QA and decision support for an in-house team.",
                    "Project: a defined build such as a migration, information architecture or measurement setup.",
                    "Programme: ongoing strategy, implementation support, content planning and reporting.",
                ],
            },
            {
                "heading": "Why SEO prices vary",
                "paragraphs": [
                    "Published prices and quotes vary widely. A small sample of packages or a search-generated summary cannot establish a typical price across India. Ask each provider for a written scope and compare like with like.",
                ],
                "bullets": [
                    "Check whether the quote covers a one-off audit, advisory support or ongoing implementation.",
                    "Compare the number and complexity of pages, markets and technical changes included.",
                    "Check whether writing, development, tools and reporting are included or billed separately.",
                    "Ask who will carry out the work and what happens when the scope changes.",
                ],
                "callout": "A very low fee is not automatically poor value, and a high fee is not automatically better. Compare written scope, who does the work and how results are reported.",
            },
            {
                "heading": "What genuinely changes the scope",
                "paragraphs": [
                    "The right scope depends on the site, the market and the team—not just the number of keywords on a proposal.",
                ],
                "bullets": [
                    "Site size, template complexity and existing technical debt.",
                    "Competitive intensity and the maturity of current content.",
                    "Number of services, industries and real service areas.",
                    "Available writing, design and development capacity.",
                    "Quality of current analytics and conversion tracking.",
                ],
            },
            {
                "heading": "Questions to ask before comparing proposals",
                "paragraphs": [
                    "A useful proposal should make the work visible. If deliverables are vague, the fee is impossible to evaluate.",
                ],
                "bullets": [
                    "What will be reviewed in the first thirty days?",
                    "Who owns implementation, and how are recommendations written?",
                    "Which deliverables remain with the business after the engagement?",
                    "How are conversions defined and reported?",
                    "What is explicitly out of scope?",
                ],
            },
            {
                "heading": "Red flags",
                "paragraphs": [
                    "Low-cost SEO can become expensive when it creates technical debt, duplicate pages or reporting that hides poor-quality enquiries.",
                ],
                "bullets": [
                    "Guaranteed rankings or fixed-position promises.",
                    "Bulk backlink packages with no editorial rationale.",
                    "Large volumes of near-identical city pages.",
                    "Reports made only of screenshots and vanity metrics.",
                    "No written scope, owner or measurement definition.",
                ],
                "callout": "Compare proposals on transparent scope, decision-quality reporting and what your team keeps afterwards—not the cheapest headline fee.",
            },
        ],
    },
    {
        "slug": "choose-seo-consultant-india",
        "name": "How to Choose an SEO Consultant in India",
        "short": "A due-diligence framework for evaluating expertise, process, evidence and working fit.",
        "description": "A practical framework for choosing an SEO consultant in India, covering goals, diagnostics, evidence, communication, reporting and red flags.",
        "category": "SEO Strategy",
        "reading": "8 min read",
        "intro": "The best consultant for one business may be wrong for another. Evaluate the fit between your goals, internal capacity and the consultant’s actual working method.",
        "sections": [
            {
                "heading": "Define the outcome before shortlisting",
                "paragraphs": [
                    "Write down the business action you want more of: qualified enquiries, demos, purchases, local visits or another measurable event. Also list the team capacity available for implementation.",
                    "That brief makes it much easier to distinguish a strategist, a technical specialist, a local SEO practitioner and a full-service team.",
                ],
                "bullets": [],
            },
            {
                "heading": "Evaluate the diagnostic approach",
                "paragraphs": [
                    "Ask how the first month would work. A credible process should include discovery, evidence gathering, root-cause analysis and prioritisation—not an instant list of generic fixes.",
                ],
                "bullets": [
                    "What data and access would be requested?",
                    "How are technical issues separated from content and conversion problems?",
                    "How are recommendations prioritised and assigned owners?",
                    "What would count as a completed fix?",
                ],
            },
            {
                "heading": "Ask for evidence without demanding guarantees",
                "paragraphs": [
                    "Case studies are useful when they explain the starting constraint, the decisions made, the work shipped and the measurement limits. Ranking guarantees are not evidence; they are a warning sign.",
                ],
                "bullets": [
                    "Look for original examples and clear before/after context.",
                    "Ask what did not work and how the approach changed.",
                    "Check whether results are tied to qualified outcomes, not just traffic.",
                    "Verify that any confidential client details are shared with permission.",
                ],
            },
            {
                "heading": "Confirm the working model",
                "paragraphs": [
                    "Good working relationships are explicit about communication, documentation, approvals and handover. These details matter as much as the initial strategy.",
                ],
                "bullets": [
                    "Who is the day-to-day point of contact?",
                    "What documentation and artefacts are handed over?",
                    "How often are priorities reviewed?",
                    "What happens when engineering or content capacity changes?",
                ],
                "callout": "Choose the consultant who can explain trade-offs clearly. Confidence without a visible process is not expertise.",
            },
        ],
    },
    {
        "slug": "local-seo-indian-businesses",
        "name": "Local SEO Strategy for Indian Businesses",
        "short": "A practical foundation for profiles, location pages, reviews and local measurement.",
        "description": "A local SEO strategy for Indian businesses covering business data, Google Business Profiles, useful location pages, reviews, structured data and measurement.",
        "category": "Local SEO",
        "reading": "7 min read",
        "intro": "Local SEO works when a business is easy to verify, easy to understand and easy to contact. Consistency and genuinely useful pages matter more than publishing a page for every nearby pin code.",
        "sections": [
            {
                "heading": "Create one source of truth for business data",
                "paragraphs": [
                    "Document the accurate name, address, phone number, hours, service areas, categories and profile URLs. Use that source across the website, business profiles and priority listings so updates do not drift.",
                ],
                "bullets": [
                    "Keep a record of who owns each profile.",
                    "Use primary categories deliberately rather than adding every loosely related option.",
                    "Record the date of every material business-information change.",
                ],
            },
            {
                "heading": "Build location pages with real local substance",
                "paragraphs": [
                    "A useful location page explains what is available in that area, who the business serves, and what the visitor should do next. Swapping only the city name is not a local strategy.",
                ],
                "bullets": [
                    "Add area-specific services, availability or context.",
                    "Link to relevant service and industry pages.",
                    "Use consistent contact details and clear conversion actions.",
                    "Avoid claiming a physical presence that does not exist.",
                ],
            },
            {
                "heading": "Make reputation a repeatable process",
                "paragraphs": [
                    "Reviews work best when requests are part of normal customer service and responses are useful to future readers. Follow platform policies and never gate or incentivise reviews improperly.",
                ],
                "bullets": [
                    "Ask after a completed service through a simple, consistent workflow.",
                    "Respond with context rather than defensiveness.",
                    "Watch for duplicate profiles and inconsistent business details.",
                ],
            },
            {
                "heading": "Measure local actions separately",
                "paragraphs": [
                    "Track qualified enquiries, calls, direction requests, profile interactions and location-page conversions. Keep branded demand visible so it does not mask growth in non-branded local discovery.",
                ],
                "bullets": [],
                "callout": "A location hub should be architecture, not decoration. It should help people and search engines understand how each genuine service area fits together.",
            },
        ],
    },
    {
        "slug": "seo-vs-google-ads-india",
        "name": "SEO vs Google Ads for Indian Businesses: How to Decide",
        "short": "Choose channels based on intent, timeline, budget control and the quality of measurement.",
        "description": "A practical comparison of SEO and Google Ads for Indian businesses, including time horizons, intent, budget control, landing pages and measurement.",
        "category": "Paid & Organic",
        "reading": "6 min read",
        "intro": "SEO and Google Ads are not competing ideologies. They are different ways to capture demand, and the right mix depends on timing, margins and how reliably conversions can be measured.",
        "sections": [
            {
                "heading": "Understand the different jobs",
                "paragraphs": [
                    "Organic search builds durable visibility across research, comparison and decision-stage queries. Paid search buys immediate presence on selected queries, with much tighter control over budget and targeting.",
                ],
                "bullets": [
                    "SEO is better suited to compounding content, technical improvements and broader intent coverage.",
                    "Google Ads is useful for launches, seasonal demand and testing message-market fit.",
                    "Both depend on a landing page that matches the query and makes the next action clear.",
                ],
            },
            {
                "heading": "Consider timeline and budget control",
                "paragraphs": [
                    "Paid search can generate traffic quickly but stops when spend stops. Organic work usually takes longer to show movement, but useful pages and technical improvements can keep paying off after the initial work.",
                ],
                "bullets": [
                    "Use paid search when a date-specific campaign needs immediate visibility.",
                    "Use SEO when the business can invest in durable architecture and content.",
                    "Review margin and conversion value before judging either channel on traffic alone.",
                ],
            },
            {
                "heading": "Use shared evidence",
                "paragraphs": [
                    "Search-term reports, conversion language and landing-page behaviour from paid campaigns can inform SEO priorities. Organic query data can reveal gaps worth testing in paid search.",
                ],
                "bullets": [
                    "Compare high-converting paid queries with organic content coverage.",
                    "Use the same conversion definitions wherever possible.",
                    "Keep brand and non-brand demand separated in reporting.",
                ],
            },
            {
                "heading": "A simple decision framework",
                "paragraphs": [
                    "Start with the business question, not the channel. If the need is immediate and measurable, paid search may lead. If the constraint is weak architecture or thin decision-stage content, SEO should lead.",
                ],
                "bullets": [],
                "callout": "The strongest programmes use clean measurement and shared landing-page learning across both channels.",
            },
        ],
    },
]

RESOURCES.insert(
    0,
    {
        "slug": "location-pages-without-doorway-risk",
        "name": "City Pages Without Doorway Risk: The Test I Use",
        "short": "One question decides whether a city page should exist — and what to do with the ones that shouldn’t.",
        "description": "How to build city and service-area pages Google treats as useful, not doorways: the city-name test, what each page needs, and when to merge or hold a page back.",
        "category": "Local SEO",
        "reading": "7 min read",
        "intro": "Most multi-city sites don’t have too few location pages. They have too many that say the same thing. This is the test I apply before any city page goes live, and what I do with the pages that fail it.",
        "sections": [
            {
                "heading": "What Google actually objects to",
                "paragraphs": [
                    "Google’s spam policies describe doorway pages as pages created to rank for similar, specific searches — for example a set of city pages that all funnel visitors to the same place, or near-identical pages that sit closer to search results than to a useful, browsable site. The problem is not having city pages. It is having city pages with nothing different to say.",
                    "The same policies cover scaled content: publishing many pages mainly to manipulate rankings, whether they are written by hand, generated from a template or produced with AI. A shared template is fine. A template where only the city name changes is not.",
                ],
                "bullets": [],
            },
            {
                "heading": "The city-name test",
                "paragraphs": [
                    "Before a city page ships, swap the city name for another city and read the page again. Is it still true?",
                    "If the page is still true with a different city in it, it is a doorway page wearing a city name and it should not be published yet. If the swap makes sentences false — the wrong authority, the wrong sectors, the wrong projects — the page is genuinely about that place.",
                ],
                "bullets": [],
                "callout": "Swap the city name. If the page is still true, it isn’t ready. If the swap makes it false, it’s a real city page.",
            },
            {
                "heading": "What a real city page needs",
                "paragraphs": [
                    "Three things, in this order of importance:",
                ],
                "bullets": [
                    "A local fact that is not the city name: the authority that issues an approval, the sectors that dominate, how people there actually search.",
                    "An honest statement of where the work was done. No local project yet? Say so plainly — it costs far less trust than a vague claim.",
                    "A reason to get in touch from that city: how you deliver there, what you need to quote, and what happens next.",
                ],
            },
            {
                "heading": "When one regional page beats three city pages",
                "paragraphs": [
                    "Regions like Delhi NCR are the clearest case. Delhi, Gurugram and Noida are searched separately, but for most businesses the honest content is the same. One regional page that covers each city properly is stronger than three thin pages competing with one another.",
                    f"In one client programme, a single Delhi NCR page reached #4 on Google for its main term ({RESULTS_DATE} check) without a published local project. It ranked on structure, clarity and proof from other cities.",
                ],
                "bullets": [],
            },
            {
                "heading": "What to do with pages that fail",
                "paragraphs": [
                    "Don’t leave them live and hope. Choose one of three actions:",
                ],
                "bullets": [
                    "Merge: 301-redirect the thin page to the strongest relevant page and move anything genuinely useful across.",
                    "Hold back: keep the page out of the index and out of navigation until it has distinct content.",
                    "Earn it: add the local facts, proof and next step that make it pass the test, then publish.",
                ],
                "callout": "On this site, the Mumbai and Pune pages were redirected and the Kochi page became one Kerala page on 27 November 2026. The five remaining city pages each pass the test.",
            },
            {
                "heading": "Keep the home page out of the fight",
                "paragraphs": [
                    "A common self-inflicted problem: the home page targets the same city as the city page, so the two compete and neither ranks well. Let the home page claim the country or the category, and let each city page own its city.",
                ],
                "bullets": [],
            },
        ],
    },
)

RESOURCES.append(
    {
        "slug": "seo-consultant-vs-agency-india",
        "name": "SEO Consultant vs SEO Agency in India: How to Choose",
        "short": "When one accountable specialist is the better fit, when a full-service team is, and the questions that tell them apart.",
        "description": "SEO consultant or SEO agency in India? Compare cost, accountability, speed and scope, with the questions to ask either one before you sign.",
        "category": "SEO Strategy",
        "reading": "6 min read",
        "intro": "Both can work. The better choice depends on how many services you need, how much you want to be involved and how closely you want to see the work.",
        "sections": [
            {
                "heading": "Where an agency fits",
                "paragraphs": [
                    "An agency suits businesses that need several channels delivered together: SEO, paid ads, social media, design and content under one contract. A team can cover more ground at once and usually has capacity for larger production work.",
                ],
                "bullets": [
                    "You want ads, social media, design and SEO from one team.",
                    "You have little internal time to brief or review work.",
                    "You need large volumes of content or creative produced quickly.",
                ],
            },
            {
                "heading": "Where a dedicated consultant fits",
                "paragraphs": [
                    "A consultant suits businesses that want strategy, prioritisation and quality control from one accountable specialist, often alongside an in-house team or existing developers and writers.",
                ],
                "bullets": [
                    "You want to deal directly with the person making the decisions.",
                    "Your team can ship fixes but needs direction and review.",
                    "You want SEO as the focus, not one line item among many.",
                ],
            },
            {
                "heading": "Cost and accountability",
                "paragraphs": [
                    "Consulting and agency prices vary with the scope and the people involved. Price alone does not separate the two. Compare who does the work, what is written into the agreement and how results are reported.",
                ],
                "bullets": [
                    "Ask who will actually work on your site, and for how many hours.",
                    "Ask for a written scope and what is out of scope.",
                    "Ask for dated results from similar work, including what did not move.",
                ],
            },
            {
                "heading": "Questions to ask either one",
                "paragraphs": [
                    "The same checks apply whichever you choose.",
                ],
                "bullets": [
                    "What will be reviewed in the first thirty days?",
                    "How are recommendations prioritised and who implements them?",
                    "How are enquiries, not only rankings, measured?",
                    "What do I keep if the engagement ends?",
                    "Do you guarantee rankings? (If yes, walk away.)",
                ],
                "callout": "Choose the option that can show its process and its results with dates. The label on the business matters less than the evidence.",
            },
        ],
    }
)

RESOURCES.extend(
[
    {
        "slug": "choose-seo-expert-kerala",
        "name": "How to Choose an SEO Expert in Kerala",
        "short": "What to check before hiring an SEO expert or company in Kerala, from “best” claims and proof to language, city focus and NRI search.",
        "description": "How to choose an SEO expert in Kerala: how to check “best SEO expert” claims, what proof to ask for and what matters locally, from Malayalam to NRI search.",
        "category": "SEO Strategy",
        "reading": "6 min read",
        "intro": "Search for the best SEO expert in Kerala and almost every page says it is theirs. This guide is about telling the difference with checks you can run yourself. The general framework is in the India-wide guide to choosing an SEO consultant; this one covers what is specific to Kerala.",
        "sections": [
            {
                "heading": "Treat “best SEO expert in Kerala” lists as a starting point",
                "paragraphs": [
                    "There is no official ranking of SEO experts, in Kerala or anywhere else. Many pages that claim the top spot are written by the people or companies listed on them, and lists produced by AI assistants are assembled from those same web pages and profiles. Read them as a list of names to investigate, not as verification.",
                ],
                "bullets": [
                    "Check who published the list and whether the author is also on it.",
                    "Look for the method: criteria, dates and what was actually checked.",
                    "Search the person’s name and the company name separately and see what independent sources say.",
                ],
            },
            {
                "heading": "Ask for results you can check",
                "paragraphs": [
                    "A credible result names the search term, the page that ranked, the date it was recorded and the starting point. A screenshot without a date is weak evidence. Ask what did not work as well; an honest answer tells you more than a polished case study.",
                ],
                "bullets": [
                    "Can you search the term yourself and find the page?",
                    "Is the result tied to enquiries or sales, not only rankings?",
                    "Does the expert say what the client did and what the consultant did?",
                    "Is any client named with permission?",
                ],
            },
            {
                "heading": "Check that the experience fits a Kerala business",
                "paragraphs": [
                    "Many Kerala businesses sell to people who are searching from outside the state: Malayalis in the Gulf looking at property, schools or jewellery back home, and travellers planning stays weeks ahead. Ask how the expert would handle those searches and how reporting would separate in-state enquiries from NRI and visitor enquiries.",
                    "Language matters too. Confirm whether calls, documents and reports are in Malayalam, English or both, and who you will actually speak to week to week.",
                ],
                "bullets": [
                    "Which Kerala cities and industries has the expert worked in, and what is the evidence?",
                    "How will local searches be separated from searches made abroad?",
                    "Is the work done by the person you meet, or passed to someone else?",
                ],
            },
            {
                "heading": "Look at the Google Business Profile before you trust a listing",
                "paragraphs": [
                    "For local searches the Google Business Profile matters as much as the website. Google’s guidelines do not allow keywords to be stuffed into a business name, so a Maps listing named like a search phrase is a reason to look closer. Check that the address and service area are real and that the reviews come from real customers.",
                ],
                "bullets": [
                    "Be wary of anyone who promises a Maps position or a number of reviews.",
                    "Make sure the profile belongs to your business and that you are an owner of it.",
                ],
            },
            {
                "heading": "Decide between an agency and a dedicated expert",
                "paragraphs": [
                    "If you need ads, design, social media and SEO from one team, an agency may suit you. If you want one accountable specialist who leads the strategy and the hands-on work, a dedicated expert may suit you. The guide to consultants versus agencies covers cost and accountability in more detail.",
                ],
                "bullets": [],
            },
            {
                "heading": "A short checklist before you sign",
                "paragraphs": [
                    "I am an SEO consultant myself, so weigh this guide accordingly and apply the same checks to me.",
                ],
                "bullets": [
                    "A written scope and plan before any work starts.",
                    "Dated results you can verify, and an honest account of what did not work.",
                    "Clarity on who does the work and who implements the changes.",
                    "No ranking guarantees, and a realistic timeline.",
                    "Reporting tied to enquiries, not only to rankings.",
                ],
                "callout": "If a claim cannot be checked, treat it as a claim, not as evidence, including mine.",
            },
        ],
    },
    {
        "slug": "geo-aeo-what-to-expect",
        "name": "GEO and AEO for Small Businesses in India: What to Expect",
        "short": "What generative and answer engine optimisation can and cannot do, what actually helps, and how to measure it honestly.",
        "description": "What GEO and AEO can and cannot do for a small business in India: how AI answers pick sources, what helps, what to measure, and why nobody can guarantee a mention.",
        "category": "AI Search",
        "reading": "6 min read",
        "intro": "GEO (generative engine optimisation) and AEO (answer engine optimisation) are names for the work of being cited when people ask AI tools and answer boxes for a recommendation. The honest version is less dramatic than most sales pitches.",
        "sections": [
            {
                "heading": "What GEO and AEO actually mean",
                "paragraphs": [
                    "Both terms describe making your business easy for AI assistants and answer features to find, understand and cite. They sit on top of ordinary SEO; they do not replace it.",
                    "Google’s documentation on its AI features says no special markup or AI-specific files are needed, and that it does not use llms.txt files. A page has to be indexed and eligible to appear in Search with a snippet, and the usual fundamentals apply: helpful, accurate, up-to-date content on crawlable pages.",
                ],
                "bullets": [],
                "callout": "Platforms change their behaviour. The statements here about Google and OpenAI reflect their published documentation as checked on 6 December 2026.",
            },
            {
                "heading": "How AI tools choose what to mention",
                "paragraphs": [
                    "AI answers are built from search results and web pages. For questions about services and local businesses they tend to draw on third-party sources as well as company websites: directories, review sites, comparison lists and community discussions. That is why what other sites say about you can matter as much as your own pages.",
                    "Different tools behave differently, so a change that helps in one may do nothing in another. Treat any claim of a universal formula with suspicion.",
                ],
                "bullets": [],
            },
            {
                "heading": "What helps, in a sensible order",
                "paragraphs": [
                    "Most of the useful work is unglamorous and overlaps with good SEO.",
                ],
                "bullets": [
                    "Let AI search crawlers in. OpenAI says its search crawler, OAI-SearchBot, must be allowed for a site to appear in ChatGPT search answers, so check robots.txt and any security or bot-protection settings.",
                    "Be easy to identify: one consistent business name, description and contact details across your site, your Google Business Profile and any directories.",
                    "Put a clear, plain-language answer near the top of key pages, with the facts a buyer asks about.",
                    "Earn genuine mentions: real customer reviews, honest directory profiles and inclusion in independent lists on merit.",
                    "Keep pages accurate and up to date, and remove claims you cannot support.",
                ],
            },
            {
                "heading": "How to measure it honestly",
                "paragraphs": [
                    "You cannot see inside an AI tool, so there is no reliable “share of AI voice” number. What you can do is ask a fixed set of real buyer questions in each tool on a regular schedule and record whether you are named, how you are described and which sources are cited.",
                    "Also look for visits that arrive from AI tools in your analytics, and keep tracking ordinary search impressions and clicks. Expect a delay of weeks before changes show, and judge progress over a quarter rather than a week.",
                ],
                "bullets": [],
            },
            {
                "heading": "What not to buy",
                "paragraphs": [
                    "The easiest way to waste money is to pay for a promise nobody controls.",
                ],
                "bullets": [
                    "Guaranteed mentions or “rank number one in ChatGPT”.",
                    "Fake reviews, paid mentions presented as independent, or mass-posting in forums.",
                    "AI-written pages published in bulk to look busy.",
                ],
                "callout": "Anyone promising a mention in ChatGPT, Gemini or Google AI Overviews is promising something nobody controls.",
            },
        ],
    },
]
)

RESOURCE_SERVICE_LINKS = {
    "choose-seo-expert-kerala": ["seo-consulting", "local-seo", "analytics-reporting"],
    "geo-aeo-what-to-expect": ["ai-search-optimization", "content-strategy", "technical-seo"],
    "location-pages-without-doorway-risk": ["local-seo", "content-strategy", "seo-consulting"],
    "technical-seo-audit-checklist": ["technical-seo", "seo-services", "analytics-reporting"],
    "choosing-seo-keywords-that-convert": ["content-strategy", "seo-consulting", "analytics-reporting"],
    "local-seo-foundation-checklist": ["local-seo", "website-design", "analytics-reporting"],
    "practical-seo-measurement": ["analytics-reporting", "seo-consulting", "google-ads-management"],
    "seo-cost-india": ["seo-consulting", "seo-services", "analytics-reporting"],
    "seo-cost-kerala": ["seo-consulting", "seo-services", "local-seo"],
    "choose-seo-consultant-india": ["seo-consulting", "technical-seo", "analytics-reporting"],
    "seo-consultant-vs-agency-india": ["seo-consulting", "seo-services", "analytics-reporting"],
    "local-seo-indian-businesses": ["local-seo", "website-design", "analytics-reporting"],
    "seo-vs-google-ads-india": ["google-ads-management", "seo-services", "analytics-reporting"],
}

# In-body links from each guide to the pages that answer hiring searches
# ("freelance SEO expert in <city>", "independent SEO consultant"). Markdown-style
# [anchor](/path/) links; every path is checked against the built pages.
RESOURCE_HIRE_LINKS = {
    "technical-seo-audit-checklist": "Want this checklist run on your site? I do audits like this as an [independent SEO consultant](/services/seo-consulting/), including for businesses looking for a [freelance SEO expert in Chennai](/locations/chennai/) or a [freelance SEO expert in Bengaluru](/locations/bengaluru/).",
    "choosing-seo-keywords-that-convert": "Hiring searches show the pattern well: a person to hire plus a place. You can see the pages I built for two of them, [freelance SEO expert in Kochi](/locations/kerala/kochi/) and [freelance SEO expert in Thrissur](/locations/kerala/thrissur/).",
    "local-seo-foundation-checklist": "If you run a business in Kerala and want this foundation set up for you, see how I work as a [freelance SEO expert in Thrissur](/locations/kerala/thrissur/) and a [freelance SEO expert in Calicut](/locations/kerala/calicut/).",
    "practical-seo-measurement": "This is the same setup I use with clients, whether they find me as an [independent SEO consultant](/services/seo-consulting/) or as a [freelance SEO expert in Bengaluru](/locations/bengaluru/).",
    "seo-cost-india": "For what one consultant charges, see how to [hire a freelance SEO consultant](/hire-freelance-seo-consultant/) and my [independent SEO consultant](/services/seo-consulting/) page. The pages for a [freelance SEO expert in Chennai](/locations/chennai/) and a [freelance SEO expert in Bengaluru](/locations/bengaluru/) answer the cost question for those cities too.",
    "choose-seo-consultant-india": "If you are weighing up an [independent SEO consultant](/services/seo-consulting/), see how [hiring me works](/hire-freelance-seo-consultant/). The same questions apply city by city. Here is how I answer them as a [freelance SEO expert in Chennai](/locations/chennai/) and a [freelance SEO expert in Bengaluru](/locations/bengaluru/).",
    "local-seo-indian-businesses": "For Kerala businesses, the pages for a [freelance SEO expert in Kochi](/locations/kerala/kochi/) and a [freelance SEO expert in Calicut](/locations/kerala/calicut/) show how this strategy is applied locally.",
    "seo-vs-google-ads-india": "If SEO turns out to be the better fit and you want one person to run it, see how I work as an [independent SEO consultant](/services/seo-consulting/) or a [freelance SEO expert in Thrissur](/locations/kerala/thrissur/).",
    "location-pages-without-doorway-risk": "My own city pages are built to this test. Compare the pages for a [freelance SEO expert in Thrissur](/locations/kerala/thrissur/) and a [freelance SEO expert in Chennai](/locations/chennai/).",
    "seo-consultant-vs-agency-india": "If a consultant suits you better, see how to [hire a freelance SEO consultant](/hire-freelance-seo-consultant/). My [independent SEO consultant](/services/seo-consulting/) page sets out the scope and prices, and the pages for a [freelance SEO expert in Kochi](/locations/kerala/kochi/) and a [freelance SEO expert in Bengaluru](/locations/bengaluru/) cover those cities.",
    "choose-seo-expert-kerala": "If you are in Kerala, see how I work, what I charge and what to expect as an [SEO freelancer in Kerala](/locations/kerala/), or go straight to your city: [freelance SEO expert in Thrissur](/locations/kerala/thrissur/), [freelance SEO expert in Kochi](/locations/kerala/kochi/) or [freelance SEO expert in Calicut](/locations/kerala/calicut/).",
    "geo-aeo-what-to-expect": "If you want help with this as a small business, see my [AI search optimisation](/services/ai-search-optimization/) service, or how I work as an [independent SEO consultant](/services/seo-consulting/) or a [freelance SEO expert in Calicut](/locations/kerala/calicut/).",
}

# One sentence directly under a guide's opening answer, for a guide that already
# draws searches meant for a service page. Same link format as RESOURCE_HIRE_LINKS.
RESOURCE_OPENING_LINKS = {
    "choose-seo-consultant-india": "Shortlisting now? This is how I work as an [independent SEO consultant in India](/services/seo-consulting/), with the scope and fees on the page.",
    "seo-cost-india": "Hiring in Kerala? See [what 35 Kerala providers charge for SEO](/resources/seo-cost-kerala/), and check your own quote.",
}

RESOURCE_ANSWERS = {
    "location-pages-without-doorway-risk": "A city page is ready only if it becomes false when you swap in another city’s name. If the swap leaves it true, it is a template, not a city page: merge it into a regional page or redirect it instead of letting similar pages compete.",
    "technical-seo-audit-checklist": "A technical audit is useful when it ends in prioritised, evidence-backed fixes, each with an owner and a way to verify it after release. Check crawlability and indexation together, group root-cause fixes first, and recrawl to confirm the change.",
    "choosing-seo-keywords-that-convert": "Choose a keyword only when its search intent, your offer and one specific page line up. Read the live results as evidence, give each keyword a single owning URL, and treat search volume as one input, not the goal.",
    "local-seo-foundation-checklist": "Local SEO rests on one consistent source of business data, location pages with real substance, a repeatable way to earn reviews and separate measurement of local actions. Avoid publishing near-identical city pages.",
    "practical-seo-measurement": "Agree what a good outcome is before choosing metrics, check that the data can be trusted, give decision-makers one focused view, and say plainly where attribution is uncertain.",
    "seo-cost-kerala": "SEO in Kerala costs about ₹10,000 a month to start. That is the middle first-plan price of 35 Kerala providers that publish their fees, and half of them start between ₹7,250 and ₹15,000. Across all 94 plans the middle price is ₹15,000 (December 2026).",
    "seo-cost-india": "SEO quotes with the same monthly fee can describe very different work. Compare the written scope, who does the work, how results are reported and what you keep afterwards, not the headline price.",
    "choose-seo-consultant-india": "Choose an SEO consultant by checking how they diagnose problems, what evidence they can show and how they will work with you. Treat a ranking guarantee as a warning sign, not as proof.",
    "local-seo-indian-businesses": "Local SEO works when a business is easy to verify, understand and contact: consistent business details, genuinely useful location pages, a repeatable review process and local actions measured separately.",
    "seo-vs-google-ads-india": "SEO and Google Ads do different jobs. Ads give you quicker, more controllable visibility; SEO builds visibility more gradually. The right mix depends on timing, margins and how reliably you can measure conversions.",
    "seo-consultant-vs-agency-india": "An agency fits when you need several services handled by a team; a dedicated consultant fits when you want one accountable specialist and a closer view of the work. Either way, ask to see the process and dated results.",
    "choose-seo-expert-kerala": "Choose an SEO expert in Kerala by checking dated results you can verify, a written plan before work starts, who actually does the work and honest timelines. Lists of the “best SEO experts in Kerala” are not verified rankings, and nobody can guarantee a position.",
    "geo-aeo-what-to-expect": "GEO and AEO mean working to be cited in AI answers and answer boxes. For a small business that is mostly good SEO, clear and accurate information about who you are, and genuine mentions on the sites AI tools draw from. Nobody can guarantee a mention in ChatGPT, Gemini or Google AI Overviews.",
}

RESOURCE_RELATED = {
    "choose-seo-expert-kerala": ["seo-cost-kerala", "choose-seo-consultant-india", "seo-consultant-vs-agency-india"],
    "seo-cost-kerala": ["choose-seo-expert-kerala", "seo-cost-india", "seo-consultant-vs-agency-india"],
    "geo-aeo-what-to-expect": ["practical-seo-measurement", "local-seo-indian-businesses", "choose-seo-consultant-india"],
    "choose-seo-consultant-india": ["choose-seo-expert-kerala", "seo-consultant-vs-agency-india", "seo-cost-india"],
}

KERALA_HUB_ANSWER = (
    f"{OWNER_NAME} is a freelance, independent SEO consultant from Thrissur, Kerala, based in Chennai, who works with Kerala "
    f"businesses remotely, in Malayalam or English, and does the work personally rather than through an agency team. One-off SEO support is {SEO_HOURLY_FEE} per hour, and monthly plans "
    f"for one website start at {SEO_STARTER_FEE} for up to {SEO_STARTER_HOURS} hours. There is no published Kerala client "
    f"result yet; the method comes from a case study in which an MEP contractor reached #1 on Google India in Bengaluru "
    f"({RESULTS_DATE})."
)

STATIC_LABELS = {
    "about": "About",
    "services": "Services",
    "industries": "Industries",
    "locations": "Locations",
    "resources": "Resources",
    "case-studies": "Case studies",
    "free-seo-review": "Free SEO review",
    "hire-freelance-seo-consultant": "Hire a freelance SEO consultant",
    "contact": "Contact",
    "thank-you": "Thank you",
    "privacy": "Privacy Policy",
    "terms": "Terms",
}

CASE_STUDIES = [
    {
        "slug": "mindtech-solutions-mep-seo",
        "name": "Multi-city SEO for an MEP contractor",
        "crumb": "Mindtech Solutions",
        "client": "Mindtech Solutions",
        "client_url": "https://mindtechsolutions.co.in/",
        "sector": "MEP, HVAC and fit-out contracting",
        "markets": "Bengaluru, Hyderabad, Chennai, Delhi NCR — and India nationally",
        "role": "SEO strategy, website, lead tracking and release management",
        "period": "August to November 2026",
        "short": "From brand-only searches to page 1 for five commercial terms — and a national Google AI Overview citation.",
        "title": "Case Study: Multi-City SEO for an MEP Contractor",
        "description": "How an MEP contractor went from brand-only Google visibility to page 1 for five commercial terms in about three months, plus a national AI Overview citation.",
        "h1": "From brand-only searches to page 1: multi-city SEO for an MEP contractor",
        "lede": (
            "Mindtech Solutions is an MEP, HVAC and fit-out contractor working across India. "
            "When the baseline was recorded in August 2026, Google showed the site almost only "
            "to people who already knew the name. By November it held page-1 positions in two "
            "markets and appeared in Google’s AI Overview for MEP contractors in India."
        ),
        "start": [
            "Google Search Console showed the site mainly for brand searches — people typing the company name.",
            "None of the client’s 15 priority commercial keywords had produced a single reportable impression.",
            "Search Console still listed several commercial pages as discovered but not yet indexed.",
            "Enquiries arrived by phone and email with no record of which page or search produced them.",
        ],
        "timeline": [
            ("Aug 2026", "Indexation and keyword baseline", "Audited crawl and indexation, confirmed every commercial page had one H1, a self-referencing canonical and sitemap inclusion, and recorded a keyword baseline before changing anything."),
            ("Aug 2026", "Money-page metadata", "Aligned titles, descriptions and H1s on the four priority service pages, then verified the live pages byte-for-byte against the approved source."),
            ("Sep 2026", "Privacy-safe lead tracking", "Consent-based GA4 and Microsoft Clarity, a reference number on every enquiry and source and landing-page fields — proved end to end with controlled test enquiries."),
            ("Sep 2026", "Commercial SEO on the money pages", "Rewrote the commercial pages around buyer intent and added the sections buyers look for before they ask for a quote."),
            ("Oct 2026", "Proof beside the claim", "Approved project cards, an ISO 9001:2015 certification link and FAQs with matching structured data on the Bengaluru MEP page, plus contextual links from related pages. A project write-up gained Article and VideoObject structured data."),
            ("Oct–Nov 2026", "Design system and safe releases", "A design-token system with automated consistency checks, then release automation with a tested rollback, so SEO changes could ship often without breaking the site."),
            ("Nov 2026", "City pages that pass the test", "Hyderabad, Chennai and Delhi NCR pages built on local authorities, local sectors and an honest line about where work was done. Thin service × city combinations were held back or redirected instead of published."),
            ("Nov 2026", "Home page goes national", "Retargeted the home page to India with a headline that names no city, so it stopped competing with the Bengaluru page for the same searches."),
            ("Nov 2026", "AI search corroboration", "When a business directory appeared among the sources of the AI Overview, the client was submitted to it to strengthen third-party corroboration."),
        ],
        "method": [
            {"title": "One page per intent", "text": "Each service and city page has a single job. The home page claims India; each city page claims its city."},
            {"title": "The city-name test", "text": "A city page ships only if swapping the city name would make it false. Otherwise it is held back or merged."},
            {"title": "Proof next to claims", "text": "Approved projects, certifications and video sit on the page that makes the claim, mirrored in structured data."},
            {"title": "Releases with evidence", "text": "Every change goes through a reviewed pull request, automated checks, a staging preview and a rollback point."},
        ],
        "differently": [
            "Start third-party corroboration earlier. The AI Overview’s sources included a business directory and an industry list; listings like that take weeks to approve, so they should begin alongside the on-page work, not after it.",
            "Collect Google Business Profile facts in week one. The client was not yet in any map pack at the last check, and profile work depends on business inputs that take time to gather.",
        ],
    },
]

RESOURCES.append(
    {
        "slug": "seo-cost-kerala",
        "name": "SEO Cost in Kerala: 94 Published Prices, Compared",
        "short": "What 35 Kerala providers charge each month, with a check for your own quote.",
        "description": "What 35 SEO providers in Kerala charge: first plans run from ₹2,000 to ₹26,000 a month, with a middle price of ₹10,000. Check your own quote against them.",
        "category": "SEO Strategy",
        "reading": "6 min read",
        "intro": "One owner is quoted ₹5,000 a month and another ₹40,000, for what sounds like the same work. These are the prices Kerala providers put on their own websites, so you can see where your quote sits.",
        "sections": [],  # Built from the price file; see kerala_price_sections().
    }
)

LABEL_LOOKUP = dict(STATIC_LABELS)
for collection in (SERVICES, INDUSTRIES, NICHES, LOCATIONS, RESOURCES, CASE_STUDIES, *STATE_CITIES.values()):
    for item in collection:
        LABEL_LOOKUP[item["slug"]] = item.get("crumb", item["name"])

SERVICE_BY_SLUG = {item["slug"]: item for item in SERVICES}
INDUSTRY_BY_SLUG = {item["slug"]: item for item in INDUSTRIES}
LOCATION_BY_SLUG = {item["slug"]: item for item in LOCATIONS}
RESOURCE_BY_SLUG = {item["slug"]: item for item in RESOURCES}

SERVICE_SEO_TITLES = {
    "seo-consulting": "Independent SEO Consultant in India | Sreejith Digital",
    "technical-seo": "Technical SEO Consultant India | Audits & Implementation",
    "local-seo": "Local SEO Services India | Profiles & Location Pages",
    "ai-search-optimization": "AI SEO Expert India | AI Search Optimisation (AEO, GEO)",
    "seo-services": "SEO Services India | Organic Growth Programme",
    "content-strategy": "SEO Content Strategy India | Topic Clusters & Briefs",
    "analytics-reporting": "SEO Analytics & Reporting India | GA4 & Search Console",
    "google-ads-management": "Google Ads Management India | Paid Search Consulting",
    "website-design": "SEO-Ready Website Design India | Fast Static Sites",
}

INDUSTRY_SEO_TITLES = {
    "construction-mep-contractors": "SEO for Construction & MEP Contractors in India",
    "b2b-saas": "B2B & SaaS SEO India | Sreejith Digital",
    "professional-services": "SEO for Professional Services Firms | Sreejith Digital",
    "ecommerce": "Ecommerce SEO India | Category & Technical SEO",
    "local-multi-location": "Multi-Location SEO India | Sreejith Digital",
}


INDUSTRY_H1 = {
    "construction-mep-contractors": "SEO for construction & MEP contractors",
    "b2b-saas": "SEO for B2B and SaaS companies",
    "professional-services": "SEO for professional services firms",
    "ecommerce": "Ecommerce SEO for Indian online stores",
    "local-multi-location": "SEO for local and multi-location businesses",
}


def branded(title: str, limit: int = 62) -> str:
    """Append the brand only when the title stays readable in results."""
    suffix = f" | {SITE_NAME}"
    if SITE_NAME in title or len(title) + len(suffix) > limit:
        return title
    return title + suffix


def service_label(item: dict) -> str:
    """Keep the original submitted value for existing lead integrations."""
    return "Monthly SEO" if item["slug"] == "seo-services" else item["name"]


NAV_ITEMS = [
    ("Services", "/services/"),
    ("Locations", "/locations/"),
    ("Results", "/case-studies/"),
    ("Fees & hiring", HIRE_URL),
    ("Guides", "/resources/"),
    ("About", "/about/"),
    ("Contact", "/contact/"),
]


def render_locations_menu(current: str) -> str:
    """Keep the approved location hierarchy, using the same data as the pages."""
    def link(label: str, href: str, description: str = "", extra: str = "") -> str:
        active = ' aria-current="page"' if current == href else ""
        detail = f'<span>{e(description)}</span>' if description else ""
        return (
            f'<a class="nav-panel__link{extra}" href="{e(href)}"{active}>'
            f'<strong>{e(label)}</strong>{detail}</a>'
        )

    sub = " nav-panel__link--sub"
    wide = sub + " nav-panel__link--wide"
    links = [link("All locations", "/locations/", "Where I work and what I’ve done there", " nav-panel__link--overview")]
    for location in LOCATIONS:
        slug = location["slug"]
        links.append(link(location["name"], f"/locations/{slug}/", location["short"]))
        if slug == "chennai":
            links.append(link("Tambaram (Chennai)", TAMBARAM_PATH, TAMBARAM["short"]))
            links.append('<div class="nav-panel__sub">')
            for area in CHENNAI_AREAS:
                links.append(link(area["name"], chennai_area_path(area["slug"]), extra=sub))
            links.append("</div>")
        elif slug == "kerala":
            links.append('<div class="nav-panel__sub">')
            for city in KERALA_CITIES:
                links.append(link(city_label(city), f'/locations/kerala/{city["slug"]}/', extra=sub))
            links.append(link("Digital marketer in Calicut", CALICUT_DM_PATH, extra=wide))
            links.append(link("Digital marketer in Kochi", KOCHI_DM_PATH, extra=wide))
            links.append("</div>")
        elif slug == "tamil-nadu":
            links.append('<div class="nav-panel__sub">')
            for city in STATE_CITIES["tamil-nadu"]:
                links.append(link(city_label(city), f'/locations/tamil-nadu/{city["slug"]}/', extra=sub))
            links.append("</div>")
    selected = current.startswith("/locations/")
    return f'''<li>
  <details class="nav-group"{' data-active="true"' if selected else ''}>
    <summary class="nav-link"{' data-current="true"' if selected else ''}>
      Locations<span class="nav-chevron" aria-hidden="true">⌄</span>
    </summary>
    <div class="nav-panel">
      <p class="nav-panel__label">Explore Locations</p>
      {''.join(links)}
    </div>
  </details>
</li>'''


def render_nav(current: str) -> str:
    """Keep every service in reach. Each directory links to its full collection."""
    items = []
    for label, path in NAV_ITEMS:
        if path == "/locations/":
            items.append(render_locations_menu(current))
        elif path == "/services/":
            choices = [("All services", path)] + [
                (service_label(item), f'/services/{item["slug"]}/') for item in SERVICES
            ]
            links = []
            for name, href in choices:
                active = ' aria-current="page"' if current == href else ""
                links.append(f'<a class="nav-panel__link" href="{href}"{active}><strong>{e(name)}</strong></a>')
            selected = ' data-current="true"' if current.startswith(path) else ""
            items.append(f'''<li>
  <details class="nav-group">
    <summary class="nav-link"{selected}>Services<span class="nav-chevron" aria-hidden="true">⌄</span></summary>
    <div class="nav-panel">{"".join(links)}</div>
  </details>
</li>''')
        else:
            active = ' aria-current="page"' if current == path else ""
            items.append(f'<li><a class="nav-link" href="{path}"{active}>{e(label)}</a></li>')
    return f'<ul class="nav-list">{"".join(items)}</ul>'


def render_header(current: str) -> str:
    return f'''<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header" data-header>
  <div class="container header-inner">
    <a class="brand" href="/" aria-label="{e(SITE_NAME)} home">
      <span class="brand__mark" aria-hidden="true"><span></span></span>
      <span class="brand__text">SREEJITH <span>DIGITAL</span></span>
    </a>
    <nav class="primary-nav" id="primary-nav" data-primary-nav aria-label="Primary navigation">
      {render_nav(current)}
    </nav>
    <a class="btn btn--small btn--primary header-cta" href="/free-seo-review/">Free SEO review <span aria-hidden="true">→</span></a>
    <button class="nav-toggle" type="button" data-nav-toggle aria-controls="primary-nav" aria-expanded="false" aria-label="Open navigation">
      <span></span><span></span><span></span>
    </button>
  </div>
</header>'''


def analytics_enabled() -> bool:
    return bool(GTM_CONTAINER_ID or GA4_MEASUREMENT_ID or CLARITY_PROJECT_ID)


def state_city_link_list(state_slug: str, cities: list[dict], label: str) -> str:
    links = "".join(
        f'<li><a href="/locations/{state_slug}/{e(city["slug"])}/">{e(label.format(city=city_label(city)))}</a></li>'
        for city in cities
    )
    return f'<ul class="kerala-city-links">{links}</ul>'


def kerala_city_links(label: str) -> str:
    return state_city_link_list("kerala", KERALA_CITIES, label)


def kerala_city_section(title: str, description: str) -> str:
    return f'''<section class="section section--surface">
  <div class="container">
    {section_header("Kerala", title, description, ("Kerala SEO overview", "/locations/kerala/"))}
    {kerala_city_links("SEO expert in {city}")}
  </div>
</section>'''


def render_footer() -> str:
    service_links = "".join(
        f'<li><a href="/services/{e(item["slug"])}/">{e(service_label(item))}</a></li>'
        for item in SERVICES[:6]
    )
    explore_links = "".join(
        f'<li><a href="{e(href)}">{e(label)}</a></li>'
        for label, href in [
            ("About", "/about/"),
            ("Case studies", "/case-studies/"),
            ("Industries", "/industries/"),
            ("Locations", "/locations/"),
            ("Resources", "/resources/"),
            ("Hire a freelance SEO consultant", HIRE_URL),
            ("Free SEO review", "/free-seo-review/"),
            ("Contact", "/contact/"),
        ]
    )
    cookie_link = (
        '<li><button class="footer-link-button" type="button" data-consent-open>Cookie settings</button></li>'
        if analytics_enabled()
        else ""
    )
    return f'''<footer class="site-footer">
  <div class="container footer-grid">
    <div class="footer-intro">
      <a class="brand" href="/" aria-label="{e(SITE_NAME)} home">
        <span class="brand__mark" aria-hidden="true"><span></span></span>
        <span class="brand__text">SREEJITH <span>DIGITAL</span></span>
      </a>
      <p>Senior SEO consulting by {e(OWNER_NAME)}. Based in {e(OWNER_BASE_CITY)}, working with businesses across India. Dated results, no ranking promises.</p>
      <a class="footer-email" href="mailto:{e(CONTACT_EMAIL)}">{e(CONTACT_EMAIL)}</a>
    </div>
    <div class="footer-column">
      <h2>Services</h2>
      <ul>{service_links}</ul>
    </div>
    <div class="footer-column">
      <h2>Explore</h2>
      <ul>{explore_links}</ul>
    </div>
    <div class="footer-column">
      <h2>Company</h2>
      <ul>
        <li><a href="/privacy/">Privacy Policy</a></li>
        <li><a href="/terms/">Terms</a></li>
        {cookie_link}
      </ul>
    </div>
  </div>
  <div class="container footer-column footer-kerala">
    <h2>Kerala SEO guides</h2>
    {kerala_city_links("{city} SEO guide")}
    <h2>Tamil Nadu SEO guides</h2>
    {state_city_link_list("tamil-nadu", STATE_CITIES["tamil-nadu"], "{city} SEO guide")}
  </div>
  <div class="container footer-bottom">
    <p>© <span data-year>2026</span> {e(SITE_NAME)} · Designed, developed, maintained &amp; optimized by {e(OWNER_NAME)}</p>
    <p>{e(OWNER_BASE_CITY)}, India · Remote-first across India</p>
  </div>
</footer>'''


def breadcrumb_items(path: str) -> list[tuple[str, str | None]]:
    if path == "/":
        return [("Home", None)]
    parts = [part for part in path.strip("/").split("/") if part]
    crumbs: list[tuple[str, str | None]] = [("Home", "/")]
    accumulated = ""
    for index, part in enumerate(parts):
        accumulated += f"/{part}"
        label = LABEL_LOOKUP.get(part, part.replace("-", " ").title())
        is_last = index == len(parts) - 1
        crumbs.append((label, None if is_last else accumulated + "/"))
    return crumbs


def breadcrumb_schema(path: str) -> dict:
    crumbs = breadcrumb_items(path)
    elements = []
    for index, (label, href) in enumerate(crumbs, start=1):
        item = {
            "@type": "ListItem",
            "position": index,
            "name": label,
        }
        item["item"] = BASE_URL + (href if href else path)
        elements.append(item)
    return {
        "@type": "BreadcrumbList",
        "@id": BASE_URL + path + "#breadcrumb",
        "itemListElement": elements,
    }


def render_breadcrumbs(path: str) -> str:
    crumbs = breadcrumb_items(path)
    parts = []
    for label, href in crumbs:
        if href:
            parts.append(f'<li><a href="{e(href)}">{e(label)}</a></li>')
        else:
            parts.append(f'<li aria-current="page">{e(label)}</li>')
    return f'<nav class="breadcrumbs" aria-label="Breadcrumb"><ol>{"".join(parts)}</ol></nav>'


def verified_profile_urls() -> list[str]:
    return list(dict.fromkeys(url.strip() for url in OWNER_PROFILES.values() if url.strip()))


def profile_links_html() -> str:
    """Visible links to the owner's verified public profiles, named by site."""
    return " · ".join(
        f'<a href="{e(url.strip())}" rel="me noopener">{e(name)}</a>'
        for name, url in OWNER_PROFILES.items() if url.strip()
    )


def person_node() -> dict:
    person = {
        "@type": "Person",
        "@id": PERSON_ID,
        "name": OWNER_NAME,
        "jobTitle": OWNER_JOB_TITLE,
        "url": BASE_URL + "/about/",
        "description": f"{OWNER_JOB_TITLE} working in SEO since {OWNER_SEO_SINCE}, from {OWNER_ORIGIN}, based in {OWNER_BASE_CITY}.",
        "worksFor": {"@id": BUSINESS_ID},
        "homeLocation": {"@type": "Place", "name": "Chennai, Tamil Nadu, India"},
        "knowsAbout": OWNER_KNOWS_ABOUT,
    }
    if OWNER_PHOTO:
        person["image"] = BASE_URL + OWNER_PHOTO
    if OWNER_LANGUAGES:
        person["knowsLanguage"] = OWNER_LANGUAGES
    return person


def business_node() -> dict:
    return {
        "@type": "ProfessionalService",
        "@id": BUSINESS_ID,
        "name": SITE_NAME,
        "url": BASE_URL + "/",
        "description": DEFAULT_DESCRIPTION,
        "email": CONTACT_EMAIL,
        "image": BASE_URL + OG_IMAGE,
        "logo": {
            "@type": "ImageObject",
            "url": BASE_URL + "/assets/img/icon-512.png",
            "width": 512,
            "height": 512,
        },
        "founder": {"@id": PERSON_ID},
        "openingHoursSpecification": [{
            "@type": "OpeningHoursSpecification",
            "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
            "opens": WORKING_HOURS[0],
            "closes": WORKING_HOURS[1],
        }],
        "address": {
            "@type": "PostalAddress",
            "addressLocality": "Chennai",
            "addressRegion": "Tamil Nadu",
            "postalCode": OWNER_POSTAL_CODE,
            "addressCountry": "IN",
        },
        "areaServed": [
            {"@type": place["@type"], "name": place["name"], "sameAs": place["sameAs"]}
            for place in [COUNTRY_PLACE, *LOCATION_PLACES.values()]
        ] + [
            {"@type": "City", "name": city["name"], "sameAs": WIKI + city["wiki"]}
            for cities in STATE_CITIES.values()
            for city in cities
        ] + [{"@type": "City", "name": TAMBARAM["name"], "sameAs": WIKI + TAMBARAM["wiki"]}],
        "knowsAbout": OWNER_KNOWS_ABOUT,
    }


def base_schema(path: str, title: str, description: str, page_type: str, about_id: str) -> list[dict]:
    web_site = {
        "@type": "WebSite",
        "@id": WEBSITE_ID,
        "url": BASE_URL + "/",
        "name": SITE_NAME,
        "publisher": {"@id": BUSINESS_ID},
        "inLanguage": "en-IN",
    }
    web_page = {
        "@type": page_type,
        "@id": BASE_URL + path + "#webpage",
        "url": BASE_URL + path,
        "name": title,
        "description": description,
        "isPartOf": {"@id": WEBSITE_ID},
        "about": {"@id": about_id},
        "inLanguage": "en-IN",
    }
    if page_type == "ProfilePage":
        web_page["mainEntity"] = {"@id": PERSON_ID}
    business, person = business_node(), person_node()
    profiles = verified_profile_urls()
    if profiles:
        business["sameAs"] = profiles
        person["sameAs"] = profiles
    graph = [business, person, web_site, web_page]
    if path != "/" and not path.endswith(".html"):
        crumbs = breadcrumb_schema(path)
        web_page["breadcrumb"] = {"@id": crumbs["@id"]}
        graph.append(crumbs)
    return graph


def faq_schema(faqs: list[tuple[str, str]]) -> dict:
    return {
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": question,
                "acceptedAnswer": {"@type": "Answer", "text": answer},
            }
            for question, answer in faqs
        ],
    }


def analytics_head() -> str:
    if not analytics_enabled():
        return ""
    config = json.dumps({"gtm": GTM_CONTAINER_ID, "ga4": GA4_MEASUREMENT_ID, "clarity": CLARITY_PROJECT_ID})
    return f"  <script>window.SD_ANALYTICS = {config};</script>\n" + cloudflare_web_analytics()


# Cloudflare Web Analytics counts every visit, including visitors who decline the
# optional measurement, without cookies, local storage or personal data. The token
# is the public site tag shown in the Cloudflare dashboard, not a secret.
CLOUDFLARE_WEB_ANALYTICS_TOKEN = "a3ab2544655a412491cae82757d58c37"


def cloudflare_web_analytics() -> str:
    beacon = json.dumps({"token": CLOUDFLARE_WEB_ANALYTICS_TOKEN})
    return f"  <script defer src=\"https://static.cloudflareinsights.com/beacon.min.js\" data-cf-beacon='{beacon}'></script>\n"


def consent_banner() -> str:
    if not analytics_enabled():
        return ""
    return '''<div class="consent-banner" data-consent-banner hidden role="region" aria-label="Optional measurement choices">
  <p>Analytics cookies and Google Ads measurement are off unless you turn them on. <a href="/privacy/">Details</a></p>
  <div class="consent-options" id="consent-options" data-consent-options hidden>
    <label class="consent-option"><input type="checkbox" data-consent-analytics><span><strong>Analytics</strong><small>Google Analytics and Clarity help improve this site.</small></span></label>
    <label class="consent-option"><input type="checkbox" data-consent-ads><span><strong>Google Ads measurement</strong><small>Measure enquiries from ads. No remarketing.</small></span></label>
  </div>
  <div class="consent-actions">
    <button class="btn btn--small btn--secondary consent-choose" type="button" data-consent-choose aria-expanded="false" aria-controls="consent-options">Choose</button>
    <button class="btn btn--small btn--secondary" type="button" data-consent-reject>Reject optional</button>
    <button class="btn btn--small btn--secondary" type="button" data-consent-save>Save choices</button>
  </div>
</div>'''


def mobile_cta() -> str:
    return '''<div class="mobile-cta" data-mobile-cta>
  <a class="btn btn--primary" href="/free-seo-review/">Get a free SEO review <span aria-hidden="true">→</span></a>
</div>'''


def render_page(
    *,
    path: str,
    title: str,
    description: str,
    main: str,
    schema_extra: list[dict] | None = None,
    body_class: str = "",
    robots: str = "index, follow",
    og_type: str = "website",
    page_type: str = "WebPage",
    about_id: str = BUSINESS_ID,
    show_mobile_cta: bool = True,
) -> str:
    if len(re.findall(r"<h1\b", main)) != 1:
        raise ValueError(f"Expected exactly one H1 on {path}")
    article_meta = ""
    if og_type == "article":
        article_meta = f'  <meta property="article:author" content="{e(OWNER_NAME)}">\n'
    canonical = BASE_URL + path
    graph = base_schema(path, title, description, page_type, about_id)
    if schema_extra:
        graph.extend(schema_extra)
    structured_data = json.dumps(
        {"@context": "https://schema.org", "@graph": graph},
        ensure_ascii=False,
        indent=2,
    ).replace("</", "<\\/")
    classes = [body_class] if body_class else []
    if show_mobile_cta:
        classes.append("has-mobile-cta")
    body_class_attr = f' class="{e(" ".join(classes))}"' if classes else ""
    canonical_tag = f'  <link rel="canonical" href="{e(canonical)}">\n' if "noindex" not in robots else ""
    og_photo = page_og_image(path)
    og_image, og_alt = og_photo if og_photo else (OG_IMAGE, "Sreejith Digital — SEO consulting, Chennai and across India")
    return f'''<!doctype html>
<html lang="en-IN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#0f2a26">
  <title>{e(title)}</title>
  <meta name="description" content="{e(description)}">
  <meta name="author" content="{e(OWNER_NAME)}">
  <meta name="robots" content="{e(robots)}">
{canonical_tag}  <meta property="og:type" content="{e(og_type)}">
  <meta property="og:site_name" content="{e(SITE_NAME)}">
  <meta property="og:locale" content="en_IN">
  <meta property="og:title" content="{e(title)}">
  <meta property="og:description" content="{e(description)}">
  <meta property="og:url" content="{e(canonical)}">
  <meta property="og:image" content="{BASE_URL}{og_image}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{e(og_alt)}">
{article_meta}  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{e(title)}">
  <meta name="twitter:description" content="{e(description)}">
  <meta name="twitter:image" content="{BASE_URL}{og_image}">
  <link rel="icon" href="/favicon.ico" sizes="48x48">
  <link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
  <link rel="apple-touch-icon" href="/apple-touch-icon.png">
  <link rel="manifest" href="/site.webmanifest">
  <link rel="preload" href="/assets/fonts/fraunces-latin.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="/assets/css/styles.css?v={ASSET_VERSION}">
  <script type="application/ld+json">
{structured_data}
  </script>
{analytics_head()}  <script src="/assets/js/main.js?v={SITE_VERSION if path in ("/contact/", "/free-seo-review/") else ASSET_VERSION}" defer></script>
</head>
<body{body_class_attr}>
{render_header(path)}
<main id="main">
{main}
</main>
{render_footer()}
{mobile_cta() if show_mobile_cta else ""}
{consent_banner()}
</body>
</html>
'''


def write_text(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content.rstrip() + "\n", encoding="utf-8")


def output_path(url_path: str) -> Path:
    if url_path == "/":
        return SITE_ROOT / "index.html"
    return SITE_ROOT / url_path.strip("/") / "index.html"


GENERATED_PATHS: list[str] = []
SITEMAP_EXCLUDE = {"/thank-you/"}


def write_page(**kwargs: object) -> None:
    path = str(kwargs["path"])
    GENERATED_PATHS.append(path)
    write_text(output_path(path), render_page(**kwargs))  # type: ignore[arg-type]


def section_header(eyebrow: str, title: str, text: str = "", link: tuple[str, str] | None = None) -> str:
    link_html = ""
    if link:
        link_html = f'<a class="text-link" href="{e(link[1])}">{e(link[0])} <span aria-hidden="true">→</span></a>'
    text_html = f'<p class="section-intro">{e(text)}</p>' if text else ""
    return f'''<div class="section-head">
  <div>
    <p class="eyebrow">{e(eyebrow)}</p>
    <h2>{e(title)}</h2>
    {text_html}
  </div>
  {link_html}
</div>'''


# Labels that say nothing about their target. Screen readers and search engines
# also get the card's title, so the link reads "View service: Local SEO".
GENERIC_LINK_LABELS = {
    "Learn more", "View service", "View approach", "Read guide", "See the service", "See the sector page",
}

# One small diagram per service, drawn from what the work does: a page climbing
# the results, a crawl path, a pin on a street grid. Geometry only; colours come
# from the stylesheet. They are decorative, so they are hidden from assistive tech.
SERVICE_DIAGRAMS = {
    "seo-consulting": '<rect class="d-hit" x="18" y="21" width="84" height="25" rx="6"/><path class="d-mark" d="M28 34l5 5 9-10M54 34h36"/>'
                      '<rect class="d-soft" x="18" y="54" width="84" height="19" rx="5"/><rect class="d-soft" x="18" y="81" width="84" height="19" rx="5"/>'
                      '<path class="d-line" d="M30 63.5h42M30 90.5h28"/>',
    "seo-services": '<rect class="d-hit" x="16" y="19" width="62" height="19" rx="5"/><rect class="d-soft" x="16" y="45" width="62" height="14" rx="4"/>'
                    '<rect class="d-soft" x="16" y="66" width="62" height="14" rx="4"/><rect class="d-ghost" x="17.5" y="88" width="59" height="13" rx="4"/>'
                    '<path class="d-climb" d="M97 98V28M87 39l10-11 10 11"/>',
    "technical-seo": '<path class="d-line" d="M60 40v28M27 68v-6a8 8 0 0 1 8-8h50a8 8 0 0 1 8 8v6"/><rect class="d-paper" x="44" y="20" width="32" height="20" rx="5"/>'
                     '<rect class="d-soft" x="14" y="68" width="26" height="32" rx="5"/><rect class="d-hit" x="47" y="68" width="26" height="32" rx="5"/>'
                     '<rect class="d-soft" x="80" y="68" width="26" height="32" rx="5"/><path class="d-mark" d="M54 84l4 4 8-9"/>',
    "local-seo": '<path class="d-faint" d="M12 38h96M12 84h96M32 12v96M90 12v96M12 106l62-66"/>'
                 '<path class="d-hit" d="M60 21c-14 0-24 10-24 23 0 17 24 42 24 42s24-25 24-42c0-13-10-23-24-23z"/><circle class="d-hole" cx="60" cy="45" r="9"/>',
    "ai-search-optimization": '<path class="d-soft" d="M24 20h72a10 10 0 0 1 10 10v44a10 10 0 0 1-10 10H54l-16 16V84H24a10 10 0 0 1-10-10V30a10 10 0 0 1 10-10z"/>'
                              '<path class="d-line" d="M28 36h62M28 48h46"/><rect class="d-hit" x="27" y="58" width="42" height="16" rx="8"/><path class="d-mark" d="M37 66h22"/>',
    "content-strategy": '<path class="d-line" d="M34 30h32M34 60h32M34 90h32"/><circle class="d-soft" cx="24" cy="30" r="9"/><circle class="d-hit" cx="24" cy="60" r="9"/>'
                        '<circle class="d-soft" cx="24" cy="90" r="9"/><rect class="d-soft" x="70" y="18" width="34" height="24" rx="5"/>'
                        '<rect class="d-hit" x="70" y="48" width="34" height="24" rx="5"/><rect class="d-soft" x="70" y="78" width="34" height="24" rx="5"/>',
    "analytics-reporting": '<path class="d-line" d="M16 101h88"/><path class="d-faint" d="M16 30h60"/><rect class="d-soft" x="22" y="70" width="15" height="24" rx="3"/>'
                           '<rect class="d-soft" x="43" y="56" width="15" height="38" rx="3"/><rect class="d-soft" x="64" y="62" width="15" height="32" rx="3"/>'
                           '<rect class="d-hit" x="85" y="30" width="15" height="64" rx="3"/>',
    "google-ads-management": '<rect class="d-hit" x="16" y="18" width="88" height="30" rx="6"/><path class="d-mark" d="M27 28h16M27 38h54"/>'
                             '<path class="d-line" d="M20 63h60M20 90h52"/><path class="d-faint" d="M20 74h78M20 101h66"/>',
    "website-design": '<rect class="d-soft" x="16" y="16" width="88" height="88" rx="8"/><path class="d-faint" d="M16 36h88"/>'
                      '<path class="d-line" d="M28 26h18M28 52h48M28 64h34"/><rect class="d-hit" x="28" y="76" width="38" height="17" rx="5"/><path class="d-mark" d="M38 84.5h18"/>',
}


def service_diagram(href: str | None) -> str:
    """The diagram of the service page a card links to, if it links to one."""
    match = re.fullmatch(r"/services/([a-z-]+)/", href or "")
    if not match or match.group(1) not in SERVICE_DIAGRAMS:
        return ""
    return (
        '<div class="card__media card__media--diagram"><svg viewBox="0 0 120 120" width="120" height="120" '
        f'aria-hidden="true" focusable="false">{SERVICE_DIAGRAMS[match.group(1)]}</svg></div>'
    )


def card_layout(cards: list[dict]) -> str:
    """What a card does decides how it looks, so the same kind of list looks the same on every page.

    sheet   text that links nowhere: one ruled panel, not a row of boxes that look clickable
    photos  links to pages that have a photo
    tiles   links to services: the service's diagram beside the text
    index   links to pages without a picture: rows, like a list of search results
    Two more are asked for by name: lead (one large card, the rest as rows) and
    stages (a sequence on a line).
    """
    if not any(card.get("href") for card in cards):
        return "sheet"
    if all(card.get("image") for card in cards):
        return "photos"
    if any(service_diagram(card.get("href")) for card in cards):
        return "tiles"
    return "index"


def card_grid(cards: list[dict], columns: int = 3, *, layout: str = "") -> str:
    layout = layout or card_layout(cards)
    # Rows and tiles set their own column count from how many there are, so no row ends half empty.
    if layout == "index":
        columns = 2 if len(cards) > 5 else 1
    elif layout == "tiles":
        columns = 3 if len(cards) % 3 == 0 and len(cards) != 6 else 2
    items = []
    for index, card in enumerate(cards):
        tag = ""
        if card.get("status"):
            tag = status_tag(card["status"], card["tag"])
        elif card.get("tag"):
            tag = f'<span class="card__tag">{e(card["tag"])}</span>'
        link = card.get("href")
        link_html = ""
        classes = ["card"]
        if link:
            label = card.get("link_label", "Learn more")
            if label not in GENERIC_LINK_LABELS:
                classes.append("card--named")  # the label names the page, so it stays in view
            context = f'<span class="visually-hidden">: {e(card["title"])}</span>' if label in GENERIC_LINK_LABELS else ""
            link_html = (
                f'<a class="card__link" href="{e(link)}"><span class="card__label">{e(label)}{context}</span> '
                '<span class="card__arrow" aria-hidden="true">→</span></a>'
            )
        media = ""
        if layout in {"photos", "tiles", "lead"}:
            sizes = LEAD_PHOTO_SIZES if layout == "lead" and index == 0 else CARD_PHOTO_SIZES
            media = service_diagram(link) or card_media(link, sizes)
        if media:
            classes.append("card--media")
        items.append(
            f'''<article class="{" ".join(classes)}">
  {media}
  <div class="card__head">{tag}<h3>{e(card["title"])}</h3></div>
  <p>{e(card["text"])}</p>
  {link_html}
</article>'''
        )
    rest = f' style="--rest: {len(cards) - 1}"' if layout == "lead" and len(cards) > 1 else ""
    grid = f'<div class="card-grid card-grid--{layout} card-grid--{columns}"{rest}>{"".join(items)}</div>'
    return "\n".join(line for line in grid.splitlines() if line.strip())


def plan_cards(plans: list[dict]) -> str:
    """Prices as the largest thing in the panel; the bar shows how the hours compare."""
    most = max((plan.get("hours", 0) for plan in plans), default=0)
    items = []
    for plan in plans:
        before = f'<span>{e(plan["before"])}</span> ' if plan.get("before") else ""
        after = f' <span>{e(plan["after"])}</span>' if plan.get("after") else ""
        meter = (
            f'<span class="plan__meter" style="--fill: {plan["hours"] / most:.2f}" aria-hidden="true"></span>'
            if plan.get("hours") else ""
        )
        link = (
            f'<a class="card__link" href="{e(plan["href"])}"><span class="card__label">{e(plan["link_label"])}</span> '
            '<span class="card__arrow" aria-hidden="true">→</span></a>'
            if plan.get("href") else ""
        )
        items.append(
            f'''<article class="plan">
  <h3>{e(plan["title"])}</h3>
  <p class="plan__price">{before}<strong>{e(plan["price"])}</strong>{after}</p>
  <p class="plan__terms">{e(plan["terms"])}{meter}</p>
  <p class="plan__text">{e(plan["text"])}</p>
  {link}
</article>'''
        )
    grid = f'<div class="plans plans--{len(plans)}">{"".join(items)}</div>'
    return "\n".join(line for line in grid.splitlines() if line.strip())


SEO_PLANS = [
        {"title": "Starter", "price": SEO_STARTER_FEE, "hours": SEO_STARTER_HOURS, "text": "Focus on the most important SEO priorities for one website."},
        {"title": "Growth", "price": "₹10,000", "hours": 10, "text": "More time for page and technical improvements on one website."},
        {"title": "Advanced", "price": "₹12,000", "hours": 12, "text": "Deeper work across pages, technical issues and content planning for one website."},
]
ADS_PLANS = [
        {"title": "Starter", "price": "₹20,000", "hours": 10, "text": "A focused campaign setup and its main management priorities."},
        {"title": "Growth", "price": "₹35,000", "hours": 17, "text": "Broader campaign scope with more analysis and optimisation."},
        {"title": "Advanced", "price": "₹50,000", "hours": 25, "text": "Deeper analysis and planning for a more complex account."},
]


def monthly_plans(service: str) -> list[dict]:
    """The same prices, names and identifiers drive the cards, form and offers."""
    group = "SEO" if service == "seo" else "Google Ads"
    cards = []
    for item in SEO_PLANS if service == "seo" else ADS_PLANS:
        key = f'{service}-{item["title"].lower()}'
        cards.append({
            **item, "key": key, "amount": int(item["price"].replace("₹", "").replace(",", "")),
            "label": f'{group} {item["title"]}', "after": "/ month",
            "terms": f'Up to {item["hours"]} hours',
            "href": f"/contact/?plan={key}#enquiry-form",
            "link_label": f'Enquire about {item["title"]}',
        })
    return cards


def monthly_offers(service: str) -> list[dict]:
    """Describe only published monthly fees, without treating the hour cap as a rate."""
    scope = "One website." if service == "seo" else "Advertising spend is separate."
    return [
        {
            "@type": "Offer",
            "name": plan["label"],
            "url": BASE_URL + plan["href"],
            "seller": {"@id": BUSINESS_ID},
            "price": plan["amount"],
            "priceCurrency": "INR",
            "description": f'Up to {plan["hours"]} hours per month, including the update. {scope}',
            "priceSpecification": {
                "@type": "UnitPriceSpecification",
                "price": plan["amount"], "priceCurrency": "INR", "unitText": "month",
                "billingDuration": "P1M",
            },
        }
        for plan in monthly_plans(service)
    ]


def pricing_section(service: str) -> str:
    """Show the agreed monthly scope and separate hourly support for one service."""
    if service == "seo":
        title = "SEO plans for one website"
        intro = "Choose the amount of support your site needs. Every plan receives professional attention; higher plans provide more time and wider scope."
        hourly = f"One-off SEO support: {SEO_HOURLY_FEE} per hour."
        detail = "One website is included in each SEO plan."
    else:
        title = "Google Ads management plans"
        intro = "Choose the support that fits your account. Every plan receives professional attention; higher plans provide more time for a broader or more complex account."
        hourly = "One-off Google Ads support: ₹2,000 per hour."
        detail = "Advertising spend is separate from my fee and is paid to Google."
    plans = monthly_plans(service)
    section = f'''<section class="section section--surface" id="pricing">
  <div class="container">
    {section_header("Pricing", title, intro)}
    {plan_cards(plans)}
    <div class="prose plans-note">
      <p><strong>{e(hourly)}</strong> {e(detail)}</p>
      <p>Each monthly plan includes a monthly update within the stated hours. We agree the specific work and who implements it before starting. Extra work is quoted separately. Rankings, leads and results are not guaranteed.</p>
      <p><a class="text-link" href="/contact/">Discuss your requirements <span aria-hidden="true">→</span></a></p>
    </div>
  </div>
</section>'''
    return "\n".join(line.rstrip() for line in section.splitlines())


def location_pricing() -> str:
    """Link location visitors to the same approved plans, without inventing local rates."""
    plans = [
        {"before": "Monthly from", "price": SEO_STARTER_FEE, "terms": f"One-off {SEO_HOURLY_FEE}/hour", "title": "SEO", "text": "Monthly plans for one website, with up to 8, 10 or 12 hours of support, depending on the plan.", "href": "/services/seo-services/#pricing", "link_label": "See SEO plans"},
        {"before": "Monthly from", "price": "₹20,000", "terms": "One-off ₹2,000/hour", "title": "Google Ads management", "text": "Monthly plans offer up to 10, 17 or 25 hours, depending on the plan. Advertising spend is separate and paid to Google.", "href": "/services/google-ads-management/#pricing", "link_label": "See Google Ads plans"},
    ]
    section = f'''<section class="section section--surface">
  <div class="container">
    {section_header("Pricing", "Choose the level of support you need", "Every plan receives professional attention. Larger plans provide more time and wider scope; the work is agreed before we begin.")}
    {plan_cards(plans)}
  </div>
</section>'''
    return "\n".join(line.rstrip() for line in section.splitlines())


def check_list(items: list[str]) -> str:
    return '<ul class="check-list">' + "".join(
        f'<li><span aria-hidden="true">✓</span><span>{e(item)}</span></li>' for item in items
    ) + "</ul>"


def place_list(items: list[str]) -> str:
    """Place names in two columns. A tick would claim something was checked."""
    return '<ul class="place-list">' + "".join(f"<li>{e(item)}</li>" for item in items) + "</ul>"


def numbered_steps(steps: list[tuple[str, str]]) -> str:
    items = []
    for index, (title, text) in enumerate(steps, start=1):
        items.append(
            f'''<li class="step">
  <span class="step__number">{index:02d}</span>
  <div><h3>{e(title)}</h3><p>{e(text)}</p></div>
</li>'''
        )
    return f'<ol class="steps">{"".join(items)}</ol>'


def faq_html(faqs: list[tuple[str, str]]) -> str:
    items = []
    for question, answer in faqs:
        items.append(
            f'<details class="faq-item"><summary>{e(question)}</summary><div><p>{e(answer)}</p></div></details>'
        )
    return f'<div class="faq-list">{"".join(items)}</div>'


def dash_list(items: list[str]) -> str:
    """Neutral list for problems and open items (ticks would signal success)."""
    return '<ul class="dash-list">' + "".join(f"<li>{e(item)}</li>" for item in items) + "</ul>"


def status_tag(key: str, label: str) -> str:
    return f'<span class="status-tag status-tag--{e(key)}">{e(label)}</span>'


def inline_links(text: str) -> str:
    """Escape text and turn [anchor](/internal/path/) into internal links."""
    out, pos = [], 0
    for match in re.finditer(r"\[([^\]]+)\]\((/[a-z0-9/-]*)\)", text):
        out.append(e(text[pos:match.start()]))
        out.append(f'<a href="{match.group(2)}">{e(match.group(1))}</a>')
        pos = match.end()
    out.append(e(text[pos:]))
    return "".join(out)


def answer_block(text: str, label: str = "In short") -> str:
    return f'''<div class="answer-block">
  <p class="eyebrow">{e(label)}</p>
  <p>{e(text)}</p>
</div>'''


def rankings_table(rows: list[dict], caption: str) -> str:
    body = "".join(
        f'<tr><td>{e(row["term"])}</td><td>{e(row["city"])}</td><td class="num"><span class="rank">#{row["position"]}</span></td></tr>'
        for row in rows
    )
    return f'''<div class="table-wrap">
  <table class="data-table">
    <caption class="visually-hidden">{e(caption)}</caption>
    <thead><tr><th scope="col">Search term (topic)</th><th scope="col">Market</th><th scope="col" class="num">Google position</th></tr></thead>
    <tbody>{body}</tbody>
  </table>
</div>
<p class="table-note">{e(caption)} Rankings move daily; this is a dated snapshot, not a guarantee.</p>'''


def proof_strip() -> str:
    return f'''<div class="proof-strip">
  <div class="proof-stat"><strong>#1</strong><span>Client’s retail fit-out page, Bengaluru — Google India, {e(RESULTS_DATE)}</span></div>
  <div class="proof-stat"><strong>5 terms</strong><span>On page 1 within about three months of a brand-only baseline</span></div>
  <div class="proof-stat"><strong>AI Overview</strong><span>Client cited for “MEP contractors in India” — {e(AI_CITATION_DATE)}</span></div>
</div>'''


def timeline_html(items: list[tuple[str, str, str]]) -> str:
    entries = "".join(
        f'<li><span class="timeline__date">{e(date)}</span><h3>{e(title)}</h3><p>{e(text)}</p></li>'
        for date, title, text in items
    )
    return f'<ol class="timeline">{entries}</ol>'


# --- Graphics (12 Dec 2026): inline SVG and CSS only, no images, no scripts. ---

GRAPHIC_ICONS = {
    "search": '<circle cx="10.5" cy="10.5" r="6"/><path d="M15 15l5 5"/>',
    "results": '<rect x="4" y="4" width="16" height="16" rx="2"/><path d="M8 9h8M8 13h8M8 17h5"/>',
    "page": '<path d="M7 3h7l4 4v14H7z"/><path d="M14 3v4h4M10 12h5M10 16h5"/>',
    "enquiry": '<rect x="3" y="6" width="18" height="13" rx="2"/><path d="M3 8l9 6 9-6"/>',
    "tracked": '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
}


def graphic_icon(name: str) -> str:
    return (
        '<svg class="g-icon" viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" '
        f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{GRAPHIC_ICONS[name]}</svg>'
    )


def journey_graphic(stages: list[tuple[str, str, str]] | None = None, *, title: str = "From a search to an enquiry you can trace") -> str:
    """Process diagram as an ordered list, so screen readers get the steps in order."""
    stages = stages or [
        ("search", "Search", "Someone types a service and a town, or asks an AI assistant."),
        ("results", "Shortlist", "Google shows the map, the organic results and an AI answer. Your page has to be one of them."),
        ("page", "Your page", "One page per need, with proof beside the claim and the form near the top."),
        ("enquiry", "Enquiry", "A short form, tested on a phone, that asks only what you need."),
        ("tracked", "Traced", "Each enquiry names the page and where the visitor came from, so you see what pays."),
    ]
    items = "".join(
        f'<li class="journey__step"><span class="journey__icon">{graphic_icon(icon)}</span>'
        f'<strong>{e(label)}</strong><span>{e(text)}</span></li>'
        for icon, label, text in stages
    )
    return f'''<figure class="journey">
  <figcaption class="journey__title">{e(title)}</figcaption>
  <ol class="journey__steps">{items}</ol>
</figure>'''


def demand_rows(rows: list[tuple[str, str]]) -> str:
    """Table rows with a bar beside each figure; the number stays the source of truth."""
    values = [int(volume.replace(",", "")) for _, volume in rows]
    top = max(values) or 1
    return "".join(
        f'<tr><td>{e(term)}</td><td class="num bar-cell"><span class="bar" aria-hidden="true" '
        f'style="--bar:{value / top:.3f}"></span><span class="bar-value">{e(volume)}</span></td></tr>'
        for (term, volume), value in zip(rows, values)
    )


def rank_ladder(rows: list[dict], caption: str) -> str:
    """Page 1 as ten slots, with each client page in its dated position."""
    by_position = {row["position"]: row for row in rows}
    slots = []
    for position in range(1, 11):
        row = by_position.get(position)
        if row:
            slots.append(
                f'<li class="ladder__slot ladder__slot--hit"><span class="ladder__pos">#{position}</span>'
                f'<span class="ladder__term">{e(row["term"])} · {e(row["city"])}</span></li>'
            )
        else:
            slots.append(f'<li class="ladder__slot" aria-hidden="true"><span class="ladder__pos">#{position}</span></li>')
    return f'''<figure class="ladder">
  <figcaption><span class="ladder__title">Where each page ranked on Google page 1</span><span class="ladder__source">{e(caption)}</span></figcaption>
  <ol class="ladder__slots">{"".join(slots)}</ol>
</figure>'''


def before_after_graphic() -> str:
    return f'''<figure class="before-after">
  <figcaption class="visually-hidden">Mindtech Solutions before and after: in August 2026 none of 15 priority keywords showed in Search Console; on {e(RESULTS_DATE)} five commercial terms were on Google India page 1, the best at #1.</figcaption>
  <div class="before-after__side">
    <span class="before-after__label">August 2026</span>
    <strong class="before-after__figure">0 of 15</strong>
    <span>priority keywords showing in Search Console</span>
    <span class="dot-row" aria-hidden="true">{"".join('<i></i>' for _ in range(15))}</span>
  </div>
  <span class="before-after__arrow" aria-hidden="true">→</span>
  <div class="before-after__side before-after__side--after">
    <span class="before-after__label">{e(RESULTS_DATE)}</span>
    <strong class="before-after__figure">5 on page 1</strong>
    <span>commercial terms on Google India, best at #1</span>
    <span class="dot-row" aria-hidden="true">{"".join('<i class="on"></i>' for _ in range(5))}</span>
  </div>
</figure>'''


def audit_graphic() -> str:
    """Decorative picture of the written review: three numbered changes."""
    return '''<div class="audit-graphic" aria-hidden="true">
  <svg viewBox="28 4 184 172" width="184" height="172" focusable="false">
    <rect class="ag-sheet" x="34" y="10" width="172" height="160" rx="10"/>
    <rect class="ag-bar" x="54" y="30" width="96" height="10" rx="3"/>
    <rect class="ag-line" x="54" y="48" width="132" height="5" rx="2.5"/>
    <circle class="ag-badge" cx="64" cy="80" r="11"/><text class="ag-num" x="64" y="84">1</text>
    <rect class="ag-line" x="84" y="74" width="100" height="5" rx="2.5"/><rect class="ag-line ag-line--soft" x="84" y="84" width="72" height="5" rx="2.5"/>
    <circle class="ag-badge" cx="64" cy="114" r="11"/><text class="ag-num" x="64" y="118">2</text>
    <rect class="ag-line" x="84" y="108" width="92" height="5" rx="2.5"/><rect class="ag-line ag-line--soft" x="84" y="118" width="80" height="5" rx="2.5"/>
    <circle class="ag-badge" cx="64" cy="148" r="11"/><text class="ag-num" x="64" y="152">3</text>
    <rect class="ag-line" x="84" y="142" width="104" height="5" rx="2.5"/><rect class="ag-line ag-line--soft" x="84" y="152" width="60" height="5" rx="2.5"/>
  </svg>
  <span>Three changes, in writing</span>
</div>'''


def case_study_cards() -> str:
    study = CASE_STUDIES[0]
    return card_grid(
        [
            {"tag": "Starting point", "title": "Brand-only visibility", "text": "In August 2026, none of the client’s 15 priority keywords showed in Search Console; Google mostly showed the site for its own name."},
            {"tag": "What we did", "title": "Structure, proof, tracking", "text": "Technical fixes, one page per intent, approved project proof beside claims, consent-based lead tracking and careful releases."},
            {"tag": "Outcome", "title": "Page 1 + AI Overview", "text": f"#1, #3, #4, #5 and #8 for commercial terms ({RESULTS_DATE}) and a national AI Overview citation ({AI_CITATION_DATE}).", "href": f"/case-studies/{study['slug']}/", "link_label": "Read the case study"},
        ],
        3,
        layout="stages",
    )


def cta_section(
    title: str = "Want a clear, honest view of your search potential?",
    text: str = "Send your website and your goal. You’ll get the three changes I’d make first and a straight answer on whether SEO is the right channel for you now.",
    second: tuple[str, str] = ("See the case study", CASE_STUDY_URL),
) -> str:
    return f'''<section class="section cta-section">
  <div class="container cta-panel">
    <div>
      <p class="eyebrow">Next step</p>
      <h2>{e(title)}</h2>
      <p>{e(text)}</p>
    </div>
    <div class="cta-actions">
      <a class="btn btn--primary" href="/free-seo-review/">Get a free SEO review <span aria-hidden="true">→</span></a>
      <a class="btn btn--secondary" href="{e(second[1])}">{e(second[0])}</a>
    </div>
  </div>
</section>'''


def page_hero(
    *,
    path: str,
    eyebrow: str,
    title: str,
    lede: str,
    meta: list[str] | None = None,
    aside: str = "",
    tag_html: str = "",
    kerala_review: bool = False,
    hero_cta: bool = False,
) -> str:
    """The lede is escaped, except that [anchor](/path/) becomes an internal link."""
    meta_html = ""
    if meta:
        meta_html = '<div class="page-hero__meta">' + "".join(
            f'<span>{e(item)}</span>' for item in meta
        ) + "</div>"
    grid_class = " page-hero__grid--aside" if aside else ""
    aside_html = f'<aside class="hero-aside">{aside}</aside>' if aside else ""
    review_html = f"\n        {kerala_hero_review()}" if (kerala_review or hero_cta) else ""
    return f'''<section class="page-hero">
  <div class="container">
    {render_breadcrumbs(path)}
    <div class="page-hero__grid{grid_class}">
      <div>
        <p class="eyebrow">{e(eyebrow)}</p>
        {tag_html}
        <h1>{e(title)}</h1>
        <p class="page-hero__lede">{inline_links(lede)}</p>{review_html}
        {meta_html}
      </div>
      {aside_html}
    </div>
    {page_plate(path)}
  </div>
</section>'''


def kerala_hero_review() -> str:
    return f"""<div class="kerala-hero-review">
  <a class="btn btn--primary" data-hero-review href="#review-form">Get a free SEO review <span aria-hidden="true">→</span></a>
  <p><a href="{CASE_STUDY_URL}">Mindtech Solutions reached Google India page 1 for five commercial terms ({e(RESULTS_DATE)}).</a></p>
</div>"""


def inline_review_section(*, form_location: str, title: str, text: str) -> str:
    """The short free-review form on the landing page itself, so a visitor can ask without changing page."""
    return f'''<section class="section review-form-section inline-review" id="review-form">
  <div class="container contact-layout">
    <div class="contact-form-wrap">
      <div class="contact-form-head">
        <p class="eyebrow">Free SEO review</p>
        <h2>{e(title)}</h2>
        <p>{e(text)}</p>
      </div>
      {enquiry_form(offer="Free SEO review", form_location=form_location, message_required=False, website_required=True, submit_label="Request my free review", compact=True)}
    </div>
    <aside class="contact-aside">
      <div class="aside-panel">
        <p class="eyebrow">What happens next</p>
        <h3>Three steps, no obligation</h3>
        <ol class="mini-steps">
          <li><span>01</span><p><strong>Send</strong><br>Your website and goal. Three fields are required.</p></li>
          <li><span>02</span><p><strong>Review</strong><br>I read the site, the search results and your competitors myself.</p></li>
          <li><span>03</span><p><strong>Decide</strong><br>You get the three changes I’d make first, usually within one business day.</p></li>
        </ol>
        <p class="aside-panel__alt"><a class="text-link" href="/contact/#phone">Prefer WhatsApp or a call? Get my number <span aria-hidden="true">→</span></a></p>
      </div>
    </aside>
    <div class="review-checks">
      <div>
        <p class="eyebrow">Before you hire</p>
        <h3>What you can check</h3>
      </div>
      {check_list([f"Published fees: from {SEO_STARTER_FEE} a month or {SEO_HOURLY_FEE} an hour", f"Dated client results, recorded {RESULTS_DATE}", "One independent consultant, not an agency", "No ranking guarantees"])}
      <a class="btn btn--secondary" href="{'#pricing' if form_location == 'hire-page' else HIRE_URL + '#pricing'}">Compare SEO fees <span aria-hidden="true">→</span></a>
    </div>
  </div>
</section>'''


def service_cards(items: list[dict], columns: int = 3) -> str:
    return card_grid(
        [
            {
                "title": service_label(item),
                "text": item["short"],
                "href": f'/services/{item["slug"]}/',
                "link_label": "View service",
            }
            for item in items
        ],
        columns,
    )


def location_cards(items: list[dict], columns: int = 3) -> str:
    return card_grid(
        [
            {
                "status": item["status_key"],
                "tag": item["status"],
                "title": item["name"],
                "text": item["short"],
                "href": f'/locations/{item["slug"]}/',
                "link_label": f'SEO in {item["name"]}',
                "image": True,
            }
            for item in items
        ],
        columns,
    )


BUDGET_OPTIONS = [
    "Not sure yet",
    "Under ₹15,000 per month",
    "₹15,000 – ₹40,000 per month",
    "₹40,000 – ₹1,00,000 per month",
    "Above ₹1,00,000 per month",
    "One-off project or audit",
]


def plan_field() -> str:
    choices = []
    for service, slug in [("seo", "seo-services"), ("ads", "google-ads-management")]:
        for plan in monthly_plans(service):
            budget = BUDGET_OPTIONS[1 if plan["amount"] < 15000 else 2 if plan["amount"] < 40000 else 3]
            choices.append(
                f'<option value="{e(plan["label"])}" data-key="{plan["key"]}" '
                f'data-service="{e(SERVICE_BY_SLUG[slug]["name"])}" data-budget="{e(budget)}">'
                f'{e(plan["label"])} — {e(plan["price"])}/month</option>'
            )
    return f'''<div class="field field--full">
      <label for="plan">Monthly plan (optional)</label>
      <select id="plan" name="plan" aria-describedby="plan-help">
        <option value="">No plan selected</option>
        {"".join(choices)}
      </select>
      <p id="plan-help" class="form-note" role="status">Choose a plan or ask a question. Sending this form is free.</p>
    </div>'''


def enquiry_form(*, offer: str, form_location: str, message_required: bool, website_required: bool, submit_label: str, compact: bool | None = None) -> str:
    service_options = "".join(
        f'<option value="{e(item["name"])}"'
        + (' selected' if form_location == f'service-{item["slug"]}' else '')
        + f'>{e(service_label(item))}</option>' for item in SERVICES
    )
    budget_options = "".join(f'<option value="{e(value)}">{e(value)}</option>' for value in BUDGET_OPTIONS)
    if compact is None:
        compact = form_location == "free-seo-review"
    next_key = ' enterkeyhint="next"' if compact else ""
    website_keys = ' inputmode="url"' + next_key
    star = '&nbsp;<span aria-hidden="true">*</span>'
    message_label = "What would you like help with on your website?" + ("" if message_required else " (optional)")
    optional_fields = f"""    <div class="field">
      <label for="service">What do you need?</label>
      <select id="service" name="service">
        <option value="Not sure yet">Not sure yet</option>
        {service_options}
        <option value="Something else">Something else</option>
      </select>
    </div>
    {plan_field() if form_location == "contact" else ""}<div class="field field--full">
      <label for="budget">Monthly service fee budget</label>
      <p class="form-note">For Google Ads, this excludes the advertising spend paid to Google. If known, include that amount in your message.</p>
      <select id="budget" name="budget">
        {budget_options}
      </select>
    </div>
    <div class="field field--full">
      <label for="message">{e(message_label)}{star if message_required else ""}</label>
      <textarea id="message" name="message" rows="5" maxlength="4000"{" required" if message_required else ""} placeholder="Your main goal, the cities or customers you want, and anything already tried."></textarea>
    </div>
    <div class="field field--full">
      <label for="found_by">What did you search to find me? (optional)</label>
      <input id="found_by" name="found_by" type="text" maxlength="150" autocomplete="off" placeholder="For example: seo expert in Calicut">
    </div>"""
    fields_end = (
        '\n  </div>\n  <details class="review-details" data-review-details>\n'
        '    <summary>Add details (optional)</summary>\n'
        f'    <div class="form-grid">\n{optional_fields}\n    </div>\n  </details>'
        if compact else f'\n{optional_fields}\n  </div>'
    )
    return f'''<form class="contact-form" id="enquiry-form" data-enquiry-form data-contact-email="{e(CONTACT_EMAIL)}" action="{e(ENQUIRY_ENDPOINT)}" method="post">
  <input type="hidden" name="offer" value="{e(offer)}">
  <input type="hidden" name="form_location" value="{e(form_location)}">
  <input type="hidden" name="started_at" value="" data-started-at>
  <div class="form-trap" aria-hidden="true">
    <label for="company_url">Leave this field empty</label>
    <input id="company_url" name="company_url" type="text" tabindex="-1" autocomplete="off">
  </div>
  <div class="form-grid">
    <div class="field">
      <label for="name">Name{star}</label>
      <input id="name" name="name" type="text" autocomplete="name" maxlength="100"{next_key} required>
    </div>
    <div class="field">
      <label for="email">Email{star}</label>
      <input id="email" name="email" type="email" autocomplete="email" maxlength="200"{next_key} required>
    </div>
    <div class="{"field" if message_required else "field field--full"}">
      <label for="website">Website{star if website_required else ""}</label>
      <input id="website" name="website" type="text" placeholder="example.com" autocomplete="url" autocapitalize="none" spellcheck="false" maxlength="300" aria-describedby="website-help website-error"{website_keys}{" required" if website_required else ""}>
      <p class="form-note" id="website-help">Enter a domain or a full website address.</p>
      <p class="form-note" id="website-error" role="alert" hidden></p>
    </div>{fields_end}
  <label class="checkbox-field">
    <input type="checkbox" name="consent" value="yes" required>
    <span>I agree that {e(SITE_NAME)} may use these details to reply to my enquiry. See the <a href="/privacy/">privacy policy</a>.</span>
  </label>
  {f'<div class="form-turnstile" data-turnstile-slot data-turnstile-key="{e(TURNSTILE_SITE_KEY)}"></div>' if TURNSTILE_SITE_KEY else ""}
  <div class="form-actions">
    <button class="btn btn--primary" type="submit">{e(submit_label)} <span aria-hidden="true">→</span></button>
    <p class="form-note">I read every enquiry myself and usually reply within one business day.</p>
  </div>
  <p class="form-status" data-form-status role="status" aria-live="polite"></p>
</form>
<noscript><p class="form-note">If the form does not send, email <a href="mailto:{e(CONTACT_EMAIL)}">{e(CONTACT_EMAIL)}</a> with your website and goal.</p></noscript>'''


def home_page() -> None:
    service_slugs = ["seo-services", "local-seo", "technical-seo", "ai-search-optimization", "seo-consulting", "content-strategy", "website-design"]
    industry_cards_data = [
        {
            "tag": "Proven" if item.get("proof") else "",
            "title": item["name"],
            "text": item["short"],
            "href": f'/industries/{item["slug"]}/',
            "link_label": "View approach",
            "image": True,
        }
        for item in INDUSTRIES
    ]
    resource_cards_data = [
        {
            "title": item["name"],
            "text": item["short"],
            "href": f'/resources/{item["slug"]}/',
            "link_label": "Read guide",
        }
        for item in (RESOURCE_BY_SLUG["seo-cost-india"], RESOURCE_BY_SLUG["seo-consultant-vs-agency-india"], RESOURCE_BY_SLUG["choose-seo-consultant-india"])
    ]
    approach_steps = [
        ("Baseline", "Record where you stand today — Search Console, rankings, AI answers and enquiries — before changing anything."),
        ("Fix the foundation", "Crawl, indexation, structure and tracking first, because everything else depends on them."),
        ("Build distinct pages", "One page per intent, proof beside every claim, and no page that would still be true with another city’s name."),
        ("Release and measure", "Ship through checked releases, then report what moved, what didn’t, and what comes next — with dates."),
    ]
    why_items = [
        "You work directly with the person doing the work",
        f"Working in SEO since {OWNER_SEO_SINCE}",
        "Dated, verifiable results — including what hasn’t moved yet",
        "Strategy and hands-on technical delivery in one place",
        "Consent-based tracking that counts real enquiries",
        "Careful releases with checks and a rollback point",
        "No ranking guarantees, no invented case studies",
    ]
    homepage_faqs = [
        ("What does an SEO consultant do?", "An SEO consultant finds what is stopping a website from being found and trusted, sets priorities, and helps ship the fixes — technical, content and local — then measures the effect on enquiries. You deal with one accountable specialist rather than an account manager."),
        ("Do you work with businesses outside Chennai?", "Yes. I’m based in Chennai and work remotely with businesses across India. I have pages for Bengaluru, Delhi NCR, Hyderabad, Chennai, Kerala and Tamil Nadu — plus eight Kerala cities and Coimbatore, Trichy, Madurai and Salem — each with an honest status."),
        ("How much does a freelance SEO consultant cost?", f"One-off consulting is {SEO_HOURLY_FEE} per hour. Monthly SEO for one website starts at {SEO_STARTER_FEE} for up to {SEO_STARTER_HOURS} hours. Larger plans give more time and wider scope, and the work is agreed before we begin."),
        ("Do you guarantee rankings?", "No. Nobody controls Google’s rankings. What I show instead is dated client results — including the terms that haven’t reached page 1 yet — and the method behind them."),
        ("How long does SEO take for a business like mine?", "Brand searches and niche long-tail terms can move within weeks to a few months; competitive city terms usually take six months or more. The case study shows one client reaching page 1 for five terms in about three months, but every market is different."),
        ("What is AI search optimisation, and do I need it?", "It is making sure Google’s AI Overviews and assistants like ChatGPT can identify your business and cite it. Google says it is still SEO; the extra emphasis is entity clarity and third-party mentions. If your buyers ask AI tools for shortlists, it matters."),
    ]
    results_rows = "".join(
        f'<tr><td>{e(row["term"])} · {e(row["city"])}</td><td class="num">#{row["position"]}</td></tr>'
        for row in CLIENT_RANKINGS
    )
    main = f'''<section class="hero">
  <div class="container hero-grid">
    <div class="hero-copy">
      <p class="eyebrow eyebrow--pill">Independent SEO consultant · Chennai · Across India</p>
      <h1>Freelance SEO expert in India</h1>
      <p class="hero-tagline">For businesses that need enquiries, not just traffic.</p>
      <p class="hero-lede">I’m {e(OWNER_NAME)}, a freelance SEO consultant — originally from <a href="/locations/kerala/thrissur/">Thrissur</a>, <a href="/locations/kerala/">Kerala</a>, based in Chennai. I work independently, combining SEO strategy with hands-on technical work, and I show dated results instead of ranking promises.</p>
      <div class="hero-actions">
        <a class="btn btn--primary" href="#review-form">Get a free SEO review <span aria-hidden="true">→</span></a>
        <a class="btn btn--secondary" href="{CASE_STUDY_URL}">See the case study</a>
      </div>
    </div>
    <aside class="hero-results" aria-label="Client results">
      <p class="eyebrow">Client results · Google India · {e(RESULTS_DATE)}</p>
      <table class="data-table hero-results__table">
        <caption>Mindtech Solutions · MEP contractor</caption>
        <thead><tr><th scope="col">Search term and market</th><th scope="col" class="num">Position</th></tr></thead>
        <tbody>{results_rows}</tbody>
      </table>
      <p class="hero-results__note"><strong>Honest reporting.</strong> Every result has a date and a method.</p>
    </aside>
  </div>
  <ul class="container editorial-stats" aria-label="Case study summary">
    <li><strong>5 commercial terms</strong><span>Page 1</span></li>
    <li><strong>~3 months</strong><span>From brand-only visibility</span></li>
    <li><strong>Verified</strong><span>{e(RESULTS_DATE)}</span></li>
  </ul>
</section>

<section class="start-options" aria-labelledby="start-options-title">
  <div class="container">
    <h2 id="start-options-title">What kind of help do you need?</h2>
    <div class="start-options__links">
      <a href="/services/seo-consulting/"><strong>I need advice</strong><span>SEO consulting at {SEO_HOURLY_FEE} an hour</span></a>
      <a href="/services/seo-services/"><strong>I need monthly SEO</strong><span>From {SEO_STARTER_FEE} for up to {SEO_STARTER_HOURS} hours on one website</span></a>
      <a href="/services/"><strong>I have a specific problem</strong><span>Compare technical SEO, local search, Ads and other services</span></a>
    </div>
    <a class="text-link" href="{HIRE_URL}#pricing">Compare fees and hours <span aria-hidden="true">→</span></a>
  </div>
</section>

{inline_review_section(form_location="home", title="Send your website for a free SEO review", text="Three fields: your name, email and website. You get the three changes I’d make first, in writing.")}

<section class="section">
  <div class="container">
    <p class="statement">Most websites don’t have a keyword problem. They have pages that can’t prove what they claim, structures that confuse Google, and enquiries nobody can trace back to a search.</p>
  </div>
  <div class="container prose-layout">
    <div class="prose">
      <h2>SEO that connects search visibility with real enquiries</h2>
      <p>I start with a baseline, fix the foundation, then build pages that each have one clear job — with proof next to every claim. Changes ship through checked releases, so the site keeps working while it improves.</p>
      <p>You work with me directly, from the first review to the monthly report. When something works, you’ll see the date and the evidence. When something hasn’t moved yet, you’ll see that too.</p>
    </div>
    <aside class="aside-panel aside-panel--ink">
      <p class="eyebrow">What you can expect</p>
      <h3>Qualified enquiries, not vanity traffic</h3>
      {check_list([
        "A written baseline before any change",
        "One page per search intent",
        "Proof beside every claim",
        "Consent-based enquiry tracking",
        "Monthly, plain-language reporting",
      ])}
      <a class="btn btn--secondary btn--full" href="/free-seo-review/">Request a free review <span aria-hidden="true">→</span></a>
    </aside>
  </div>
  <div class="container">
    {journey_graphic()}
  </div>
</section>

<section class="section section--surface">
  <div class="container">
    {section_header("Recent work", "An MEP contractor, page\u00a01 in about three months", "One detailed case study, with dates, the method and the misses.", ("Read the case study", CASE_STUDY_URL))}
    {before_after_graphic()}
    {case_study_cards()}
  </div>
</section>

<section class="section">
  <div class="container">
    {section_header("Services", "Choose the right entry point", "Start with one focused service, or combine strategy, technical work, local search and AI search into one programme.", ("All services", "/services/"))}
    {service_cards([SERVICE_BY_SLUG[slug] for slug in service_slugs], 3)}
  </div>
</section>

<section class="section section--surface">
  <div class="container">
    {section_header("Where I work", "Six markets, each with an honest status", "Client results, past projects or home ground — every location page says which. I work remotely with businesses anywhere in India.", ("All locations", "/locations/"))}
    {location_cards(LOCATIONS, 3)}
    <p class="section-intro">Chennai, area by area: {chennai_area_links()}</p>
    <p class="section-intro">SEO company intent in Tamil Nadu, city by city: {" · ".join(f'<a href="/locations/tamil-nadu/{city["slug"]}/">{e(city_label(city))}</a>' for city in STATE_CITIES["tamil-nadu"])}</p>
  </div>
</section>

{kerala_city_section("SEO across Kerala", "Choose a city to see how its customers search and where I would start.")}

<section class="section">
  <div class="container">
    {section_header("Industries", "Strategy shaped by how customers buy", "The method is consistent; the page structure follows how your buyers research and decide.", ("All industries", "/industries/"))}
    {card_grid(industry_cards_data, 3, layout="lead")}
  </div>
</section>

<section class="section section--surface">
  <div class="container split-section">
    <div>
      {section_header("How I work", "Baseline, foundation, distinct pages, measured releases")}
      {numbered_steps(approach_steps)}
    </div>
    <aside class="aside-panel">
      <p class="eyebrow">Why work with me</p>
      <h3>Built around evidence</h3>
      {check_list(why_items)}
      <a class="btn btn--secondary btn--full" href="/about/">About {e(OWNER_NAME)} <span aria-hidden="true">→</span></a>
    </aside>
  </div>
</section>

<section class="section">
  <div class="container">
    {section_header("Questions", "Useful answers before you get in touch")}
    {faq_html(homepage_faqs)}
  </div>
</section>

<section class="section section--surface">
  <div class="container">
    {section_header("Resources", "Guides written from real work", "Practical explanations for Indian businesses evaluating SEO, city pages, pricing and consultants.", ("All resources", "/resources/"))}
    {card_grid(resource_cards_data, 3)}
  </div>
</section>

{cta_section()}
'''
    write_page(
        path="/",
        title=HOME_TITLE,
        description=HOME_DESCRIPTION,
        main=main,
        body_class="page-home",
        schema_extra=[faq_schema(homepage_faqs)],
    )


def about_page() -> None:
    principles = [
        {"title": "Baseline before change", "text": "Every engagement starts with a written record of where things stand, so results can be measured honestly."},
        {"title": "Evidence over folklore", "text": "Use data and observed behaviour, and say clearly when the evidence is incomplete."},
        {"title": "Architecture first", "text": "A clean structure makes content, city pages, internal links and reporting easier to scale."},
        {"title": "Report the misses", "text": "Show what hasn’t moved alongside what has. A results page that only shows wins means nothing."},
    ]
    models = [
        {"title": "Audit & roadmap", "text": "A focused review that ends with a prioritised, implementation-ready plan."},
        {"title": "Consulting retainer", "text": "Ongoing strategy, implementation review, releases and monthly reporting."},
        {"title": "Build project", "text": "A defined build — site structure, city pages, schema or tracking — with clear acceptance checks."},
    ]
    experience_items = "".join(
        f'''<li><span class="timeline__date">{e(item["period"])}</span><h3>{e(item["org"])}</h3><p><strong>{e(item["role"])}.</strong> {e(item["summary"])}{f' <a href="{e(item["href"])}">Read the case study</a>.' if item.get("href") else ""}</p></li>'''
        for item in EXPERIENCE
    )
    profiles_html = ""
    profiles = verified_profile_urls()
    if profiles:
        profiles_html = '<p class="profile-links">Also on: ' + profile_links_html() + "</p>"
    glance = [
        f"From {OWNER_ORIGIN}, based in {OWNER_BASE_CITY}",
        "Works remotely with businesses across India",
        "Strategy and hands-on technical delivery",
        "No ranking guarantees",
    ]
    if OWNER_LANGUAGES:
        glance.insert(2, "Works in " + ", ".join(OWNER_LANGUAGES))
    main = f'''{page_hero(
        path="/about/",
        eyebrow="About",
        title=f"{OWNER_NAME}, SEO consultant",
        lede=f"I run {SITE_NAME}: SEO strategy plus the technical work that makes it stick — site structure, structured data, enquiry tracking and careful releases. From {OWNER_ORIGIN}, based in {OWNER_BASE_CITY}, and working remotely as a [freelance SEO expert in India](/).",
        meta=[f"From {OWNER_ORIGIN} · based in {OWNER_BASE_CITY}", f"SEO since {OWNER_SEO_SINCE}", "Strategy + delivery"],
    )}

<section class="section">
  <div class="container prose-layout">
    <div class="prose">
      <p class="lead">Most SEO problems I see aren’t a missing keyword. They are sites that can’t prove what they say, page structures that compete with themselves, and enquiries nobody can trace back to a search.</p>
      <h2>One person, end to end</h2>
      <p>You work with the person doing the work. I plan the strategy, write the page briefs, implement the technical changes and report the results myself, so nothing gets lost between an account manager and a junior team.</p>
      <h2>Release discipline, borrowed from engineering</h2>
      <p>Every change I ship to a client site goes through a reviewed pull request, automated checks, a staging preview and a rollback point. It is unusual in SEO, and it is why client sites keep working while they improve quickly.</p>
      <h2>Honest about results</h2>
      <p>I show dated results with the method behind them, including the terms that haven’t reached page 1 yet. If a channel other than SEO would serve you better right now, I’ll say so.</p>
      {profiles_html}
    </div>
    <aside class="aside-panel">
      <p class="eyebrow">At a glance</p>
      <h3>{e(OWNER_NAME)}</h3>
      {check_list(glance)}
      <a class="btn btn--secondary btn--full" href="{CASE_STUDY_URL}">See recent work <span aria-hidden="true">→</span></a>
    </aside>
  </div>
</section>

<section class="section section--surface">
  <div class="container">
    {section_header("Work history", "Where I’ve worked and what I did", "Confirmed engagements only. Detailed results are on the case-study pages.")}
    <ol class="timeline">{experience_items}</ol>
  </div>
</section>

<section class="section">
  <div class="container">
    {section_header("Principles", "How the work is approached", "A few rules keep the engagement useful and the reporting credible.")}
    {card_grid(principles, 4)}
  </div>
</section>

<section class="section section--surface">
  <div class="container">
    {section_header("Engagement models", "A scope that fits your team", "The shape of the work follows your goals and your team’s capacity, not a fixed package.")}
    {card_grid(models, 3)}
  </div>
</section>

{cta_section("Have a project in mind?", "Share the current site, the goal and the constraint. I’ll come back with the most useful next step — even if it isn’t working with me.")}
'''
    write_page(
        path="/about/",
        title=f"About {OWNER_NAME} — SEO Consultant, Chennai",
        description=f"{OWNER_NAME} runs {SITE_NAME}, an SEO practice based in Chennai: strategy, technical SEO and careful releases for businesses across India.",
        main=main,
        page_type="ProfilePage",
        about_id=PERSON_ID,
    )


SERVICES_GUIDE = [
    ("I need someone to carry out SEO each month", "seo-services", "Monthly SEO", f"Agreed work and a monthly update for one website, from {SEO_STARTER_FEE} for up to {SEO_STARTER_HOURS} hours."),
    ("I am not sure what is wrong or where to start", "seo-consulting", "SEO consulting", "A written baseline and a short list of priorities, with a free review as the first step."),
    ("Pages are indexed but rankings are flat, or the site is slow", "technical-seo", "Technical SEO", "Fixes the crawl, speed and structure problems that hold good pages back."),
    ("My customers search for a city or area", "local-seo", "Local SEO", "Google Business Profile, consistent business details and useful city pages."),
    ("I want to appear in AI answers and summaries", "ai-search-optimization", "AI search optimisation", "Answer-first pages, consistent facts and open crawler access. No mention can be guaranteed."),
    ("I publish content but without a plan", "content-strategy", "Content strategy", "Maps each search intent to one page with a clear job."),
    ("I cannot tell what is working", "analytics-reporting", "Analytics and reporting", "Measurement you can trust and plain, dated monthly reports."),
    ("I need enquiries now while organic builds", "google-ads-management", "Google Ads management", "Search campaigns tied to a clear offer and reliable conversion tracking."),
    ("My site is new, slow to change or hard to use", "website-design", "Website design", "A fast, clear site built so search and enquiries work from day one."),
]


def services_guide_table() -> str:
    rows = "".join(
        f'<tr><td><strong>{e(situation)}</strong></td><td data-label="Start with"><a href="/services/{slug}/">{e(name)}</a></td><td data-label="What it does">{e(why)}</td></tr>'
        for situation, slug, name, why in SERVICES_GUIDE
    )
    return f'''<div class="table-wrap">
  <table class="data-table data-table--stack">
    <caption class="visually-hidden">Which service fits which situation</caption>
    <thead><tr><th scope="col">If this sounds like you</th><th scope="col">Start with</th><th scope="col">What it does</th></tr></thead>
    <tbody>{rows}</tbody>
  </table>
</div>'''


def services_hub() -> None:
    main = f'''{page_hero(
        path="/services/",
        eyebrow="Services",
        title="SEO services that connect strategy and delivery",
        lede="Use one focused service, or combine consulting, technical SEO, local search, AI search, content and measurement into a single programme.",
        meta=[f"{len(SERVICES)} focused services", "Strategy + implementation", "Fixed hours, agreed scope"],
    )}

<section class="section">
  <div class="container">
    {section_header("Which service fits?", "Start from your situation", "Match what you are seeing to the service that usually addresses it. If two apply, start with the first and add the second later.")}
    {services_guide_table()}
    <p class="prose">Explore <a href="/industries/">work by industry</a>, check <a href="/locations/">service areas</a> or <a href="{HIRE_URL}#pricing">compare monthly fees</a>.</p>
  </div>
</section>

<section class="section section--surface">
  <div class="container">
    {section_header("Explore services", "Choose the work you need now", "Each page explains what is covered, who it suits, deliverables, process and common questions.")}
    {service_cards(SERVICES, 3)}
  </div>
</section>

<section class="section section--surface">
  <div class="container split-section">
    <div>
      {section_header("How services connect", "Avoid isolated fixes", "A technical issue, a content gap and a weak enquiry path often share one root cause. The services are designed to combine without competing priorities.")}
      {numbered_steps([
        ("Establish the foundation", "Technical SEO and analytics define what can be trusted and measured."),
        ("Clarify demand", "Content strategy and keyword-to-URL mapping give each page a distinct job."),
        ("Capture intent", "Local SEO, AI search and Google Ads connect the offer to the moment of action."),
        ("Keep it accountable", "Consulting and reporting turn activity into a maintained roadmap."),
      ])}
    </div>
    <aside class="aside-panel">
      <p class="eyebrow">Not sure where to start?</p>
      <h3>Start with a free review</h3>
      <p>A short written review is usually enough to tell whether you need an audit, a strategy, hands-on delivery or something else entirely.</p>
      <a class="btn btn--primary" href="/free-seo-review/">Get a free SEO review <span aria-hidden="true">→</span></a>
    </aside>
  </div>
</section>

{cta_section()}
'''
    write_page(
        path="/services/",
        title="SEO Services: Consulting, Technical, Local & AI Search",
        description="SEO services from a senior consultant: consulting, technical, local and AI search, content strategy, reporting, Google Ads and website builds.",
        main=main,
        page_type="CollectionPage",
    )


def md_links(text: str) -> str:
    """Escape text, then turn [label](/path/) into an internal link.

    [label](https://...) becomes a link to an outside source. Use it only for
    the document a statement rests on (Google, OpenAI or Perplexity
    documentation, a named study), never for a list of links.
    """
    import re as _re
    return _re.sub(r'\[([^\]]+)\]\(((?:/|https://)[^)\s]+)\)', r'<a href="\2">\1</a>', e(text))


SEO_PRICED_SERVICES = {"seo-services", "seo-consulting", "local-seo", "technical-seo", "content-strategy", "ai-search-optimization"}
UNPRICED_SERVICES = {"website-design", "analytics-reporting"}
SERVICE_FORM_TEXT = {
    "seo-consulting": ("Want an independent view of your site?", "Send your website and goal. The free review tells you the three changes I’d make first and whether consulting is the right place to start."),
    "local-seo": ("Want more calls from Google Maps and local searches?", "Send your website and the areas you serve. The free review names the three local changes I’d make first."),
    "technical-seo": ("Think a technical fault is holding your site back?", "Send your website. The free review points to the three technical issues I’d check first, in writing."),
    "content-strategy": ("Not sure what to publish next?", "Send your website and what you sell. The free review names the three pages or topics I’d put first."),
    "ai-search-optimization": ("Want to be found in AI answers as well as Google?", "Send your website. The free review tells you the three changes I’d make first so search and AI tools can read and trust your pages."),
    "analytics-reporting": ("Can’t tell which pages bring enquiries?", "Send your website. The free review tells you what I’d measure first and what your current setup cannot show."),
    "website-design": ("Is your website losing visitors before they enquire?", "Send your website. The free review lists the three page changes I’d make first for more enquiries."),
    "seo-services": ("Want to know where to start?", "Send your website and goal. The free review tells you the three changes I’d make first."),
    "google-ads-management": ("Want your ad account reviewed?", "Send your website and the keywords you pay for. The free review tells you the three changes I’d make first."),
}


def unpriced_service_note(name: str) -> str:
    """Honest pricing block for services that have no published fee yet; no invented figure."""
    return f'''<section class="section section--surface" id="pricing">
  <div class="container">
    {section_header("Pricing", f"How {name.lower()} is priced", "This service has no published monthly plan yet, so I quote it in writing after the free review.")}
    <div class="prose">
      <p>You get a written scope and one price before any work starts, so there is nothing to discover later. If the work is mainly search, the published <a href="/services/seo-services/#pricing">SEO plans</a> start at {SEO_STARTER_FEE} a month. Rankings, leads and results are not guaranteed.</p>
      <p><a class="text-link" href="/contact/">Ask for a written quote <span aria-hidden="true">→</span></a></p>
    </div>
  </div>
</section>'''


def service_form(service: dict) -> str:
    title, text = SERVICE_FORM_TEXT[service["slug"]]
    return inline_review_section(form_location=f'service-{service["slug"]}', title=title, text=text)


def service_guide_cards(slug: str) -> list[dict]:
    """Guide cards, then sector-page cards, in the order listed in SERVICE_GUIDES."""
    cards = [
        {
            "tag": "Guide",
            "title": RESOURCE_BY_SLUG[guide]["name"],
            "text": RESOURCE_BY_SLUG[guide]["short"],
            "href": f"/resources/{guide}/",
            "link_label": "Read guide",
        }
        for guide in SERVICE_GUIDES[slug]["guides"]
    ]
    for sector in SERVICE_GUIDES[slug]["sectors"]:
        niche = NICHE_BY_SLUG.get(sector)
        page = niche or INDUSTRY_BY_SLUG[sector]
        cards.append(
            {
                "tag": "Sector",
                "title": niche["crumb"] if niche else page["name"],
                "text": page["short"],
                "href": f"/industries/{sector}/",
                "link_label": "See the sector page",
            }
        )
    return cards


def service_page(service: dict) -> None:
    path = f'/services/{service["slug"]}/'
    related = [SERVICE_BY_SLUG[slug] for slug in SERVICE_RELATED.get(service["slug"], [])] or [
        item for item in SERVICES if item["slug"] != service["slug"]
    ][:3]
    headings = SERVICE_HEADINGS.get(service["slug"], {})
    extra_html = ""
    if service.get("sections"):
        extra_blocks = "".join(
            f"<h2>{e(heading)}</h2>" + "".join(f"<p>{md_links(p)}</p>" for p in paras)
            for heading, paras in service["sections"]
        )
        extra_html = (
            '<section class="section section--surface"><div class="container"><div class="prose">'
            + extra_blocks
            + "</div></div></section>"
        )
    included_cards = [{"title": title, "text": text} for title, text in service["included"]]
    related_cards = [
        {
            "title": item["name"],
            "text": item["short"],
            "href": f'/services/{item["slug"]}/',
            "link_label": "View service",
        }
        for item in related
    ]
    service_schema = {
        "@type": "Service",
        "@id": BASE_URL + path + "#service",
        "name": service_label(service),
        "serviceType": service_label(service),
        "description": service["description"],
        "provider": {"@id": BUSINESS_ID},
        "areaServed": {"@type": "Country", "name": "India"},
        "url": BASE_URL + path,
    }
    if service["slug"] in {"seo-services", "google-ads-management"}:
        service_schema["offers"] = monthly_offers("seo" if service["slug"] == "seo-services" else "ads")
    proof_html = ""
    if service["slug"] in SERVICE_PROOF:
        proof_html = f'''<section class="section">
  <div class="container split-section">
    <div>
      {section_header("Evidence", headings.get("evidence", "This service in real work"), SERVICE_PROOF[service["slug"]], ("Read the case study", CASE_STUDY_URL))}
    </div>
    <aside class="aside-panel">
      <p class="eyebrow">Client results · {e(RESULTS_DATE)}</p>
      <h3>MEP contractor, Google India</h3>
      {check_list([f'#{row["position"]} — {row["term"]}, {row["city"]}' for row in CLIENT_RANKINGS[:3]])}
      <a class="btn btn--secondary btn--full" href="{CASE_STUDY_URL}">See the method <span aria-hidden="true">→</span></a>
    </aside>
  </div>
</section>'''
    aside = f'''<p class="eyebrow">Best for</p>
<p>{e(service["audience"])}</p>
<a class="btn btn--primary btn--full" href="/free-seo-review/">Get a free SEO review <span aria-hidden="true">→</span></a>'''
    pricing = (
        pricing_section("seo") if service["slug"] in SEO_PRICED_SERVICES
        else pricing_section("ads") if service["slug"] == "google-ads-management"
        else unpriced_service_note(service["name"]) if service["slug"] in UNPRICED_SERVICES
        else ""
    )
    kerala_guides = {
        "local-seo": ("Local SEO across Kerala", "Find guidance on local searches and the areas customers look for in each city."),
        "seo-consulting": ("SEO consulting across Kerala", "See how I would prioritise SEO for a business in your city."),
    }
    kerala_html = kerala_city_section(*kerala_guides[service["slug"]]) if service["slug"] in kerala_guides else ""
    chennai_html = ""
    if service["slug"] in {"local-seo", "seo-services"}:
        kerala_line = (
            '<p>Outside Chennai, see <a class="text-link" href="/locations/kerala/">SEO in Kerala</a> '
            'and <a class="text-link" href="/locations/tamil-nadu/">SEO in Tamil Nadu</a>.</p>'
            if service["slug"] == "seo-services" else ""
        )
        chennai_html = f'''<section class="section">
  <div class="container">
    {section_header("Chennai", f'{service["name"]} in Chennai, area by area', "I’m based in south Chennai. Each area page covers who buys there, how they search and where I’d start.", ("SEO in Chennai", "/locations/chennai/"))}
    <p class="section-intro">{chennai_area_links()}</p>
    {kerala_line}
  </div>
</section>'''
    related_resources_html = ""
    if service["slug"] == "seo-consulting":
        guide_cards = [
            {
                "tag": "Buyer guide",
                "title": "How to Choose an SEO Consultant in India",
                "text": "Compare goals, evidence, process, reporting and working fit before you commit.",
                "href": "/resources/choose-seo-consultant-india/",
                "link_label": "Read the guide",
            },
            {
                "tag": "Buyer guide",
                "title": "SEO Consultant vs SEO Agency in India",
                "text": "Understand the differences in accountability, delivery capacity and scope.",
                "href": "/resources/seo-consultant-vs-agency-india/",
                "link_label": "Compare the options",
            },
            {
                "tag": "Next step",
                "title": "Hire a freelance SEO consultant",
                "text": "How hiring me works: published fees, a free written review and a written scope before work starts.",
                "href": HIRE_URL,
                "link_label": "See how hiring works",
            },
        ]
        related_resources_html = f'''<section class="section section--surface">
  <div class="container">
    <div class="section-head">
      <div>
        <p class="eyebrow">Helpful next steps</p>
        <h2>Compare your options</h2>
        <p class="section-intro">Use these guides to assess fit and decide what kind of SEO support your business needs.</p>
      </div>
    </div>
    {card_grid(guide_cards, 3)}
    {niche_cards_block([n["slug"] for n in NICHES], title="SEO for clinics, Ayurveda centres and builders", text="Sector pages for Kerala clinics, Kerala Ayurveda centres and Chennai builders and interior designers.")}
  </div>
</section>'''
    elif service["slug"] in SERVICE_GUIDES:
        guides = SERVICE_GUIDES[service["slug"]]
        related_resources_html = f'''<section class="section">
  <div class="container">
    {section_header("Guides", guides["title"], guides.get("text", ""), ("All resources", "/resources/"))}
    {card_grid(service_guide_cards(service["slug"]))}
  </div>
</section>'''
    main = f'''{page_hero(
        path=path,
        eyebrow="Service",
        title=service.get("page_heading", service["name"]),
        lede=service["intro"],
        meta=SERVICE_HERO_LABELS.get(service["slug"], ["Focused scope", "Practical deliverables", "Clear handover"]),
        aside=aside,
    )}

<section class="section section--tight">
  <div class="container">
    {answer_block(SERVICE_ANSWERS[service["slug"]])}
  </div>
</section>

<section class="section">
  <div class="container">
    {section_header("What is covered", headings.get("covered", "Practical work, clearly scoped"), service["description"])}
    {card_grid(included_cards, 3)}
  </div>
</section>

{extra_html}
{proof_html}

{pricing}
{related_resources_html}{kerala_html}{chennai_html}

<section class="section section--surface">
  <div class="container split-section split-section--reverse">
    <aside class="aside-panel">
      <p class="eyebrow">Deliverables</p>
      <h3>What you keep</h3>
      {check_list(service["deliverables"])}
    </aside>
    <div>
      {section_header("Process", headings.get("process", "A straightforward sequence"), "The exact scope is agreed before work begins, but the shape stays consistent.")}
      {numbered_steps(service["process"])}
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    {section_header("Common questions", headings.get("faq", "Useful detail before you get in touch"))}
    {faq_html(service["faq"])}
  </div>
</section>

<section class="section section--surface">
  <div class="container">
    {section_header("Related services", headings.get("related", "Work that often connects"), "Combine only what supports the current goal.", ("All services", "/services/"))}
    {card_grid(related_cards, 3)}
  </div>
</section>

{service_form(service)}
'''
    write_page(
        path=path,
        title=SERVICE_SEO_TITLES[service["slug"]],
        description=SERVICE_META_DESCRIPTIONS.get(service["slug"], service["description"]),
        main=main,
        schema_extra=[service_schema, faq_schema(service["faq"])],
    )


def industries_hub() -> None:
    cards = [
        {
            "tag": "Proven" if item.get("proof") else "",
            "title": item["name"],
            "text": item["short"],
            "href": f'/industries/{item["slug"]}/',
            "link_label": "View approach",
            "image": True,
        }
        for item in INDUSTRIES
    ]
    main = f'''{page_hero(
        path="/industries/",
        eyebrow="Industries",
        title="SEO shaped by how your customers buy",
        lede="Different business models create different search problems. These pages explain the common constraints and how the work is structured around them.",
        meta=["Contractors", "B2B & SaaS", "Professional services", "Ecommerce", "Multi-location", "Clinics", "Ayurveda", "Builders"],
    )}

<section class="section">
  <div class="container">
    {section_header("Explore industries", "A starting point, not a template", "“Proven” marks the sector with a published case study. The others share the same method.")}
    {card_grid(cards, 3, layout="lead")}
    {niche_cards_block([n["slug"] for n in NICHES], title="Kerala and Chennai sector pages", text="Pages for sectors where local search decides who gets the patient, the guest or the buyer.")}
  </div>
</section>

<section class="section section--surface">
  <div class="container">
    {section_header("Shared foundation", "What every industry engagement starts with")}
    {check_list([
      "A clear commercial outcome and a realistic time horizon",
      "One primary URL for each priority search intent",
      "Technical foundations that support the content",
      "Enquiry tracking the whole team can trust",
      "A page structure that can grow without overlap",
    ])}
  </div>
</section>

{cta_section("Need an industry-specific view?", "Tell me the business model and the current bottleneck. I’ll suggest the most useful starting point.")}
'''
    write_page(
        path="/industries/",
        title="SEO by Industry: Contractors, B2B, Ecommerce & Services",
        description="SEO approaches for contractors, B2B and SaaS, professional services, ecommerce, multi-location businesses, Kerala clinics and Ayurveda centres, and Chennai builders.",
        main=main,
        page_type="CollectionPage",
    )


def seo_guidance(guide: dict) -> str:
    sections = "".join(
        f"<h2>{e(title)}</h2>"
        + "".join(f"<p>{e(paragraph)}</p>" for paragraph in paragraphs)
        for title, paragraphs in guide["sections"]
    )
    return f'''<section class="section">
  <div class="container narrow prose">
    {sections}
  </div>
</section>

<section class="section section--surface">
  <div class="container narrow">
    <h2>{e(guide["plan_title"])}</h2>
    {numbered_steps(guide["plan"])}
  </div>
</section>

<section class="section">
  <div class="container narrow">
    <h2>Common questions</h2>
    {faq_html(guide["faqs"])}
  </div>
</section>'''


INDUSTRY_PROOF_NOTE = {
    "b2b-saas": "I have no published SaaS client result yet. The only dated proof on this site is an MEP contractor, which shows the method, not a promise for software companies.",
    "professional-services": "I have no published result for a law, accounting or consulting firm yet. The dated client proof on this site is an MEP contractor; treat it as evidence of method only.",
    "ecommerce": "I have no published ecommerce store result yet. The dated client proof on this site is an MEP contractor, so I do not claim sales or revenue lift for shops.",
    "local-multi-location": "I have no published multi-branch result yet. The dated client proof on this site is a multi-city MEP contractor; it shows the method, not a result for your branches.",
}


def industry_closing(industry: dict) -> str:
    note = INDUSTRY_PROOF_NOTE.get(industry["slug"])
    proof = ""
    if note:
        proof = f'''<section class="section section--tight">
  <div class="container narrow prose">
    <h2>What proof exists today</h2>
    <p>{e(note)} <a href="{CASE_STUDY_URL}">Read the dated case study</a>. Rankings and leads are not guaranteed.</p>
  </div>
</section>

'''
    pricing = location_pricing() + "\n\n" if industry["slug"] in INDUSTRY_PROOF_NOTE else ""
    form = inline_review_section(
        form_location=f'industry-{industry["slug"]}',
        title=f'Send your {industry["name"].lower()} website',
        text="Three fields: your name, email and website. You get the three changes I’d make first, in writing.",
    )
    return proof + pricing + form


def industry_page(industry: dict) -> None:
    path = f'/industries/{industry["slug"]}/'
    approach_cards = [
        {"tag": f"{index:02d}", "title": title, "text": text}
        for index, (title, text) in enumerate(industry["approach"], start=1)
    ]
    service_links = [
        {
            "title": SERVICE_BY_SLUG[slug]["name"],
            "text": SERVICE_BY_SLUG[slug]["short"],
            "href": f"/services/{slug}/",
            "link_label": "View service",
        }
        for slug in industry["services"]
    ]
    flagship = industry.get("flagship")
    guide = INDUSTRY_GUIDES.get(industry["slug"])
    proof_html = ""
    if industry.get("proof") and flagship:
        proof_html = f'''<section class="section section--surface">
  <div class="container split-section">
    <div>
      {section_header("Evidence", "Results for an MEP contractor", "Google India results for Mindtech Solutions, with the exact searches and observation dates.", ("Read the case study", CASE_STUDY_URL))}
      {rankings_table(CLIENT_RANKINGS, f"Client pages, Google India, recorded {RESULTS_DATE}.")}
    </div>
    <aside class="aside-panel">
      <p class="eyebrow">Google AI Overview · {e(AI_CITATION_DATE)}</p>
      <h3>Cited for “MEP contractors in India”</h3>
      <p>Google’s AI Overview listed the client beside four national MEP contractors, with a link to its website.</p>
      <p class="eyebrow">Outside page one on {e(RESULTS_DATE)}</p>
      {dash_list(CLIENT_NOT_YET)}
    </aside>
  </div>
</section>'''
    elif industry.get("proof"):
        proof_html = f'''<section class="section section--surface">
  <div class="container">
    {section_header("Evidence", "This approach in real work", "A multi-city MEP contractor, from brand-only visibility to page 1 — with dates and the misses.", ("Read the case study", CASE_STUDY_URL))}
    {case_study_cards()}
  </div>
</section>'''
    hero_meta = (flagship or {}).get("hero_meta") or (
        ["Context-led strategy", "No generic template"] + (["Published case study"] if industry.get("proof") else [])
    )
    constraints_lead = "" if flagship else f'<div class="prose"><p class="lead">{e(industry["intro"])}</p></div>'
    constraints_html = f'''<section class="section{" section--surface" if flagship else ""}">
  <div class="container split-section">
    <div>
      {section_header("Common constraints", "What usually gets in the way", flagship["constraints_intro"] if flagship else industry["description"])}
      {constraints_lead}
    </div>
    <aside class="aside-panel">
      <p class="eyebrow">Watch for</p>
      <h3>Common search friction</h3>
      {dash_list(industry["challenges"])}
    </aside>
  </div>
</section>'''
    services_html = f'''<section class="section{"" if flagship else " section--surface"}">
  <div class="container">
    {section_header("Useful starting points", "Services that often fit", "Common combinations, not fixed bundles.", ("All services", "/services/"))}
    {card_grid(service_links, 3)}
  </div>
</section>'''
    schema_extra = None
    if flagship:
        buyer_rows = "".join(
            f'<tr><td><strong>{e(who)}</strong></td><td data-label="Searches for">{e(searches)}</td><td data-label="Checks before calling">{e(checks)}</td></tr>'
            for who, searches, checks in flagship["buyers"]
        )
        work_cards = [{"title": title, "text": text} for title, text in flagship["work"]]
        cta_title, cta_text = flagship["cta"]
        body = f'''<section class="section section--tight">
  <div class="container">
    {answer_block(flagship["answer"])}
    <div class="prose"><p>On 30 November 2026, Mindtech’s Bengaluru MEP page appeared first for “MEP contractors in Bangalore”. Its fire protection page appeared third for “fire fighting contractors in Bangalore”. <a href="{CASE_STUDY_URL}#bangalore-trade-searches">See the pages and how the rankings were checked</a>.</p>
    <p>Send your website, the trade you want enquiries for and the cities you serve. I’ll send a free written review with the first three changes I’d make.</p>
    <p><a href="/free-seo-review/">Request a contractor website review →</a></p></div>
  </div>
</section>

{proof_html}

<section class="section">
  <div class="container">
    {section_header("Your buyers", "Who searches for a contractor, and what they check", "Buyers shortlist by service and city, then look for proof before they call.")}
    <div class="table-wrap">
      <table class="data-table data-table--stack">
        <caption class="visually-hidden">Who searches for a contractor, what they search for and what they check</caption>
        <thead><tr><th scope="col">Buyer</th><th scope="col">Searches for</th><th scope="col">Checks before calling</th></tr></thead>
        <tbody>{buyer_rows}</tbody>
      </table>
    </div>
  </div>
</section>

{constraints_html}

<section class="section">
  <div class="container">
    {section_header("What you get", "What the work includes", "The building blocks behind the case-study results, applied to your services and cities.")}
    {card_grid(work_cards, 3)}
  </div>
</section>

<section class="section section--surface">
  <div class="container split-section">
    <div>
      {section_header("Fit", "Who this works for", "An honest check before you spend time on a call.")}
      {check_list(flagship["fit"])}
    </div>
    <aside class="aside-panel">
      <p class="eyebrow">Not a fit yet</p>
      <h3>When something else should come first</h3>
      {dash_list(flagship["not_fit"])}
    </aside>
  </div>
</section>

{location_pricing().replace('class="section section--surface"', 'class="section"', 1)}

<section class="section section--surface">
  <div class="container">
    {section_header("FAQs", "Questions contractors ask")}
    {faq_html(flagship["faqs"])}
  </div>
</section>

{services_html}

{inline_review_section(form_location="industry-construction-mep-contractors", title=cta_title, text=cta_text)}'''
        schema_extra = [
            {
                "@type": "Service",
                "@id": BASE_URL + path + "#service",
                "name": INDUSTRY_H1[industry["slug"]],
                "serviceType": "Search engine optimization",
                "description": flagship["meta_description"],
                "provider": {"@id": BUSINESS_ID},
                "areaServed": {"@type": "Country", "name": "India"},
                "audience": {
                    "@type": "BusinessAudience",
                    "audienceType": "Construction, MEP, HVAC, fire protection, electrical and fit-out contractors",
                },
                "url": BASE_URL + path,
            },
            faq_schema(flagship["faqs"]),
        ]
    elif guide:
        body = f'''{seo_guidance(guide)}

{services_html}

<section class="section section--tight">
  <div class="container narrow prose">
    <p>Working with customers in Kerala? See <a href="/locations/kerala/">how I approach SEO across Kerala</a> and find the guide for your city.</p>
  </div>
</section>

{industry_closing(industry)}'''
        schema_extra = [faq_schema(guide["faqs"])]
    else:
        body = f'''{constraints_html}

{proof_html}

<section class="section">
  <div class="container">
    {section_header("Approach", "How the work is structured", "A practical sequence that keeps pages, content and measurement aligned.")}
    {card_grid(approach_cards, 3)}
  </div>
</section>

{services_html}

{industry_closing(industry)}'''
    main = f'''{page_hero(
        path=path,
        eyebrow="Industry",
        title=INDUSTRY_H1[industry["slug"]],
        lede=industry["intro"],
        meta=hero_meta,
    )}

{body}
'''
    write_page(
        path=path,
        title=INDUSTRY_SEO_TITLES[industry["slug"]],
        description=(flagship or {}).get("meta_description", industry["description"]),
        main=main,
        schema_extra=schema_extra,
    )


def locations_item_list() -> dict:
    """Every location page, in hierarchy order, for search engines and AI systems."""
    entries = [(f'SEO expert in {item["name"]}', f'/locations/{item["slug"]}/') for item in LOCATIONS]
    chennai_at = next(i for i, item in enumerate(LOCATIONS) if item["slug"] == "chennai") + 1
    entries[chennai_at:chennai_at] = [(f'SEO expert in {TAMBARAM["name"]}', TAMBARAM_PATH)] + [
        (f'SEO expert in {area["name"]}, Chennai', chennai_area_path(area["slug"])) for area in CHENNAI_AREAS
    ]
    entries += [
        (f"SEO expert in {city_label(city)}", f'/locations/{state_slug}/{city["slug"]}/')
        for state_slug, cities in STATE_CITIES.items()
        for city in cities
    ]
    return {
        "@type": "ItemList",
        "@id": BASE_URL + "/locations/#list",
        "name": "Location pages",
        "itemListElement": [
            {"@type": "ListItem", "position": index, "name": name, "url": BASE_URL + href}
            for index, (name, href) in enumerate(entries, start=1)
        ],
    }


def locations_hub() -> None:
    main = f'''{page_hero(
        path="/locations/",
        eyebrow="Locations",
        title="Where I work — and what I’ve done there",
        lede="I’m a [freelance SEO expert in India](/), based in Chennai. Pick your market to see what businesses there need from search, how I’d start, and the results I can show.",
        meta=["Based in Chennai", "Remote across India", "Dated, verifiable results"],
    )}

<section class="section">
  <div class="container">
    {section_header("Markets", "Markets I work in", "Local context, the work done there and how to get started.", ("Local SEO service", "/services/local-seo/"))}
    {location_cards(LOCATIONS, 3)}
    <p class="section-intro">Chennai, area by area: {chennai_area_links()}</p>
  </div>
</section>

<section class="section">
  <div class="container">
    {section_header("Kerala", "Kerala, city by city", "Eight Kerala cities, each with its main industries, how its customers search and how I would start.", ("Kerala overview", "/locations/kerala/"))}
    {state_city_cards("kerala", KERALA_CITIES, 4)}
  </div>
</section>

<section class="section section--surface">
  <div class="container">
    {section_header("Tamil Nadu", "Tamil Nadu, city by city", "Coimbatore, Trichy, Madurai and Salem, each with its main industries, how its customers search and how I would start.", ("Tamil Nadu overview", "/locations/tamil-nadu/"))}
    {state_city_cards("tamil-nadu", STATE_CITIES["tamil-nadu"], 3)}
  </div>
</section>

<section class="section">
  <div class="container prose-layout">
    <div class="prose">
      <p class="lead">Wherever you are in India, you work with me directly: one specialist from the first audit to the monthly report.</p>
      <h2>How working together goes</h2>
      <p>We start with a written baseline of where your site stands, which searches bring enquiries today and which could. Then we agree a short list of changes, ship them carefully and report what moved, in plain language, every month.</p>
      <h2>Results you can check</h2>
      <p>Bengaluru and Delhi NCR show client results with dates and the pages that ranked. Hyderabad shows a past project. Where I don’t have a published local result yet, the page says so, and it will be updated when that changes.</p>
      <p><a href="/case-studies/">See the case study →</a></p>
    </div>
    <aside class="aside-panel">
      <p class="eyebrow">What you get</p>
      <h3>One specialist, start to finish</h3>
      {check_list([
        "A written baseline before any change",
        "Calls in English or Malayalam",
        "In-person meetings in Chennai",
        "Reporting tied to enquiries",
        "No ranking guarantees",
      ])}
    </aside>
  </div>
</section>

{cta_section("Want more enquiries from your area?", "Send your website and the places you serve. You’ll get the three changes I’d make first.")}
'''
    write_page(
        path="/locations/",
        title="Where I Work: SEO Consulting by City | Sreejith Digital",
        description="SEO pages for India by state and city: Chennai, Bengaluru, Delhi NCR, Hyderabad, Kerala, Tamil Nadu and eleven city guides with an honest status.",
        main=main,
        page_type="CollectionPage",
        schema_extra=[locations_item_list()],
    )


def kerala_quick_facts() -> str:
    """Plain facts about the consultant, for readers and for AI answers (all owner-confirmed site facts)."""
    facts = [
        ("Who", f"{OWNER_NAME}, independent SEO consultant (not an agency)"),
        ("From", f'{OWNER_ORIGIN}; <a href="/locations/kerala/thrissur/">Thrissur page</a>'),
        ("Based in", f"{OWNER_BASE_CITY}; works with Kerala businesses remotely"),
        ("Languages", ", ".join(OWNER_LANGUAGES)),
        ("Working in SEO since", str(OWNER_SEO_SINCE)),
        ("Fees", f"{SEO_HOURLY_FEE} per hour, or from {SEO_STARTER_FEE} a month for up to {SEO_STARTER_HOURS} hours"),
        ("Proof", f'<a href="{CASE_STUDY_URL}">MEP contractor case study</a>, #1 on Google India in Bengaluru ({e(RESULTS_DATE)}); no published Kerala result yet'),
        *([("Profile", profile_links_html())] if verified_profile_urls() else []),
        ("Kerala cities", '<a href="/locations/kerala/thrissur/">Thrissur</a>, <a href="/locations/kerala/kochi/">Kochi</a>, <a href="/locations/kerala/calicut/">Calicut</a>, <a href="/locations/kerala/trivandrum/">Trivandrum</a> and four more below'),
    ]
    rows = "".join(
        f"<div><dt>{e(label)}</dt><dd>{value if '<a ' in value else e(value)}</dd></div>" for label, value in facts
    )
    return f'''<div class="quick-facts">
      <h2 class="quick-facts__title">Freelance SEO consultant in Kerala: quick facts</h2>
      <dl>{rows}</dl>
    </div>'''


def location_page(location: dict) -> None:
    path = f'/locations/{location["slug"]}/'
    kerala_review = location["slug"] == "kerala"
    results = [row for row in CLIENT_RANKINGS if location.get("results_city") and row["city"] == location["results_city"]]
    service_schema = {
        "@type": "Service",
        "@id": BASE_URL + path + "#service",
        "name": f'SEO consulting for {location["name"]}',
        "serviceType": "SEO consulting",
        "description": location["description"],
        "provider": {"@id": BUSINESS_ID},
        "areaServed": LOCATION_PLACES[location["slug"]],
        "url": BASE_URL + path,
    }
    if results:
        status_panel = f'''<p class="eyebrow">Client results · {e(RESULTS_DATE)}</p>
<h3>Google India positions</h3>
{check_list([f'#{row["position"]} — {row["term"]}' for row in results])}
<a class="btn btn--secondary btn--full" href="{CASE_STUDY_URL}">See how <span aria-hidden="true">→</span></a>'''
    else:
        status_panel = f'''<p class="eyebrow">Status</p>
<h3>{e(LOCATION_STATUS_NOTE[location["status_key"]])}</h3>
{check_list(location["engage"])}
<a class="btn btn--secondary btn--full" href="{CASE_STUDY_URL}">See the method in action <span aria-hidden="true">→</span></a>'''
    cities_html = ""
    if location["slug"] == "kerala":
        cities_html = f'''<section class="section section--surface">
  <div class="container">
    {section_header("Across the state", "Freelance SEO in each Kerala city", "Eight cities, each with its main industries, how its customers search and how I would start.")}
    {state_city_cards("kerala", KERALA_CITIES, 4)}
    <p class="table-note">Hiring in Calicut and want SEO, Google Ads and the website handled by one person? See <a href="/locations/kerala/calicut/digital-marketer/">digital marketer in Calicut</a>. In Kochi, see <a href="/locations/kerala/kochi/digital-marketer/">freelance digital marketer in Kochi</a>.</p>
    {niche_cards_block(["dental-clinics-kerala", "ayurveda-centres-kerala"], title="SEO for Kerala clinics and Ayurveda centres", text="Two sectors where Kerala patients and guests search hard before they choose.")}
  </div>
</section>'''
    elif location["slug"] == "tamil-nadu":
        cities_html = f'''<section class="section section--surface">
  <div class="container">
    {section_header("Across the state", "SEO services in Tamil Nadu cities", "Coimbatore, Trichy, Madurai and Salem, each with its main industries, how its customers search and how I would start.")}
    {state_city_cards("tamil-nadu", STATE_CITIES["tamil-nadu"], 3)}
    <div class="prose"><p><a class="text-link" href="/locations/chennai/">SEO in Chennai, where I’m based <span aria-hidden="true">→</span></a></p></div>
    <p class="section-intro">Chennai, area by area: {chennai_area_links()}</p>
  </div>
</section>'''
    elif location["slug"] == "chennai":
        cities_html = f'''<section class="section">
  <div class="container">
    {section_header("Home area", "Freelance SEO expert in Tambaram", "I live in Perungalathur, inside Tambaram City Municipal Corporation. Businesses in Tambaram, Chromepet, Pallavaram and Selaiyur can meet me in person when a project needs it.", ("SEO in Tambaram", TAMBARAM_PATH))}
    <div class="niche-links">
    {section_header("By area", "SEO across Chennai", "Five more areas where the customers, and the way they search, are different enough to need their own plan.")}
    {chennai_area_cards()}
    </div>
    {niche_cards_block(["builders-interior-designers-chennai"], title="SEO for Chennai builders and interior designers", text="Project, locality and portfolio pages for south Chennai and GST Road, tracked beside your ads.")}
  </div>
</section>'''
    results_html = ""
    if results:
        results_html = rankings_table(results, f"Client pages, Google India, recorded {RESULTS_DATE}.")
    work_first = f"<p>{e(location['work'][0])}</p>"
    work_rest = "".join(f"<p>{e(paragraph)}</p>" for paragraph in location["work"][1:])
    context_paragraphs = "".join(f"<p>{e(paragraph)}</p>" for paragraph in location["context"])
    other_locations = [item for item in LOCATIONS if item["slug"] != location["slug"]]
    related_cards = [
        {"title": SERVICE_BY_SLUG[slug]["name"], "text": SERVICE_BY_SLUG[slug]["short"], "href": f"/services/{slug}/", "link_label": "View service"}
        for slug in location["services"]
    ] + [
        {"title": INDUSTRY_BY_SLUG[slug]["name"], "text": INDUSTRY_BY_SLUG[slug]["short"], "href": f"/industries/{slug}/", "link_label": "View approach"}
        for slug in location["industries"][:1]
    ]
    offer_panel = ""
    work_layout = " split-section split-section--reverse"
    review_panel = f'''
    <aside class="aside-panel">
      <p class="eyebrow">{e(location["engage_heading"])}</p>
      <h3>How it works</h3>
      {check_list(location["engage"])}
      <a class="btn btn--primary btn--full" href="/free-seo-review/">Get a free SEO review <span aria-hidden="true">→</span></a>
    </aside>'''
    if location["slug"] == "kerala":
        offer_panel = f'''<h2>Freelance SEO for small businesses</h2>
<p>Get help with a specific issue at {SEO_HOURLY_FEE} per hour, or ongoing support for one website from {SEO_STARTER_FEE} per month for up to {SEO_STARTER_HOURS} hours.</p>
<p>Send your website and goal for a free written review with the three changes I’d make first.</p>
<p><a class="text-link" href="/services/seo-consulting/#pricing">See SEO consulting plans <span aria-hidden="true">→</span></a></p>
<p><a class="text-link" href="/resources/seo-cost-kerala/">Compare my fees with 35 Kerala providers <span aria-hidden="true">→</span></a></p>
<p><a class="text-link" href="/resources/choose-seo-expert-kerala/">How to choose an SEO expert in Kerala <span aria-hidden="true">→</span></a></p>'''
        review_panel = ""
        work_layout = ""
    answer_section = ""
    top_form = ""
    bottom_form = inline_review_section(form_location=f'location-{location["slug"]}', title=f'Growing in {location["name"]}? Send your website', text="Tell me the cities you serve. You’ll get the three changes I’d make first, in writing.")
    if kerala_review:
        answer_section = f'''<section class="section section--tight">
  <div class="container">
    {answer_block(KERALA_HUB_ANSWER)}
    {kerala_quick_facts()}
  </div>
</section>'''
        top_form = inline_review_section(form_location="location-kerala", title="Send your website for a free Kerala SEO review", text="Three fields: your name, email and website. I reply myself, with the three changes I’d make first, in writing, in Malayalam or English.")
        bottom_form = ""
    main = f'''{page_hero(
        path=path,
        eyebrow=f'Location · {location["name"]}',
        title=location["h1"],
        lede=location["lede"],
        meta=([location["delivery"]] if kerala_review
              else [location["delivery"], "Dated, honest reporting"]),
        kerala_review=kerala_review,
        hero_cta=True,
        aside=offer_panel,
        tag_html=status_tag(location["status_key"], location["status"]),
    )}

{answer_section}
{top_form}

<section class="section">
  <div class="container split-section">
    <div class="prose">
      <h2>{e(location["context_heading"])}</h2>
      {context_paragraphs}
    </div>
    <aside class="aside-panel">
      {status_panel}
    </aside>
  </div>
</section>

{cities_html}

{location_pricing()}

<section class="section{' section--surface' if location['slug'] not in {'kerala', 'tamil-nadu'} else ''}">
  <div class="container{work_layout}">{review_panel}
    <div class="prose">
      <h2>{e(location["work_heading"])}</h2>
      {work_first}
      {results_html}
      {work_rest}
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    {section_header("Questions", f'SEO in {location["name"]}: common questions')}
    {faq_html(location["faqs"])}
  </div>
</section>

<section class="section section--surface">
  <div class="container">
    {section_header("Relevant services", "Connect the market to the offer", "The services and approach that fit businesses here most often.", ("All services", "/services/"))}
    {card_grid(related_cards, 4)}
  </div>
</section>

<section class="section">
  <div class="container">
    {section_header("Other markets", "Where else I work", "Each market page has its own context and status.", ("All locations", "/locations/"))}
    {location_cards(other_locations, 5)}
  </div>
</section>

{bottom_form}
'''
    write_page(
        path=path,
        title=location["title"],
        description=location["description"],
        main=main,
        schema_extra=[service_schema, faq_schema(location["faqs"])],
        body_class="kerala-review-journey" if kerala_review else "",
    )


def state_city_cards(state_slug: str, items: list[dict], columns: int = 4) -> str:
    return card_grid(
        [
            {
                "tag": f'{item["district"]} district',
                "title": city_label(item),
                "text": item["short"],
                "href": f'/locations/{state_slug}/{item["slug"]}/',
                "link_label": f"SEO expert in {city_label(item)}",
            }
            for item in items
        ],
        columns,
    )


def city_answer(city: dict) -> str:
    """Entity-first answer for AI Overviews and assistants (about 55 words)."""
    label = city_label(city)
    answer = (
        f"{OWNER_NAME} is an SEO consultant from Thrissur, Kerala, based in Chennai, who works with "
        f"{label} businesses remotely, in Malayalam or English. His published work took an MEP contractor to #1 on Google India "
        f"in Bengaluru ({RESULTS_DATE}) and into Google’s AI Overview for “MEP contractors in India” "
        f"({AI_CITATION_DATE})."
    )
    # Calicut and Thrissur (owner go-ahead, 26 Dec 2026): state the fee and the
    # absence of a local office in the short answer that search and AI answers quote.
    if city["slug"] in {"calicut", "thrissur"}:
        answer += (
            f" Monthly SEO starts at {SEO_STARTER_FEE} for up to {SEO_STARTER_HOURS} hours, "
            f"and there is no office in {label}."
        )
    return answer


def state_city_answer(state_slug: str, city: dict) -> str:
    """Entity-first answer; Kerala keeps its original wording."""
    if state_slug == "kerala":
        return city_answer(city)
    return str(city["answer"])


def state_city_page(state_slug: str, city: dict) -> None:
    path = f'/locations/{state_slug}/{city["slug"]}/'
    city_niche_html = ""
    if state_slug == "kerala" and city["slug"] in {"kochi", "thrissur", "calicut"}:
        city_niche_html = niche_cards_block(
            ["dental-clinics-kerala", "ayurveda-centres-kerala"],
            title="Clinics and Ayurveda centres",
            text="Sector pages for two kinds of business that win patients and guests from Google in Kerala.",
        )
    kerala_review = state_slug == "kerala"
    label = city_label(city)
    state_label = STATE_CITY_STATE_NAMES[state_slug]
    other_names = [name for name in [city["name"], *city.get("alt_names", [])] if name != label]
    aka = f' ({", ".join(other_names)})' if other_names else ""
    service_schema = {
        "@type": "Service",
        "@id": BASE_URL + path + "#service",
        "name": f"SEO services in {label}",
        "serviceType": "Search engine optimization",
        "description": city["description"],
        "provider": {"@id": BUSINESS_ID},
        "areaServed": city_place(city, state_slug),
        "url": BASE_URL + path,
    }
    nearby = [STATE_CITY_BY_SLUG[state_slug][slug] for slug in city["nearby"]]
    district_heading = (
        f'Across {city["district"]} district' if city["district"] != city["name"] else f"Across {label} and nearby towns"
    )
    economy_cards = [{"title": title, "text": text} for title, text in city["economy"]]
    search_paragraphs = "".join(f"<p>{e(paragraph)}</p>" for paragraph in city["search"])
    if state_slug == "kerala":
        gap_html = (
            f'<p>My published work: an MEP contractor’s pages reached #1, #3, #4, #5 and #8 on Google India for commercial terms ({e(RESULTS_DATE)}), '
            f'and the client was cited in Google’s AI Overview for “MEP contractors in India” ({e(AI_CITATION_DATE)}). '
            f'That work is in other markets; when I have a published {e(label)} result, it will be here with its dates.</p>'
        )
        working_together_items = [
            "A written baseline before any change",
            "Calls in Malayalam or English; meetings when I’m in Kerala",
            "Reporting that separates local, NRI and visitor enquiries",
        ]
        nearby_heading = "Other Kerala cities"
        nearby_intro = "What businesses in nearby cities need from search."
    else:
        gap_html = (
            f'<p>My published case study is from Bengaluru, where an MEP contractor reached page-one commercial positions on Google India '
            f'({e(RESULTS_DATE)}) and was cited in Google’s AI Overview for “MEP contractors in India” '
            f'({e(AI_CITATION_DATE)}). When I have a published {e(label)} result, it will be here with its dates.</p>'
        )
        working_together_items = [
            "A written baseline before any change",
            "Calls in English or Malayalam",
            "Based in Chennai, same state; meetings when travelling",
            "Reporting that separates city, state and national enquiries",
        ]
        nearby_heading = "Other Tamil Nadu cities"
        nearby_intro = "What businesses in nearby cities need from search."
    city_offers = {
        "kochi": ("SEO for Kochi contractors and service businesses",
                  "Tell me which contracts you want and where your buyers search. I’ll review one service page and suggest three changes in writing."),
        "thrissur": ("SEO consulting for Thrissur small businesses",
                     "A Thrissur jeweller may want more bridal appointments. A technology consultancy in Koratty may want project enquiries from outside Kerala. Send me your website and the kind of enquiry you want. I’ll suggest three changes in writing, in Malayalam or English."),
    }
    offer_html = ""
    thrissur_links = ""
    if state_slug == "kerala" and city["slug"] == "thrissur":
        thrissur_links = (
            "\n    <p>Thrissur is my home town, and calls can be in Malayalam. For how I work across the state, see "
            '<a href="/locations/kerala/">freelance SEO consultant in Kerala</a>; before you hire anyone, read '
            '<a href="/resources/choose-seo-expert-kerala/">how to choose an SEO expert in Kerala</a> and '
            '<a href="/resources/seo-cost-kerala/">what SEO costs in Kerala</a>. '
            f'Nearby: <a href="/locations/kerala/kochi/">Kochi</a> and <a href="/locations/kerala/palakkad/">Palakkad</a>.</p>'
        )
    if state_slug == "kerala" and city["slug"] == "calicut":
        offer_html = (
            '<div class="prose"><p>Want SEO, Google Ads and website fixes handled together? See '
            f'<a href="{CALICUT_DM_PATH}">hiring a digital marketer in Calicut</a>. Comparing quotes? See '
            '<a href="/resources/seo-cost-kerala/">what SEO costs in Kerala</a>.</p></div>'
        )
    if state_slug == "kerala" and city["slug"] == "kochi":
        kochi_dm_note = (
            '<div class="prose"><p>Need Google Ads and website fixes as well as SEO? See '
            f'<a href="{KOCHI_DM_PATH}">freelance digital marketer in Kochi</a>. Comparing quotes? See '
            '<a href="/resources/seo-cost-kerala/">what SEO costs in Kerala</a>.</p></div>'
        )
    else:
        kochi_dm_note = ""
    if state_slug == "kerala" and city["slug"] in city_offers:
        heading, description = city_offers[city["slug"]]
        offer_html = f'''<div class="prose"><h2>{e(heading)}</h2><p>{e(description)}</p>
    <p>One-off consulting is {SEO_HOURLY_FEE} per hour. Monthly SEO for one website starts at {SEO_STARTER_FEE} for up to {SEO_STARTER_HOURS} hours.</p>
    <p><a href="#review-form">Get a free written SEO review →</a></p>
    <p>On 30 November 2026, Mindtech’s Chennai and Delhi pages each appeared at #7 for “MEP contractors in Chennai” and “MEP contractors in Delhi” in a Google India check from Kerala; Search Console averages for 24 November to 21 December 2026 were 9.2 for “MEP companies in Chennai” (a different search from the one checked on 30 November) and 10.6 for “MEP contractors in Delhi”, so treat those as page 1 to 2. These are results for Mindtech in other cities, not Kerala searches. <a href="{CASE_STUDY_URL}">See the contractor case study</a>.</p>{thrissur_links}</div>'''
    examples = {
        "kannur": "A handloom shop could use [category content](/services/content-strategy/) to help shoppers compare fabrics and find the right collection.",
        "kollam": "For an exporter, a [technical SEO review](/services/technical-seo/) can check whether buyers can find product specifications and certificates through search.",
        "malappuram": "If you also serve customers abroad, [enquiry tracking](/services/analytics-reporting/) can separate overseas requests from local ones.",
        "palakkad": "A Kanjikode supplier could [organise product pages](/services/content-strategy/) around the materials, quantities and lead times a buyer needs for a quote.",
        "trivandrum": "For a software team near Technopark, I’d [plan comparison pages](/services/content-strategy/) around the questions buyers ask before a demo.",
        "coimbatore": "For a pump supplier, a [technical SEO audit](/services/technical-seo/) can show whether filters hide individual model pages from search.",
        "madurai": "A college can use [local SEO](/services/local-seo/) to show visiting families the right campus, directions and admissions contact.",
        "salem": "For a steel supplier, I’d [plan product content](/services/content-strategy/) around grades, order sizes and delivery areas.",
        "trichy": "An engineering supplier could start with a [technical review](/services/technical-seo/) of how buyers reach quotation forms from product specifications.",
    }
    example = examples.get(city["slug"])
    city_services_html = f"<p>{inline_links(example)}</p>" if example else ""
    if state_slug == "kerala" and city["slug"] in {"thrissur", "calicut", "kochi"}:
        city_services_html = (
            f'<p>Services that fit most {e(label)} businesses: <a href="/services/local-seo/">local SEO and Google Business Profile</a>, '
            '<a href="/services/technical-seo/">technical SEO audits</a> and '
            '<a href="/services/ai-search-optimization/">AI search optimisation</a>.</p>'
        )
    main = f'''{page_hero(
        path=path,
        eyebrow=f"{state_label} · {label}{aka}",
        title=city["h1"],
        lede=city["lede"],
        meta=([f'{city["district"]} district'] if kerala_review
              else [f'{city["district"]} district', "Dated, honest reporting"]),
        kerala_review=kerala_review,
        hero_cta=True,
        tag_html=status_tag("home", city.get("status_label", "Home state")),
    )}

<section class="section section--tight">
  <div class="container">
    {answer_block(state_city_answer(state_slug, city))}{offer_html}{kochi_dm_note}
  </div>
</section>

<section class="section">
  <div class="container">
    {section_header("Local market", city["economy_heading"], f"The search work that pays off depends on how {label} businesses sell — and to whom.")}
    {card_grid(economy_cards, 3 if len(economy_cards) == 6 else 4)}
  </div>
</section>

<section class="section section--surface">
  <div class="container split-section">
    <div class="prose">
      <h2>How people in {e(label)} search</h2>
      {search_paragraphs}
    </div>
    <aside class="aside-panel">
      <p class="eyebrow">Areas covered</p>
      <h3>{e(district_heading)}</h3>
      {place_list(city["areas"])}
    </aside>
  </div>
</section>

<section class="section">
  <div class="container split-section">
    <div>
      <h2>How I’d start with a {e(label)} business</h2>
      <p class="lead">The first three months of work, shaped by what your buyers search for.</p>
      {numbered_steps(CITY_PLANS[city["slug"]])}
      {city_services_html}
    </div>
    <aside class="aside-panel">
      <p class="eyebrow">Hiring checklist</p>
      <h3>Before you hire anyone, ask for</h3>
      {check_list(["The page that ranked", "The date it was recorded", "What didn’t work, and why"])}
      <a class="btn btn--primary btn--full" href="/free-seo-review/">Get a free SEO review <span aria-hidden="true">→</span></a>
    </aside>
  </div>
</section>

<section class="section section--surface">
  <div class="container prose-layout">
    <div class="prose">
      <h2>Results you can check</h2>
      {gap_html}
      <p><a href="{CASE_STUDY_URL}">Read the case study, including what hasn’t reached page 1 yet →</a></p>
    </div>
    <aside class="aside-panel">
      <p class="eyebrow">Working together</p>
      <h3>SEO services in {e(label)}, from Chennai</h3>
      {check_list(working_together_items)}
    </aside>
  </div>
</section>

{location_pricing()}

<section class="section">
  <div class="container">
    {section_header("Questions", f"SEO in {label}: common questions")}
    {faq_html(city["faqs"])}
  </div>
</section>

<section class="section section--surface">
  <div class="container">
    {section_header("Nearby", nearby_heading, nearby_intro, ("SEO freelancer in Kerala" if state_slug == "kerala" else f"{state_label} overview", f"/locations/{state_slug}/"))}
    {state_city_cards(state_slug, nearby, 3)}
    {city_niche_html}
  </div>
</section>

{inline_review_section(form_location=f'city-{city["slug"]}', title=f"Growing in {label}? Send your website", text="Tell me the areas you serve. You’ll get the three changes I’d make first, in writing.")}
'''
    write_page(
        path=path,
        title=city["title"],
        description=city["description"],
        main=main,
        schema_extra=[service_schema, faq_schema(city["faqs"])],
        body_class="kerala-review-journey" if kerala_review else "",
    )


# ---------------------------------------------------------------------------
# Tambaram: the home-area page under Chennai (owner decision, 12 Dec 2026).
# The owner is based in Perungalathur, one of the town panchayats merged into
# Tambaram City Municipal Corporation. Area-level only: no street is published.
# Local facts checked on Wikipedia (Tambaram, Tambaram City Municipal
# Corporation, Kilambakkam bus terminus) on 12 Dec 2026.
# ---------------------------------------------------------------------------
TAMBARAM_PATH = "/locations/chennai/tambaram/"
TAMBARAM = {
    "slug": "tambaram",
    "name": "Tambaram",
    "crumb": "Tambaram",
    "wiki": "Tambaram",
    "district": "Chengalpattu",
    "title": "Freelance SEO Expert in Tambaram, Chennai | Sreejith Digital",
    "description": (
        f"Freelance SEO expert based in Perungalathur, Tambaram: SEO and digital marketing for Chromepet, "
        f"Pallavaram and Selaiyur businesses. {SEO_HOURLY_FEE}/hour or from {SEO_STARTER_FEE}/month."
    ),
    "h1": "Freelance SEO expert in Tambaram",
    "lede": (
        "I’m based in Perungalathur, inside Tambaram City Municipal Corporation, on the GST Road side of south Chennai. "
        "If your business is in Tambaram, Chromepet, Pallavaram or Selaiyur, you can work with an SEO consultant who lives "
        "nearby and can meet you when a project needs it. I’m an independent consultant, not an agency."
    ),
    "short": "My home area: Tambaram, Chromepet, Pallavaram, Selaiyur and Perungalathur.",
    "answer": (
        f"{OWNER_NAME} is an independent SEO consultant based in Perungalathur, in Tambaram City Municipal Corporation, "
        f"south Chennai, working with Tambaram, Chromepet, Pallavaram and Selaiyur businesses directly in English or "
        f"Malayalam and meeting in person when a project needs it. One-off SEO support is {SEO_HOURLY_FEE} per hour; "
        f"monthly plans start at {SEO_STARTER_FEE}."
    ),
    "economy": [
        ("Export zone suppliers and IT units",
         "The Madras Export Processing Zone on GST Road has run since 1984, with IT companies and small manufacturing "
         "units. Their buyers are usually outside Tambaram, often outside India, so their pages need specifications, "
         "certifications and proof, not a Tambaram keyword."),
        ("Colleges and admissions",
         "Madras Christian College in East Tambaram, the Madras Institute of Technology in Chromepet and Vels in "
         "Pallavaram draw students and parents from across Tamil Nadu. Admission searches peak in a few months each "
         "year, so course, fee and hostel pages have to be ready before that window."),
        ("Clinics and hospitals",
         "From the large government hospitals at Chromepet and the Tambaram Sanatorium to private clinics, diagnostic "
         "centres and eye hospitals, healthcare searches here are local and urgent. An accurate Google Business Profile, "
         "doctor details and clear appointment routes matter more than long articles."),
        ("Shops and local services",
         "Most Tambaram businesses are shops, contractors, coaching centres, interior firms and repair services that "
         "serve a few kilometres around them. For them, the map results and one honest service page decide most "
         "enquiries."),
    ],
    "search": [
        "People here search by locality, not only by city: Chromepet, Pallavaram, Selaiyur, East Tambaram, Sembakkam, "
        "Perungalathur. A clinic or shop should name the localities it really serves on its Google Business Profile and on "
        "one strong service page, rather than building a thin page for every neighbourhood.",
        "Measured search demand for SEO services in Tambaram itself is small. On 12 December 2026 keyword tools showed close "
        "to zero monthly searches for “SEO company in Tambaram”, although Google still suggests it, and about 20 a month for "
        "“digital marketing agency in Tambaram”. The map results for that search were held by agencies with Tambaram "
        "addresses, and the rest of page one was local agencies and directories.",
        "Tambaram is also a transport hub: its railway station is one of the four main train terminals in the Chennai area, "
        "and the Kilambakkam bus terminus opened on GST Road in December 2023. Businesses that serve travellers or people "
        "moving into the new housing along GST Road should check how those searches show up in Search Console.",
    ],
    "areas": [
        "Tambaram (East and West)", "Chromepet", "Pallavaram", "Selaiyur", "Perungalathur",
        "Sembakkam", "Chitlapakkam", "Madambakkam", "Pammal", "Vandalur",
    ],
    "plan": [
        ("Check what people really search",
         "I start with your Search Console data and the map results from where your customers are. A Chromepet clinic, an "
         "MEPZ supplier and a Selaiyur coaching centre need very different keywords, so the first job is choosing the right ones."),
        ("Fix the profile and one page",
         "For local businesses that means a complete Google Business Profile with the real service areas, and one service "
         "page that answers price, timing and location questions. For exporters and IT units it means specification and "
         "proof pages for buyers elsewhere."),
        ("Measure enquiries, not just positions",
         "Every month you get calls, forms and direction requests by page and by source, with what changed and why. We can "
         "meet in Tambaram to go through it when that helps."),
    ],
    "faqs": [
        ("Do you meet Tambaram clients in person?",
         "Yes, when a project needs it. I’m based in Perungalathur, so Tambaram, Chromepet, Pallavaram and Selaiyur are close. "
         "Most work happens remotely because it’s faster, but a kick-off or a walk-through of your premises is easy to arrange."),
        ("How much does SEO cost for a Tambaram business?",
         f"One-off consulting is {SEO_HOURLY_FEE} per hour. Monthly SEO for one website starts at {SEO_STARTER_FEE} for up to "
         f"{SEO_STARTER_HOURS} hours. We agree the work and who implements it before anything starts."),
        ("Should I make a separate page for Chromepet, Pallavaram and every other area?",
         "Usually not. One strong page for your service, with the localities you really serve, plus those areas on your Google "
         "Business Profile, works better than a stack of near-identical pages. A separate page makes sense only when an area "
         "has its own branch, staff, offer or kind of customer."),
        ("How do I show up in the Google map results in Tambaram?",
         "Map results depend mostly on your Google Business Profile, your reviews, how relevant you are and how close you are "
         "to the person searching. I set up and fix the profile and the pages behind it. Nobody can promise a position, and "
         "reviews from real customers matter most."),
        ("Do you also handle digital marketing and Google Ads?",
         "Yes. Alongside SEO I manage Google Ads and can rebuild a website when it holds the business back. I lead the work "
         "myself, so you deal with one person rather than an agency team."),
    ],
}

LABEL_LOOKUP[TAMBARAM["slug"]] = TAMBARAM["crumb"]


def tambaram_place() -> dict:
    return {
        "@type": "City",
        "name": TAMBARAM["name"],
        "sameAs": WIKI + TAMBARAM["wiki"],
        "containedInPlace": {
            "@type": "AdministrativeArea",
            "name": f'{TAMBARAM["district"]} district',
            "sameAs": WIKI + f'{TAMBARAM["district"]}_district',
            "containedInPlace": STATE_PLACES["Tamil Nadu"],
        },
    }


def tambaram_page() -> None:
    path = TAMBARAM_PATH
    label = TAMBARAM["name"]
    service_schema = {
        "@type": "Service",
        "@id": BASE_URL + path + "#service",
        "name": f"SEO services in {label}",
        "serviceType": "Search engine optimization",
        "description": TAMBARAM["description"],
        "provider": {"@id": BUSINESS_ID},
        "areaServed": [tambaram_place()] + [
            {"@type": "Place", "name": f"{area}, Chennai"}
            for area in ["Chromepet", "Pallavaram", "Selaiyur", "Perungalathur"]
        ],
        "url": BASE_URL + path,
    }
    economy_cards = [{"title": title, "text": text} for title, text in TAMBARAM["economy"]]
    search_paragraphs = "".join(f"<p>{e(paragraph)}</p>" for paragraph in TAMBARAM["search"])
    main = f'''{page_hero(
        path=path,
        eyebrow="Chennai · Tambaram",
        title=TAMBARAM["h1"],
        lede=TAMBARAM["lede"],
        meta=["Based in Perungalathur", "Meetings in person when needed"],
        hero_cta=True,
        tag_html=status_tag("home", "Home area"),
    )}

<section class="section section--tight">
  <div class="container">
    {answer_block(TAMBARAM["answer"])}
  </div>
</section>

{inline_review_section(form_location="city-tambaram", title="Business in Tambaram? Send your website", text="Tell me the areas you serve and the enquiries you want. You’ll get the three changes I’d make first, in writing.")}

<section class="section">
  <div class="container">
    {section_header("Local market", "What Tambaram businesses need from search", "The work that pays off depends on who your customers are and where they search from.")}
    {card_grid(economy_cards, 4)}
  </div>
</section>

<section class="section section--surface">
  <div class="container split-section">
    <div class="prose">
      <h2>How people in Tambaram search</h2>
      {search_paragraphs}
    </div>
    <aside class="aside-panel">
      <p class="eyebrow">Areas covered</p>
      <h3>Tambaram and nearby</h3>
      {check_list(TAMBARAM["areas"])}
    </aside>
  </div>
</section>

<section class="section">
  <div class="container split-section">
    <div>
      <h2>How I’d start with a Tambaram business</h2>
      <p class="lead">The first three months of work, shaped by what your customers search for.</p>
      {numbered_steps(TAMBARAM["plan"])}
    </div>
    <aside class="aside-panel">
      <p class="eyebrow">Services</p>
      <h3>SEO and digital marketing</h3>
      <ul class="check-list">
        <li><span aria-hidden="true">✓</span><span><a href="/services/local-seo/">Local SEO and Google Business Profile</a></span></li>
        <li><span aria-hidden="true">✓</span><span><a href="/services/technical-seo/">Technical SEO audits</a></span></li>
        <li><span aria-hidden="true">✓</span><span><a href="/services/google-ads-management/">Google Ads management</a></span></li>
        <li><span aria-hidden="true">✓</span><span><a href="/services/website-design/">Website design</a></span></li>
      </ul>
    </aside>
  </div>
</section>

<section class="section section--surface">
  <div class="container prose-layout">
    <div class="prose">
      <h2>Results you can check</h2>
      <p>My published case study is an MEP contractor whose pages reached Google India page one for commercial terms ({e(RESULTS_DATE)}); that work is in Bengaluru, not Tambaram. I don’t have a published Tambaram client result yet. When I do, it will be here with its dates.</p>
      <p><a href="{CASE_STUDY_URL}">Read the case study, including what hasn’t reached page 1 yet →</a></p>
    </div>
    <aside class="aside-panel">
      <p class="eyebrow">Working together</p>
      <h3>From Perungalathur, nearby</h3>
      {check_list(["A written baseline before any change", "Calls in English or Malayalam", "Meetings in Tambaram when a project needs one", "Reporting tied to enquiries, not just rankings"])}
    </aside>
  </div>
</section>

{location_pricing()}

<section class="section">
  <div class="container">
    {section_header("Questions", "SEO in Tambaram: common questions")}
    {faq_html(TAMBARAM["faqs"])}
  </div>
</section>

<section class="section section--surface">
  <div class="container prose">
    <p>Builders and interior designers along GST Road can see <a class="text-link" href="/industries/builders-interior-designers-chennai/">SEO for builders and interior designers in Chennai</a>.</p>
    <p>For the rest of the city, see <a class="text-link" href="/locations/chennai/">freelance SEO expert in Chennai</a>, or <a class="text-link" href="{HIRE_URL}">how hiring me works</a>. Closest areas: <a class="text-link" href="{chennai_area_path("velachery")}">SEO in Velachery</a>, <a class="text-link" href="{chennai_area_path("omr")}">SEO on OMR</a> and <a class="text-link" href="{chennai_area_path("porur")}">SEO in Porur</a>.</p>
  </div>
</section>
'''
    write_page(
        path=path,
        title=TAMBARAM["title"],
        description=TAMBARAM["description"],
        main=main,
        schema_extra=[service_schema, faq_schema(TAMBARAM["faqs"])],
    )


# ---------------------------------------------------------------------------
# Chennai area pages (owner request, 29 Dec 2026). Each area is here because it
# has its own kind of buyer, not only its own name: swap the area name and the
# page becomes false. No office, client or result is claimed in any of them.
# Local facts read on Wikipedia, 29 Dec 2026 (Velachery, Velachery MRTS, Porur,
# Porur Junction metro, Manapakkam, Rajiv Gandhi Salai, Perungudi,
# Sholinganallur, Siruseri, Anna Nagar, Ambattur, Ambattur Industrial Estate).
# ---------------------------------------------------------------------------
CHENNAI_AREAS = [
    {
        "slug": "velachery",
        "name": "Velachery",
        "wiki": "Velachery",
        "title": "Freelance SEO Expert in Velachery, Chennai | Sreejith Digital",
        "description": f"Freelance SEO expert for Velachery shops, clinics, tutors and home services: map results, service pages and reviews. From {SEO_STARTER_FEE}/month, no agency layers.",
        "h1": "Freelance SEO expert in Velachery",
        "lede": "Velachery customers usually decide within a few kilometres of home. I help shops, clinics, tuition centres and home-service firms here show up in the map results and turn that search into a call. I’m an independent consultant based in Perungalathur, not an agency.",
        "short": "Shops, clinics, tuition centres and home services that sell to nearby households.",
        "answer": f"{OWNER_NAME} is a freelance SEO consultant based in Perungalathur, south Chennai, who works with Velachery businesses on Google Business Profiles, local service pages and enquiry tracking. There is no Velachery office. One-off SEO support is {SEO_HOURLY_FEE} per hour; monthly plans start at {SEO_STARTER_FEE}.",
        "meta": ["Local customers first", "Meetings in person when needed"],
        "buyers_title": "Who searches in Velachery, and what should answer them",
        "buyers": [
            ("A family that has just moved in", "“AC service near me”, “packers and movers Velachery”", "A complete Google Business Profile, and one page per service with a starting price"),
            ("A parent comparing tuition", "“maths tuition in Velachery”", "A page for each subject and class, with batch timings and fees"),
            ("A patient choosing a clinic", "“dentist Velachery open Sunday”", "Doctor pages, correct opening hours and a call button that works on a phone"),
            ("A shopper on the way to the malls", "“salon near Phoenix Marketcity”", "Photos, offers and directions on the profile, kept current"),
        ],
        "economy": [
            ("Shops beside two malls", "Phoenix Marketcity and Grand Mall both opened here in 2013. An independent shop won’t outrank a mall for its own name, but it can win the specific searches a mall page never answers: the brand, the repair, the alteration, the size in stock."),
            ("Households that keep changing", "IT staff settle in Velachery because it sits between the OMR offices and the city. New residents have no regular electrician, dentist or tutor yet, so they search, and they read recent reviews before they call."),
            ("Businesses that work around the rains", "Low-lying parts of Velachery flood in the north-east monsoon. Pump hire, waterproofing, vehicle recovery and appliance repair all see demand arrive at once, so those pages need to be live and indexed well before November."),
        ],
        "search_heading": "What decides a Velachery enquiry",
        "search": [
            "Distance matters a great deal here. Google’s map results weigh how close you are to the person searching, so a business near Vijayanagar bus stand and one near the MRTS station can see quite different results for the same words.",
            "The rail link changed recently: the MRTS line was extended from Velachery to St. Thomas Mount in March 2026. If customers now reach you by train, say so on your page and in your profile, with the walking directions.",
            "What this means for budget: start with the profile, the reviews and two or three service pages. Long blog articles rarely bring a Velachery shop its next customer.",
        ],
        "areas": ["Vijayanagar", "Dhandeeswaram", "Baby Nagar", "Taramani", "Madipakkam", "Adambakkam", "Pallikaranai", "Perungudi"],
        "areas_heading": "Velachery and next door",
        "plan": [
            ("Fix the Google profile", "Correct category, hours, service areas, photos and a simple way to ask every happy customer for an honest review."),
            ("Build the two pages that sell", "Your best-earning service first, with price, timing, area and proof. Then the second."),
            ("Count the calls", "Calls, forms and direction requests by page, every month, so you can see whether the work pays for itself."),
        ],
        "services": ["local-seo", "seo-services", "google-ads-management"],
        "guide": ("/resources/local-seo-foundation-checklist/", "local SEO checklist"),
        "faqs": [
            ("Should I hire an SEO company in Velachery or a freelancer?", "An agency suits you if you want social media, design and ads run by a team. A freelancer suits you if you want one person who does the SEO and answers for it. For a single shop or clinic the work is usually small enough for one person."),
            ("How much does SEO cost for a Velachery business?", f"Monthly SEO starts at {SEO_STARTER_FEE} for up to {SEO_STARTER_HOURS} hours. If you only need your Google profile and one page put right, one-off work is {SEO_HOURLY_FEE} per hour."),
            ("Why does a competitor appear above me on the map?", "Usually one of three things: they are closer to the person searching, their profile matches the search better, or they have more recent reviews. The first you can’t change. The other two you can."),
            ("Do you have an office in Velachery?", "No. I’m based in Perungalathur, on the Tambaram side of south Chennai. Most work is done remotely, and I can come to Velachery when a meeting would help."),
        ],
        "related": ["omr", "tambaram"],
    },
    {
        "slug": "omr",
        "name": "OMR",
        "wiki": "Rajiv_Gandhi_Salai",
        "title": "Freelance SEO Expert on OMR, Chennai | Sreejith Digital",
        "description": f"Freelance SEO consultant for OMR software, SaaS and B2B firms from Perungudi to Siruseri: rank for what buyers type, not for “OMR”. {SEO_HOURLY_FEE}/hour or monthly.",
        "h1": "Freelance SEO expert on OMR",
        "lede": "Most companies on OMR sell to people who will never visit OMR. For software, SaaS and B2B service firms between Perungudi and Siruseri, I build the product and comparison pages that buyers in other cities and countries search for.",
        "short": "Software, SaaS and B2B firms whose buyers are in other cities and countries.",
        "answer": f"{OWNER_NAME} is a freelance SEO consultant in south Chennai who works with software, SaaS and B2B companies along OMR (Rajiv Gandhi Salai) on technical SEO, product pages and visibility in AI answers. There is no OMR office. One-off consulting is {SEO_HOURLY_FEE} per hour; monthly plans start at {SEO_STARTER_FEE}.",
        "meta": ["Buyers outside Chennai", "Works with your developers"],
        "buyers_title": "Four kinds of OMR business, four different searches",
        "buyers": [
            ("SaaS product company", "“inventory software for distributors”", "Use-case, integration and comparison pages, with pricing a buyer can understand"),
            ("IT services firm", "“SAP support partner for manufacturing”", "One page per service and industry, with named work and the people who did it"),
            ("Apartment project or co-living", "“2 BHK in Sholinganallur ready to move”", "A project page with price range, registration number and commute details"),
            ("Café, gym or clinic near an IT park", "“lunch near SIPCOT Siruseri”", "A Google profile with weekday hours and photos; the website comes second"),
        ],
        "economy": [
            ("Software with buyers elsewhere", "Tidel Park, the Perungudi and Sholinganallur offices and the SIPCOT IT park at Siruseri make this Chennai’s software road. “OMR” rarely belongs in these companies’ keywords. The buyer’s problem does."),
            ("Developer-built websites", "Many product sites here are built as web apps. They look fine in a browser but can leave Google with an almost empty page. That is a technical check to do in the first week, before anyone writes content."),
            ("Homes for the people who work here", "Residential projects follow the offices south towards Kelambakkam. These buyers do search by place, down to the junction, and they compare commute times before price."),
        ],
        "search_heading": "Where OMR companies lose enquiries",
        "search": [
            "The common gap is language. The home page describes a “platform” or a “solution”, while the buyer types the job they need done. Closing that gap on five pages usually matters more than publishing fifty articles.",
            "Shortlists are also changing. Buyers ask ChatGPT or Google’s AI answers for options before they visit any site. Being named there depends on clear product facts, consistent company details and mentions on other sites, and nobody can guarantee it.",
            "OMR is a 45 km road, not one neighbourhood. If you do serve local customers, name the actual stretch: Perungudi, Thoraipakkam, Sholinganallur, Navalur or Siruseri.",
        ],
        "areas": ["Tidel Park and Taramani", "Perungudi", "Thoraipakkam", "Karapakkam", "Sholinganallur", "Navalur", "Siruseri", "Kelambakkam"],
        "areas_heading": "Along Rajiv Gandhi Salai",
        "plan": [
            ("Check what Google can read", "Crawling, page rendering, indexing and speed, written up as tickets your developers can act on."),
            ("Match pages to buying questions", "Sales calls and Search Console tell us what buyers ask. Those become product, use-case and comparison pages."),
            ("Track demos, not visits", "Demo requests and qualified enquiries by landing page, separated by country where that matters."),
        ],
        "services": ["technical-seo", "ai-search-optimization", "content-strategy"],
        "guide": ("/industries/b2b-saas/", "SEO for B2B and SaaS companies"),
        "faqs": [
            ("Should our OMR company target “Chennai” keywords at all?", "Only if clients choose you for being in Chennai. Many IT services buyers do look for a Chennai partner, so one strong page can earn its place. A SaaS product usually needs no city at all."),
            ("Can you work with our in-house developers?", "Yes. I write each fix as a clear task with the reason, the example and how to test it, then check it after release. Your team keeps control of the code."),
            ("Our site is built in React. Is that a problem for SEO?", "Not by itself. The question is whether the text and links are there when Google fetches the page. I test that first, because if they aren’t, content work is wasted."),
            ("How much does SEO cost for a B2B or SaaS company?", f"A one-off review or technical audit is charged at {SEO_HOURLY_FEE} per hour with the hours agreed first. Monthly work starts at {SEO_STARTER_FEE} for up to {SEO_STARTER_HOURS} hours; product sites with many pages usually need a larger plan."),
            ("Do you have an office on OMR?", "No. I’m based in Perungalathur and work remotely, with meetings in south Chennai when a workshop or kick-off needs one."),
        ],
        "related": ["velachery", "porur"],
    },
    {
        "slug": "porur",
        "name": "Porur",
        "wiki": "Porur",
        "title": "Freelance SEO Expert in Porur, Chennai | Sreejith Digital",
        "description": f"Freelance SEO expert for Porur clinics, diagnostic centres, builders and local firms, from Valasaravakkam to Iyyapanthangal. {SEO_HOURLY_FEE}/hour or from {SEO_STARTER_FEE}/month.",
        "h1": "Freelance SEO expert in Porur",
        "lede": "Porur runs on healthcare, new housing and the offices along Mount-Poonamallee Road. I help clinics, builders and local service firms here explain what they do clearly enough for a careful buyer to pick up the phone.",
        "short": "Clinics, builders and service firms around Mount-Poonamallee Road.",
        "answer": f"{OWNER_NAME} is a freelance SEO consultant based in Perungalathur, Chennai, working with Porur clinics, builders and service businesses on local SEO, trustworthy service pages and enquiry tracking. There is no Porur office. One-off SEO support is {SEO_HOURLY_FEE} per hour; monthly plans start at {SEO_STARTER_FEE}.",
        "meta": ["Healthcare and housing", "Careful, checkable claims"],
        "buyers_title": "How Porur’s main buyers search",
        "buyers": [
            ("A patient told to see a specialist", "“physiotherapist in Porur”", "A page per treatment, with the doctor’s qualifications, fees and visiting hours"),
            ("A family attending a hospital", "“scan centre near Ramachandra hospital”", "Correct map pin, opening hours and what to bring"),
            ("A home buyer following the metro", "“flats near Porur metro”", "A project page with status, registration number and walking distance"),
            ("An office manager near DLF or Commerzone", "“corporate catering Manapakkam”", "A business page with capacity, menus or rates, and a named contact"),
        ],
        "economy": [
            ("Care around a teaching hospital", "Sri Ramachandra’s medical college and hospital brings patients and their families to Porur every day. Smaller clinics, physiotherapists, labs and pharmacies nearby are found by treatment and by landmark, not by brand."),
            ("Housing and the new metro", "Metro services through Porur Junction began on 11 October 2026, with more stations still being built. Home buyers now search by station. Project pages that still say “upcoming metro” are out of date."),
            ("Offices on Mount-Poonamallee Road", "L&T and DLF Cybercity at Manapakkam, and Commerzone in Porur, created steady business demand for catering, transport, facilities and staffing. Those buyers want capacity and paperwork, not a discount banner."),
        ],
        "search_heading": "What makes Porur different to work on",
        "search": [
            "Healthcare is the most careful category in search. Google looks for evidence that health information comes from someone qualified, so each page should show who wrote it, who treats you and what is not promised.",
            "Porur also sits on a boundary. Mugalivakkam, Ramapuram and Valasaravakkam are next door, while Iyyapanthangal belongs to another local body. Customers don’t know or care, so list the places you really serve instead of relying on “Porur” alone.",
            "If you moved, renamed or opened a second branch, check old listings first. Two addresses for the same clinic confuse patients as much as they confuse Google.",
        ],
        "areas": ["Porur Junction", "Mugalivakkam", "Manapakkam", "Ramapuram", "Valasaravakkam", "Alapakkam", "Karambakkam", "Iyyapanthangal"],
        "areas_heading": "Porur and the west side",
        "plan": [
            ("Clean up the facts", "Name, address, phone, hours, doctors or project details made identical everywhere they appear."),
            ("Write the pages people check before calling", "Treatments, projects or services, with qualifications, prices or ranges and honest limits."),
            ("See which pages bring bookings", "Appointments, site visits and quote requests, reported monthly by page."),
        ],
        "services": ["local-seo", "content-strategy", "website-design"],
        "guide": ("/industries/builders-interior-designers-chennai/", "SEO for Chennai builders and interior designers"),
        "faqs": [
            ("Do you work with clinics and hospitals in Porur?", "Yes. I don’t have a published Porur clinic result yet, so judge me on the method. I keep health pages factual: qualifications, services, timings and fees, with no cure claims and no invented reviews."),
            ("Can a small clinic compete with a large hospital on Google?", "Not for the broad searches. It can for specific ones: one treatment, one doctor, evening hours or a nearby street. That is where I’d start."),
            ("Should my project page mention the metro?", "Yes, if it is accurate. Name the station, say whether it is open, and give a walking distance you have checked. Update the page as other stations open."),
            ("How much does SEO cost in Porur?", f"One-off work is {SEO_HOURLY_FEE} per hour. Monthly SEO for one website starts at {SEO_STARTER_FEE} for up to {SEO_STARTER_HOURS} hours, with the scope agreed in writing first."),
            ("Do you have an office in Porur?", "No. I’m based in Perungalathur. We can work by phone and video, and meet in Porur when it helps to see the premises."),
        ],
        "related": ["anna-nagar", "tambaram"],
    },
    {
        "slug": "anna-nagar",
        "name": "Anna Nagar",
        "wiki": "Anna_Nagar",
        "title": "Freelance SEO Expert in Anna Nagar, Chennai | Sreejith Digital",
        "description": f"Freelance SEO consultant for Anna Nagar doctors, schools, restaurants and showrooms where buyers compare several names. Fees published: from {SEO_STARTER_FEE}/month.",
        "h1": "Freelance SEO expert in Anna Nagar",
        "lede": "In Anna Nagar, customers rarely lack choice. They compare three or four specialists, schools or showrooms before they contact one. I help established businesses here win that comparison with clearer pages, better evidence and a well-kept Google profile.",
        "short": "Specialists, schools, restaurants and showrooms that customers compare closely.",
        "answer": f"{OWNER_NAME} is a freelance SEO consultant based in south Chennai who works with Anna Nagar specialists, schools, restaurants and showrooms on service pages, reputation and local search. There is no Anna Nagar office. One-off SEO support is {SEO_HOURLY_FEE} per hour; monthly plans start at {SEO_STARTER_FEE}.",
        "meta": ["Established local brands", "Fees published up front"],
        "buyers_title": "What Anna Nagar customers compare",
        "buyers": [
            ("Someone choosing a specialist", "“best dermatologist Anna Nagar”", "Doctor profile, conditions treated, consultation fee and recent genuine reviews"),
            ("A parent shortlisting schools", "“CBSE schools in Anna Nagar fees”", "Admissions page with dates, fee structure, transport and a visit form"),
            ("A group choosing dinner", "“family restaurant 2nd Avenue Anna Nagar”", "Current menu, photos, parking and table booking on the profile"),
            ("A couple buying jewellery or furniture", "“sofa showroom Anna Nagar West”", "Range, price bands, delivery and showroom hours, not only a catalogue"),
        ],
        "economy": [
            ("Specialist practices", "Anna Nagar is home to many doctors, with mid-size hospitals and nursing homes serving the area. Patients often have a name already and search to confirm it, so what appears for your own name matters as much as any keyword."),
            ("Schools and admissions", "The area was planned in the 1970s with school zones, and it still has many established schools. Parents search months before admissions open. A PDF notice from last year is not an answer."),
            ("Food and retail on the avenues", "2nd Avenue is known for restaurants and shops, the Roundtana for showrooms, and VR Chennai added a mall near Thirumangalam. Chains bring big websites. Local names win on detail, freshness and reviews."),
        ],
        "search_heading": "Reputation is the search strategy here",
        "search": [
            "Before building new pages I’d look at what Google shows for your own business name: reviews, old addresses, unanswered questions, and directory pages sitting above your website. That is the page most of your customers see just before they decide.",
            "Addresses here follow a grid of numbered avenues and main roads, with East and West used constantly. Write yours the way people say it, with a landmark such as the Tower Park, the Roundtana or the nearest metro station.",
            "Reviews need a steady habit, not a campaign. Ask every customer, never pay for one, and reply to the bad ones politely with facts. A short burst of perfect reviews looks as odd to customers as it does to Google.",
        ],
        "areas": ["Anna Nagar East", "Anna Nagar West", "Shanthi Colony", "Thirumangalam", "Roundtana", "Aminjikarai", "Villivakkam", "Mogappair"],
        "areas_heading": "Anna Nagar and around",
        "plan": [
            ("Search your own name first", "I record what a customer sees today and fix what is wrong, missing or out of date."),
            ("Win the comparison", "Pages that answer the questions people use to choose: who, how much, how long, what if it goes wrong."),
            ("Protect it", "A simple monthly routine for reviews, photos and hours, with enquiries reported beside it."),
        ],
        "services": ["seo-consulting", "local-seo", "content-strategy"],
        "guide": ("/industries/professional-services/", "SEO for professional services"),
        "faqs": [
            ("Is an SEO company in Anna Nagar better placed than a consultant across the city?", "For map results, what counts is where your business is, not where your SEO person sits. Choose on evidence and on who does the work. I’m in south Chennai and say so."),
            ("Can you remove a bad review?", "No, and be careful of anyone who says they can. If a review breaks Google’s rules it can be reported. Otherwise a calm, factual reply and a steady flow of genuine reviews work better."),
            ("We already get customers by referral. Do we need SEO?", "Referred customers still look you up. If the search shows wrong hours, an old address or a rival’s advert, some of them don’t arrive. That check is small and worth doing even if you do nothing else."),
            ("How much does SEO cost for an Anna Nagar business?", f"One-off consulting is {SEO_HOURLY_FEE} per hour. Monthly SEO starts at {SEO_STARTER_FEE} for up to {SEO_STARTER_HOURS} hours. The area doesn’t change the price; the amount of work does."),
        ],
        "related": ["ambattur", "porur"],
    },
    {
        "slug": "ambattur",
        "name": "Ambattur",
        "wiki": "Ambattur",
        "title": "Freelance SEO Expert in Ambattur, Chennai | Sreejith Digital",
        "description": f"Freelance SEO for Ambattur manufacturers, component makers and contractors: product pages that win quote requests from buyers across India. {SEO_HOURLY_FEE}/hour.",
        "h1": "Freelance SEO expert in Ambattur",
        "lede": "A purchase manager in Pune won’t search for “Ambattur”. They’ll search for the part, the grade and the tolerance. I help manufacturers, component suppliers and contractors here turn their capability list into pages that bring quote requests.",
        "short": "Manufacturers, component makers and contractors that sell on specification.",
        "answer": f"{OWNER_NAME} is a freelance SEO consultant in Chennai who works with Ambattur manufacturers, component suppliers and contractors on product pages, technical SEO and quote-request tracking. There is no Ambattur office. One-off SEO support is {SEO_HOURLY_FEE} per hour; monthly plans start at {SEO_STARTER_FEE}.",
        "meta": ["B2B and industrial", "Quote requests, not traffic"],
        "buyers_title": "What industrial buyers type",
        "buyers": [
            ("Purchase manager at a vehicle maker", "“precision turned components manufacturer Chennai”", "A process page with machines, tolerances, materials and quality certificates"),
            ("Design engineer with a drawing", "“sheet metal prototype small batch”", "Minimum quantity, lead time and an enquiry form that accepts a drawing"),
            ("Plant head hiring a contractor", "“electrical contractor for factory Chennai”", "Completed projects with scope, capacity and year"),
            ("Buying house sourcing garments", "“woven shirt manufacturer minimum order”", "Capacity, minimum order, compliance and sampling time"),
        ],
        "economy": [
            ("Component and engineering units", "The Ambattur Industrial Estate dates from 1964 and houses well over a thousand small and medium units, many in vehicle parts and engineering. Plenty of them have decades of work and a five-page website that mentions none of it."),
            ("Contractors who serve factories", "Electrical, HVAC, fire and fabrication contractors win work on proof of similar jobs. My published case study is about exactly this kind of buyer, for a contractor in other cities."),
            ("Garments and packed goods", "Clothing and food companies also run plants in the estate. Their buyers ask about capacity and compliance long before price, and those answers are usually trapped in a brochure."),
        ],
        "search_heading": "Why a good factory can be invisible online",
        "search": [
            "Industrial searches are small in number and large in value. A specification search may happen only a few times a month, yet one of those buyers can be worth a year of orders. Judging this work by visitor numbers would hide whether it is succeeding.",
            "Marketplaces such as IndiaMART take many of these searches. They are useful, but there you are one row in a list. Your own page can show the machine, the certificate and the finished part, and the enquiry comes only to you.",
            "The person who knows the answers is usually on the shop floor, not in marketing. I’d rather spend an hour with your production head than a week writing around the gaps.",
        ],
        "areas": ["Ambattur Industrial Estate", "Padi", "Korattur", "Mogappair", "Athipet", "Ayapakkam", "Avadi", "Thirumullaivoyal"],
        "areas_heading": "Ambattur and the industrial belt",
        "plan": [
            ("List what you can really make or do", "Processes, materials, sizes, certificates and past jobs, collected from the people who do the work."),
            ("Publish one page per capability", "Each with specifications, photos of your own work, limits and a request-for-quote form."),
            ("Trace each quote to its search", "So you know which capability earns its page and which one needs a different approach."),
        ],
        "services": ["seo-services", "technical-seo", "analytics-reporting"],
        "guide": ("/industries/construction-mep-contractors/", "SEO for construction and MEP contractors"),
        "faqs": [
            ("Can SEO work for a small manufacturing unit?", "It can when you make something buyers search for by name or specification. If all your work comes from two long-term customers and you’re at capacity, you probably don’t need it, and I’ll say so."),
            ("We are already on IndiaMART. Why have our own pages?", "Keep the listing if it brings orders. Your own pages do what a listing can’t: explain the process, show certificates and receive the enquiry without five competitors beside it."),
            ("Do you have results with industrial companies?", f"My published case study is an MEP contractor whose pages reached Google India page one for commercial searches in Bengaluru and Delhi NCR ({RESULTS_DATE}). It is a contractor, not a manufacturer, and not in Ambattur. The case study also lists what hadn’t worked."),
            ("How much does SEO cost for a manufacturer?", f"One-off work is {SEO_HOURLY_FEE} per hour. Monthly SEO starts at {SEO_STARTER_FEE} for up to {SEO_STARTER_HOURS} hours. A focused start is three or four capability pages, not a full rebuild."),
            ("Will you visit the factory?", "Yes, when it helps, and for a first set of capability pages it usually does. I’m based in Perungalathur, on the other side of the city, so we’d plan one useful visit and do the rest remotely."),
        ],
        "related": ["anna-nagar", "porur"],
    },
]
CHENNAI_AREA_BY_SLUG = {item["slug"]: item for item in CHENNAI_AREAS}


def chennai_area_path(slug: str) -> str:
    return f"/locations/chennai/{slug}/"


for _area in CHENNAI_AREAS:
    LABEL_LOOKUP[_area["slug"]] = _area["name"]


def chennai_area_links(*, tambaram: bool = True) -> str:
    """Inline links to Tambaram and every Chennai area page, for hub and service pages."""
    links = [(TAMBARAM["name"], TAMBARAM_PATH)] if tambaram else []
    links += [(area["name"], chennai_area_path(area["slug"])) for area in CHENNAI_AREAS]
    return " · ".join(f'<a href="{href}">SEO {"on" if name == "OMR" else "in"} {e(name)}</a>' for name, href in links)


def chennai_area_cards() -> str:
    return card_grid([
        {"title": area["name"], "text": area["short"], "href": chennai_area_path(area["slug"]), "link_label": f'SEO {"on" if area["slug"] == "omr" else "in"} {area["name"]}'}
        for area in CHENNAI_AREAS
    ], 3)


def chennai_area_page(area: dict) -> None:
    path = chennai_area_path(area["slug"])
    label = area["name"]
    where = "on" if area["slug"] == "omr" else "in"
    service_schema = {
        "@type": "Service",
        "@id": BASE_URL + path + "#service",
        "name": f"SEO services {where} {label}, Chennai",
        "serviceType": "Search engine optimization",
        "description": area["description"],
        "provider": {"@id": BUSINESS_ID},
        "areaServed": {
            "@type": "Place",
            "name": f"{label}, Chennai",
            "sameAs": WIKI + area["wiki"],
            "containedInPlace": LOCATION_PLACES["chennai"],
        },
        "url": BASE_URL + path,
    }
    buyer_rows = "".join(
        f'<tr><th scope="row">{e(who)}</th><td>{e(query)}</td><td>{e(answer)}</td></tr>'
        for who, query, answer in area["buyers"]
    )
    economy_cards = [{"title": title, "text": text} for title, text in area["economy"]]
    search_paragraphs = "".join(f"<p>{e(paragraph)}</p>" for paragraph in area["search"])
    service_items = "".join(
        f'<li><span aria-hidden="true">✓</span><span><a href="/services/{slug}/">{e(SERVICE_BY_SLUG[slug]["name"])}</a></span></li>' for slug in area["services"]
    )
    guide_href, guide_label = area["guide"]
    related = " and ".join(
        f'<a class="text-link" href="{chennai_area_path(slug)}">SEO {"on" if slug == "omr" else "in"} {e(LABEL_LOOKUP[slug])}</a>' for slug in area["related"]
    )
    main = f'''{page_hero(
        path=path,
        eyebrow=f"Chennai · {label}",
        title=area["h1"],
        lede=area["lede"],
        meta=area["meta"],
        hero_cta=True,
        tag_html=status_tag("home", "Home city"),
    )}

<section class="section section--tight">
  <div class="container">
    {answer_block(area["answer"])}
  </div>
</section>

<section class="section">
  <div class="container">
    {section_header("Your buyers", area["buyers_title"], "Typical searches, to show the pattern. Your own Search Console data decides the real list.")}
    <div class="table-wrap">
      <table class="data-table">
        <caption class="visually-hidden">{e(area["buyers_title"])}</caption>
        <thead><tr><th scope="col">Who is searching</th><th scope="col">What they might type</th><th scope="col">What should answer it</th></tr></thead>
        <tbody>{buyer_rows}</tbody>
      </table>
    </div>
  </div>
</section>

{inline_review_section(form_location=f'area-{area["slug"]}', title=f"Business {where} {label}? Send your website", text="Tell me who you want to hear from. You’ll get the three changes I’d make first, in writing.")}

<section class="section">
  <div class="container">
    {section_header("Local market", f"What is different about {label}")}
    {card_grid(economy_cards, 3)}
  </div>
</section>

<section class="section section--surface">
  <div class="container split-section">
    <div class="prose">
      <h2>{e(area["search_heading"])}</h2>
      {search_paragraphs}
    </div>
    <aside class="aside-panel">
      <p class="eyebrow">Areas covered</p>
      <h3>{e(area["areas_heading"])}</h3>
      {place_list(area["areas"])}
    </aside>
  </div>
</section>

<section class="section">
  <div class="container split-section">
    <div>
      <h2>Where I’d start</h2>
      {numbered_steps(area["plan"])}
    </div>
    <aside class="aside-panel">
      <p class="eyebrow">Services</p>
      <h3>What this usually needs</h3>
      <ul class="check-list">{service_items}</ul>
      <p>Also useful: <a class="text-link" href="{guide_href}">{e(guide_label)}</a>.</p>
    </aside>
  </div>
</section>

<section class="section section--surface">
  <div class="container prose">
    <h2>Results you can check</h2>
    <p>I don’t have a published {e(label)} client result yet. My dated case study is an MEP contractor in other Indian cities, and it includes the searches that hadn’t reached page one. <a href="{CASE_STUDY_URL}">Read the case study →</a></p>
  </div>
</section>

{location_pricing()}

<section class="section">
  <div class="container">
    {section_header("Questions", f"SEO {where} {label}: common questions")}
    {faq_html(area["faqs"])}
  </div>
</section>

<section class="section section--surface">
  <div class="container prose">
    <p>For the whole city, see <a class="text-link" href="/locations/chennai/">freelance SEO expert in Chennai</a>. Nearby: {related}.</p>
  </div>
</section>
'''
    write_page(
        path=path,
        title=area["title"],
        description=area["description"],
        main=main,
        schema_extra=[service_schema, faq_schema(area["faqs"])],
    )


# ---------------------------------------------------------------------------
# Calicut: "digital marketer in Calicut" page (owner go-ahead, 23 Dec 2026).
# The competitor jijojosephseo.in earns most of its traffic from "digital marketer
# in Calicut". This page targets that hiring intent; /locations/kerala/calicut/
# keeps "freelance SEO expert in Calicut". No Calicut client result exists yet,
# and the page says so; add one with its dates when there is one.
# ---------------------------------------------------------------------------
CALICUT_DM_PATH = "/locations/kerala/calicut/digital-marketer/"
CALICUT_PATH = "/locations/kerala/calicut/"
KOCHI_DM_PATH = "/locations/kerala/kochi/digital-marketer/"
CALICUT_DM = {
    "title": "Digital Marketer in Calicut (Kozhikode) | Sreejith Digital",
    "description": (
        f"Hire one digital marketer in Calicut (Kozhikode): SEO, Google Ads, website fixes and enquiry tracking "
        f"in one plan. From {SEO_STARTER_FEE}/month, dated proof."
    ),
    "h1": "Digital marketer in Calicut",
    "lede": (
        "If you run a Calicut business and want more enquiries from Google, you can hire one digital marketer who plans "
        "and does the search work: SEO, Google Ads, website fixes and tracking. I work remotely from Chennai, I’m from "
        "Thrissur, and you deal with me directly, not an account manager."
    ),
    "answer": (
        f"{OWNER_NAME} is an independent digital marketer for Calicut (Kozhikode) businesses, working remotely in Malayalam or "
        f"English. The work covers search: SEO, Google Ads, website fixes and enquiry tracking. Monthly SEO starts at "
        f"{SEO_STARTER_FEE} for up to {SEO_STARTER_HOURS} hours, Google Ads management from ₹20,000, and one-off help is "
        f"{SEO_HOURLY_FEE} an hour. I don’t run social media accounts, and I have no office in Calicut."
    ),
    "scope": [
        ("SEO and Google Maps", "Search pages, your Google Business Profile and local listings, so people searching for what you sell in Kozhikode find you first.", "/services/seo-services/", "SEO services"),
        ("Google Ads", "Search campaigns for services and products that have urgent, high-intent buyers. Your ad spend goes to Google; my fee is separate.", "/services/google-ads-management/", "Google Ads management"),
        ("Website fixes", "Speed, page structure and clear enquiry paths on the site you have, or a rebuild when the site is holding the business back.", "/services/website-design/", "Website design"),
        ("Tracking and reports", "Calls, forms and WhatsApp clicks traced to the page or campaign that produced them, reported monthly with dates.", "/services/analytics-reporting/", "Analytics and reporting"),
    ],
    "fit": [
        "You sell to people in Calicut, north Kerala or Malayali buyers in the Gulf, and Google is where they look.",
        "You want one accountable person for SEO, ads and the website, not three suppliers.",
        "You can share Search Console, Google Business Profile and analytics access, or let me set them up.",
        "You want reports tied to enquiries, not only rankings.",
    ],
    "not_fit": [
        "You want Instagram, Facebook or YouTube accounts run for you. I don’t do that.",
        "You need a team on call, a studio shoot or print and hoardings. An agency suits that better.",
        "You want a guaranteed ranking or a fixed number of leads. Nobody honest can promise either.",
    ],
    "steps": [
        ("Free written review", "Send your website and what you sell. You get the three changes I’d make first, in writing, usually within one business day."),
        ("Baseline before changes", "I record where you stand: Search Console, your Google profile, the map results and who is winning. It is dated, so progress can be checked later."),
        ("Fix the money pages", "The few pages, listings and campaigns that decide enquiries get fixed first. Many Calicut businesses win more from one clear service page and a complete profile than from ten blog posts."),
        ("Report monthly", "A dated note on what changed, what it produced in calls and forms, and what comes next. Where something didn’t work, it says so."),
    ],
    "faqs": [
        ("What does a digital marketer in Calicut actually do?",
         "In my case, the search side: SEO so you appear on Google and Maps, Google Ads for buyers ready to act, website fixes so visitors can enquire, and tracking so you know what produced each call or form. I don’t manage social media accounts."),
        ("Should I hire a digital marketer, an SEO expert or an agency in Calicut?",
         "Hire an SEO expert if search is the only gap. Hire a digital marketer like me if you want SEO, Google Ads and the website handled together by one person. Choose an agency if you also need social media, design and video from a team. My Calicut SEO page covers the SEO-only route."),
        ("How much does a digital marketer cost in Calicut?",
         f"My published fees are {SEO_HOURLY_FEE} per hour for one-off help, monthly SEO from {SEO_STARTER_FEE} for up to {SEO_STARTER_HOURS} hours, and Google Ads management from ₹20,000 a month plus your ad spend. Larger plans give more time. The work is agreed in writing before we start."),
        ("Can you show results from a Calicut client?",
         f"Not yet, and I won’t pretend otherwise. My published client result is an MEP contractor in other cities: five commercial terms on Google India page 1, recorded {RESULTS_DATE}, with the terms that had not reached page 1 listed beside them. A Calicut result will appear here with its dates when there is one."),
        ("Do you have an office in Calicut?",
         "No. I’m from Thrissur and based in Chennai, and I work with Calicut businesses remotely, by call or WhatsApp. I can meet in person when I’m in Kerala. I won’t list an address I don’t have."),
        ("Will you guarantee first-page rankings or a number of leads?",
         "No. Rankings depend on your competition, your site and Google. I promise a written baseline, clear work, honest dated reporting and the same person on your account throughout."),
        ("Should my site say Calicut or Kozhikode?",
         "Both, in different places. Most people type “Calicut”, so use it in titles and headings. Use “Kozhikode” in your address and Google Business Profile, which follow the official name."),
        ("Can you reach customers in the Gulf as well as in Calicut?",
         "Yes. Many Calicut businesses sell to families and buyers abroad. That means pages that answer remote questions such as price, delivery and documents, and reports that split enquiries by country so you can see what the Gulf audience is worth."),
    ],
}

LABEL_LOOKUP["digital-marketer"] = "Digital marketer"




def calicut_digital_marketer_page() -> None:
    path = CALICUT_DM_PATH
    data = CALICUT_DM
    calicut = KERALA_CITY_BY_SLUG["calicut"]
    service_schema = {
        "@type": "Service",
        "@id": BASE_URL + path + "#service",
        "name": "Digital marketing for Calicut (Kozhikode) businesses",
        "serviceType": "Digital marketing: SEO, Google Ads, website optimisation and analytics",
        "description": data["description"],
        "provider": {"@id": BUSINESS_ID},
        "areaServed": city_place(calicut),
        "url": BASE_URL + path,
    }
    scope_cards = [
        {"tag": "Included", "title": title, "text": text, "href": href, "link_label": label}
        for title, text, href, label in data["scope"]
    ]
    main = f'''{page_hero(
        path=path,
        eyebrow="Kerala · Calicut (Kozhikode)",
        title=data["h1"],
        lede=data["lede"],
        meta=["SEO · Google Ads · website · tracking", "Malayalam or English", "From " + SEO_STARTER_FEE + " a month"],
        hero_cta=True,
        tag_html=status_tag("home", "Home state"),
    )}

<section class="section section--tight">
  <div class="container">
    {answer_block(data["answer"])}
  </div>
</section>

<section class="section">
  <div class="container">
    {section_header("What you get", "One digital marketer for the search work", "Four parts, planned together so they don’t pull against each other.")}
    {card_grid(scope_cards, 4)}
  </div>
</section>

<section class="section section--surface">
  <div class="container split-section">
    <div>
      <h2>Is this right for your Calicut business?</h2>
      <p class="lead">Honest fit check, before either of us spends money.</p>
      <h3>It suits you if</h3>
      {check_list(data["fit"])}
    </div>
    <aside class="aside-panel">
      <p class="eyebrow">Not the right fit</p>
      <h3>Look elsewhere if</h3>
      {dash_list(data["not_fit"])}
    </aside>
  </div>
</section>

<section class="section">
  <div class="container split-section">
    <div>
      <h2>How I’d start with a Calicut business</h2>
      <p class="lead">What happens between your first message and your first monthly report.</p>
      {numbered_steps(data["steps"])}
    </div>
    <aside class="aside-panel">
      <p class="eyebrow">Working together</p>
      <h3>Remote, direct, dated</h3>
      {check_list(["One person on your account, not an account manager", "A written baseline before any change", "Calls in Malayalam or English; meetings when I’m in Kerala", "Reports that separate local, Kerala and Gulf enquiries"])}
    </aside>
  </div>
</section>

<section class="section section--surface">
  <div class="container prose-layout">
    <div class="prose">
      <h2>Results you can check</h2>
      <p>I don’t have a published Calicut client result yet, so I won’t show one. What I can show is dated work for an MEP contractor in other Indian cities. On {e(RESULTS_DATE)}, its pages held these positions on Google India, counting organic results only:</p>
      {rankings_table(CLIENT_RANKINGS, f"Mindtech Solutions, Google India, {RESULTS_DATE}")}
      <p>It started in August 2026 with none of 15 priority keywords producing a reportable impression. Six terms, including the Hyderabad and Chennai MEP pages, had not reached page 1 when I checked, and the case study lists them. A first Calicut result will be added here with its dates and method.</p>
      <p><a href="{CASE_STUDY_URL}">Read the full case study, including what hasn’t worked yet →</a></p>
    </div>
    <aside class="aside-panel">
      <p class="eyebrow">Hiring checklist</p>
      <h3>Before you hire anyone, ask for</h3>
      {check_list(["The page that ranked", "The date it was recorded", "What didn’t work, and why"])}
    </aside>
  </div>
</section>

{inline_review_section(form_location="city-calicut-digital-marketer", title="Business in Calicut? Send your website", text="Tell me what you sell and where your buyers are. You’ll get the three changes I’d make first, in writing.")}

{location_pricing()}

<section class="section">
  <div class="container">
    {section_header("Questions", "Hiring a digital marketer in Calicut: common questions")}
    {faq_html(data["faqs"])}
  </div>
</section>

<section class="section section--surface">
  <div class="container prose">
    <p>If search engine optimisation alone is what you need, see <a class="text-link" href="{CALICUT_PATH}">freelance SEO expert in Calicut</a>. For how I work across the state, see <a class="text-link" href="/locations/kerala/">freelance SEO consultant in Kerala</a>, <a class="text-link" href="{HIRE_URL}">how hiring me works</a> and <a class="text-link" href="/resources/seo-cost-india/">what SEO costs in India</a>.</p>
    <p>Nearby: <a class="text-link" href="/locations/kerala/malappuram/">Malappuram</a>, <a class="text-link" href="/locations/kerala/kannur/">Kannur</a> and <a class="text-link" href="/locations/kerala/thrissur/">Thrissur</a>.</p>
  </div>
</section>
'''
    write_page(
        path=path,
        title=data["title"],
        description=data["description"],
        main=main,
        schema_extra=[service_schema, faq_schema(data["faqs"])],
        body_class="kerala-review-journey",
    )


# Kochi: "freelance digital marketer in kochi" is the most-searched freelancer
# phrase found for Kerala or Tamil Nadu (Semrush India, 29 Dec 2026: 880 a month).
KOCHI_DM = {
    "title": "Freelance Digital Marketer in Kochi | Sreejith Digital",
    "description": (
        f"Freelance digital marketer for Kochi and Ernakulam firms: SEO, Google Ads and tracking from one person. "
        f"SEO from {SEO_STARTER_FEE}/month. No social media."
    ),
    "h1": "Freelance digital marketer in Kochi",
    "lede": (
        "Does your website get visits but no enquiries? Do your ads cost more than they bring in, or can nobody say which is "
        "working? I help Kochi businesses fix the Google side of all three, and I’m the person who does the work."
    ),
    "answer": (
        f"{OWNER_NAME} is a freelance digital marketer who works with Kochi and Ernakulam businesses remotely from Chennai, in "
        f"Malayalam or English. He handles SEO, Google Ads and enquiry tracking. SEO starts at {SEO_STARTER_FEE} a month for up to "
        f"{SEO_STARTER_HOURS} hours, Google Ads management at ₹20,000 a month plus ad spend, and one-off help is {SEO_HOURLY_FEE} an hour. "
        "He does not run social media accounts and has no office in Kochi."
    ),
    "choices": [
        ("A software or services firm in Kakkanad", "SEO, then case-study pages", "Your buyers compare suppliers over weeks and are often outside Kerala, so pages keep working after an ad budget stops."),
        ("A contractor or fit-out firm in Kalamassery", "SEO on trade pages, with a small Google Ads test", "Ads show within days which trades bring quote requests. Those trades then get the best pages."),
        ("A clinic or home-service business in Edappally or Vyttila", "Google Business Profile first", "People choose from the map, by distance and reviews, before they open a website."),
        ("An exporter using Cochin Port", "Product and grade pages", "Overseas buyers search by product, grade and certificate. The word Kochi rarely appears."),
        ("A stay in Fort Kochi", "Own booking page, then ads in season", "You pay for direct bookings only in the weeks when travellers are planning."),
    ],
    "brief": [
        ("Your last three enquiries", "Where each one came from, if you know. This often shows the real problem faster than any report."),
        ("What a customer is worth", "A rough figure is enough. It decides whether Google Ads can pay for itself."),
        ("Access, not passwords", "Invite me as a user to Search Console, Google Ads and your Google Business Profile. You keep ownership of every account."),
    ],
    "steps": [
        ("Week 1: find the leak", "I check whether calls, forms and WhatsApp clicks are being counted, and which pages people leave from."),
        ("Weeks 2 to 4: fix what buyers see first", "One or two service pages, your Google profile and, if you run ads, the searches that waste money."),
        ("Month 2 onwards: put time where enquiries come from", "Each month you get one page: what changed, what it brought in and what I would stop."),
    ],
    "faqs": [
        ("How much does a freelance digital marketer charge in Kochi?",
         f"Fees vary widely, so ask what the hours cover. Mine are published: {SEO_HOURLY_FEE} per hour for one-off work, SEO from {SEO_STARTER_FEE} a month for up to {SEO_STARTER_HOURS} hours, and Google Ads management from ₹20,000 a month. Your ad spend is paid to Google separately."),
        ("Will you manage our Instagram and Facebook pages?",
         "No. I work on Google search, Google Maps, Google Ads and the website. If social media is your main channel, hire someone who shows you accounts they have grown. Some firms use a social media person and me side by side."),
        ("Freelancer or digital marketing agency in Kochi: which suits a small firm?",
         "A freelancer suits you when the budget covers one or two channels and you want to talk to the person doing the work. An agency suits you when you need design, video, social media and ads at the same time, or cover when someone is on leave."),
        ("Do we keep our accounts and data if we stop?",
         "Yes. The website, Google Ads account, Search Console and Business Profile stay in your name from the first day. I’m added as a user, and you can remove me at any time."),
        ("Do you have a Kochi office or a Kochi case study?",
         "Neither. I’m from Thrissur and based in Chennai, and I can meet when I’m in Kerala. My published result is for a contractor in other Indian cities. A Kochi result will be shown here, with its date, when there is one."),
    ],
}


def kochi_digital_marketer_page() -> None:
    path = KOCHI_DM_PATH
    data = KOCHI_DM
    service_schema = {
        "@type": "Service",
        "@id": BASE_URL + path + "#service",
        "name": "Freelance digital marketing for Kochi (Ernakulam) businesses",
        "serviceType": "Digital marketing: SEO, Google Ads and analytics",
        "description": data["description"],
        "provider": {"@id": BUSINESS_ID},
        "areaServed": city_place(KERALA_CITY_BY_SLUG["kochi"]),
        "url": BASE_URL + path,
    }
    rows = "".join(
        f'<tr><th scope="row">{e(who)}</th><td>{e(first)}</td><td>{e(why)}</td></tr>' for who, first, why in data["choices"]
    )
    brief_cards = [{"title": title, "text": text} for title, text in data["brief"]]
    main = f'''{page_hero(
        path=path,
        eyebrow="Kerala · Kochi (Ernakulam)",
        title=data["h1"],
        lede=data["lede"],
        meta=["SEO · Google Ads · tracking", "Malayalam or English", "One person, no hand-offs"],
        hero_cta=True,
        tag_html=status_tag("home", "Home state"),
    )}

<section class="section section--tight">
  <div class="container">
    {answer_block(data["answer"])}
  </div>
</section>

<section class="section">
  <div class="container">
    {section_header("Where to start", "What I’d do first, by type of Kochi business", "Buying every service at once is the usual waste. Most firms should start with one.")}
    <div class="table-wrap">
      <table class="data-table">
        <caption class="visually-hidden">First step by type of Kochi business</caption>
        <thead><tr><th scope="col">Your business</th><th scope="col">Start with</th><th scope="col">Why</th></tr></thead>
        <tbody>{rows}</tbody>
      </table>
    </div>
  </div>
</section>

{inline_review_section(form_location="city-kochi-digital-marketer", title="Not sure which one you are? Send your website", text="Tell me what you sell and what an enquiry is worth to you. I’ll reply in writing with the first three changes.")}

<section class="section section--surface">
  <div class="container">
    {section_header("Before we talk", "Three things that make the first call useful")}
    {card_grid(brief_cards, 3)}
  </div>
</section>

<section class="section">
  <div class="container split-section">
    <div>
      <h2>The first two months</h2>
      {numbered_steps(data["steps"])}
    </div>
    <aside class="aside-panel">
      <p class="eyebrow">Not included</p>
      <h3>Hire someone else for</h3>
      {dash_list(["Running Instagram, Facebook or YouTube", "Video shoots, print and hoardings", "A guaranteed rank or number of leads"])}
      <p><a class="text-link" href="{CASE_STUDY_URL}">See dated results, including the misses</a></p>
    </aside>
  </div>
</section>

{location_pricing()}

<section class="section">
  <div class="container">
    {section_header("Questions", "Hiring a freelance digital marketer in Kochi")}
    {faq_html(data["faqs"])}
  </div>
</section>

<section class="section section--surface">
  <div class="container prose">
    <p>Only need search? See <a class="text-link" href="/locations/kerala/kochi/">freelance SEO expert in Kochi</a>. For the whole state, see <a class="text-link" href="/locations/kerala/">SEO freelancer in Kerala</a>. You can also read about <a class="text-link" href="/services/google-ads-management/">Google Ads management</a> and <a class="text-link" href="/resources/seo-vs-google-ads-india/">SEO or Google Ads first</a>.</p>
  </div>
</section>
'''
    write_page(
        path=path,
        title=data["title"],
        description=data["description"],
        main=main,
        schema_extra=[service_schema, faq_schema(data["faqs"])],
        body_class="kerala-review-journey",
    )


def niche_cards(slugs: list[str]) -> str:
    cards = [
        {
            "title": NICHE_BY_SLUG[slug]["crumb"],
            "text": NICHE_BY_SLUG[slug]["short"],
            "href": f"/industries/{slug}/",
            "link_label": "See the sector page",
            "image": True,
        }
        for slug in slugs
    ]
    return card_grid(cards, 3) if len(cards) > 2 else card_grid(cards, 2, layout="tiles")


def niche_cards_block(slugs: list[str], *, title: str, text: str) -> str:
    """Sector-page cards inside an existing section of a city, state or service page."""
    return f'''<div class="niche-links">
    {section_header("By sector", title, text)}
    {niche_cards(slugs)}
    </div>'''


def niche_area_place(niche: dict) -> list[dict]:
    if niche["area"] == "chennai":
        return [LOCATION_PLACES["chennai"], tambaram_place()]
    return [STATE_PLACES["Kerala"]] + [
        city_place(STATE_CITY_BY_SLUG["kerala"][slug], "kerala") for slug in niche["cities"]
    ]


def niche_page(niche: dict) -> None:
    path = f'/industries/{niche["slug"]}/'
    service_schema = {
        "@type": "Service",
        "@id": BASE_URL + path + "#service",
        "name": niche["h1"],
        "serviceType": "Search engine optimization",
        "description": niche["description"],
        "provider": {"@id": BUSINESS_ID},
        "audience": {"@type": "BusinessAudience", "audienceType": niche["audience"]},
        "areaServed": niche_area_place(niche),
        "url": BASE_URL + path,
    }
    search_rows = demand_rows(niche["searches"])
    work_cards = [{"title": title, "text": text} for title, text in niche["work"]]
    service_cards = [
        {
            "title": SERVICE_BY_SLUG[slug]["name"],
            "text": SERVICE_BY_SLUG[slug]["short"],
            "href": f"/services/{slug}/",
            "link_label": "See the service",
        }
        for slug in niche["services"]
    ]
    if niche["area"] == "chennai":
        place_links = (
            f'<a class="text-link" href="{TAMBARAM_PATH}">SEO in Tambaram</a>, '
            '<a class="text-link" href="/locations/chennai/">freelance SEO expert in Chennai</a>'
        )
        meet_line = f"I live in {OWNER_LOCALITY}, near Tambaram, so meetings in south Chennai are easy."
    else:
        city_links = ", ".join(
            f'<a class="text-link" href="/locations/kerala/{slug}/">{e(STATE_CITY_BY_SLUG["kerala"][slug]["name"])}</a>'
            for slug in niche["cities"]
        )
        place_links = f'{city_links} and <a class="text-link" href="/locations/kerala/">freelance SEO in Kerala</a>'
        meet_line = f"I’m from {OWNER_ORIGIN.split(',')[0]}, so calls in Malayalam are easy, and we can meet when I’m in Kerala."
    proof = niche["proof"].format(date=RESULTS_DATE)
    main = f'''{page_hero(
        path=path,
        eyebrow=niche["eyebrow"],
        title=niche["h1"],
        lede=niche["lede"],
        meta=niche["hero_meta"],
        hero_cta=True,
    )}

<section class="section section--tight">
  <div class="container">
    {answer_block(niche["answer"])}
  </div>
</section>

{inline_review_section(form_location=niche["form_location"], title=niche["form_title"], text=niche["form_text"])}

<section class="section">
  <div class="container split-section">
    <div>
      {section_header("Search demand", niche["search_title"], niche["search_intro"])}
      <div class="table-wrap">
        <table class="data-table data-table--bars">
          <caption class="visually-hidden">{e(niche["search_title"])}: average monthly searches in India</caption>
          <thead><tr><th scope="col">Search</th><th scope="col" class="num">Searches a month</th></tr></thead>
          <tbody>{search_rows}</tbody>
        </table>
      </div>
      <p class="table-note">Average monthly searches in India, exact phrase, from Semrush on {e(SEMRUSH_DATE)}. Searches with “near me” or a locality add to these. {e(niche["search_note"])}</p>
    </div>
    <aside class="aside-panel">
      <p class="eyebrow">Where enquiries are lost</p>
      <h3>Before anyone calls you</h3>
      <p>{e(niche["leaks_intro"])}</p>
      {dash_list(niche["leaks"])}
    </aside>
  </div>
</section>

<section class="section section--surface">
  <div class="container">
    {section_header("What I do", "From the first search to a booked enquiry", "Rankings matter only when the page they lead to turns a visit into a call, a form or a booking.")}
    {journey_graphic()}
    {card_grid(work_cards, 3)}
  </div>
</section>

<section class="section">
  <div class="container split-section">
    <div>
      <h2>What the free audit covers</h2>
      <p class="lead">A written review of your site, your Google profile and your competitors, with the three changes I’d make first.</p>
      {audit_graphic()}
      {check_list(niche["audit"])}
      <p><a class="btn btn--primary" href="#review-form">Request the free audit <span aria-hidden="true">→</span></a></p>
    </div>
    <aside class="aside-panel">
      <p class="eyebrow">A good fit</p>
      <h3>When this works well</h3>
      {check_list(niche["fit"])}
      <p class="eyebrow">Not a fit</p>
      {dash_list(niche["not_fit"])}
    </aside>
  </div>
</section>

<section class="section section--surface">
  <div class="container prose-layout">
    <div class="prose">
      <h2>Results you can check</h2>
      <p>{e(proof)}</p>
      <p><a href="{CASE_STUDY_URL}">Read the case study, including what hasn’t reached page 1 yet →</a></p>
    </div>
    <aside class="aside-panel">
      <p class="eyebrow">Working together</p>
      <h3>One person, start to finish</h3>
      {check_list(["A written baseline before any change", "Calls in English or Malayalam", meet_line, "Reporting tied to enquiries, not just rankings"])}
    </aside>
  </div>
</section>

{location_pricing()}

<section class="section">
  <div class="container">
    {section_header("Questions", f'{niche["h1"]}: common questions')}
    {faq_html(niche["faqs"])}
  </div>
</section>

<section class="section section--surface">
  <div class="container">
    {section_header("Related services", "The services this work draws on")}
    {card_grid(service_cards, 3)}
    <p>Nearby pages: {place_links}, or <a class="text-link" href="/services/seo-consulting/">work with me as an independent SEO consultant</a>.</p>
  </div>
</section>

{cta_section(*niche["cta"])}
'''
    write_page(
        path=path,
        title=niche["title"],
        description=niche["description"],
        main=main,
        schema_extra=[service_schema, faq_schema(niche["faqs"])],
    )


# --- Published SEO prices in Kerala (counted 31 Dec 2026) ---------------------
# The CSV is both the public download and the only source of the figures on
# /resources/seo-cost-kerala/, so the page can never disagree with the file.
KERALA_PRICES_FILE = "/assets/data/kerala-seo-prices-2026-12.csv"
KERALA_PRICES_DATE = "31 December 2026"
KERALA_PRICES_MONTH = "December 2026"
INDIA_PRICES_URL = "https://ndcompany.in/blogs/seo-cost-india"


def middle_half(values: list[int]) -> tuple[float, float, float]:
    """Lower quarter, middle and upper quarter, by the same rule as a spreadsheet's QUARTILE."""
    ordered = sorted(values)

    def at(share: float) -> float:
        place = (len(ordered) - 1) * share
        low = int(place)
        high = min(low + 1, len(ordered) - 1)
        return ordered[low] + (ordered[high] - ordered[low]) * (place - low)

    return at(0.25), at(0.5), at(0.75)


def rupees(value: float) -> str:
    return f"₹{int(value + 0.5):,}"


def price_summary(values: list[int]) -> dict:
    low, middle, high = middle_half(values)
    return {
        "count": len(values), "middle": rupees(middle), "half": f"{rupees(low)} to {rupees(high)}",
        "range": f"{rupees(min(values))} to {rupees(max(values))}", "low": low, "high": high,
        "min": rupees(min(values)), "max": rupees(max(values)),
    }


def kerala_prices() -> dict:
    with (SITE_ROOT / KERALA_PRICES_FILE.lstrip("/")).open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    providers: dict[str, dict] = {}
    for row in rows:
        entry = providers.setdefault(row["provider"], {**row, "plans": []})
        entry["plans"].append(int(row["price_inr_per_month"]))
    items = list(providers.values())
    every = [price for item in items for price in item["plans"]]
    first = [min(item["plans"]) for item in items]
    three = [sorted(item["plans"]) for item in items if len(item["plans"]) >= 3]
    per_keyword = [
        int(row["price_inr_per_month"]) / int(row["max_keywords"]) for row in rows if row["max_keywords"]
    ]
    return {
        "items": items, "all": every, "first": first,
        "all_summary": price_summary(every), "first_summary": price_summary(first),
        "second_summary": price_summary([plans[1] for plans in three]),
        "top_summary": price_summary([plans[-1] for plans in three]),
        "keyword_summary": price_summary(per_keyword), "keyword_middle": middle_half(per_keyword)[1],
        "keyword_providers": len({row["provider"] for row in rows if row["max_keywords"]}),
        "gst_extra": sum(item["gst"] == "extra" for item in items),
        "monthly_exit": sum(item["commitment"] == "can leave monthly" for item in items),
        "minimum_term": sum(item["commitment"] == "minimum term" for item in items),
    }


KERALA_PRICES = kerala_prices()
KP_COUNT = len(KERALA_PRICES["items"])
KP_PLANS = len(KERALA_PRICES["all"])


def price_table(caption: str, head: list[str], rows: list[list[str]], note: str = "") -> str:
    """A small figures table: the first column names the row, the rest are numbers."""
    labels = head[1:]
    head_html = f'<th scope="col">{e(head[0])}</th>' + "".join(f'<th scope="col" class="num">{e(cell)}</th>' for cell in labels)
    body = "".join(
        f'<tr><th scope="row">{e(row[0])}</th>'
        + "".join(f'<td class="num" data-label="{e(label)}">{e(cell)}</td>' for label, cell in zip(labels, row[1:]))
        + "</tr>"
        for row in rows
    )
    note_html = f'<p class="table-note">{e(note)}</p>' if note else ""
    return f'''<div class="table-wrap">
    <table class="data-table data-table--stack data-table--figures">
      <caption class="visually-hidden">{e(caption)}</caption>
      <thead><tr>{head_html}</tr></thead>
      <tbody>{body}</tbody>
    </table>
  </div>
  {note_html}'''


def price_strip() -> str:
    """Every published plan as one dot, on a scale where each step is the same percentage rise."""
    prices = KERALA_PRICES["all"]
    low, high = math.log(min(prices)), math.log(max(prices))
    columns, step, pitch, radius = 26, 24, 21, 9
    width = columns * step

    def share(price: float) -> float:
        return (math.log(price) - low) / (high - low)

    stacks: dict[int, list[int]] = {}
    for price in sorted(prices):
        stacks.setdefault(min(int(share(price) * columns), columns - 1), []).append(price)
    height = max(len(stack) for stack in stacks.values()) * pitch + 6
    dots = []
    for column, stack in sorted(stacks.items()):
        label = rupees(stack[0]) if stack[0] == stack[-1] else f"{rupees(stack[0])} to {rupees(stack[-1])}"
        circles = "".join(
            f'<circle cx="{column * step + step / 2:g}" cy="{height - 3 - radius - index * pitch}" r="{radius}"/>'
            for index in range(len(stack))
        )
        dots.append(f'<g><title>{label}: {len(stack)} {"plan" if len(stack) == 1 else "plans"}</title>{circles}</g>')
    summary = KERALA_PRICES["all_summary"]
    band_start, band_end = share(summary["low"]) * width, share(summary["high"]) * width
    ticks = "".join(
        f'<span style="left:{share(price) * 100:.2f}%">{rupees(price)}</span>' for price in (2000, 5000, 10000, 20000, 50000)
    )
    return f'''<figure class="price-strip">
    <figcaption><strong>{len(prices)} published monthly prices</strong><span>One dot is one plan. The shaded band holds the middle half: {summary["half"]}.</span></figcaption>
    <div class="price-strip__plot">
      <svg viewBox="0 0 {width} {height}" role="img" aria-label="{len(prices)} monthly SEO prices from {summary["min"]} to {summary["max"]}, half of them between {summary["half"].replace(" to ", " and ")}. The tables below give the same figures.">
        <rect class="price-strip__band" x="{band_start:.1f}" y="0" width="{band_end - band_start:.1f}" height="{height}"/>
        {"".join(dots)}
      </svg>
      <div class="price-strip__marker" data-quote-marker hidden><span>Your quote</span></div>
    </div>
    <div class="price-strip__axis" aria-hidden="true">{ticks}</div>
  </figure>'''


def quote_check() -> str:
    first = KERALA_PRICES["first_summary"]
    data = {
        "all": sorted(KERALA_PRICES["all"]), "first": sorted(KERALA_PRICES["first"]),
        "firstLow": first["low"], "firstHigh": first["high"],
        "topMiddle": middle_half([max(i["plans"]) for i in KERALA_PRICES["items"] if len(i["plans"]) >= 3])[1],
        "keywordMiddle": KERALA_PRICES["keyword_middle"],
    }
    return f'''<div class="quote-check" data-quote-check data-clarity-mask="true">
    <form class="quote-check__form" data-quote-form novalidate hidden>
      <div class="field">
        <label for="quote-price">Monthly price you were quoted (₹)</label>
        <input id="quote-price" name="quote_price" type="text" inputmode="numeric" autocomplete="off" maxlength="12" placeholder="12,000" aria-describedby="quote-error">
      </div>
      <div class="field">
        <label for="quote-keywords">Keywords included (optional)</label>
        <input id="quote-keywords" name="quote_keywords" type="text" inputmode="numeric" autocomplete="off" maxlength="4" placeholder="10">
      </div>
      <button class="btn btn--primary" type="submit">Check my quote</button>
      <p class="quote-check__error" id="quote-error" role="alert" data-quote-error></p>
    </form>
    <div class="quote-check__result" role="status" data-quote-result></div>
    {price_strip()}
    <script type="application/json" data-quote-data>{json.dumps(data)}</script>
  </div>
  <p class="table-note">The check runs in your browser. What you type is not sent to me or stored.</p>
  <script src="/assets/js/quote-check.js?v={ASSET_VERSION}" defer></script>'''


def kerala_price_sections() -> list[dict]:
    data = KERALA_PRICES
    every, first, second, top = (data[key] for key in ("all_summary", "first_summary", "second_summary", "top_summary"))
    three = second["count"]

    def group(field: str, value: str) -> tuple[dict, dict]:
        chosen = [item for item in data["items"] if item[field] == value]
        return price_summary([min(item["plans"]) for item in chosen]), price_summary([p for item in chosen for p in item["plans"]])

    solo_first, solo_all = group("type", "freelancer or consultant")
    firm_first, firm_all = group("type", "agency or company")
    areas = [(name, *group("area", name)) for name in ("Kochi and Ernakulam", "North Kerala", "Thiruvananthapuram")]
    covered = sum(area[1]["count"] for area in areas)
    bands = [(0, 5000, "Under ₹5,000"), (5000, 10000, "₹5,000 to ₹9,999"), (10000, 15000, "₹10,000 to ₹14,999"),
             (15000, 25000, "₹15,000 to ₹24,999"), (25000, 50000, "₹25,000 to ₹49,999"), (50000, 10**9, "₹50,000 and above")]
    band_rows = demand_rows([(label, str(sum(low <= price < high for price in data["all"]))) for low, high, label in bands])
    keyword = data["keyword_summary"]
    silent = KP_COUNT - data["gst_extra"]
    no_term = KP_COUNT - data["monthly_exit"] - data["minimum_term"]
    plans = "".join(
        f'<li><strong>{e(plan["title"])}</strong>: {e(plan["price"])} a month for up to {plan["hours"]} hours.</li>' for plan in SEO_PLANS
    )
    return [
        {
            "heading": f"Check your quote against {KP_PLANS} published prices",
            "paragraphs": ["Type the monthly price you were given. You will see where it sits and what to ask next."],
            "bullets": [],
            "html": quote_check(),
        },
        {
            "heading": "How much does SEO cost in Kerala a month?",
            "paragraphs": [
                f"The cheapest monthly plan has a middle price of {first['middle']} across {KP_COUNT} providers. Half of them start between {first['half'].replace(" to ", " and ")}.",
                f"Of these providers, {three} list three or more plans. Moving up one plan usually means about {second['middle']} a month, and the top plan about {top['middle']}.",
            ],
            "bullets": [],
            "html": price_table(
                f"Monthly SEO prices published by {KP_COUNT} Kerala providers, {KERALA_PRICES_MONTH}",
                ["Plan", "Middle price", "Middle half", "Lowest to highest"],
                [[f"Cheapest plan ({first['count']} providers)", first["middle"], first["half"], first["range"]],
                 [f"Second plan ({three} providers)", second["middle"], second["half"], second["range"]],
                 [f"Top plan ({three} providers)", top["middle"], top["half"], top["range"]],
                 [f"All plans ({KP_PLANS})", every["middle"], every["half"], every["range"]]],
                "Middle price is the median: half the prices are lower and half are higher.",
            ) + f'''<div class="table-wrap">
    <table class="data-table data-table--bars">
      <caption class="visually-hidden">Number of plans in each monthly price band</caption>
      <thead><tr><th scope="col">Monthly price</th><th scope="col" class="num">Plans</th></tr></thead>
      <tbody>{band_rows}</tbody>
    </table>
  </div>''',
        },
        {
            "heading": "Do freelancers charge less than agencies?",
            "paragraphs": [
                f"Not by much. The middle first plan is {solo_first['middle']} from a freelancer or consultant and {firm_first['middle']} from an agency or company. Across all their plans, both have a middle price of {solo_all['middle']}." if solo_all["middle"] == firm_all["middle"] else
                f"The middle first plan is {solo_first['middle']} from a freelancer or consultant and {firm_first['middle']} from an agency or company. Across all plans the middle prices are {solo_all['middle']} and {firm_all['middle']}.",
                "Agencies vary more, at both ends. So the label tells you little about the bill. Ask who does the work and how many hours you get.",
            ],
            "bullets": [],
            "html": price_table(
                "First monthly plan by type of provider",
                ["First plan", "Middle price", "Middle half", "Lowest to highest"],
                [[f"Freelancer or consultant ({solo_first['count']})", solo_first["middle"], solo_first["half"], solo_first["range"]],
                 [f"Agency or company ({firm_first['count']})", firm_first["middle"], firm_first["half"], firm_first["range"]]],
            ),
        },
        {
            "heading": "Does the price change by city?",
            "paragraphs": [
                "In this count, Thiruvananthapuram has the lowest first plans. These groups are small, so treat the gap as a hint and not a rule.",
            ],
            "bullets": [],
            "html": price_table(
                "First monthly plan by area",
                ["First plan", "Middle price", "Lowest to highest"],
                [[f"{name} ({summary['count']})", summary["middle"], summary["range"]] for name, summary, _ in areas],
                f"North Kerala is Kozhikode, Malappuram, Kannur, Wayanad and Palakkad. The other {KP_COUNT - covered} providers are in Thrissur, Kottayam or a town they do not state, which is too few to compare.",
            ),
        },
        {
            "heading": "What do you pay for each keyword?",
            "paragraphs": [
                f"About {keyword['middle']} a month. That is the middle figure for the {keyword['count']} plans, from {data['keyword_providers']} providers, that state a keyword limit. The full spread is {keyword['range']}.",
                "A keyword count is an easy way to compare two quotes, but a weak one. Five searches that bring enquiries are worth more than thirty that nobody makes. Ask who chooses them, and which page of your site each one belongs to.",
            ],
            "bullets": [],
            "callout": f"Turn the fee into hours. At my rate of {SEO_HOURLY_FEE} an hour, {SEO_STARTER_FEE} buys {SEO_STARTER_HOURS} hours of work. Ask each provider how many hours their fee pays for, then compare.",
        },
        {
            "heading": "What the price pages leave out",
            "paragraphs": [
                f"Two things change what you pay, and most pages checked say nothing about either. Only {data['gst_extra']} of {KP_COUNT} providers say that GST is extra. At 18%, GST turns a ₹15,000 plan into ₹17,700 a month.",
                f"The other is leaving. On that, {data['monthly_exit']} providers say you can stop with a month’s notice or less, {data['minimum_term']} set a minimum of three to six months, and {no_term} do not say on the page.",
            ],
            "bullets": [
                "Is GST included, or added to this price?",
                "Is there a minimum term, and how do I leave?",
                "How many hours a month does the fee pay for, and who does the work?",
                "Who writes the pages, and is writing included?",
                "Do I keep the accounts, pages and reports if we stop?",
            ],
        },
        {
            "heading": "How does Kerala compare with the rest of India?",
            "paragraphs": ["Published prices in Kerala are a little lower, and the price for each keyword is the same."],
            "bullets": [],
            "html": price_table(
                "Published monthly SEO prices in Kerala and across India, December 2026",
                ["Middle price", "Kerala", "India"],
                [["Cheapest plan", first["middle"], "₹12,000"], ["All plans", every["middle"], "₹20,000"],
                 ["Each keyword", keyword["middle"], "₹1,000"], ["Providers counted", str(KP_COUNT), "369"]],
            ) + f'''<p class="table-note">India figures: N&amp;D Co., <a href="{INDIA_PRICES_URL}">SEO price in India in 2027: what 369 companies charge</a>, data collected December 2026, used under <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>. The two counts used similar rules but were made separately.</p>''',
        },
        {
            "heading": "What I charge, and why it is not in the count",
            "paragraphs": [
                "I sell SEO too, so my own prices are left out of every figure above. I am from Thrissur and based in Chennai. For one website I charge:",
            ],
            "bullets": [],
            "html": f'''<ul>{plans}</ul>
  <p>A one-off question or a second opinion on a quote is {SEO_HOURLY_FEE} an hour. See <a href="/locations/kerala/">how I work with Kerala businesses</a> or <a href="{HIRE_URL}#pricing">compare the plans</a>.</p>''',
        },
        {
            "heading": "How these prices were counted",
            "paragraphs": [
                f"The count covers providers based in Kerala that publish a monthly rupee price for SEO on their own website. Pages were found through web searches and read with the help of AI software, and each price was then checked against the text of its page. The check was finished on {KERALA_PRICES_DATE}. Some pages were read from saved copies, the oldest from April 2026.",
                "Provider names are not published, because this is a study of prices and not a ranking. The source link for every price is on file. If you are a provider and a figure looks wrong, [tell me](/contact/) and I will check it.",
            ],
            "bullets": [],
            "html": dash_list([
                "A price range is counted at its low end, and a “from” price as stated.",
                "One two-month price is halved. One per-keyword price is multiplied by its five-keyword minimum.",
                "One provider’s plans cover only off-page work, such as links. They include the lowest price here.",
                "General estimates of “what SEO costs”, plans sold only as a bundle with social media, one-off audits and dollar prices are left out. One provider whose SEO plans include a few social posts is kept.",
                "This is not every provider in Kerala. Those who quote only on request are missing, and they may charge more or less.",
            ]),
        },
        {
            "heading": "Use these figures",
            "paragraphs": [],
            "bullets": [],
            "html": f'''<p>You can reuse the figures and the table of prices in an article, a report or a pitch, with credit and a link to this page (<a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>).</p>
  <p><a class="btn btn--secondary" href="{KERALA_PRICES_FILE}" download>Download the prices (CSV)</a></p>
  <p>Cite as: {e(OWNER_NAME)}, “SEO cost in Kerala: {KP_PLANS} published prices, compared”, {KERALA_PRICES_MONTH}, {BASE_URL}/resources/seo-cost-kerala/</p>''',
        },
    ]


def kerala_price_dataset() -> dict:
    page = BASE_URL + "/resources/seo-cost-kerala/"
    return {
        "@type": "Dataset",
        "@id": page + "#dataset",
        "name": f"Published monthly SEO prices in Kerala, {KERALA_PRICES_MONTH}",
        "description": f"{KP_PLANS} monthly SEO plan prices in rupees, published by {KP_COUNT} providers based in Kerala, India, with provider type, area, keyword limit, GST note and commitment. Provider names are removed.",
        "url": page,
        "creator": {"@id": PERSON_ID},
        "license": "https://creativecommons.org/licenses/by/4.0/",
        "isAccessibleForFree": True,
        "datePublished": "2026-12-31",
        "temporalCoverage": "2026-04/2026-12",
        "spatialCoverage": {"@type": "Place", "name": "Kerala, India"},
        "variableMeasured": ["Monthly price in Indian rupees", "Keyword limit", "Provider type", "Area"],
        "distribution": {"@type": "DataDownload", "encodingFormat": "text/csv", "contentUrl": BASE_URL + KERALA_PRICES_FILE},
    }


RESOURCE_BY_SLUG["seo-cost-kerala"]["sections"] = kerala_price_sections()


def resources_hub() -> None:
    cards = [
        {
            "tag": item["category"],
            "title": item["name"],
            "text": item["short"],
            "href": f'/resources/{item["slug"]}/',
            "link_label": "Read guide",
        }
        for item in RESOURCES
    ]
    main = f'''{page_hero(
        path="/resources/",
        eyebrow="Resources",
        title="Practical SEO guides, written from real work",
        lede="Short, useful explanations of the decisions behind technical SEO, city pages, keyword strategy, local search, pricing and measurement.",
        meta=["Guides", "Checklists", "Frameworks"],
    )}

<section class="section">
  <div class="container">
    {section_header("India-focused guides", "Start with a useful question", "For Indian businesses evaluating SEO, local search, measurement and paid-versus-organic decisions.")}
    {card_grid(cards, 3)}
  </div>
</section>

{cta_section("Prefer to have it applied to your site?", "A free review turns the relevant checklist into the three changes that matter most for you.")}
'''
    write_page(
        path="/resources/",
        title="SEO Guides & Checklists for Indian Businesses",
        description="Practical SEO guides for Indian businesses: city pages without doorway risk, technical audits, pricing, choosing a consultant, local search and measurement.",
        main=main,
        page_type="CollectionPage",
    )


def resource_page(resource: dict) -> None:
    path = f'/resources/{resource["slug"]}/'
    sections = []
    toc = []
    if resource["slug"] == "seo-cost-india":
        examples = "".join(
            f'<li><strong>{e(plan["title"])}</strong> costs {e(plan["price"])} per month for up to {plan["hours"]} hours.</li>'
            for plan in SEO_PLANS
        )
        toc.append('<li><a href="#my-fees">What I charge</a></li>')
        sections.append(f'''<section class="prose-section" id="my-fees">
  <h2>What I charge for one website</h2>
  <p>For a single question or a second opinion, I charge {SEO_HOURLY_FEE} an hour. For ongoing work, these are my own monthly fees. Other providers set their own prices.</p>
  <ul>{examples}</ul>
  <p>The monthly update counts towards your hours. On Starter, for example, we might fix a technical issue and improve one service page. We agree the priorities in writing first. Extra work is quoted separately.</p>
  <p><a href="{HIRE_URL}#pricing">Compare the plans and ask about one</a></p>
</section>''')
    for index, section in enumerate(resource["sections"], start=1):
        anchor = f'section-{index}'
        toc.append(f'<li><a href="#{anchor}">{e(section["heading"])}</a></li>')
        paragraphs = "".join(f'<p>{inline_links(paragraph)}</p>' for paragraph in section["paragraphs"])
        bullets = check_list(section["bullets"]) if section["bullets"] else ""
        callout = (
            f'<div class="callout"><strong>Worth remembering</strong><p>{e(section["callout"])}</p></div>'
            if section.get("callout")
            else ""
        )
        sections.append(
            f'''<section class="prose-section" id="{anchor}">
  <h2>{e(section["heading"])}</h2>
  {paragraphs}
  {section.get("html", "")}
  {bullets}
  {callout}
</section>'''
        )
    related = [RESOURCE_BY_SLUG[slug] for slug in RESOURCE_RELATED.get(resource["slug"], [])] or [
        item for item in RESOURCES if item["slug"] != resource["slug"]
    ][:3]
    related_cards = [
        {
            "tag": item["category"],
            "title": item["name"],
            "text": item["short"],
            "href": f'/resources/{item["slug"]}/',
            "link_label": "Read guide",
        }
        for item in related
    ]
    related_service_cards = [
        {
            "title": SERVICE_BY_SLUG[slug]["name"],
            "text": SERVICE_BY_SLUG[slug]["short"],
            "href": f"/services/{slug}/",
            "link_label": "View service",
        }
        for slug in RESOURCE_SERVICE_LINKS.get(resource["slug"], [])
    ]
    # Wrapped in .prose so the stylesheet's ".answer-block + .prose" spacing applies.
    opening_link = (
        f'\n      <div class="prose"><p class="guide-hire">{inline_links(RESOURCE_OPENING_LINKS[resource["slug"]])}</p></div>'
        if resource["slug"] in RESOURCE_OPENING_LINKS else ""
    )
    article_schema = {
        "@type": "TechArticle",
        "@id": BASE_URL + path + "#article",
        "headline": resource["name"],
        "description": resource["description"],
        "about": resource["category"],
        "author": {"@id": PERSON_ID},
        "publisher": {"@id": BUSINESS_ID},
        "mainEntityOfPage": {"@id": BASE_URL + path + "#webpage"},
        "image": BASE_URL + OG_IMAGE,
        "inLanguage": "en-IN",
    }
    schema = [article_schema]
    review_form = ""
    closing = cta_section("Want this applied to your site?", "A free review turns the checklist into the three changes that matter most for you.")
    if resource["slug"] == "seo-cost-kerala":
        schema.append(kerala_price_dataset())
        # Readers here are holding a quote, so the short form replaces the closing link to it.
        review_form = inline_review_section(
            form_location="resource-seo-cost-kerala",
            title="Holding a quote? Send your website first",
            text="You’ll get the three changes I’d make first, in writing and free. Then you can see whether the quote covers them.",
        )
        closing = ""
    main = f'''{page_hero(
        path=path,
        eyebrow=resource["category"],
        title=resource["name"],
        lede=resource["intro"],
        meta=[resource["category"], resource["reading"]],
    )}

<section class="section">
  <div class="container article-layout">
    <article class="prose article-prose">
      <p class="byline">By <a href="/about/">{e(OWNER_NAME)}</a>, <a href="/">freelance SEO expert in India</a></p>
      {answer_block(RESOURCE_ANSWERS[resource["slug"]])}{opening_link}
      {''.join(sections)}
      {f'<p class="guide-hire">{inline_links(RESOURCE_HIRE_LINKS[resource["slug"]])}</p>' if resource["slug"] in RESOURCE_HIRE_LINKS else ""}
      <div class="article-end"><span aria-hidden="true">✦</span><p>Written by <a href="/about/"><strong>{e(OWNER_NAME)}</strong></a> · Practical SEO guidance from real client work.</p></div>
    </article>
    <aside class="article-aside">
      <div class="aside-panel aside-panel--sticky">
        <p class="eyebrow">On this page</p>
        <h3>Contents</h3>
        <ol class="toc">{''.join(toc)}</ol>
        <a class="btn btn--secondary btn--full" href="/free-seo-review/">Get a free SEO review <span aria-hidden="true">→</span></a>
      </div>
    </aside>
  </div>
</section>

{review_form}

<section class="section">
  <div class="container">
    {section_header("Apply the guide", "Services that connect to this topic", "Use these pages when you need the work scoped and implemented.", ("All services", "/services/"))}
    {card_grid(related_service_cards, 3)}
  </div>
</section>

<section class="section section--surface">
  <div class="container">
    {section_header("Keep reading", "Related guides", "A few more practical starting points.", ("All resources", "/resources/"))}
    {card_grid(related_cards, 3)}
  </div>
</section>

{closing}
'''
    write_page(
        path=path,
        title=branded(resource["name"]),
        description=resource["description"],
        main=main,
        schema_extra=schema,
        og_type="article",
    )


def case_studies_hub() -> None:
    cards = [
        {
            "tag": study["sector"],
            "title": study["name"],
            "text": study["short"],
            "href": f'/case-studies/{study["slug"]}/',
            "link_label": "Read the case study",
        }
        for study in CASE_STUDIES
    ]
    guide = {
        "sections": [
            ("What I need before I publish a result", [
                "I write case studies for business owners deciding what kind of SEO work to commission and for teams that want to see how I check a release or measure progress. I publish a case when I can explain the starting point, the changes made and what I observed afterwards. I also include the gaps, because they help you see where the work might apply to your own site and where you would need a different approach.",
                "Results pages often leave out whether a search was branded, which page appeared or where the check was made. That makes it hard to compare a broad national search with a local enquiry. I use a dated baseline, note the pages and markets in scope, and keep a record of what was released. Where the available data does not let me verify an outcome, I describe the limitation.",
            ]),
            ("How I check visibility and enquiry evidence", [
                "For a search result, I record the query, date, market and landing page so a reader can tell what the observation covers. I distinguish organic web results from ads, Maps and citations in a Google AI Overview. I use Search Console to see how a page or query group behaved over time where there is enough data. A later search may differ with location, timing or result layout, so I keep dated checks in context.",
                "For enquiries, I look for a recorded submission and use consented measurement where available. A controlled form test can show whether the tracking and delivery work. I check lead quality and any later sale separately, using records the business can share. Search visibility can improve while suitable enquiries remain unchanged, and an enquiry may have several sources. I avoid assigning a sale to SEO without evidence that supports it.",
            ]),
            ("What I would deliver on your site", [
                "I start with a written baseline and a short list of pages tied to buyer intent. I hand over an audit with priorities, a record of the changes agreed, and a way to check whether the pages and enquiry routes work after release. In reporting I show which queries or pages changed, which questions are still open and what I would review next. You should be able to ask for the observation behind each result.",
            ]),
        ],
        "plan_title": "What I aim to establish in the first 90 days",
        "plan": [
            ("Days 1–30: establish what can be measured", "I check which priority pages are discoverable, what searches the site already appears for, and which enquiries the business can confirm. I document any missing history or tracking."),
            ("Days 31–60: update a focused group of pages", "I work from the baseline to improve the pages and links that matter most. I check the published changes and record the date so we know which period to compare."),
            ("Days 61–90: review outcomes alongside misses", "I compare what buyers could find and how the updated pages performed with the available baseline. We agree what to keep, what needs another check and what to address next."),
        ],
        "faqs": [
            ("Can I reproduce a ranking shown in the case study today?", "You can repeat the query and check the linked page, but today’s results can differ. The date and market explain the original observation and give you a basis for comparison."),
            ("Does an AI Overview citation prove that people visited the site?", "A citation shows that a link appeared in that answer during the check. Visits and enquiries need separate evidence, and the citation alone does not explain how Google chose its sources."),
            ("Will my site see the same changes in 90 days?", "I use the first 90 days to establish a baseline, ship agreed changes and review the available evidence. Your starting point, competition and ability to publish will shape what we can assess by then."),
            ("Why include searches that stayed outside page one?", "They show where the work was incomplete or the evidence was mixed. In the Mindtech study, the misses give you a clearer picture of which trades and markets still needed attention."),
        ],
    }
    main = f'''{page_hero(
        path="/case-studies/",
        eyebrow="Work",
        title="Work and results",
        lede="Where I’ve worked, what we did, how we did it and what happened — with dates, and including what hasn’t moved yet. Case studies are published only with real data.",
        meta=["Dated results", "Method included", "Misses included"],
    )}

<section class="section section--surface">
  <div class="container">
    <div class="section-head">
      <div>
        <p class="eyebrow">Published work</p>
        <h2>Mindtech Solutions’ visibility across markets</h2>
      </div>
    </div>
    <div class="prose">
      <p>Mindtech started with mostly branded Google visibility in August 2026. On {e(RESULTS_DATE)}, its pages appeared on page one for five commercial searches across Bengaluru and Delhi NCR. I recorded a national Google AI Overview citation on {e(AI_CITATION_DATE)}. The <a href="{CASE_STUDY_URL}">full Mindtech Solutions case study</a> shows the work, the exact searches and the terms that stayed outside page one.</p>
    </div>
    {card_grid(cards, 2, layout="lead")}
  </div>
</section>

{seo_guidance(guide)}

<section class="section section--tight">
  <div class="container narrow prose">
    <p>I’m <a href="/about/">Sreejith</a>. See how I scope <a href="/services/seo-consulting/">SEO consulting</a> and <a href="/services/analytics-reporting/">analytics and reporting</a>, or read how I work with <a href="/locations/kerala/">businesses across Kerala</a>.</p>
  </div>
</section>

{cta_section("Want to see where I would start?", "Send your website and the change you want to make. I’ll explain what I would review first.")}
'''
    write_page(
        path="/case-studies/",
        title="SEO Case Studies: Work, Method & Results | Sreejith Digital",
        description="SEO case studies from a senior consultant in India: where I worked, what we did, how, and dated outcomes — including what hasn’t moved yet.",
        main=main,
        page_type="CollectionPage",
        schema_extra=[faq_schema(guide["faqs"])],
    )


def case_study_page(study: dict) -> None:
    path = f'/case-studies/{study["slug"]}/'
    facts = [
        ("Client", f'<a href="{e(study["client_url"])}">{e(study["client"])}</a>'),
        ("Sector", e(study["sector"])),
        ("Markets", e(study["markets"])),
        ("My role", e(study["role"])),
        ("Period", e(study["period"])),
    ]
    facts_html = "<dl class=\"fact-list\">" + "".join(f"<div><dt>{label}</dt><dd>{value}</dd></div>" for label, value in facts) + "</dl>"
    not_yet = dash_list(CLIENT_NOT_YET)
    differently = "".join(f"<p>{e(paragraph)}</p>" for paragraph in study["differently"])
    article_schema = {
        "@type": "Article",
        "@id": BASE_URL + path + "#article",
        "headline": study["h1"],
        "description": study["description"],
        "author": {"@id": PERSON_ID},
        "publisher": {"@id": BUSINESS_ID},
        "mainEntityOfPage": {"@id": BASE_URL + path + "#webpage"},
        "image": BASE_URL + OG_IMAGE,
        "about": {"@type": "Organization", "name": study["client"], "url": study["client_url"]},
        "inLanguage": "en-IN",
    }
    main = f'''{page_hero(
        path=path,
        eyebrow="Case study · MEP contractor",
        title=study["h1"],
        lede=study["lede"],
        meta=["Baseline: Aug 2026", f"Results: {RESULTS_DATE}", f"AI Overview: {AI_CITATION_DATE}"],
        aside=f'<p class="eyebrow">Snapshot</p>{facts_html}',
    )}

<section class="section">
  <div class="container">
    {proof_strip()}
    {before_after_graphic()}
  </div>
</section>

<section class="section section--surface">
  <div class="container split-section">
    <div class="prose">
      <h2>The starting point</h2>
      <p>The site existed and Google could reach it, but almost nobody found it without already knowing the company’s name.</p>
      {dash_list(study["start"])}
    </div>
    <aside class="aside-panel">
      <p class="eyebrow">The goal</p>
      <h3>Rank for every core service in each target city</h3>
      <p>Seven services — MEP, HVAC, fire protection, electrical, HVAC AMC, building automation and retail fit-out — across Bengaluru, Hyderabad, Chennai and Delhi NCR, plus visibility as a national contractor.</p>
    </aside>
  </div>
</section>

<section class="section">
  <div class="container narrow">
    {section_header("What we did", "The work, in the order it happened", "Each step shipped through a reviewed release with automated checks.")}
    {timeline_html(study["timeline"])}
  </div>
</section>

<section class="section section--surface">
  <div class="container">
    {section_header("How it worked", "The method behind the results")}
    {card_grid(study["method"], 4)}
  </div>
</section>

<section class="section">
  <div class="container split-section">
    <div class="prose">
      <h2>Outcomes</h2>
      <h3>Google positions, {e(RESULTS_DATE)}</h3>
      {rank_ladder(CLIENT_RANKINGS, f"Mindtech Solutions pages, Google India, recorded {RESULTS_DATE}")}
      {rankings_table(CLIENT_RANKINGS, f"Client pages, Google India, recorded {RESULTS_DATE}.")}
      <h3 id="bangalore-trade-searches">Which pages appeared for Bangalore buyers?</h3>
      <p>In a Google India check from Kerala on 30 November 2026, two searches led to different Mindtech service pages:</p>
      <ul>
        <li>“MEP contractors in Bangalore” — #1, <a href="https://mindtechsolutions.co.in/mep-contractor-bangalore.html">Mindtech’s Bengaluru MEP contracting page</a>.</li>
        <li>“fire fighting contractors in Bangalore” — #3, <a href="https://mindtechsolutions.co.in/fire-protection-contractor-bangalore.html">Mindtech’s fire protection page</a>.</li>
      </ul>
      <p>For “HVAC contractors Bangalore”, Mindtech was outside the first page of organic results in the same check. For a contractor selling several trades, I check each service separately so we can see which pages still need work.</p>
      <h3>City searches on 30 November 2026</h3>
      <p>{e(NOVEMBER_MEP_CHECK)} The same Chennai page also appeared at #6 for “MEP companies in Chennai”.</p>
      {search_console_block()}
      <h3>Google AI Overview, {e(AI_CITATION_DATE)}</h3>
      <p>A logged-out Google search for “MEP contractors in India” showed an AI Overview listing five “Top Pan-India MEP Contractors”: Sterling and Wilson, Blue Star, UMPESL (Voltas), L&amp;T Construction — and Mindtech Solutions, with a citation link to its website. The description Google generated matched services, sectors and India-wide coverage stated on the site. That similarity does not establish what sources Google used or why it cited the site.</p>
    </div>
    <aside class="aside-panel">
      <p class="eyebrow">{e(RESULTS_DATE)} baseline</p>
      <h3>Outside page one at the earlier check</h3>
      {not_yet}
      <p class="table-note">Reported because results pages that only show wins mean nothing.</p>
    </aside>
  </div>
</section>

<section class="section section--surface">
  <div class="container prose-layout">
    <div class="prose">
      <h2>What I’d do differently</h2>
      {differently}
      <h2>How the results were measured</h2>
      <p>The baseline rankings were checked on {e(RESULTS_DATE)}. The 30 November checks count organic web results, excluding ads and Maps. Rankings move daily, so treat them as a dated snapshot rather than a guarantee. The AI Overview was observed in a logged-out session on {e(AI_CITATION_DATE)}. The client’s private analytics are not published here.</p>
      <p>This work was planned and delivered by {e(OWNER_NAME)}, a <a href="/">freelance SEO expert in India</a>.</p>
    </div>
    <aside class="aside-panel">
      <p class="eyebrow">Related</p>
      <h3>Go deeper</h3>
      <div class="stacked-links">
        <a class="text-link" href="/resources/location-pages-without-doorway-risk/">City pages without doorway risk <span aria-hidden="true">→</span></a>
        <a class="text-link" href="/industries/construction-mep-contractors/">SEO for construction &amp; MEP contractors <span aria-hidden="true">→</span></a>
        <a class="text-link" href="/services/ai-search-optimization/">AI search optimisation (AEO &amp; GEO) <span aria-hidden="true">→</span></a>
      </div>
    </aside>
  </div>
</section>

{cta_section("Want this method applied to your business?", "Send your website and the markets you want. You’ll get the three changes I’d make first — free.", ("How hiring me works", HIRE_URL))}
'''
    write_page(
        path=path,
        title=study["title"],
        description=study["description"],
        main=main,
        schema_extra=[article_schema],
        og_type="article",
    )


def hire_page() -> None:
    path = HIRE_URL
    faqs = [
        ("How much does it cost to hire you as a freelance SEO consultant?", f"One-off consulting is {SEO_HOURLY_FEE} per hour. Monthly SEO for one website starts at {SEO_STARTER_FEE} for up to {SEO_STARTER_HOURS} hours, and larger plans give more time and wider scope. The free review comes first, so you know what the work would involve before you pay anything."),
        ("Who does the work: you or a team?", "I do. You deal with one independent consultant, not an account manager. Your developers or writers can implement the recommendations while I provide direction and review; any hands-on work is agreed in the written scope."),
        ("Do you work with businesses outside Chennai?", "Yes. I’m based in Chennai and work remotely with businesses across India. Calls are in English or Malayalam."),
        ("Do you guarantee page-one rankings?", "No. Nobody controls Google’s results. I publish dated client results and tell you what is realistic in your market before we start."),
        ("What access do you need?", "Read-only access to Google Search Console and Google Analytics is usually enough to start. I never ask for your passwords."),
        ("How do we start?", "Send your website through the form on this page. I reply with the three changes I’d make first, usually within one business day. Work begins only when we both agree a defined scope in writing."),
    ]
    hero_aside = f'''<p class="eyebrow">Published fees</p>
  <h2>Know the cost before you ask</h2>
  {check_list([f"One-off consulting: {SEO_HOURLY_FEE} an hour", f"Monthly SEO: from {SEO_STARTER_FEE} for up to {SEO_STARTER_HOURS} hours", "Free written review first", "No ranking guarantees"])}
  <a class="btn btn--primary btn--full" href="#review-form">Get a free SEO review <span aria-hidden="true">→</span></a>'''
    steps = numbered_steps([
        ("Send your website", "Three required fields: your name, email and website. Add your goal if you like."),
        ("Get a written reply", "I review the site, the search results and your competitors myself, and reply with the three changes I’d make first, usually within one business day."),
        ("Agree the scope", "If working together makes sense, we agree in writing what I do, who implements it and how many hours it takes."),
        ("Share read-only access", "Search Console and Analytics with read-only access. No passwords."),
        ("Work and report", "I do the agreed work within the stated hours and send a dated update, including what didn’t move."),
    ])
    rows = [
        ("Who you deal with", "The consultant who does the work", "An account manager and a team", "Whoever takes the job"),
        ("Pricing", "Usually hourly or a monthly retainer", "Usually monthly packages", "Usually per gig or task"),
        ("Best for", "Strategy, audits and senior judgement", "Several services run by one team, such as ads, design and SEO", "Small, clearly defined tasks"),
        ("Check before hiring", "Dated results and a written scope", "Who will actually work on your site", "Reviews and what the gig includes"),
    ]
    table_rows = "".join(
        f'<tr><th scope="row">{e(a)}</th><td data-label="Independent consultant">{e(b)}</td>'
        f'<td data-label="SEO agency">{e(c)}</td><td data-label="Freelance marketplace">{e(d)}</td></tr>' for a, b, c, d in rows
    )
    service_schema = {
        "@type": "Service",
        "@id": BASE_URL + path + "#service",
        "name": "Freelance SEO consulting",
        "serviceType": "SEO consulting",
        "offers": monthly_offers("seo"),
        "description": "Hire Sreejith, an independent SEO consultant in India: published fees, a free written review first and a written scope before work starts.",
        "provider": {"@id": BUSINESS_ID},
        "areaServed": {"@type": "Country", "name": "India"},
        "url": BASE_URL + path,
    }
    main = f'''{page_hero(
        path=path,
        eyebrow="Hire a freelance SEO consultant",
        title="Hire a freelance SEO consultant in India",
        lede=f"I’m {OWNER_NAME}, a [freelance SEO expert in India](/) based in {OWNER_BASE_CITY}, working on SEO since {OWNER_SEO_SINCE}. You work with me directly, the fees are published and you get a free written review before you decide.",
        meta=["One consultant, not an agency", "Remote across India", "English or Malayalam"],
        aside=hero_aside,
    )}

<section class="section section--tight">
  <div class="container">
    {answer_block(f"To hire me, send your website through the form below. You get a free written review first. Monthly SEO starts at {SEO_STARTER_FEE} for up to {SEO_STARTER_HOURS} hours, one-off consulting is {SEO_HOURLY_FEE} an hour, and work starts only after we agree the scope in writing.")}
  </div>
</section>

<section class="section">
  <div class="container">
    {section_header("How hiring works", "Five steps from enquiry to first report")}
    {steps}
  </div>
</section>

{pricing_section("seo")}

<section class="section section--surface">
  <div class="container">
    {section_header("Compare your options", "Freelancer, agency or marketplace?", "Each can be the right choice. This is how they usually differ, so you can pick for your situation.")}
    <div class="table-wrap">
      <table class="data-table data-table--stack">
        <caption>How the three ways to hire SEO help usually differ</caption>
        <thead><tr><th scope="col">Question</th><th scope="col">Independent consultant</th><th scope="col">SEO agency</th><th scope="col">Freelance marketplace</th></tr></thead>
        <tbody>{table_rows}</tbody>
      </table>
    </div>
    <p class="table-note">General patterns, not rules. Read the <a href="/resources/seo-consultant-vs-agency-india/">consultant vs agency guide</a> the <a href="/resources/seo-cost-india/">SEO cost guide</a> and <a href="/resources/seo-cost-kerala/">what 35 Kerala providers charge</a> for more detail.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    {section_header("Before you hire", "What you can check today", "Dated client results, the method behind them and what didn’t work.", ("Read the case study", CASE_STUDY_URL))}
    {proof_strip()}
  </div>
</section>

<section class="section section--surface">
  <div class="container split-section">
    <div>
      <h2>A good fit if</h2>
      {check_list(["You want senior judgement on what to fix first", "You have someone to make site changes, or want hands-on help scoped in", "You prefer plain, dated reporting over dashboards"])}
    </div>
    <div>
      <h2>Not a fit if</h2>
      {dash_list(["You need guaranteed page-one rankings", "You want bulk links or mass-produced content", "You need a large team working full time"])}
    </div>
  </div>
</section>

{inline_review_section(form_location="hire-page", title="Send your website for a free review", text="You’ll get the three changes I’d make first and an honest view on whether hiring a consultant makes sense for you now.")}

<section class="section">
  <div class="container">
    {section_header("Questions", "Hiring a freelance SEO consultant")}
    {faq_html(faqs)}
  </div>
</section>
'''
    write_page(
        path=path,
        title="Hire a Freelance SEO Consultant in India | Sreejith Digital",
        description=f"Hire an independent SEO consultant in India. Published fees from {SEO_STARTER_FEE} a month or {SEO_HOURLY_FEE} an hour, a free written review first and a written scope.",
        main=main,
        schema_extra=[service_schema, faq_schema(faqs)],
    )


def free_review_page() -> None:
    faqs = [
        ("Is the review actually free?", "Yes. It is a short written review, not a full audit. If a full audit or ongoing work makes sense, I’ll explain what it would involve and you decide. No pressure either way."),
        ("What do you need from me?", "Your website address and your main goal. Later, if we work together, read-only access to Search Console helps. I never need passwords."),
        ("Do you guarantee rankings?", "No. I’ll show you dated results from real work and tell you what is realistic in your market."),
        ("How quickly will I hear back?", "I read every enquiry myself and usually reply within one business day."),
    ]
    benefits = card_grid([
        {"title": "The three biggest blockers", "text": "What is most likely holding your site back in Google right now — technical, content or structure."},
        {"title": "A channel reality check", "text": "Whether SEO, local search, AI search or paid ads is the right place to start for your market."},
        {"title": "A clear next step", "text": "What I’d do in the first month, so you can act on it with me or without me."},
    ], 3)
    benefits = "\n".join(line.rstrip() for line in benefits.splitlines())
    main = f'''{page_hero(
        path="/free-seo-review/",
        eyebrow="Free SEO review",
        title="Get a free SEO review of your website",
        lede="Send your website for a short written review.",
        meta=["Free, no obligation", "Reviewed by me, not a tool", "Reply usually within one business day"],
    )}

<section class="section review-form-section">
  <div class="container contact-layout">
    <div class="contact-form-wrap">
      <div class="contact-form-head">
        <h2>Tell me about the site</h2>
      </div>
      {enquiry_form(offer="Free SEO review", form_location="free-seo-review", message_required=False, website_required=True, submit_label="Request my free review")}
    </div>
    <aside class="contact-aside">
      <div class="aside-panel">
        <p class="eyebrow">Past client results</p>
        <h3>MEP contractor · {e(RESULTS_DATE)}</h3>
        {check_list([f'#{row["position"]} — {row["term"]}, {row["city"]}' for row in CLIENT_RANKINGS])}
        <a class="btn btn--secondary btn--full" href="{CASE_STUDY_URL}">Read the case study <span aria-hidden="true">→</span></a>
      </div>
      <div class="aside-panel">
        <p class="eyebrow">How it works</p>
        <h3>Three steps</h3>
        <ol class="mini-steps">
          <li><span>01</span><p><strong>Send</strong><br>Your website and goal.</p></li>
          <li><span>02</span><p><strong>Review</strong><br>I look at the site, the search results and your competitors.</p></li>
          <li><span>03</span><p><strong>Decide</strong><br>You get a written reply. Act on it however you like.</p></li>
        </ol>
      </div>
    </aside>
  </div>
</section>

<section class="section section--tight">
  <div class="container">
    <div class="graphic-intro">
      {audit_graphic()}
      <p>Send your website and your goal. I’ll reply with the three changes I’d make first and an honest view on whether SEO is the right channel for you right now.</p>
    </div>
    {benefits}
  </div>
</section>

<section class="section section--surface">
  <div class="container">
    {section_header("Questions", "Before you send it")}
    {faq_html(faqs)}
  </div>
</section>
'''
    write_page(
        path="/free-seo-review/",
        title="Free SEO Review for Indian Businesses | Sreejith Digital",
        description="Get a free, written SEO review from a senior consultant: the three changes to make first and an honest view on whether SEO is right for you now.",
        main=main,
        schema_extra=[faq_schema(faqs)],
        show_mobile_cta=False,
        body_class="free-review-page",
    )


def contact_page() -> None:
    main = f'''{page_hero(
        path="/contact/",
        eyebrow="Contact",
        title="Tell me what you’re trying to grow",
        lede="Share a little context and I’ll come back with the most useful next step. No sales script, no obligation and no ranking promises.",
        meta=["Direct reply from me", "Usually within one business day", "Based in Chennai"],
    )}

<section class="section">
  <div class="container contact-layout">
    <div class="contact-form-wrap">
      <div class="contact-form-head">
        <p class="eyebrow">Enquiry</p>
        <h2>Start with the essentials</h2>
        <p>Your details go straight to my inbox. Nothing is shared or sold.</p>
      </div>
      {enquiry_form(offer="General enquiry", form_location="contact", message_required=True, website_required=False, submit_label="Send enquiry")}
    </div>
    <aside class="contact-aside">
      <div class="aside-panel" id="phone" data-phone-panel>
        <p class="eyebrow">Prefer to call?</p>
        <h3>Get my phone and WhatsApp</h3>
        <p>To keep the number away from spam and scrapers, enter your email address and your own mobile number and I will show mine here. Temporary and relay emails and made-up numbers are not accepted.</p>
        <form class="phone-form" data-phone-form novalidate>
          <input type="hidden" name="started_at" value="" data-phone-started>
          <div class="form-trap" aria-hidden="true">
            <label for="phone_company_url">Leave this field empty</label>
            <input id="phone_company_url" name="company_url" type="text" tabindex="-1" autocomplete="off">
          </div>
          <div class="field">
            <label for="phone_email">Your email</label>
            <input id="phone_email" name="email" type="email" autocomplete="email" maxlength="120" placeholder="you@example.com" required>
          </div>
          {f'<div class="cf-turnstile" data-turnstile-sitekey="{e(TURNSTILE_SITE_KEY)}"></div>' if TURNSTILE_SITE_KEY else ""}
          <div class="field">
            <label for="phone_visitor">Your mobile number</label>
            <input id="phone_visitor" name="visitor_phone" type="tel" inputmode="tel" autocomplete="tel" maxlength="20" placeholder="+91 98XXXXXXXX" required>
          </div>
          <button class="btn btn--secondary btn--full" type="submit">Show my contact number</button>
          <p class="form-status" data-phone-status role="status" aria-live="polite"></p>
        </form>
        <div class="phone-result" data-phone-result hidden>
          <p><a class="contact-email-lg" data-phone-tel href="#"></a></p>
          <p><a class="btn btn--primary btn--full" data-phone-wa href="#" rel="noopener">Message on WhatsApp <span aria-hidden="true">→</span></a></p>
        </div>
        <noscript><p class="form-note">JavaScript is needed to show the number. Use the enquiry form or email instead.</p></noscript>
      </div>
      <div class="aside-panel">
        <p class="eyebrow">Prefer email?</p>
        <h3>Write directly</h3>
        <a class="contact-email-lg" href="mailto:{e(CONTACT_EMAIL)}">{e(CONTACT_EMAIL)}</a>
        <p>Include your website and one sentence about the goal. That is enough to start.</p>
      </div>{f'''
      <div class="aside-panel">
        <p class="eyebrow">Check my background</p>
        <h3>Also on</h3>
        <p class="profile-links">{profile_links_html()}</p>
      </div>''' if verified_profile_urls() else ""}
      <div class="aside-panel">
        <p class="eyebrow">Where I work from</p>
        <h3>{e(OWNER_LOCALITY)}, {e(OWNER_BASE_CITY)}</h3>
        <p>{e(OWNER_LOCALITY)}, {e(OWNER_BASE_CITY)}, Tamil Nadu {e(OWNER_POSTAL_CODE)}, India. Remote-first across India; I can meet in person by appointment, including in Kerala when I travel.</p>
        <p>Working hours: 9am–6pm IST, Monday to Friday.</p>
      </div>
      <div class="aside-panel">
        <p class="eyebrow">What happens next</p>
        <h3>A useful first exchange</h3>
        <ol class="mini-steps">
          <li><span>01</span><p><strong>Context</strong><br>I review the goal, the current site and the constraints.</p></li>
          <li><span>02</span><p><strong>Reply</strong><br>I confirm fit and suggest the most useful next step.</p></li>
          <li><span>03</span><p><strong>Scope</strong><br>We agree a focused scope only if there is a clear reason to proceed.</p></li>
        </ol>
      </div>
    </aside>
  </div>
</section>
'''
    write_page(
        path="/contact/",
        title="Contact an SEO Consultant | Sreejith Digital",
        description=f"Contact {OWNER_NAME} about SEO consulting, technical SEO, local or AI search, or a website project. Based in Chennai, working across India.",
        main=main,
        page_type="ContactPage",
        show_mobile_cta=False,
    )


def thank_you_page() -> None:
    main = f'''<section class="section error-page">
  <div class="container">
    <p class="eyebrow eyebrow--pill">Enquiry received</p>
    <h1>Thank you — your enquiry is in.</h1>
    <p class="page-hero__lede">I read every enquiry myself and usually reply within one business day. If it’s urgent, reply to my email when it arrives.</p>
    <p class="enquiry-ref" data-enquiry-ref hidden>Your reference: <strong></strong></p>
    <div class="error-actions">
      <a class="btn btn--primary" href="{CASE_STUDY_URL}">Read the case study <span aria-hidden="true">→</span></a>
      <a class="btn btn--secondary" href="/resources/">Browse the guides</a>
    </div>
  </div>
</section>'''
    write_page(
        path="/thank-you/",
        title="Thank You — Enquiry Received | Sreejith Digital",
        description="Thanks for sending your enquiry. Keep the reference number shown below and check your inbox for the next step.",
        main=main,
        robots="noindex, follow",
        body_class="page-thank-you",
        show_mobile_cta=False,
    )


def privacy_page() -> None:
    main = f'''{page_hero(
        path="/privacy/",
        eyebrow="Legal",
        title="Privacy Policy",
        lede="What this website collects, why, and the choices you have.",
        meta=[f"Last updated {PRIVACY_UPDATED}"],
    )}

<section class="section">
  <div class="container prose-layout">
    <div class="prose">
      <p class="lead">This site collects only what you choose to send, and it uses analytics cookies only if you allow them.</p>
      <h2>Who is responsible</h2>
      <p>{e(OWNER_NAME)}, trading as {e(SITE_NAME)}, Chennai, India, is responsible for personal data collected through this website. Contact: <a href="mailto:{e(CONTACT_EMAIL)}">{e(CONTACT_EMAIL)}</a>.</p>
      <h2>Information you send</h2>
      <p>The enquiry and free-review forms ask for your name, email, website, the service you need, a service fee budget range and, if you wish, the words you searched to find this site. A message is required for a general enquiry and optional for a free review. These details are used only to reply to you and, if you ask for one, to prepare your review. You give consent by ticking the box on the form, as required by India’s Digital Personal Data Protection Act, 2023.</p>
      <p>The contact page can show my phone number after you enter an email address. That address is checked for validity (including a DNS lookup of its domain), your number is checked for format, and a notice of the request, with your email address and number, is sent to my inbox so I can follow up. It is not used for marketing and is deleted with other enquiries.</p>
      <p>With each form, the site also sends the page you sent it from, the page or website you came from, the first page you opened on this visit, the website that sent you there (for example, a search engine’s name) and any campaign name in that link, so I know which search or link led to your enquiry. Until you send a form, these details stay in your browser tab and are not sent anywhere. Form submissions are processed by Cloudflare, which hosts this site, and delivered to my inbox. If the form cannot reach the server, your own email app prepares the message instead, and your email provider processes it under its own terms.</p>
      <h2>Spam protection</h2>
      <p>To stop automated spam and sales pitches, the forms use Cloudflare Turnstile, a check that usually runs invisibly when you start filling in a form and only sometimes asks you to tick a box. Turnstile processes technical signals from your browser, such as your IP address and browser characteristics, only to tell people from automated programs; Cloudflare states that it is not used for advertising and sets no advertising cookies. The site also checks each submission for signs of automated spam, such as links, sales wording or many forms from one network in a short time. Submissions that are clearly spam are not delivered; they are kept for up to 30 days so a real enquiry stopped by mistake can be found, then deleted automatically. The count of forms from one network is kept for two hours as a one-way code, never as the IP address itself.</p>
      <h2>How long it is kept</h2>
      <p>Enquiries are kept only as long as needed to respond and follow up — normally no longer than 12 months — unless we start working together, in which case they are kept for the length of the engagement and any period the law requires.</p>
      <h2>Analytics and cookies</h2>
      <p>Optional measurement is off by default. You can choose analytics and Google Ads measurement separately. Google Tag Manager loads on every visit with both choices set to “not allowed”. Until you allow analytics, Google Analytics 4 sets no cookies and receives only cookie-free signals that a page was viewed or an enquiry was sent, with no enquiry reference and no identifier that links your visits together; Google uses these to estimate overall totals. Advertising click identifiers are removed from these signals. Microsoft Clarity, the visit note described below and the detailed measurement of buttons, scrolling and questions do not run without your permission. If you allow analytics, Google Tag Manager loads Google Analytics 4 and Microsoft Clarity to measure visits and how pages are used, including which buttons and links you choose, how far you scroll and which questions you open. It also records how quickly pages load for you, and, if you start an enquiry form and leave without sending it, which form it was, the last question you were on and how many questions were filled in, never what you typed. With analytics allowed, your browser also keeps a short note of this visit (the pages you open in order, the time on each, the actions above, your device type and browser, your time zone and how many times this browser has visited). It stays in your browser and is sent to me only if you send an enquiry, together with an approximate town and region worked out from your network. Your IP address is not stored. Clarity can also record page sessions and heatmaps that show how pages are used, and an enquiry you send tags that recording with its reference so I can find it. If you allow Google Ads measurement, Tag Manager can use advertising cookies and an enquiry reference to measure whether an ad led to a submitted enquiry. The Ads tag does not receive your form name, email or message. Ad personalisation and remarketing remain off. You can change both choices at any time with “Cookie settings” in the footer. The site’s own scripts store your choices in your browser. Separately, Cloudflare Web Analytics counts every page view, whatever you choose, so I can see overall visits and page speed. It sets no cookies, uses no local storage, does not identify or follow you across sites and does not see what you type into forms.</p>
      <h2>Technical information</h2>
      <p>The hosting provider may process routine technical data such as IP addresses, request times and requested URLs to deliver the site, keep it secure and prevent abuse. This data is not used for advertising.</p>
      <p>Cloudflare Web Analytics counts page visits for the site as a whole. Cloudflare states that it does not collect or use visitors’ personal data, and it is not used for advertising, so it runs without the optional choices above.</p>
      <h2>Your rights</h2>
      <p>You can ask to see, correct or delete the personal data I hold about you, withdraw consent, or raise a concern, by emailing <a href="mailto:{e(CONTACT_EMAIL)}">{e(CONTACT_EMAIL)}</a>. I will respond within a reasonable time.</p>
      <h2>Changes</h2>
      <p>If the way this site handles data changes, this page will be updated before the change takes effect.</p>
      <h2 id="photo-credits">Photo credits</h2>
      <p>The photographs on this site are free photos from Unsplash, used under the <a href="https://unsplash.com/license">Unsplash License</a>, and stored on this site. They show places and settings, not clients or projects.</p>
      {photo_credits_list()}
    </div>
    <aside class="aside-panel">
      <p class="eyebrow">In short</p>
      <h3>Minimal by design</h3>
      {check_list([
        "Only what you choose to send",
        "Used only to reply to you",
        "Analytics only with your permission",
        "Google Ads measurement only if you allow it",
        "Ask any time to see or delete your data",
      ])}
    </aside>
  </div>
</section>
'''
    write_page(
        path="/privacy/",
        title="Privacy Policy | Sreejith Digital",
        description="How the Sreejith Digital website handles enquiries, consent, analytics, cookies and your rights under India’s DPDP Act.",
        main=main,
        show_mobile_cta=False,
    )


def terms_page() -> None:
    main = f'''{page_hero(
        path="/terms/",
        eyebrow="Legal",
        title="Terms of Use",
        lede="Basic terms for using the information published on this website.",
        meta=[f"Last updated {LAST_UPDATED}"],
    )}

<section class="section">
  <div class="container prose-layout">
    <div class="prose">
      <p class="lead">These terms cover this website only. The scope, deliverables, fees, timelines and responsibilities for any consulting engagement are set out in a separate written agreement.</p>
      <h2>Informational content</h2>
      <p>Guides, case studies and service pages are provided for general information. They are not a guarantee of search rankings, traffic, revenue or any specific commercial outcome. Search systems, competitors and business conditions change.</p>
      <h2>Results shown on this site</h2>
      <p>Client results are dated snapshots of publicly observable search results, published with context. They describe what happened for that client at that time, not what will happen for you.</p>
      <h2>No professional relationship by browsing</h2>
      <p>Reading this website, sending an enquiry or receiving a free review does not create a consulting relationship. Work begins only when both parties agree a defined scope in writing.</p>
      <h2>Intellectual property</h2>
      <p>Site copy, design and original diagrams may be linked to and quoted with attribution. They may not be republished as your own.</p>
      <h2>Third-party names</h2>
      <p>Names of third-party products and companies appear for clarity. They remain the property of their owners and do not imply endorsement or partnership.</p>
      <h2>Availability</h2>
      <p>The site is provided as-is. Reasonable care is taken to keep it accurate and available, but uninterrupted access is not guaranteed.</p>
      <h2>Contact</h2>
      <p>Questions about these terms can be sent to <a href="mailto:{e(CONTACT_EMAIL)}">{e(CONTACT_EMAIL)}</a>.</p>
    </div>
    <aside class="aside-panel">
      <p class="eyebrow">Engagements</p>
      <h3>Separate written scope</h3>
      {check_list([
        "Goals and success measures",
        "Deliverables and responsibilities",
        "Timeline and fees",
        "Access and data handling",
        "Review and approval steps",
      ])}
    </aside>
  </div>
</section>
'''
    write_page(
        path="/terms/",
        title="Terms of Use | Sreejith Digital",
        description="Terms for using the Sreejith Digital website, its guides, case studies and free review.",
        main=main,
        show_mobile_cta=False,
    )


def not_found_page() -> None:
    main = f'''<section class="section error-page">
  <div class="container">
    <p class="eyebrow eyebrow--pill">404 · Page not found</p>
    <h1>That URL has moved, or never had a page.</h1>
    <p class="page-hero__lede">These are the best places to start instead.</p>
    <div class="error-actions">
      <a class="btn btn--primary" href="/">Return home <span aria-hidden="true">→</span></a>
      <a class="btn btn--secondary" href="/free-seo-review/">Get a free SEO review</a>
    </div>
    {card_grid([
        {"tag": "Services", "title": "What I do", "text": "Consulting, technical, local and AI search.", "href": "/services/", "link_label": "Open services"},
        {"tag": "Work", "title": "What I’ve done", "text": "Case studies with dated results.", "href": "/case-studies/", "link_label": "Open case studies"},
        {"tag": "Locations", "title": "Where I work", "text": "Six markets, each with an honest status.", "href": "/locations/", "link_label": "Open locations"},
    ], 3)}
  </div>
</section>'''
    write_text(
        SITE_ROOT / "404.html",
        render_page(
            path="/404.html",
            title="Page Not Found | Sreejith Digital",
            description="The requested page could not be found. Explore services, case studies and locations instead.",
            main=main,
            robots="noindex, follow",
        ),
    )


def sitemap_paths() -> list[str]:
    paths = [path for path in GENERATED_PATHS if path not in SITEMAP_EXCLUDE]
    return sorted(set(paths), key=lambda value: (value.count("/"), value))


def page_fingerprint(html: str) -> str:
    """Hash of what a visitor reads: title, description and main text, without menus, footer or forms."""
    title = re.search(r"<title>(.*?)</title>", html, re.S)
    description = re.search(r'<meta name="description" content="([^"]*)"', html)
    main = re.search(r"<main\b.*?</main>", html, re.S)
    body = re.sub(r"<(form|script|style|svg)\b.*?</\1>", " ", main.group(0) if main else "", flags=re.S)
    text = " ".join([
        title.group(1) if title else "",
        description.group(1) if description else "",
        re.sub(r"<[^>]+>", " ", body),
    ])
    return hashlib.sha256(" ".join(unescape(text).split()).encode("utf-8")).hexdigest()[:16]


def update_page_dates() -> dict[str, str]:
    """Real last-changed date per page. A date moves to the release date only when the page's own text changes."""
    known = json.loads(PAGE_DATES_FILE.read_text(encoding="utf-8")) if PAGE_DATES_FILE.exists() else {}
    release_date = SITE_VERSION.split(".")[0]
    dates = {}
    for path in sitemap_paths():
        fingerprint = page_fingerprint(output_path(path).read_text(encoding="utf-8"))
        previous = known.get(path, {})
        same = previous.get("text") == fingerprint
        dates[path] = {"changed": previous["changed"] if same else release_date, "text": fingerprint}
    write_text(PAGE_DATES_FILE, json.dumps(dates, indent=1) + "\n")
    return {path: entry["changed"] for path, entry in dates.items()}


def write_sitemap() -> None:
    dates = update_page_dates()
    entries = "".join(
        f'''  <url>
    <loc>{BASE_URL}{e(path)}</loc>
    <lastmod>{dates[path]}</lastmod>
  </url>
'''
        for path in sitemap_paths()
    )
    content = f'''<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{entries}</urlset>
'''
    write_text(SITE_ROOT / "sitemap.xml", content)


def write_version_marker() -> None:
    content = "\n".join([
        f"release: {SITE_VERSION}",
        f"updated: {SITE_UPDATED}",
        f"indexable-pages: {len(sitemap_paths())}",
        f"homepage-title: {HOME_TITLE}",
        f"locations: {', '.join(item['name'] for item in LOCATIONS)}",
        f"kerala-cities: {', '.join(city_label(item) for item in KERALA_CITIES)}",
        f"tamil-nadu-cities: {', '.join(city_label(item) for item in STATE_CITIES['tamil-nadu'])}",
        f"chennai-areas: {', '.join([TAMBARAM['name'], *(area['name'] for area in CHENNAI_AREAS)])}",
        f"sector-pages: {', '.join(n['slug'] for n in NICHES)}",
        "",
    ])
    write_text(SITE_ROOT / "version.txt", content)


def remove_stale_pages() -> None:
    """Delete generated page folders that no longer exist in the generator."""
    expected = {output_path(path).resolve() for path in GENERATED_PATHS}
    for section in ("services", "industries", "locations", "resources", "case-studies"):
        section_dir = SITE_ROOT / section
        if not section_dir.exists():
            continue
        for index_file in section_dir.glob("*/index.html"):
            if index_file.resolve() not in expected:
                index_file.unlink()
                try:
                    index_file.parent.rmdir()
                except OSError:
                    pass
                print(f"Removed stale page: /{index_file.parent.relative_to(SITE_ROOT)}/")


def write_llms_txt() -> None:
    """A plain-text summary of the site for AI tools (llms.txt). Harmless; not a ranking factor."""
    lines = [
        f"# {SITE_NAME}",
        "",
        f"> {OWNER_NAME} is an independent SEO consultant (not an agency) from {OWNER_ORIGIN}, based in {OWNER_BASE_CITY}, India, "
        f"working in SEO since {OWNER_SEO_SINCE}. Works with businesses across India, remotely, in {' and '.join(OWNER_LANGUAGES)}.",
        "",
        f"- Fees: one-off consulting {SEO_HOURLY_FEE} per hour; monthly SEO for one website from {SEO_STARTER_FEE} for up to {SEO_STARTER_HOURS} hours.",
        f"- Proof: an MEP contractor reached #1 on Google India in Bengaluru ({RESULTS_DATE}); no published Kerala client result yet.",
        "- No ranking guarantees. A free written review comes before any paid work.",
        *[f"- {name}: {url.strip()}" for name, url in OWNER_PROFILES.items() if url.strip()],
        "",
        "## Key pages",
        "",
        f"- [Freelance SEO expert in India]({BASE_URL}/): home page and free review form",
        f"- [Freelance SEO consultant in Kerala]({BASE_URL}/locations/kerala/): Kerala hub for hiring an SEO freelancer, fees, FAQs and city pages",
        f"- [SEO expert in Thrissur]({BASE_URL}/locations/kerala/thrissur/): home town page",
        f"- [SEO expert in Kochi]({BASE_URL}/locations/kerala/kochi/)",
        f"- [SEO expert in Calicut]({BASE_URL}/locations/kerala/calicut/)",
        f"- [Digital marketer in Calicut]({BASE_URL}{CALICUT_DM_PATH}): SEO, Google Ads, website and tracking from one person",
        f"- [Freelance digital marketer in Kochi]({BASE_URL}{KOCHI_DM_PATH}): search marketing for Kochi and Ernakulam firms, with what is not included",
        f"- [Freelance SEO expert in Tambaram]({BASE_URL}{TAMBARAM_PATH}): home area in south Chennai",
        *[f"- [{area['h1']}]({BASE_URL}{chennai_area_path(area['slug'])}): {area['short']}" for area in CHENNAI_AREAS],
        f"- [Hire a freelance SEO consultant]({BASE_URL}{HIRE_URL}): fees, steps and fit",
        *[f"- [{n['h1']}]({BASE_URL}/industries/{n['slug']}/): {n['short']}" for n in NICHES],
        f"- [All services]({BASE_URL}/services/): compare advice, implementation and specialist services",
        *[f"- [{service_label(item)}]({BASE_URL}/services/{item['slug']}/): {item['short']}" for item in SERVICES],
        f"- [Free SEO review]({BASE_URL}/free-seo-review/): written feedback, with permission to reply",
        f"- [Case study: MEP contractor]({BASE_URL}{CASE_STUDY_URL}): dated results",
        f"- [How to choose an SEO expert in Kerala]({BASE_URL}/resources/choose-seo-expert-kerala/)",
        f"- [SEO cost in India]({BASE_URL}/resources/seo-cost-india/)",
        f"- [SEO cost in Kerala]({BASE_URL}/resources/seo-cost-kerala/): {KP_PLANS} monthly prices published by {KP_COUNT} Kerala providers, {KERALA_PRICES_MONTH}; middle first plan {KERALA_PRICES['first_summary']['middle']}, middle of all plans {KERALA_PRICES['all_summary']['middle']}; price file under CC BY 4.0",
        f"- [About]({BASE_URL}/about/)",
        f"- [Contact]({BASE_URL}/contact/)",
        "",
    ]
    write_text(SITE_ROOT / "llms.txt", "\n".join(lines))


def main() -> None:
    home_page()
    about_page()
    services_hub()
    for service in SERVICES:
        service_page(service)
    industries_hub()
    for industry in INDUSTRIES:
        industry_page(industry)
    locations_hub()
    for location in LOCATIONS:
        location_page(location)
    for state_slug, cities in STATE_CITIES.items():
        for city in cities:
            state_city_page(state_slug, city)
    tambaram_page()
    for area in CHENNAI_AREAS:
        chennai_area_page(area)
    calicut_digital_marketer_page()
    kochi_digital_marketer_page()
    for niche in NICHES:
        niche_page(niche)
    resources_hub()
    for resource in RESOURCES:
        resource_page(resource)
    case_studies_hub()
    for study in CASE_STUDIES:
        case_study_page(study)
    hire_page()
    free_review_page()
    contact_page()
    thank_you_page()
    privacy_page()
    terms_page()
    not_found_page()
    remove_stale_pages()
    write_sitemap()
    write_version_marker()
    write_llms_txt()
    print(f"Generated {len(sitemap_paths())} indexable pages plus thank-you, 404.html, sitemap.xml and version.txt")


if __name__ == "__main__":
    main()
