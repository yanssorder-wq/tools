#!/usr/bin/env python3
# modules/scanner/openredirect.py - Open redirect finder

from urllib.parse import urlparse, parse_qs, urlencode, urlunparse
from utils.color import green, red, yellow, cyan
from utils.http import get

PAYLOADS = [
    "https://evil.com",
    "//evil.com",
    "/\\evil.com",
    "https:evil.com",
    "///evil.com",
    "https://evil.com/%2f..",
    "//evil%E3%80%82com",
    "https://kevin.nguyen@evil.com",
]

REDIRECT_PARAMS = ["url", "redirect", "next", "return", "returnurl", "return_url", "goto", "link", "target", "dest", "destination", "redir", "redirect_uri", "redirect_url", "continue", "out"]

def inject(url, param, payload):
    parsed = urlparse(url)
    qs = parse_qs(parsed.query)
    qs[param] = [payload]
    new_query = urlencode(qs, doseq=True)
    return urlunparse((parsed.scheme, parsed.netloc, parsed.path, parsed.params, new_query, parsed.fragment))

def run(url):
    print(cyan(f"\n[+] Open redirect scanner → {url}"))
    parsed = urlparse(url)
    qs = parse_qs(parsed.query)
    params = list(qs.keys()) if qs else REDIRECT_PARAMS

    found = []
    for param in params:
        for p in PAYLOADS:
            test = inject(url, param, p) if qs else f"{url}?{param}={p}"
            r = get(test, timeout=7, allow_redirects=False)
            if r is None:
                continue
            loc = r.headers.get("Location", "") or r.headers.get("location", "")
            if "evil.com" in loc or "evil%E3%80%82com" in loc:
                print(green(f"[+] Open Redirect → {param}"))
                print(green(f"    → {loc}"))
                found.append({"param": param, "payload": p, "location": loc, "url": test})
                break

    if not found:
        print(red("[-] No open redirect found"))
    else:
        print(yellow(f"\n[*] Found {len(found)} open redirects"))
    return found

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python openredirect.py <url>")
        sys.exit(1)
    run(sys.argv[1])
