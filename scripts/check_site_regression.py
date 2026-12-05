"""Compare two generated public directories. Exits nonzero on regression."""

from __future__ import annotations

import argparse
import json
import re
from dataclasses import dataclass, field
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit

BASE = "https://sreejithdigital.com"
VOID = set("area base br col embed hr img input link meta param source track wbr".split())
INVISIBLE = {"script", "style", "template", "noscript", "svg"}
WORD = re.compile(r"\b[\w]+(?:[’'-][\w]+)*\b")
CITY = re.compile(r"^/locations/kerala/[^/]+/$")
INVARIANTS = ("title", "meta", "headings", "canonical", "schema", "links", "forms", "scripts")


@dataclass
class Page:
    title: str = ""
    meta: list = field(default_factory=list)
    headings: list = field(default_factory=list)
    canonical: str | None = None
    schema: list = field(default_factory=list)
    links: set[str] = field(default_factory=set)
    forms: list = field(default_factory=list)
    scripts: list = field(default_factory=list)
    words: int = 0

    @property
    def indexable(self) -> bool:
        return not any(name == "robots" and "noindex" in (value or "") for name, value in self.meta)


class SiteHTML(HTMLParser):
    def __init__(self, route: str):
        super().__init__()
        self.route = route
        self.page = Page()
        self.stack: list[tuple[str, bool]] = []
        self.body_text: list[str] = []
        self.main_text: list[str] = []
        self.capture: tuple[str, list[str]] | None = None
        self.active_form: list | None = None

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        hidden = (tag in INVISIBLE or attrs.get("aria-hidden") == "true"
                  or "hidden" in attrs or "form-trap" in (attrs.get("class") or "").split()
                  or "visually-hidden" in (attrs.get("class") or "").split()
                  or (bool(self.stack) and self.stack[-1][1]))
        if tag not in VOID:
            self.stack.append((tag, hidden))

        if tag in {"title", "h1", "h2"}:
            self.capture = (tag, [])
        elif tag == "script":
            if attrs.get("type") == "application/ld+json":
                self.capture = ("schema", [])
            elif attrs.get("src"):
                # The cache version changes during releases; the script path stays stable.
                self.page.scripts.append(re.sub(r"\?v=[\d.-]+$", "", attrs["src"]))
            else:
                self.capture = ("script", [])
        elif tag == "meta" and (name := attrs.get("name") or attrs.get("property") or attrs.get("http-equiv")):
            self.page.meta.append((name, attrs.get("content")))
        elif tag == "link" and attrs.get("rel") == "canonical":
            self.page.canonical = attrs.get("href")
        elif tag == "a" and (href := attrs.get("href")) is not None:
            resolved = urlsplit(urljoin(BASE + self.route, href))
            if resolved.scheme in {"http", "https"} and resolved.hostname == urlsplit(BASE).hostname:
                self.page.links.add(resolved._replace(scheme="", netloc="").geturl())
        elif tag == "form":
            self.active_form = [tuple(sorted(attributes)), []]
            self.page.forms.append(self.active_form)
        elif self.active_form is not None and tag in {"input", "textarea", "select", "option", "label", "button"}:
            self.active_form[1].append((tag, tuple(sorted(attributes))))

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        if self.capture and (self.capture[0] == tag or tag == "script" and self.capture[0] == "schema"):
            kind, parts = self.capture
            raw = "".join(parts)
            normalized = " ".join(raw.split())
            if kind == "title":
                self.page.title = normalized
            elif kind == "schema":
                self.page.schema.append(json.loads(raw))
            elif kind == "script":
                self.page.scripts.append(raw.strip())
            else:
                self.page.headings.append((kind, normalized))
            self.capture = None
        if tag == "form":
            self.active_form = None

        for index in range(len(self.stack) - 1, -1, -1):
            if self.stack[index][0] == tag:
                del self.stack[index:]
                break

    def handle_data(self, data):
        if self.capture:
            self.capture[1].append(data)
        if self.stack and not self.stack[-1][1] and any(tag == "body" for tag, _ in self.stack):
            self.body_text.append(data)
            if any(tag == "main" for tag, _ in self.stack):
                self.main_text.append(data)

    def finish(self) -> Page:
        self.close()
        self.page.words = len(WORD.findall(" ".join(self.main_text or self.body_text)))
        return self.page


