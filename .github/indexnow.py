#!/usr/bin/env python3
"""Ping IndexNow (Bing, Yandex, Seznam, Naver, Yep) with the pages changed in the latest push.

Run by .github/workflows/indexnow.yml after a push to main that touches site/.
- The key is read from the key file in site/ (a 32-character hex name ending in .txt).
- The host is read from the first <loc> in site/sitemap.xml.
- Only pages listed in the sitemap are submitted, so redirects and 404s are never sent.
Pass --all to submit every page in the sitemap (useful after a full rebuild),
and --dry-run to print what would be sent without sending it.
"""
import json
import pathlib
import re
import subprocess
import sys
import urllib.error
import urllib.request

SITE = pathlib.Path("site")


def key_file():
    for f in SITE.iterdir():
        if re.fullmatch(r"[0-9a-f]{32}\.txt", f.name):
            return f
    sys.exit("No IndexNow key file found in site/")


def sitemap_urls():
    text = (SITE / "sitemap.xml").read_text(encoding="utf-8")
    return re.findall(r"<loc>\s*([^<\s]+)\s*</loc>", text)


def changed_paths():
    try:
        out = subprocess.run(
            ["git", "diff", "--name-only", "--diff-filter=AM", "HEAD~1", "HEAD", "--", "site/"],
            check=True, capture_output=True, text=True).stdout
    except subprocess.CalledProcessError:
        return None  # first commit: submit everything
    paths = set()
    for line in out.splitlines():
        rel = line[len("site/"):]
        if rel.endswith("index.html"):
            paths.add("/" + rel[: -len("index.html")])
        elif rel.endswith(".html"):
            paths.add("/" + rel[: -len(".html")])
    return paths


def main():
    kf = key_file()
    key = kf.stem
    urls = sitemap_urls()
    if not urls:
        sys.exit("Sitemap has no URLs")
    m = re.match(r"https?://([^/]+)", urls[0])
    host = m.group(1)
    base = f"https://{host}"

    if "--all" in sys.argv:
        submit = urls
    else:
        paths = changed_paths()
        if paths is None:
            submit = urls
        else:
            wanted = {base + p for p in paths}
            submit = [u for u in urls if u in wanted]

    if not submit:
        print("No sitemap pages changed; nothing to submit.")
        return

    if "--dry-run" in sys.argv:
        print(f"[dry run] would submit {len(submit)} URL(s) for {host} with key {key}")
        for u in submit[:10]:
            print("  " + u)
        return

    payload = {"host": host, "key": key, "keyLocation": f"{base}/{kf.name}", "urlList": submit[:10000]}
    req = urllib.request.Request(
        "https://api.indexnow.org/indexnow",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json; charset=utf-8"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            status = r.status
    except urllib.error.HTTPError as e:
        status = e.code
    print(f"IndexNow: submitted {len(submit)} URL(s) for {host}, HTTP {status}")
    for u in submit[:50]:
        print("  " + u)
    if status not in (200, 202):
        sys.exit(f"IndexNow returned HTTP {status}")


if __name__ == "__main__":
    main()
