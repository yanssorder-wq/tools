#!/usr/bin/env python3
# modules/recon/subdomain.py - Subdomain enumerator

import concurrent.futures
import socket
from pathlib import Path
from utils.color import green, red, yellow, cyan
from utils.http import get

WORDLIST = Path(__file__).resolve().parents[2] / "wordlists" / "subdomains.txt"

def resolve(host):
    try:
        ip = socket.gethostbyname(host)
        return host, ip
    except Exception:
        return None

def check_http(host):
    for scheme in ("https", "http"):
        url = f"{scheme}://{host}"
        r = get(url, timeout=6)
        if r is not None:
            return url, r.status_code
    return None, None

def run(domain, threads=30, wordlist=None):
    print(cyan(f"\n[+] Subdomain enum → {domain}"))
    wl = Path(wordlist) if wordlist else WORDLIST
    if not wl.exists():
        print(red(f"[-] Wordlist not found: {wl}"))
        return []

    subs = [line.strip() for line in wl.read_text().splitlines() if line.strip() and not line.startswith("#")]
    found = []

    def worker(sub):
        host = f"{sub}.{domain}"
        res = resolve(host)
        if res:
            h, ip = res
            url, code = check_http(h)
            return h, ip, url, code
        return None

    with concurrent.futures.ThreadPoolExecutor(max_workers=threads) as exe:
        futures = {exe.submit(worker, s): s for s in subs}
        for fut in concurrent.futures.as_completed(futures):
            res = fut.result()
            if res:
                host, ip, url, code = res
                status = f"{code}" if code else "?"
                print(green(f"[+] {host} → {ip}  ({url or 'no-http'} [{status}])"))
                found.append({"host": host, "ip": ip, "url": url, "code": code})

    print(yellow(f"\n[*] Done. Found {len(found)} live subdomains."))
    return found

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python subdomain.py <domain>")
        sys.exit(1)
    run(sys.argv[1])