def build(root: Path) -> dict[str, Page]:
    pages = {}
    for path in sorted(root.rglob("*.html")):
        relative = path.relative_to(root).as_posix()
        route = "/" + (relative.removesuffix("index.html") if path.name == "index.html" else relative)
        parser = SiteHTML(route)
        parser.feed(path.read_text(encoding="utf-8"))
        pages[route] = parser.finish()
    return pages


def city_inlinks(pages: dict[str, Page]) -> dict[str, int]:
    return {
        city: sum(
            source != city and page.indexable and any(urlsplit(link).path == city for link in page.links)
            for source, page in pages.items()
        )
        for city in pages if CITY.fullmatch(city)
    }


def report(baseline: Path, candidate: Path) -> tuple[str, bool]:
    before, after = build(baseline), build(candidate)
    issues = []
    if not before or not after:
        issues.append("Each directory must contain generated HTML.")
    for route in sorted(before.keys() - after.keys()):
        issues.append(f"{route} removed")
    for route in sorted(after.keys() - before.keys()):
        issues.append(f"{route} added")

    words = []
    for route in sorted(before.keys() & after.keys()):
        original, current = before[route], after[route]
        for invariant in INVARIANTS:
            if getattr(original, invariant) != getattr(current, invariant):
                issues.append(f"{route} {invariant} changed")
        delta = (current.words - original.words) / max(original.words, 1)
        if abs(delta) > 0.02:
            issues.append(f"{route} word count {original.words} → {current.words} ({delta:+.2%}, limit ±2%)")
        if original.words != current.words:
            words.append(f"| {route} | {original.words} | {current.words} | {delta:+.2%} |")

    for filename in ("sitemap.xml", "robots.txt", "assets/js/main.js"):
        first, second = baseline / filename, candidate / filename
        if not first.is_file() or not second.is_file() or first.read_bytes() != second.read_bytes():
            issues.append(f"{filename} differs or is missing")

    incoming_before, incoming_after = city_inlinks(before), city_inlinks(after)
    if len(incoming_before) != 8 or incoming_before != incoming_after:
        issues.append("Kerala city count or unique inlinks changed")
    counts = [sum(p.indexable for p in pages.values()) for pages in (before, after)]
    lines = [
        "# Generated site regression report", "",
        f"**{'FAIL' if issues else 'PASS'}** · {len(before)} → {len(after)} HTML routes, "
        f"{counts[0]} → {counts[1]} indexable.", "",
        "Checks: titles, metadata, H1/H2, canonicals, parsed JSON-LD, internal link sets, form controls, "
        "tracking scripts, sitemap, robots and main copy word counts (±2%).", "",
        "| Kerala city URL | Before inlinks | After inlinks |", "| --- | ---: | ---: |",
        *(f"| {route} | {count} | {incoming_after.get(route, 0)} |" for route, count in incoming_before.items()),
        "", "## Main copy word count changes", "",
        "| URL | Before | After | Difference |", "| --- | ---: | ---: | ---: |",
        *(words or ["| All matched | — | — | 0% |"]),
    ]
    if issues:
        lines += ["", "## Failures", "", *(f"- {issue}" for issue in issues)]
    return "\n".join(lines) + "\n", not issues


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("baseline", type=Path)
    parser.add_argument("candidate", type=Path)
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    output, passed = report(args.baseline, args.candidate)
    if args.report:
        args.report.write_text(output, encoding="utf-8")
    print(output)
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
