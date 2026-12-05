#!/usr/bin/env python3
# modules/recon/wayback.py - Wayback Machine + live check

import json
from utils.color import green, yellow, cyan, red
from utils.http import get

def run(domain, limit=50):
    print(cyan(f"\n[+] Wayback + live check → {domain}"))
    api = f"https://web.archive.org/cdx/search/cdx?url=*.{domain}/*&output=json&fl=original&collapse=urlkey&limit={limit}"
    r = get(api, timeout=20)
    if r is None or r.status_code != 200:
        print(red("[-] Wayback API failed"))
        return []

    try:
        data = r.json()
    except Exception:
        print(red("[-] Invalid response from Wayback"))
        return []

    urls = []
    for row in data[1:]:  # skip header
        if row:
            urls.append(row[0])

    print(yellow(f"[*] Got {len(urls)} unique historical URLs"))
    live = []
    for u in urls:
        resp = get(u, timeout=6)
        if resp is not None and resp.status_code < 400:
            print(green(f"[+] LIVE {resp.status_code} {u}"))
            live.append({"url": u, "code": resp.status_code})
        else:
            print(f"    dead  {u}")

    print(yellow(f"\n[*] Live: {len(live)} / {len(urls)}"))
    return live

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python wayback.py <domain>")
        sys.exit(1)
    run(sys.argv[1])
