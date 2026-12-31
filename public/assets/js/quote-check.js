/* Quote check on /resources/seo-cost-kerala/. Runs in the browser only: nothing typed here is sent or stored. */
(() => {
  "use strict";

  const rupees = (value) => "₹" + Math.round(value).toLocaleString("en-IN");
  
  /** "₹12,000", "12000", "12k" and "12,000/month" all mean 12000. Anything unclear is null. */
  const readAmount = (text) => {
    const match = String(text).trim().toLowerCase().replace(/[₹,\s]|rs\.?|inr/g, "")
      .match(/^(\d+(?:\.\d+)?)(k)?(?:\/-|\/month|\/mo|permonth|amonth)?$/);
    return match ? Number(match[1]) * (match[2] ? 1000 : 1) : null;
  };

  const describeQuote = (price, keywords, data) => {
    const lower = data.all.filter((item) => item < price).length;
    const higher = data.all.filter((item) => item > price).length;
    const starters = data.first.filter((item) => item <= price).length;
    const usual = `${rupees(data.firstLow)} to ${rupees(data.firstHigh)}`;
    const total = data.all.length;
    const headline = lower === 0 && higher === total
      ? `${rupees(price)} a month is lower than all ${total} published prices.`
      : higher === 0 && lower === total
        ? `${rupees(price)} a month is higher than all ${total} published prices.`
        : `${rupees(price)} a month is higher than ${lower} of the ${total} published prices and lower than ${higher}.`;
    const lines = [`${starters} of ${data.first.length} providers ${starters === 1 ? "has" : "have"} a plan at this price or less.`];
    let question;
    if (price < data.firstLow) {
      lines.push(`It is below the usual range for a first plan, ${usual}.`);
      question = "Ask what is left out, and how many hours of work a month the fee pays for.";
    } else if (price <= data.firstHigh) {
      lines.push(`It is inside the usual range for a first plan, ${usual}.`);
      question = "Ask how many hours of work a month the fee pays for, and who does the work.";
    } else {
      lines.push(`It is above the usual range for a first plan, ${usual}. The middle price of a provider’s top plan is ${rupees(data.topMiddle)}.`);
      question = "Ask what the extra money buys: more pages, more writing, more towns or a harder market.";
    }
    if (keywords) {
      lines.push(`It works out at ${rupees(price / keywords)} for each keyword. The middle figure is ${rupees(data.keywordMiddle)}.`);
    }
    lines.push(`If 18% GST is added on top, you would pay ${rupees(price * 1.18)} a month.`);
    return { headline, lines, question };
  };

  if (typeof module !== "undefined") module.exports = { readAmount, describeQuote };
  if (typeof document === "undefined") return;

  document.querySelectorAll("[data-quote-check]").forEach((root) => {
    const form = root.querySelector("[data-quote-form]");
    const result = root.querySelector("[data-quote-result]");
    const error = root.querySelector("[data-quote-error]");
    const marker = root.querySelector("[data-quote-marker]");
    const data = JSON.parse(root.querySelector("[data-quote-data]").textContent);
    const priceField = form.elements.quote_price;
    const keywordField = form.elements.quote_keywords;
    const low = Math.log(data.all[0]);
    const high = Math.log(data.all[data.all.length - 1]);

    const fail = (message, field) => {
      error.textContent = message;
      field.setAttribute("aria-invalid", "true");
      field.focus();
    };

    form.addEventListener("submit", (event) => {
      event.preventDefault();
      error.textContent = "";
      [priceField, keywordField].forEach((field) => field.removeAttribute("aria-invalid"));
      const price = readAmount(priceField.value);
      if (price === null || price < 500 || price > 1000000) {
        fail("Enter the monthly price in rupees, for example 12,000.", priceField);
        return;
      }
      const keywordText = keywordField.value.trim();
      const keywords = keywordText ? Number(keywordText) : 0;
      if (keywordText && !(Number.isInteger(keywords) && keywords > 0)) {
        fail("Enter the number of keywords as a whole number, for example 10.", keywordField);
        return;
      }

      const reading = describeQuote(price, keywords, data);
      const headline = document.createElement("p");
      headline.className = "quote-check__headline";
      headline.textContent = reading.headline;
      const list = document.createElement("ul");
      reading.lines.forEach((line) => {
        const item = document.createElement("li");
        item.textContent = line;
        list.append(item);
      });
      const question = document.createElement("p");
      question.className = "quote-check__question";
      question.textContent = reading.question;
      result.replaceChildren(headline, list, question);

      const place = (Math.log(price) - low) / (high - low);
      marker.style.left = `${Math.min(Math.max(place, 0), 1) * 100}%`;
      marker.dataset.side = place > 0.5 ? "left" : "right";
      marker.hidden = false;
    });

    form.hidden = false;
  });
})();
