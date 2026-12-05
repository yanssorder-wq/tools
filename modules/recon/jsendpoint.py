#!/usr/bin/env python3
# modules/recon/jsendpoint.py - Extract endpoints from JS files

import re
from urllib.parse import urljoin, urlparse
from utils.color import green, yellow, cyan, red
from utils.http import get

JS_URL_RE = re.compile(r"""['"`](https?://[^'"`\s]+|/[^'"`\s]{2,}|[a-zA-Z0-9_\-./]+\.(?:php|asp|aspx|jsp|json|xml|api|graphql)[^'"`\s]*)['"`]""", re.I)
ENDPOINT_RE = re.compile(r"""['"`](/api/[^'"`\s]+|/v[0-9]+/[^'"`\s]+|/graphql|/rest/[^'"`\s]+|/ajax/[^'"`\s]+)['"`]""", re.I)

def extract_from_js(js_url, base):
    r = get(js_url, timeout=10)
    if r is None or r.status_code != 200:
        return []
    text = r.text
    found = set()
    for m in JS_URL_RE.finditer(text):
        u = m.group(1)
        if u.startswith("http"):
            found.add(u)
        else:
            found.add(urljoin(base, u))
    for m in ENDPOINT_RE.finditer(text):
        found.add(urljoin(base, m.group(1)))
    return list(found)

def run(target):
    print(cyan(f"\n[+] JS endpoint extractor → {target}"))
    r = get(target, timeout=12)
    if r is None:
        print(red("[-] Failed to fetch page"))
        return []

    base = f"{urlparse(target).scheme}://{urlparse(target).netloc}"
    # find script src
    scripts = re.findall(r'<script[^>]+src=["\']([^"\']+)["\']', r.text, re.I)
    scripts = [urljoin(target, s) for s in scripts]
    # also inline
    inline = re.findall(r'<script[^>]*>(.*?)</script>', r.text, re.I | re.S)

    all_eps = set()
    for s in scripts:
        print(yellow(f"[*] Scanning JS: {s}"))
        eps = extract_from_js(s, base)
        for e in eps:
            all_eps.add(e)

    for block in inline:
        for m in ENDPOINT_RE.finditer(block):
            all_eps.add(urljoin(base, m.group(1)))
        for m in JS_URL_RE.finditer(block):
            u = m.group(1)
            if u.startswith("http"):
                all_eps.add(u)
            elif u.startswith("/"):
                all_eps.add(urljoin(base, u))

    for e in sorted(all_eps):
        print(green(f"[+] {e}"))

    print(yellow(f"\n[*] Found {len(all_eps)} endpoints / urls"))
    return list(all_eps)

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python jsendpoint.py <url>")
        sys.exit(1)
    run(sys.argv[1])
