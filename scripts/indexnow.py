#!/usr/bin/env python3
"""Tell Bing and the other IndexNow search engines which pages changed.

Why: Bing had indexed none of the site's pages by 29 Nov 2026 (homepage
"Discovered but not crawled"), and Bing Webmaster Tools had received no IndexNow
pings, so Cloudflare Crawler Hints was not sending them for this Worker-served
site. Bing's index also feeds ChatGPT search and Microsoft Copilot.

The key is public by design: IndexNow checks that the file
https://sreejithdigital.com/<key>.txt exists and contains the key.

Usage:
  python3 scripts/indexnow.py --all [--wait] [--dry-run]
  python3 scripts/indexnow.py --changed <before-sha> <after-sha> [--wait] [--dry-run]

--changed submits only pages whose generated HTML changed between two commits.
It falls back to every sitemap URL when the key file itself was added in that
range (the first run) or when the older commit is unknown.
--wait polls the live site until this commit's files are deployed.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
HOST = "sreejithdigital.com"
BASE = f"https://{HOST}"
ENDPOINT = "https://api.indexnow.org/indexnow"
KEY_PATTERN = re.compile(r"^[a-f0-9]{32}$")
NOT_FOR_INDEX = {"/thank-you/"}  # noindex pages
USER_AGENT = "sreejithdigital-indexnow/1.0 (+https://sreejithdigital.com/)"


def find_key() -> str:
    for path in sorted(PUBLIC.glob("*.txt")):
        if KEY_PATTERN.match(path.stem) and path.read_text(encoding="utf-8").strip() == path.stem:
            return path.stem
    sys.exit("IndexNow key file not found: expected public/<32 hex characters>.txt containing its own name.")


def sitemap_urls() -> list[str]:
    xml = (PUBLIC / "sitemap.xml").read_text(encoding="utf-8")
    return re.findall(r"<loc>(.*?)</loc>", xml)


def file_to_url(relative: str) -> str | None:
    """public/about/index.html -> https://sreejithdigital.com/about/"""
    parts = Path(relative).parts
    if len(parts) < 2 or parts[0] != "public" or parts[-1] != "index.html":
        return None
    sub = "/".join(parts[1:-1])
    path = f"/{sub}/" if sub else "/"
    return None if path in NOT_FOR_INDEX else BASE + path


def changed_urls(before: str, after: str, key: str) -> list[str]:
    if not before or set(before) == {"0"}:
        return sitemap_urls()
    try:
        output = subprocess.run(
            ["git", "diff", "--name-only", f"{before}..{after}", "--", "public/"],
            cwd=ROOT, check=True, capture_output=True, text=True,
        ).stdout.split()
    except subprocess.CalledProcessError as error:
        print(f"git diff failed ({error.stderr.strip()}); submitting every sitemap URL.")
        return sitemap_urls()
    if f"public/{key}.txt" in output:
        print("Key file added in this range: first run, submitting every sitemap URL.")
        return sitemap_urls()
    # Deleted or redirected pages are included on purpose: engines recrawl them too.
    return sorted({url for url in map(file_to_url, output) if url})


def fetch(url: str) -> tuple[int, bytes]:
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Cache-Control": "no-cache"})
    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            return response.status, response.read()
    except urllib.error.HTTPError as error:
        return error.code, b""
    except (urllib.error.URLError, TimeoutError) as error:
        print(f"  fetch failed for {url}: {error}")
        return 0, b""


def local_file(url: str) -> Path:
    path = url[len(BASE):].strip("/")
    return PUBLIC / path / "index.html" if path else PUBLIC / "index.html"


def wait_until_live(key: str, urls: list[str], timeout: int = 900) -> bool:
    """Wait until the key file is served and one changed page matches this build."""
    probes = [(f"{BASE}/{key}.txt", (PUBLIC / f"{key}.txt").read_bytes())]
    for url in urls:
        file = local_file(url)
        if file.exists():
            probes.append((url, file.read_bytes()))
            break
    deadline = time.time() + timeout
    while time.time() < deadline:
        pending = [url for url, body in probes if fetch(url) != (200, body)]
        if not pending:
            print("Live site matches this build.")
            return True
        print(f"Waiting for deploy: {', '.join(pending)}")
        time.sleep(20)
    print("Deploy not confirmed within the time limit; submitting anyway.")
    return False


def submit(key: str, urls: list[str], dry_run: bool) -> int:
    payload = {"host": HOST, "key": key, "keyLocation": f"{BASE}/{key}.txt", "urlList": urls}
    print(f"Submitting {len(urls)} URL(s) to {ENDPOINT}")
    for url in urls:
        print(f"  {url}")
    if dry_run:
        print("Dry run: nothing sent.")
        return 0
    request = urllib.request.Request(
        ENDPOINT,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json; charset=utf-8", "User-Agent": USER_AGENT},
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            print(f"IndexNow answered {response.status} (200 = accepted, 202 = accepted, key check pending).")
            return 0
    except urllib.error.HTTPError as error:
        reason = error.read().decode("utf-8", "replace")[:300]
        print(f"IndexNow answered {error.code}: {reason}")
        # 400 bad request, 403 key not valid, 422 URL not on this host: configuration errors.
        # 429 too many requests and 5xx are temporary: do not fail the workflow for them.
        return 1 if error.code in (400, 403, 422) else 0
    except (urllib.error.URLError, TimeoutError) as error:
        print(f"IndexNow request failed: {error}")
        return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--all", action="store_true", help="submit every sitemap URL")
    mode.add_argument("--changed", nargs=2, metavar=("BEFORE", "AFTER"), help="submit pages changed between two commits")
    parser.add_argument("--wait", action="store_true", help="wait until this build is live before submitting")
    parser.add_argument("--dry-run", action="store_true", help="print what would be sent")
    args = parser.parse_args()

    key = find_key()
    urls = sitemap_urls() if args.all else changed_urls(args.changed[0], args.changed[1], key)
    if not urls:
        print("No indexable pages changed; nothing to submit.")
        return 0
    if args.wait and not args.dry_run:
        wait_until_live(key, urls)
    return submit(key, urls, args.dry_run)


if __name__ == "__main__":
    sys.exit(main())
