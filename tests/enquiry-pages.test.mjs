import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import test from "node:test";

const root = new URL("../public/", import.meta.url);
const read = (file) => readFileSync(new URL(file, root), "utf8");
const page = (path) => read(path.slice(1) + "index.html");
const paths = Array.from(read("sitemap.xml").matchAll(/<loc>https:\/\/sreejithdigital\.com(\/[^<]*)<\/loc>/g), m => m[1]);

test("all published enquiry screens use the same URL hint, service label, consent and required fields", () => {
  const forms = paths.filter(path => page(path).includes("data-enquiry-form"));
  assert.equal(forms.length, 48);
  for (const path of forms) {
    const html = page(path);
    const field = html.match(/<input id="website" [^>]*>/)[0];
    assert.equal(field.includes(" required"), path !== "/contact/", path);
    assert.match(field, /inputmode="url"/);
    assert.match(field, /aria-describedby="website-help website-error"/);
    assert.match(html, /<label for="website">/);
    assert.match(html, /<option value="SEO Services"(?: selected)?>Monthly SEO<\/option>/);
    assert.match(html, /<input type="checkbox" name="consent" value="yes" required>/);
    assert.equal(html.includes('id="plan"'), path === "/contact/");
  }
});

test("plan links, contact choices and structured monthly prices agree with visible fees", () => {
  const contact = page("/contact/");
  const choices = [...contact.matchAll(/<option value="([^"]+)" data-key="([^"]+)" data-service="([^"]+)" data-budget="([^"]+)">([^<]+)<\/option>/g)];
  assert.equal(choices.length, 6);
  const links = new Set();
  for (const path of paths) {
    const html = page(path);
    const cards = [...html.matchAll(/<article class="plan">([\s\S]+?)<\/article>/g)].map(m => m[1]);
    if (cards.length !== 3) continue;
    const graph = Array.from(html.matchAll(/<script type="application\/ld\+json">([\s\S]+?)<\/script>/g), m => JSON.parse(m[1])).flatMap(s => s["@graph"] ?? s);
    const offers = graph.find(e => e["@type"] === "Service")?.offers;
    if (["/hire-freelance-seo-consultant/", "/services/seo-services/", "/services/google-ads-management/"].includes(path)) {
      assert.equal(offers?.length, 3, path);
    }
    for (const card of cards) {
      const link = card.match(/href="(\/contact\/\?plan=([a-z-]+)#enquiry-form)"/);
      assert.ok(link, path);
      const [, url, key] = link;
      const choice = choices.find(m => m[2] === key);
      assert.ok(choice, key);
      links.add(key);
      const price = card.match(/<strong>₹([\d,]+)<\/strong>/)[1];
      assert.ok(choice[5].includes("₹" + price));
      if (offers) {
        const offer = offers.find(item => item.url === "https://sreejithdigital.com" + url);
        assert.equal(offer.name, choice[1]);
        assert.equal(offer.price, Number(price.replaceAll(",", "")));
        assert.equal(offer.priceCurrency, "INR");
        assert.equal(offer.priceSpecification.billingDuration, "P1M");
        assert.ok(offer.description.includes(card.match(/Up to \d+ hours/)[0]));
      }
    }
  }
  assert.equal(links.size, 6);
});

test("every service is selectable by need and listed in the text summary", () => {
  const guide = page("/services/").match(/<table [^>]*>\s*<caption[^>]*>Which service fits[\s\S]+?<\/table>/)[0];
  const summary = read("llms.txt");
  const services = paths.filter(p => /^\/services\/[^/]+\/$/.test(p));
  assert.equal(services.length, 9);
  for (const p of services) {
    assert.ok(guide.includes('href="' + p + '"'), p);
    assert.ok(summary.includes("https://sreejithdigital.com" + p), p);
  }
  assert.ok(summary.includes("/free-seo-review/"));
  for (const price of ["₹8,000", "₹10,000", "₹12,000"]) assert.ok(page("/resources/seo-cost-india/").includes(price));
});

test("Locations keeps the approved city and digital marketer links in every header", () => {
  const expected = [
    "/locations/", "/locations/bengaluru/", "/locations/delhi-ncr/", "/locations/hyderabad/", "/locations/chennai/",
    ...["tambaram", "velachery", "omr", "porur", "anna-nagar", "ambattur"].map(slug => "/locations/chennai/" + slug + "/"),
    "/locations/kerala/",
    ...["kochi", "trivandrum", "calicut", "thrissur", "malappuram", "kannur", "kollam", "palakkad"].map(slug => "/locations/kerala/" + slug + "/"),
    "/locations/kerala/calicut/digital-marketer/", "/locations/kerala/kochi/digital-marketer/", "/locations/tamil-nadu/",
    ...["coimbatore", "madurai", "salem", "trichy"].map(slug => "/locations/tamil-nadu/" + slug + "/"),
  ];
  for (const path of [...paths, "/thank-you/", "/404.html"]) {
    const html = path === "/404.html" ? read("404.html") : page(path);
    const header = html.match(/<header\b[^>]*>([\s\S]*?)<\/header>/)[1];
    const menus = [...header.matchAll(/<details\b[^>]*>([\s\S]*?)<\/details>/g)].map(m => m[1]);
    const locations = menus.find(menu => /<summary\b[^>]*>\s*Locations\b/.test(menu));
    assert.ok(locations, path + " needs the Locations menu");
    assert.deepEqual([...locations.matchAll(/<a\b[^>]*href="([^"]+)"/g)].map(m => m[1]), expected, path);
    assert.equal(menus.length, 2, path + " should keep only Services and Locations as dropdowns");
  }
});

test("every sitemap page has its own recorded change date, never later than the release", () => {
  const release = read("version.txt").match(/release: (\d{4}-\d{2}-\d{2})/)[1];
  const recorded = JSON.parse(readFileSync(new URL("../scripts/page_dates.json", import.meta.url), "utf8"));
  const entries = [...read("sitemap.xml").matchAll(/<loc>https:\/\/sreejithdigital\.com([^<]*)<\/loc>\s*<lastmod>([^<]*)<\/lastmod>/g)];
  assert.equal(entries.length, paths.length);
  for (const [, path, date] of entries) {
    assert.match(date, /^\d{4}-\d{2}-\d{2}$/, path);
    assert.ok(date <= release, path + " is dated after the release");
    assert.equal(date, recorded[path].changed, path);
  }
});

test("the shorter navigation keeps all sitemap pages within two links from home", () => {
  const site = "https://sreejithdigital.com";
  const pages = new Map(paths.map(path => [path, page(path)]));
  const services = paths.filter(path => /^\/services\/[^/]+\/$/.test(path));
  const depth = new Map([["/", 0]]);
  const queue = ["/"];
  for (const path of queue) {
    const html = pages.get(path);
    const header = html.match(/<header\b[^>]*>([\s\S]*?)<\/header>/)[1];
    for (const service of services) assert.ok(header.includes('href="' + service + '"'), path + " needs " + service);
    for (const [, href] of html.matchAll(/<a\b[^>]*\bhref="([^"]+)"/g)) {
      const url = new URL(href, site + path);
      if (url.origin !== site || !pages.has(url.pathname)) continue;
      if (url.hash) {
        const id = decodeURIComponent(url.hash.slice(1));
        assert.ok(pages.get(url.pathname).includes('id="' + id + '"'), path + " links to missing " + href);
      }
      if (depth.has(url.pathname)) continue;
      depth.set(url.pathname, depth.get(path) + 1);
      queue.push(url.pathname);
    }
  }
  for (const path of paths) assert.ok(depth.get(path) <= 2, path + " is too deep or unreachable");
});
