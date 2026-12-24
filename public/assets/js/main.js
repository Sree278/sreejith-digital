(() => {
  "use strict";

  const header = document.querySelector("[data-header]");
  const nav = document.querySelector("[data-primary-nav]");
  const navToggle = document.querySelector("[data-nav-toggle]");
  const navGroups = Array.from(document.querySelectorAll(".nav-group"));
  const yearElements = document.querySelectorAll("[data-year]");
  const keralaJourney = document.querySelector("body.kerala-review-journey");
  const mobileDock = keralaJourney && window.matchMedia("(max-width: 560px)");
  const pageScrollTop = () => mobileDock?.matches ? keralaJourney.scrollTop : window.scrollY;

  yearElements.forEach((element) => {
    element.textContent = String(new Date().getFullYear());
  });

  const setNavState = (open) => {
    if (!nav || !navToggle) return;
    nav.classList.toggle("is-open", open);
    navToggle.setAttribute("aria-expanded", String(open));
    navToggle.setAttribute("aria-label", open ? "Close navigation" : "Open navigation");
  };

  const closeNav = () => setNavState(false);

  const closeNavGroups = () => {
    navGroups.forEach((group) => group.removeAttribute("open"));
  };

  if (navToggle && nav) {
    navToggle.addEventListener("click", () => {
      setNavState(!nav.classList.contains("is-open"));
    });

    nav.addEventListener("click", (event) => {
      const link = event.target.closest("a");
      if (link && window.matchMedia("(max-width: 1079px)").matches) {
        closeNav();
      }
    });
  }

  navGroups.forEach((group) => {
    group.addEventListener("toggle", () => {
      if (!group.open) return;
      navGroups.forEach((other) => {
        if (other !== group) other.removeAttribute("open");
      });
    });
  });

  document.addEventListener("click", (event) => {
    const target = event.target;
    if (!(target instanceof Element)) return;

    if (!target.closest(".nav-group")) {
      closeNavGroups();
    }

    if (
      nav &&
      nav.classList.contains("is-open") &&
      !target.closest(".site-header") &&
      window.matchMedia("(max-width: 1079px)").matches
    ) {
      closeNav();
    }
  });

  document.addEventListener("focusin", (event) => {
    if (!(event.target instanceof Element)) return;
    if (!event.target.closest(".nav-group")) closeNavGroups();
  });

  document.addEventListener("keydown", (event) => {
    if (event.key !== "Escape") return;
    closeNavGroups();
    closeNav();
  });

  window.addEventListener("resize", () => {
    if (window.innerWidth >= 1080) closeNav();
  });

  const updateHeader = () => {
    if (header) header.classList.toggle("is-scrolled", pageScrollTop() > 8);
  };
  const handleWindowScroll = () => {
    updateHeader();
    if (window.matchMedia("(min-width: 1080px)").matches) {
      closeNavGroups();
    }
  };
  updateHeader();
  window.addEventListener("scroll", handleWindowScroll, { passive: true });
  keralaJourney?.addEventListener("scroll", handleWindowScroll, { passive: true });

  /* ---------------------------------------------------------------------
     Storage helpers — browser storage can be unavailable; never let it throw.
     --------------------------------------------------------------------- */
  const store = {
    get(key) {
      try { return window.localStorage.getItem(key); } catch (error) { return null; }
    },
    set(key, value) {
      try { window.localStorage.setItem(key, value); return window.localStorage.getItem(key) === value; } catch (error) { return false; }
    },
    sessionGet(key) {
      try { return window.sessionStorage.getItem(key); } catch (error) { return null; }
    },
    sessionSet(key, value) {
      try { window.sessionStorage.setItem(key, value); return window.sessionStorage.getItem(key) === value; } catch (error) { return false; }
    },
    remove(key) {
      try { window.localStorage.removeItem(key); } catch (error) { /* ignore */ }
    },
    sessionRemove(key) {
      try { window.sessionStorage.removeItem(key); } catch (error) { /* ignore */ }
    },
  };

  /* ---------------------------------------------------------------------
     Arrival: the first page of this visit, the site that sent the visitor
     and any campaign tags. Kept in this tab only and sent only with an
     enquiry, so each email shows which search or link led to it.
     --------------------------------------------------------------------- */
  const ARRIVAL_KEY = "sd-arrival";
  const readArrival = () => {
    try { return JSON.parse(store.sessionGet(ARRIVAL_KEY) || "null") || {}; } catch (error) { return {}; }
  };
  if (!store.sessionGet(ARRIVAL_KEY)) {
    let params = null;
    try { params = new URLSearchParams(window.location.search || ""); } catch (error) { params = null; }
    const tag = (key) => String((params && params.get(key)) || "").replace(/[^\w .:/+-]/g, "").slice(0, 60);
    let arrivedFrom = "direct";
    try {
      if (document.referrer) {
        const from = new URL(document.referrer);
        arrivedFrom = from.origin === window.location.origin ? "this site (new tab)" : from.hostname;
      }
    } catch (error) { arrivedFrom = "unknown"; }
    const tags = [tag("utm_source"), tag("utm_medium"), tag("utm_campaign"), tag("utm_term")].filter(Boolean).join(" / ");
    const adsClick = params && (params.has("gclid") || params.has("gbraid") || params.has("wbraid")) ? "Google Ads click" : "";
    store.sessionSet(ARRIVAL_KEY, JSON.stringify({
      landing_page: String(window.location.pathname || "").slice(0, 200),
      arrived_at: new Date().toISOString(),
      arrived_from: arrivedFrom.slice(0, 120),
      campaign: [tags, adsClick].filter(Boolean).join(" · ").slice(0, 200),
    }));
  }

  const PENDING_FORM_STATE_KEY = "sd-pending-form-state";
  const restorePendingFormState = () => {
    const raw = store.sessionGet(PENDING_FORM_STATE_KEY);
    if (!raw) return;
    store.sessionRemove(PENDING_FORM_STATE_KEY);
    try {
      const saved = JSON.parse(raw);
      if (saved.path !== window.location.pathname || !Array.isArray(saved.forms)) return;
      const forms = document.querySelectorAll("[data-enquiry-form]");
      saved.forms.forEach((fields, formIndex) => {
        const form = forms[formIndex];
        if (!form || !Array.isArray(fields)) return;
        const controls = form.querySelectorAll("input, textarea, select");
        fields.forEach((field) => {
          const control = controls[field.index];
          if (!control || control.name !== field.name || control.type === "file" || control.type === "password") return;
          if (control.type === "checkbox" || control.type === "radio") control.checked = field.checked;
          else control.value = field.value;
        });
      });
    } catch (error) {
      // Ignore an invalid one-time draft; never block the page.
    }
  };
  const savePendingFormState = () => {
    const forms = document.querySelectorAll("[data-enquiry-form]");
    const saved = Array.from(forms, (form) => Array.from(form.querySelectorAll("input, textarea, select"))
      .map((control, index) => ({ control, index }))
      .filter(({ control }) => control.name && control.type !== "hidden" && control.type !== "file" && control.type !== "password")
      .map(({ control, index }) => ({
        index,
        name: control.name,
        checked: control.type === "checkbox" || control.type === "radio" ? control.checked : undefined,
        value: control.type === "checkbox" || control.type === "radio" ? undefined : control.value,
      })))
      .map((fields) => fields.filter((field) => field.checked || field.value));
    if (!saved.some((fields) => fields.length)) {
      store.sessionRemove(PENDING_FORM_STATE_KEY);
      return;
    }
    store.sessionSet(PENDING_FORM_STATE_KEY, JSON.stringify({ path: window.location.pathname, forms: saved }));
  };
  restorePendingFormState();

  /* ---------------------------------------------------------------------
     Measurement uses Google Consent Mode v2 in advanced mode: Tag Manager
     loads on every visit with analytics and ads set to "denied" until the
     visitor saves a choice. While denied, Google tags send cookieless pings
     only (no cookies, no identifiers, ad click IDs redacted). Clarity, the
     visit story and engagement events still wait for analytics consent.
     --------------------------------------------------------------------- */
  const analyticsConfig = window.SD_ANALYTICS || null;
  const CONSENT_KEY = "sd-analytics-consent";
  const ADS_CONSENT_KEY = "sd-advertising-consent";
  const readStoredChoice = (key) => store.sessionGet(`override-${key}`) || store.get(key);
  const hasSavedChoice = (key) => ["granted", "denied"].includes(readStoredChoice(key));
  const readChoice = (key) => readStoredChoice(key) === "granted" ? "granted" : "denied";
  const saveChoice = (key, value) => {
    const localSaved = store.set(key, value);
    if (localSaved) {
      store.sessionRemove(`override-${key}`);
      return true;
    }
    // A session override prevents an older local grant from returning in this tab.
    return store.sessionSet(`override-${key}`, value);
  };
  let choices = { analytics: readChoice(CONSENT_KEY), ads: readChoice(ADS_CONSENT_KEY) };
  let tagsLoaded = false;
  const hasMeasurementConsent = () => choices.analytics === "granted" || choices.ads === "granted";
  const consentSignals = () => ({
    analytics_storage: choices.analytics,
    ad_storage: choices.ads,
    ad_user_data: choices.ads,
    // This site measures enquiries from ads; it does not use remarketing.
    ad_personalization: "denied",
    functionality_storage: "granted",
    security_storage: "granted",
  });

  const loadMeasurement = () => {
    if (!analyticsConfig || tagsLoaded) return;
    // Advanced consent mode applies to GTM only. Without GTM, the configured
    // fallbacks are analytics products and still wait for analytics consent.
    if (!analyticsConfig.gtm && choices.analytics !== "granted") return;
    tagsLoaded = true;
    window.dataLayer = window.dataLayer || [];
    window.gtag = window.gtag || function gtag() { window.dataLayer.push(arguments); };
    // Consent Mode v2 must precede GTM so tags see the chosen state at launch.
    window.gtag("consent", "default", consentSignals());
    // Without ads consent, strip ad click identifiers from Google requests.
    window.gtag("set", "ads_data_redaction", choices.ads !== "granted");
    if (analyticsConfig.gtm) {
      // In GTM, the GA4 tag and generate_lead send cookieless pings while
      // analytics is denied; Clarity and the other tags still require consent.
      // Cloudflare's Google tag gateway serves this container from the site's
      // own domain and loads it itself. Never load it twice, or every tag would
      // fire twice. The gateway no longer starts the container, so the start
      // event goes here, after the consent default, unless one is already queued.
      const injected = window.google_tags_first_party || [];
      const started = window.dataLayer.some((item) => item && item.event === "gtm.js");
      if (!started) window.dataLayer.push({ "gtm.start": Date.now(), event: "gtm.js" });
      if (typeof injected.indexOf === "function" && injected.indexOf(analyticsConfig.gtm) !== -1) return;
      const gtm = document.createElement("script");
      gtm.async = true;
      gtm.src = `https://www.googletagmanager.com/gtm.js?id=${encodeURIComponent(analyticsConfig.gtm)}`;
      document.head.appendChild(gtm);
      return;
    }
    if (analyticsConfig.ga4 && choices.analytics === "granted") {
      const tag = document.createElement("script");
      tag.async = true;
      tag.src = `https://www.googletagmanager.com/gtag/js?id=${encodeURIComponent(analyticsConfig.ga4)}`;
      document.head.appendChild(tag);
      window.dataLayer = window.dataLayer || [];
      window.gtag = function gtag() { window.dataLayer.push(arguments); };
      window.gtag("js", new Date());
      window.gtag("config", analyticsConfig.ga4, { anonymize_ip: true });
    }
    if (analyticsConfig.clarity && choices.analytics === "granted") {
      (function clarityLoader(c, l, a, r, i) {
        c[a] = c[a] || function clarityQueue() { (c[a].q = c[a].q || []).push(arguments); };
        const t = l.createElement(r);
        t.async = 1;
        t.src = `https://www.clarity.ms/tag/${encodeURIComponent(i)}`;
        const y = l.getElementsByTagName(r)[0];
        y.parentNode.insertBefore(t, y);
      })(window, document, "clarity", "script", analyticsConfig.clarity);
    }
  };

  const trackEvent = (name, params, purpose = "analytics") => {
    if (purpose === "analytics" && choices.analytics !== "granted") return false;
    if (purpose === "lead" && !hasMeasurementConsent()) return false;
    // A cookieless conversion ping needs GTM loaded under advanced consent mode.
    if (purpose === "cookieless" && !(tagsLoaded && analyticsConfig && analyticsConfig.gtm)) return false;
    if (purpose === "analytics") noteJourneyAction(name, params);
    if (analyticsConfig && analyticsConfig.gtm) {
      // GTM reads these from the dataLayer (custom-event triggers).
      window.dataLayer = window.dataLayer || [];
      window.dataLayer.push(Object.assign({ event: name }, params || {}));
      return true;
    }
    if (choices.analytics === "granted" && typeof window.gtag === "function") {
      window.gtag("event", name, params || {});
      return true;
    }
    return false;
  };

  /* ---------------------------------------------------------------------
     Visit story (analytics consent only): the pages of this visit in order
     with time on each, the actions taken on them, device and browser family,
     and whether this browser has visited before. Kept in this browser and
     sent only inside an enquiry the visitor chooses to send. Without
     analytics consent nothing is kept, and any earlier record is removed.
     --------------------------------------------------------------------- */
  const JOURNEY_KEY = "sd-journey";
  const VISITS_KEY = "sd-visits";
  const MAX_STEPS = 60;
  const journeyAllowed = () => Boolean(analyticsConfig) && choices.analytics === "granted";
  const readJson = (raw) => { try { return JSON.parse(raw || "null"); } catch (error) { return null; } };
  const readJourney = () => readJson(store.sessionGet(JOURNEY_KEY));
  const saveJourney = (journey) => {
    if (journey.steps.length > MAX_STEPS) journey.steps = journey.steps.slice(-MAX_STEPS);
    store.sessionSet(JOURNEY_KEY, JSON.stringify(journey));
  };
  const deviceSummary = () => {
    const ua = String((window.navigator && window.navigator.userAgent) || "");
    const browser = /Edg\//.test(ua) ? "Edge" : /OPR\/|Opera/.test(ua) ? "Opera" : /SamsungBrowser/.test(ua) ? "Samsung Internet"
      : /Firefox\//.test(ua) ? "Firefox" : /Chrome\//.test(ua) ? "Chrome" : /Safari\//.test(ua) ? "Safari" : "Other browser";
    const os = /Android/.test(ua) ? "Android" : /iPhone|iPad|iPod/.test(ua) ? "iOS" : /Windows/.test(ua) ? "Windows"
      : /Mac OS X/.test(ua) ? "macOS" : /Linux/.test(ua) ? "Linux" : "Other system";
    const kind = /Mobi|iPhone|Android.+Mobile/.test(ua) ? "Phone" : /iPad|Tablet|Android/.test(ua) ? "Tablet" : "Computer";
    return `${kind} · ${browser} · ${os}`;
  };
  const visitorTimeZone = () => {
    try { return Intl.DateTimeFormat().resolvedOptions().timeZone || ""; } catch (error) { return ""; }
  };
  const startJourney = () => {
    if (!journeyAllowed()) {
      store.sessionRemove(JOURNEY_KEY);
      store.remove(VISITS_KEY);
      return;
    }
    let journey = readJourney();
    if (!journey || !Array.isArray(journey.steps)) {
      const visits = readJson(store.get(VISITS_KEY)) || {};
      const count = (Number(visits.count) || 0) + 1;
      const today = new Date().toISOString().slice(0, 10);
      const firstSeen = String(visits.first || today).slice(0, 10);
      store.set(VISITS_KEY, JSON.stringify({ first: firstSeen, last: today, count }));
      journey = { started: Date.now(), visit: count, first_seen: firstSeen, previous: String(visits.last || ""),
        device: deviceSummary(), time_zone: visitorTimeZone(), steps: [] };
    }
    journey.steps.push({ k: "page", p: String(window.location.pathname || "").slice(0, 120), at: Date.now() });
    saveJourney(journey);
  };
  const noteJourneyAction = (name, params) => {
    if (!journeyAllowed()) return;
    const journey = readJourney();
    if (!journey || !Array.isArray(journey.steps)) return;
    const p = params || {};
    const label = {
      cta_click: () => `clicked "${p.cta_text || p.cta_url || "button"}"`,
      scroll_depth: () => `scrolled ${p.percent_scrolled}%`,
      faq_open: () => `opened FAQ "${p.faq_question || ""}"`,
      form_start: () => "started the form",
      form_abandon: () => `left the form at ${p.form_field || "?"}`,
      phone_reveal: () => "asked for the phone number",
    }[name];
    if (!label) return;
    journey.steps.push({ k: "act", d: String(label()).slice(0, 90) });
    saveJourney(journey);
  };
  const formatDuration = (ms) => {
    const seconds = Math.max(0, Math.round(ms / 1000));
    if (seconds < 60) return `${seconds}s`;
    const minutes = Math.floor(seconds / 60);
    return minutes < 60 ? `${minutes}m ${seconds % 60}s` : `${Math.floor(minutes / 60)}h ${minutes % 60}m`;
  };
  // The story of this visit for the enquiry email: a short path and the
  // full steps. Empty without analytics consent.
  const journeyStory = () => {
    if (!journeyAllowed()) return null;
    const journey = readJourney();
    if (!journey || !Array.isArray(journey.steps) || !journey.steps.length) return null;
    const pages = journey.steps.filter((step) => step.k === "page");
    const now = Date.now();
    const lines = [];
    const path = [];
    journey.steps.forEach((step, index) => {
      if (step.k === "page") {
        const next = pages[pages.indexOf(step) + 1];
        const spent = formatDuration((next ? next.at : now) - step.at);
        lines.push(`${path.length + 1}. ${step.p} (${spent})`);
        path.push(`${step.p} (${spent})`);
      } else if (lines.length) {
        lines.push(`   - ${step.d}`);
      }
    });
    const visit = Number(journey.visit) || 1;
    const visitLine = visit > 1
      ? `Visit ${visit} from this browser (first seen ${journey.first_seen}, previous visit ${journey.previous || "?"})`
      : "First visit from this browser";
    return {
      text: [
        visitLine,
        `Device:    ${journey.device || "?"}`,
        `Time zone: ${journey.time_zone || "?"}`,
        `Time on site before sending: ${formatDuration(now - Number(journey.started || now))}`,
        "Pages and actions, in order:",
        ...lines,
      ].join("\n").slice(0, 2400),
      path: path.join(" > ").slice(0, 400),
      visit: String(visit),
      device: String(journey.device || ""),
    };
  };

  /* ---------------------------------------------------------------------
     Engagement (analytics consent only): calls to action, scroll depth and
     FAQ answers opened. trackEvent drops these without analytics consent.
     --------------------------------------------------------------------- */
  const CTA_PATHS = /^\/(contact|free-seo-review|hire-freelance-seo-consultant|thank-you)\//;
  document.addEventListener("click", (event) => {
    const link = event.target && event.target.closest ? event.target.closest("a[href]") : null;
    if (!link) return;
    const href = link.getAttribute("href") || "";
    let ctaUrl = "";
    if (href.startsWith("mailto:")) ctaUrl = "email";
    else {
      try {
        const url = new URL(href, window.location.href);
        if (url.origin !== window.location.origin) return;
        const isButton = /(^|\s)btn(\s|$)/.test(link.className || "");
        if (!isButton && !CTA_PATHS.test(url.pathname) && !url.hash.startsWith("#enquiry")) return;
        ctaUrl = (url.pathname + url.hash).slice(0, 120);
      } catch (error) { return; }
    }
    trackEvent("cta_click", {
      cta_text: String(link.textContent || "").replace(/\s+/g, " ").trim().slice(0, 80),
      cta_url: ctaUrl,
    });
  });

  const scrollMarks = [25, 50, 75];
  const reportScrollDepth = () => {
    if (!scrollMarks.length) return;
    const box = mobileDock && mobileDock.matches ? keralaJourney : document.documentElement;
    if (!box || !box.scrollHeight) return;
    const viewport = box === keralaJourney ? box.clientHeight : window.innerHeight;
    const percent = ((pageScrollTop() + viewport) / box.scrollHeight) * 100;
    while (scrollMarks.length && percent >= scrollMarks[0]) {
      trackEvent("scroll_depth", { percent_scrolled: scrollMarks.shift() });
    }
  };
  window.addEventListener("scroll", reportScrollDepth, { passive: true });
  keralaJourney?.addEventListener("scroll", reportScrollDepth, { passive: true });

  document.addEventListener("toggle", (event) => {
    const item = event.target;
    if (!item || !item.open || !item.classList || !item.classList.contains("faq-item")) return;
    const summary = item.querySelector("summary");
    trackEvent("faq_open", { faq_question: String((summary && summary.textContent) || "").trim().slice(0, 100) });
  }, true);

  // Real-visitor page speed (Core Web Vitals), analytics consent only. The
  // web-vitals library is self-hosted and loads only after that consent.
  let vitalsStarted = false;
  const startWebVitals = () => {
    if (vitalsStarted || !analyticsConfig || choices.analytics !== "granted") return;
    vitalsStarted = true;
    const send = (metric) => trackEvent("web_vitals", {
      metric_name: metric.name,
      // Milliseconds, except CLS, which is unitless and sent x1000.
      metric_value: Math.round(metric.name === "CLS" ? metric.value * 1000 : metric.value),
      metric_rating: metric.rating,
    });
    const script = document.createElement("script");
    script.src = "/assets/js/vendor/web-vitals-6.2.3.js";
    script.async = true;
    script.onload = () => {
      const wv = window.webVitals;
      if (!wv) return;
      ["onLCP", "onINP", "onCLS", "onTTFB"].forEach((fn) => { if (typeof wv[fn] === "function") wv[fn](send); });
    };
    document.head.appendChild(script);
  };

  const banner = document.querySelector("[data-consent-banner]");
  const analyticsCheckbox = banner && banner.querySelector("[data-consent-analytics]");
  const adsCheckbox = banner && banner.querySelector("[data-consent-ads]");
  const consentOptions = banner && banner.querySelector("[data-consent-options]");
  const chooseButton = banner && banner.querySelector("[data-consent-choose]");
  // The two optional purposes sit behind "Choose" so the first layer stays one
  // line plus equal Reject/Save buttons. Both boxes stay unticked by default.
  const setOptionsOpen = (open) => {
    if (consentOptions) consentOptions.hidden = !open;
    if (chooseButton && chooseButton.setAttribute) chooseButton.setAttribute("aria-expanded", open ? "true" : "false");
  };
  const setBannerOpen = (open) => {
    if (!banner) return;
    if (open) {
      if (analyticsCheckbox) analyticsCheckbox.checked = choices.analytics === "granted";
      if (adsCheckbox) adsCheckbox.checked = choices.ads === "granted";
      // Reopened from the footer with a choice on: show it so it can be withdrawn.
      setOptionsOpen(choices.analytics === "granted" || choices.ads === "granted");
    }
    banner.hidden = !open;
    document.body.classList.toggle("consent-open", open);
  };

  if (analyticsConfig) {
    loadMeasurement();
    startJourney();
    startWebVitals();
    const hasSavedChoices = hasSavedChoice(CONSENT_KEY) && hasSavedChoice(ADS_CONSENT_KEY);
    if (!hasSavedChoices && banner) {
      // Ask quietly: only once the visitor has started reading (a scroll) or
      // after 10 seconds, never the moment the page opens.
      let asked = false;
      const ask = () => {
        if (asked || (hasSavedChoice(CONSENT_KEY) && hasSavedChoice(ADS_CONSENT_KEY))) return;
        asked = true;
        window.removeEventListener("scroll", onScroll);
        keralaJourney?.removeEventListener("scroll", onScroll);
        window.clearTimeout(timer);
        setBannerOpen(true);
      };
      const onScroll = () => { if (pageScrollTop() > 300) ask(); };
      const timer = window.setTimeout(ask, 10000);
      window.addEventListener("scroll", onScroll, { passive: true });
      keralaJourney?.addEventListener("scroll", onScroll, { passive: true });
    }
  }

  document.addEventListener("click", (event) => {
    const target = event.target;
    if (!(target instanceof Element)) return;
    if (target.closest("[data-consent-choose]")) {
      setOptionsOpen(Boolean(consentOptions && consentOptions.hidden));
      return;
    }
    const saveButton = target.closest("[data-consent-save], [data-consent-reject]");
    if (saveButton) {
      const previous = choices;
      const reject = saveButton.hasAttribute("data-consent-reject");
      choices = {
        analytics: !reject && analyticsCheckbox && analyticsCheckbox.checked ? "granted" : "denied",
        ads: !reject && adsCheckbox && adsCheckbox.checked ? "granted" : "denied",
      };
      const analyticsSaved = saveChoice(CONSENT_KEY, choices.analytics);
      const adsSaved = saveChoice(ADS_CONSENT_KEY, choices.ads);
      setBannerOpen(false);
      if (tagsLoaded) {
        window.gtag("consent", "update", consentSignals());
        if (choices.analytics === "denied" && typeof window.clarity === "function") window.clarity("consent", false);
        // A loaded Clarity tag cannot be unloaded, and All Pages tags will not
        // rerun after analytics is granted. Refresh on these changes, preserving
        // any unfinished enquiry fields for this tab before leaving the page.
        if (previous.analytics !== choices.analytics || previous.ads !== choices.ads) {
          if (analyticsSaved && adsSaved) {
            savePendingFormState();
            window.location.reload();
          } else {
            window.alert("Your cookie choice could not be saved in this browser. Please enable browser storage and save your choice again.");
          }
          return;
        }
      } else if (hasMeasurementConsent()) {
        if (!analyticsSaved || !adsSaved) {
          window.alert("Your cookie choice could not be saved in this browser. Please enable browser storage and save your choice again.");
          return;
        }
        loadMeasurement();
        startJourney();
        startWebVitals();
      } else if (!analyticsSaved || !adsSaved) {
        window.alert("Your cookie choice could not be saved in this browser. Please enable browser storage and save your choice again.");
        return;
      }
      recordConfirmedLead();
      return;
    }
    if (target.closest("[data-consent-open]")) setBannerOpen(true);
  });

  /* ---------------------------------------------------------------------
     Sticky mobile CTA: hide it while a form or the footer is on screen.
     --------------------------------------------------------------------- */
  const mobileCta = document.querySelector("[data-mobile-cta]");
  const heroReview = keralaJourney?.querySelector("[data-hero-review]");
  const answerBlock = keralaJourney?.querySelector(".answer-block");
  if (mobileCta && heroReview) {
    const blockers = keralaJourney.querySelectorAll(".site-footer, .cta-section, [data-enquiry-form]");
    const updateDock = () => {
      const headerBottom = header?.getBoundingClientRect().bottom ?? 0;
      const afterHero = heroReview.getBoundingClientRect().bottom <= headerBottom;
      const afterAnswer = !answerBlock || answerBlock.getBoundingClientRect().bottom <= headerBottom;
      const otherActionVisible = Array.from(blockers).some((element) => {
        const rect = element.getBoundingClientRect();
        return rect.bottom > headerBottom && rect.top < window.innerHeight;
      });
      mobileCta.classList.toggle("is-active", mobileDock.matches && afterHero && afterAnswer && !otherActionVisible);
    };
    keralaJourney.addEventListener("scroll", updateDock, { passive: true });
    window.addEventListener("resize", updateDock);
    window.addEventListener("pageshow", updateDock);
    updateDock();
  } else if (mobileCta && "IntersectionObserver" in window) {
    const blockers = document.querySelectorAll(".hero-actions, .site-footer, .cta-section, form");
    const visible = new Set();
    const observer = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) visible.add(entry.target);
        else visible.delete(entry.target);
      });
      mobileCta.classList.toggle("is-hidden", visible.size > 0);
    }, { threshold: 0.05 });
    blockers.forEach((element) => observer.observe(element));
  }

  /* ---------------------------------------------------------------------
     Enquiry forms: POST to the Worker endpoint; if it is not configured or
     unreachable, fall back to preparing the email in the visitor's app.
     --------------------------------------------------------------------- */
  const makeReference = () => {
    const now = new Date();
    const pad = (value) => String(value).padStart(2, "0");
    const date = `${now.getFullYear()}${pad(now.getMonth() + 1)}${pad(now.getDate())}`;
    const random = Math.random().toString(36).slice(2, 8).toUpperCase();
    return `SD-${date}-${random}`;
  };

  const fieldLabels = {
    name: "Name",
    email: "Business email",
    website: "Website",
    service: "What do you need?",
    budget: "Monthly service fee budget",
    message: "Message",
    offer: "Enquiry type",
    form_location: "Form",
  };

  /* ---------------------------------------------------------------------
     Cloudflare Turnstile (human check), loaded once and only when a form
     needs it. Explicit rendering, so each form keeps its own widget id.
     --------------------------------------------------------------------- */
  let turnstileLoading = null;
  const loadTurnstile = () => {
    if (window.turnstile) return Promise.resolve(window.turnstile);
    if (!turnstileLoading) {
      turnstileLoading = new Promise((resolve, reject) => {
        const script = document.createElement("script");
        script.src = "https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit";
        script.async = true;
        script.dataset.turnstile = "1";
        script.onload = () => (window.turnstile ? resolve(window.turnstile) : reject(new Error("turnstile")));
        script.onerror = () => { turnstileLoading = null; reject(new Error("turnstile")); };
        document.head.appendChild(script);
      });
    }
    return turnstileLoading;
  };

  document.querySelectorAll("[data-enquiry-form]").forEach((form) => {
    if (!(form instanceof HTMLFormElement)) return;
    const status = form.querySelector("[data-form-status]");
    const startedAt = form.querySelector("[data-started-at]");
    const submitButton = form.querySelector('button[type="submit"]');
    if (startedAt instanceof HTMLInputElement) startedAt.value = String(Date.now());

    // Human check: rendered when the visitor first touches the form, so pages
    // that are only read never load it. Most visitors never see a puzzle.
    const turnstileSlot = form.querySelector("[data-turnstile-slot]");
    let enquiryWidget = null;
    let widgetPending = null;
    const renderEnquiryCheck = () => {
      if (!turnstileSlot || widgetPending) return widgetPending || Promise.resolve(null);
      widgetPending = loadTurnstile().then((turnstile) => {
        enquiryWidget = turnstile.render(turnstileSlot, {
          sitekey: turnstileSlot.getAttribute("data-turnstile-key"),
          action: "enquiry",
          appearance: "interaction-only",
          size: "flexible",
        });
        return enquiryWidget;
      }).catch(() => { widgetPending = null; return null; });
      return widgetPending;
    };
    // Wait briefly for the check's token; send without it rather than lose the enquiry.
    const enquiryToken = async () => {
      if (!turnstileSlot) return "";
      // The 4-second limit covers loading the check's script too, so a
      // stalled script can never hold back a real enquiry.
      const deadline = Date.now() + 4000;
      await Promise.race([
        renderEnquiryCheck(),
        new Promise((resolve) => window.setTimeout(resolve, 4000)),
      ]);
      while (Date.now() < deadline) {
        const value = window.turnstile && enquiryWidget !== null ? window.turnstile.getResponse(enquiryWidget) : "";
        if (value) return value;
        await new Promise((resolve) => window.setTimeout(resolve, 200));
      }
      return "";
    };
    if (turnstileSlot) {
      ["focusin", "pointerdown"].forEach((type) => form.addEventListener(type, () => { renderEnquiryCheck(); }, { once: true }));
    }

    const details = form.querySelector("[data-review-details]");
    if (details) {
      const openSavedDetails = () => {
        if (details.querySelector("textarea").value.trim()
          || Array.from(details.querySelectorAll("select")).some((select) => select.selectedIndex > 0)) {
          details.open = true;
        }
      };
      openSavedDetails();
      window.addEventListener("pageshow", openSavedDetails);
    }

    const setStatus = (text, state) => {
      if (!status) return;
      status.textContent = text;
      if (state) status.dataset.state = state;
      else status.removeAttribute("data-state");
    };

    let started = false;
    let sent = false;
    let abandonReported = false;
    let lastField = "";
    const formLocation = () => form.querySelector('[name="form_location"]')?.value || "";
    // Only the visible questions are named; never their values.
    const TRACKED_FIELDS = ["name", "email", "website", "service", "budget", "message", "consent"];
    const noteField = (event) => {
      const name = event.target && event.target.name;
      if (TRACKED_FIELDS.includes(name)) lastField = name;
    };
    form.addEventListener("focusin", noteField);
    form.addEventListener("input", (event) => {
      noteField(event);
      setStatus("");
      if (!started) {
        started = true;
        trackEvent("form_start", { form_location: formLocation() });
      }
    });
    // Started but left without sending: which form, the last question
    // touched and how many were filled in (a count, not the answers).
    window.addEventListener("pagehide", () => {
      if (!started || sent || abandonReported) return;
      abandonReported = true;
      const filled = TRACKED_FIELDS.filter((name) => {
        const field = form.elements.namedItem(name);
        if (!field || !("value" in field)) return false;
        return field.type === "checkbox" ? field.checked : String(field.value).trim() !== "";
      }).length;
      trackEvent("form_abandon", { form_location: formLocation(), form_field: lastField || "none", fields_filled: filled });
    });

    // The page the visitor read just before this form (same site), or the
    // site they arrived from. Sent with the enquiry so each email names it.
    const cameFrom = () => {
      try {
        if (!document.referrer) return "direct";
        const from = new URL(document.referrer);
        if (from.origin === window.location.origin) return from.pathname.slice(0, 200);
        return `external: ${from.hostname}`.slice(0, 200);
      } catch (error) {
        return "";
      }
    };

    const fallbackToEmail = (data, reference) => {
      sent = true;
      const recipient = form.dataset.contactEmail || "hello@sreejithdigital.com";
      const name = String(data.get("name") || "").trim();
      const subject = `${String(data.get("offer") || "Enquiry")} — ${name || "sreejithdigital.com"} [${reference}]`;
      const lines = ["Enquiry from sreejithdigital.com", `Reference: ${reference}`, ""];
      Object.entries(fieldLabels).forEach(([field, label]) => {
        const value = String(data.get(field) || "").trim();
        lines.push(`${label}: ${value || "—"}`);
      });
      setStatus("The form couldn’t reach the server, so your email app will open with the enquiry ready to send.", "error");
      window.location.href =
        `mailto:${recipient}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(lines.join("\n"))}`;
    };

    /* Code step: a normal enquiry is held until the visitor confirms it with a
       6-digit code, by email or (when switched on) by text message. */
    const codeStep = form.querySelector("[data-code-step]");
    let codeActive = false;
    let codeRef = "";
    let codeMethod = "";
    let smsConfirmation = null;
    let smsAuth = null;
    let codeSource = {};
    const codeEl = (name) => codeStep && codeStep.querySelector(`[data-code-${name}]`);
    const codeStatus = (text, state) => {
      const el = codeEl("status");
      if (!el) return;
      el.textContent = text;
      if (state) el.dataset.state = state; else el.removeAttribute("data-state");
    };
    const callVerify = async (path, body) => {
      const response = await fetch(`/api/enquiry/${path}`, {
        method: "POST",
        headers: { "Content-Type": "application/json", Accept: "application/json" },
        body: JSON.stringify(Object.assign({ reference: codeRef }, body)),
      });
      let result = null;
      try { result = await response.json(); } catch (error) { result = null; }
      return result || { ok: false, code: "network" };
    };
    const goThankYou = (counted) => {
      store.sessionSet("sd-last-enquiry", counted ? codeRef : "");
      store.sessionSet("sd-last-enquiry-source", JSON.stringify(codeSource));
      window.location.href = `/thank-you/?ref=${encodeURIComponent(codeRef)}`;
    };
    const showCodeStep = (result, reference, payload) => {
      codeActive = true;
      codeRef = result.reference || reference;
      codeSource = { form_location: payload.form_location || "", lead_page: payload.page, came_from: payload.came_from };
      Array.from(form.children).forEach((child) => { if (child !== codeStep) child.hidden = true; });
      codeStep.hidden = false;
      const smsButton = codeEl("method") && codeStep.querySelector('[data-code-method="sms"]');
      if (smsButton) smsButton.hidden = !(result.methods || []).includes("sms");
      const heading = codeEl("heading");
      if (heading) heading.focus();
      if (!(result.methods || []).includes("sms")) {
        const intro = codeEl("intro");
        if (intro) intro.textContent = "Sending a 6-digit code to your email…";
        chooseMethod("email");
      }
    };
    async function chooseMethod(method) {
      codeMethod = method;
      codeStatus(method === "sms" ? "Sending the text message…" : "Sending the email…");
      try {
        const started = await callVerify("send-code", { method });
        if (started.ok && started.fallback) { goThankYou(false); return; }
        if (!started.ok) {
          const messages = {
            held: "Thank you. I have saved your enquiry and will review and reply to it personally.",
            sms_limit: "Text codes are limited right now. Please use the email code instead.",
            sms_unavailable: "Text codes are not available. Please use the email code instead.",
            wait: "Please wait a minute before asking for another code.",
            too_many_codes: "Too many codes were sent. Please email me directly and I will reply.",
            network: "That did not reach the server. Please try again.",
          };
          if (started.code === "held") { codeStatus(messages.held, ""); window.setTimeout(() => goThankYou(false), 2500); return; }
          codeStatus(messages[started.code] || "Something went wrong. Please try again.", "error");
          const choose = codeEl("choose"); if (choose) choose.hidden = false;
          return;
        }
        if (method === "sms") {
          const options = await (await fetch("/api/enquiry/options")).json();
          const base = "https://www.gstatic.com/firebasejs/10.14.1/";
          const [{ initializeApp }, auth] = await Promise.all([import(`${base}firebase-app.js`), import(`${base}firebase-auth.js`)]);
          smsAuth = auth.getAuth(initializeApp(options.firebase, "enquiry"));
          const verifier = new auth.RecaptchaVerifier(smsAuth, codeStep.querySelector("[data-sms-recaptcha]") || codeStep, { size: "invisible" });
          smsConfirmation = await auth.signInWithPhoneNumber(smsAuth, started.phone, verifier);
          const intro = codeEl("intro");
          if (intro) intro.textContent = `A 6-digit code was sent by text message to ${started.phone}. Enter it below and your enquiry reaches me.`;
          codeStatus("");
        } else {
          const intro = codeEl("intro");
          if (intro) intro.textContent = `A 6-digit code was emailed to ${started.email_hint}. Enter it below and your enquiry reaches me.`;
          codeStatus("");
        }
        const choose = codeEl("choose"); if (choose) choose.hidden = true;
        const enter = codeEl("enter"); if (enter) enter.hidden = false;
        const help = codeEl("help");
        if (help) help.textContent = method === "sms" ? "The text can take a minute. It comes from Google or Firebase." : "The email can take a minute. Check your spam or promotions folder.";
        const input = codeEl("input"); if (input) input.focus();
      } catch (error) {
        codeStatus(method === "sms" ? "The text message could not be sent. Please use the email code instead." : "Something went wrong. Please try again.", "error");
        const choose = codeEl("choose"); if (choose) choose.hidden = false;
      }
    }
    async function submitCode() {
      const input = codeEl("input");
      const code = input ? String(input.value).replace(/\D/g, "") : "";
      if (code.length !== 6) { codeStatus("Please enter the 6-digit code.", "error"); return; }
      codeStatus("Checking…");
      try {
        let body;
        if (codeMethod === "sms") {
          if (!smsConfirmation) { codeStatus("Please ask for a new code.", "error"); return; }
          const credential = await smsConfirmation.confirm(code);
          body = { method: "sms", id_token: await credential.user.getIdToken() };
        } else {
          body = { method: "email", code };
        }
        const result = await callVerify("verify", body);
        if (result.ok && result.delivered) { sent = true; goThankYou(true); return; }
        const messages = {
          wrong_code: "That code is not right. Please check it and try again.",
          code_expired: "That code has expired. Please ask for a new one.",
          too_many_tries: "Too many wrong tries. Please ask for a new code.",
          send_failed: "Your code is right but the enquiry could not be sent. Please try again in a moment.",
        };
        codeStatus(messages[result.code] || "Something went wrong. Please try again.", "error");
      } catch (error) {
        codeStatus("That code is not right or has expired. Please check it or ask for a new one.", "error");
      }
    }
    if (codeStep) {
      codeStep.querySelectorAll("[data-code-method]").forEach((button) => button.addEventListener("click", () => chooseMethod(button.getAttribute("data-code-method"))));
      const submitBtn = codeEl("submit"); if (submitBtn) submitBtn.addEventListener("click", submitCode);
      const resendBtn = codeEl("resend");
      if (resendBtn) resendBtn.addEventListener("click", () => chooseMethod(codeMethod || "email"));
    }

    form.addEventListener("submit", async (event) => {
      event.preventDefault();
      if (codeActive) { submitCode(); return; }
      if (!form.reportValidity()) {
        setStatus("Please complete the required fields before sending.", "error");
        return;
      }

      const data = new FormData(form);
      const reference = makeReference();
      const payload = { reference };
      data.forEach((value, key) => { payload[key] = String(value); });
      payload.page = window.location.pathname;
      payload.came_from = cameFrom();
      const arrival = readArrival();
      payload.landing_page = String(arrival.landing_page || "");
      payload.arrived_from = String(arrival.arrived_from || "");
      payload.campaign = String(arrival.campaign || "");
      payload.arrived_at = String(arrival.arrived_at || "");
      const story = journeyStory();
      if (story) {
        payload.journey = story.text;
        payload.journey_path = story.path;
        payload.visit_number = story.visit;
        payload.device = story.device;
        // Tag this visit's Clarity recording with the enquiry reference.
        if (typeof window.clarity === "function") window.clarity("set", "enquiry_ref", reference);
      }

      if (submitButton) submitButton.disabled = true;
      setStatus("Sending…");
      delete payload["cf-turnstile-response"];
      payload.turnstile_token = await enquiryToken();

      const controller = "AbortController" in window ? new AbortController() : null;
      const timer = controller ? window.setTimeout(() => controller.abort(), 12000) : null;

      try {
        const response = await fetch(form.getAttribute("action") || "/api/enquiry", {
          method: "POST",
          headers: { "Content-Type": "application/json", Accept: "application/json" },
          body: JSON.stringify(payload),
          signal: controller ? controller.signal : undefined,
        });
        let result = null;
        try { result = await response.json(); } catch (error) { result = null; }
        if (response.ok && result && result.ok && result.verify && codeStep) {
          showCodeStep(result, reference, payload);
          return;
        }
        if (response.ok && result && result.ok) {
          sent = true;
          const ref = result.reference || reference;
          store.sessionSet("sd-last-enquiry", result.delivered === true ? ref : "");
          store.sessionSet("sd-last-enquiry-source", JSON.stringify({
            form_location: payload.form_location || "",
            lead_page: payload.page,
            came_from: payload.came_from,
          }));
          window.location.href = `/thank-you/?ref=${encodeURIComponent(ref)}`;
          return;
        }
        fallbackToEmail(data, reference);
      } catch (error) {
        fallbackToEmail(data, reference);
      } finally {
        if (timer) window.clearTimeout(timer);
        if (submitButton) submitButton.disabled = false;
        // A token works once; get a fresh one in case the visitor sends again.
        if (window.turnstile && enquiryWidget !== null) window.turnstile.reset(enquiryWidget);
      }
    });
  });

  /* ---------------------------------------------------------------------
     Contact page: reveal the phone number after an email check.
     The number is never in the page; /api/contact returns it on success.
     --------------------------------------------------------------------- */
  document.querySelectorAll("[data-phone-form]").forEach((form) => {
    if (!(form instanceof HTMLFormElement)) return;
    const panel = form.closest("[data-phone-panel]");
    const status = form.querySelector("[data-phone-status]");
    const started = form.querySelector("[data-phone-started]");
    const result = panel ? panel.querySelector("[data-phone-result]") : null;
    const button = form.querySelector('button[type="submit"]');
    if (started instanceof HTMLInputElement) started.value = String(Date.now());

    const turnstileHost = form.querySelector("[data-turnstile-sitekey]");
    let phoneWidget = null;
    if (turnstileHost) {
      loadTurnstile()
        .then((turnstile) => { phoneWidget = turnstile.render(turnstileHost, { sitekey: turnstileHost.getAttribute("data-turnstile-sitekey") }); })
        .catch(() => {});
    }
    const resetPhoneCheck = () => { if (window.turnstile && phoneWidget !== null) window.turnstile.reset(phoneWidget); };

    const messages = {
      invalid_email: "Please enter a valid email address.",
      invalid_phone: "Please enter a valid mobile number, for example +91 98XXXXXXXX.",
      email_not_accepted: "That email address can’t be used. Please use a Gmail, Outlook, Yahoo, iCloud or your company email (no temporary or relay addresses).",
      rate_limited: "Too many requests. Please try again later or use the enquiry form.",
      challenge_failed: "Please complete the check and try again.",
      try_again: "We couldn’t check that address just now. Please try again in a moment.",
      not_configured: "The number isn’t available online right now. Please use the enquiry form or email.",
      daily_limit: "The number has been requested too many times today. Please use the enquiry form and I will reply personally.",
      link_invalid: "That confirmation link has expired or was already used. Please request a new one.",
    };
    const showNumber = (data) => {
      const tel = panel.querySelector("[data-phone-tel]");
      const wa = panel.querySelector("[data-phone-wa]");
      if (tel) { tel.textContent = data.phone; tel.setAttribute("href", `tel:${data.phone}`); }
      if (wa && /^https:\/\/wa\.me\/[0-9]+$/.test(data.whatsapp || "")) wa.setAttribute("href", data.whatsapp);
      form.hidden = true;
      if (result) result.hidden = false;
      bringIntoView(result || panel);
      trackEvent("phone_reveal", {});
    };
    // The panel sits low on the page; show the visitor where the answer appears.
    const bringIntoView = (element) => {
      if (!element || !element.scrollIntoView) return;
      const reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
      element.scrollIntoView({ behavior: reduce ? "auto" : "smooth", block: "center" });
    };
    const setStatus = (text, state) => {
      if (!status) return;
      status.textContent = text;
      if (state) status.dataset.state = state;
      else status.removeAttribute("data-state");
    };

    // Opened from the confirmation email: ?verify=<signed token>
    const verifyToken = new URLSearchParams(window.location.search).get("verify");
    if (verifyToken) {
      setStatus("Confirming your email…");
      bringIntoView(panel);
      fetch("/api/contact/verify", {
        method: "POST",
        headers: { "Content-Type": "application/json", Accept: "application/json" },
        body: JSON.stringify({ token: verifyToken }),
      })
        .then((response) => response.json().catch(() => null).then((data) => ({ response, data })))
        .then(({ response, data }) => {
          if (response.ok && data && data.ok && data.phone) {
            showNumber(data);
            window.history.replaceState(null, "", window.location.pathname);
          } else {
            setStatus(messages[data && data.code] || "Something went wrong. Please use the enquiry form or email.", "error");
          }
        })
        .catch(() => setStatus("The check couldn’t reach the server. Please use the enquiry form or email.", "error"));
    }
    form.addEventListener("submit", async (event) => {
      event.preventDefault();
      const emailField = form.querySelector('[name="email"]');
      if (!(emailField instanceof HTMLInputElement) || !emailField.value.trim() || !emailField.checkValidity()) {
        setStatus(messages.invalid_email, "error");
        return;
      }
      const phoneField = form.querySelector('[name="visitor_phone"]');
      if (!(phoneField instanceof HTMLInputElement) || !/^\+?[0-9][0-9\s().-]{7,18}$/.test(phoneField.value.trim())) {
        setStatus(messages.invalid_phone, "error");
        return;
      }
      const payload = {
        email: emailField.value.trim(),
        visitor_phone: phoneField.value.trim(),
        started_at: started instanceof HTMLInputElement ? started.value : "",
        company_url: String(new FormData(form).get("company_url") || ""),
      };
      if (window.turnstile && phoneWidget !== null) payload.turnstile_token = window.turnstile.getResponse(phoneWidget) || "";
      if (button) button.disabled = true;
      setStatus("Checking…");
      try {
        const response = await fetch("/api/contact", {
          method: "POST",
          headers: { "Content-Type": "application/json", Accept: "application/json" },
          body: JSON.stringify(payload),
        });
        let data = null;
        try { data = await response.json(); } catch (error) { data = null; }
        if (response.ok && data && data.ok && data.phone) {
          showNumber(data);
          return;
        }
        if (response.ok && data && data.ok && data.step === "verify_sent") {
          setStatus("Check your inbox: I have emailed you a link. Open it within 30 minutes to see my number.", "ok");
          resetPhoneCheck();
          return;
        }
        setStatus(messages[data && data.code] || "Something went wrong. Please use the enquiry form or email.", "error");
      } catch (error) {
        setStatus("The check couldn’t reach the server. Please use the enquiry form or email.", "error");
      } finally {
        // A Turnstile token works once; always get a fresh one for the next try.
        if (!form.hidden) resetPhoneCheck();
        if (button) button.disabled = false;
      }
    });
  });

  /* ---------------------------------------------------------------------
     Thank-you page: show the reference and record one lead per enquiry.
     --------------------------------------------------------------------- */
  const refHolder = document.querySelector("[data-enquiry-ref]");
  function recordConfirmedLead() {
    if (!refHolder) return;
    const params = new URLSearchParams(window.location.search);
    const ref = (params.get("ref") || "").replace(/[^A-Z0-9-]/gi, "").slice(0, 40);
    if (!/^SD-[0-9]{8}-[A-Z0-9]{6}$/.test(ref) || store.sessionGet("sd-last-enquiry") !== ref) return;
    // Which page and form the enquiry came from, so GA4 can report leads by page.
    let source = {};
    try { source = JSON.parse(store.sessionGet("sd-last-enquiry-source") || "{}") || {}; } catch (error) { source = {}; }
    const leadParams = { reference: ref };
    ["form_location", "lead_page", "came_from"].forEach((key) => {
      if (typeof source[key] === "string" && source[key]) leadParams[key] = source[key].slice(0, 100);
    });
    const purposes = [
      ["analytics", "generate_lead"],
      ["ads", "ads_generate_lead"],
    ];
    purposes.forEach(([purpose, event]) => {
      const trackedKey = `sd-lead-${purpose}-${ref}`;
      if (store.sessionGet(trackedKey)) return;
      if (choices[purpose] === "granted") {
        if (trackEvent(event, leadParams, "lead")) store.sessionSet(trackedKey, "1");
        return;
      }
      // Advanced consent mode: without analytics consent GA4 still gets one
      // cookieless generate_lead, without the enquiry reference. Ads
      // conversions keep waiting for Google Ads consent.
      if (purpose === "analytics") {
        const anonymous = Object.assign({}, leadParams, { reference: undefined });
        if (trackEvent(event, anonymous, "cookieless")) store.sessionSet(trackedKey, "1");
      }
    });
  }
  if (refHolder) {
    const params = new URLSearchParams(window.location.search);
    const ref = (params.get("ref") || "").replace(/[^A-Z0-9-]/gi, "").slice(0, 40);
    if (ref) {
      const strong = refHolder.querySelector("strong");
      if (strong) strong.textContent = ref;
      refHolder.hidden = false;
      recordConfirmedLead();
    }
  }
})();
