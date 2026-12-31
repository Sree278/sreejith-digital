import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import test from "node:test";
import vm from "node:vm";

const root = new URL("../public/", import.meta.url);
const read = (file) => readFileSync(new URL(file, root), "utf8");
const html = read("resources/seo-cost-kerala/index.html");
const [head, ...lines] = read("assets/data/kerala-seo-prices-2026-12.csv").trim().split("\n");
const columns = head.split(",");
// The one quoted field contains a comma, so split only on commas outside quotes.
const rows = lines.map((line) => Object.fromEntries(line.match(/("[^"]*"|[^,]*)(?:,|$)/g).slice(0, columns.length)
  .map((cell, index) => [columns[index], cell.replace(/,$/, "").replaceAll('"', "")])));
const prices = rows.map((row) => Number(row.price_inr_per_month));
const first = Object.values(Object.groupBy(rows, (row) => row.provider))
  .map((plans) => Math.min(...plans.map((plan) => Number(plan.price_inr_per_month))));
const middle = (values) => {
  const sorted = values.toSorted((a, b) => a - b);
  const half = sorted.length / 2;
  return Number.isInteger(half) ? (sorted[half - 1] + sorted[half]) / 2 : sorted[Math.floor(half)];
};

const sandbox = { module: { exports: {} } };
vm.runInNewContext(read("assets/js/quote-check.js"), sandbox);
const { readAmount, describeQuote } = sandbox.module.exports;
const data = JSON.parse(html.match(/<script type="application\/json" data-quote-data>([^<]+)<\/script>/)[1]);

test("the headline figures on the Kerala price page come from the published file", () => {
  assert.equal(first.length, 35);
  assert.equal(prices.length, 94);
  assert.equal(middle(first), 10000);
  assert.equal(middle(prices), 15000);
  assert.deepEqual(data.all, prices.toSorted((a, b) => a - b));
  assert.deepEqual(data.first, first.toSorted((a, b) => a - b));
  assert.match(html, /<title>SEO Cost in Kerala: 94 Published Prices, Compared<\/title>/);
  assert.match(html, /about ₹10,000 a month to start\. That is the middle first-plan price of 35 Kerala providers/);
  assert.match(html, /half of them start between ₹7,250 and ₹15,000\. Across all 94 plans the middle price is ₹15,000/);
  const strip = html.match(/<figure class="price-strip">[\s\S]+?<\/figure>/)[0];
  assert.equal(strip.match(/<circle /g).length, 94);
});

test("the price file and page name no provider", () => {
  assert.deepEqual(columns, ["provider", "type", "area", "plan", "price_inr_per_month", "max_keywords", "price_basis", "gst", "commitment"]);
  assert.ok(rows.every((row) => /^K\d\d$/.test(row.provider)));
  const outside = [...html.matchAll(/<a [^>]*href="https?:\/\/([^/"]+)/g)].map((match) => match[1]);
  const allowed = new Set(["ndcompany.in", "creativecommons.org", "sreejithdigital.com"]);
  const home = new Set([...read("resources/seo-cost-india/index.html").matchAll(/<a [^>]*href="https?:\/\/([^/"]+)/g)].map((match) => match[1]));
  assert.deepEqual(outside.filter((host) => !allowed.has(host) && !home.has(host)), []);
});

test("quotes are read however a visitor types them", () => {
  for (const text of ["12000", "12,000", "₹12,000", "Rs. 12,000", "12k", "₹12,000/month", " 12,000 / month ", "12,000/-"]) {
    assert.equal(readAmount(text), 12000, text);
  }
  for (const text of ["", "abc", "10-15", "-5000", "12,000 to 15,000"]) assert.equal(readAmount(text), null, text);
});

test("the quote check states the right position, range and question", () => {
  const inside = describeQuote(12000, 10, data);
  const lower = prices.filter((price) => price < 12000).length;
  const higher = prices.filter((price) => price > 12000).length;
  assert.equal(inside.headline, `₹12,000 a month is higher than ${lower} of the 94 published prices and lower than ${higher}.`);
  assert.match(inside.lines.join(" "), /inside the usual range for a first plan, ₹7,250 to ₹15,000/);
  assert.match(inside.lines.join(" "), /₹1,200 for each keyword\. The middle figure is ₹1,000/);
  assert.match(inside.lines.join(" "), /₹14,160 a month/);
  assert.match(describeQuote(5000, 0, data).lines.join(" "), /below the usual range/);
  assert.match(describeQuote(40000, 0, data).lines.join(" "), /above the usual range.*₹30,000/);
  assert.match(describeQuote(1000, 0, data).headline, /lower than all 94/);
  assert.match(describeQuote(200000, 0, data).headline, /₹2,00,000 a month is higher than all 94/);
});

test("the dataset markup points to a file that exists", () => {
  const graph = [...html.matchAll(/<script type="application\/ld\+json">([\s\S]+?)<\/script>/g)].flatMap((match) => JSON.parse(match[1])["@graph"]);
  const dataset = graph.find((node) => node["@type"] === "Dataset");
  assert.ok(read(new URL(dataset.distribution.contentUrl).pathname.slice(1)).startsWith("provider,"));
  assert.equal(dataset.license, "https://creativecommons.org/licenses/by/4.0/");
});
