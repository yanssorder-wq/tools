#!/usr/bin/env python3
# modules/recon/paramdiscover.py - Hidden parameter discovery

import concurrent.futures
from pathlib import Path
from utils.color import green, yellow, cyan, red
from utils.http import get

WORDLIST = Path(__file__).resolve().parents[2] / "wordlists" / "params.txt"

def run(target, threads=20, wordlist=None):
    print(cyan(f"\n[+] Parameter discovery → {target}"))
    wl = Path(wordlist) if wordlist else WORDLIST
    if not wl.exists():
        print(red(f"[-] Wordlist not found: {wl}"))
        return []

    params = [line.strip() for line in wl.read_text().splitlines() if line.strip() and not line.startswith("#")]

    # baseline
    base = get(target, timeout=8)
    if base is None:
        print(red("[-] Cannot reach target"))
        return []
    base_len = len(base.content)
    base_code = base.status_code

    found = []

    def worker(param):
        # try as query param
        sep = "&" if "?" in target else "?"
        url = f"{target}{sep}{param}=test"
        r = get(url, timeout=7)
        if r is None:
            return None
        # different length or status often indicates the param is accepted / processed
        if r.status_code != base_code or abs(len(r.content) - base_len) > 30:
            return param, url, r.status_code, len(r.content)
        return None

    with concurrent.futures.ThreadPoolExecutor(max_workers=threads) as exe:
        futures = {exe.submit(worker, p): p for p in params}
        for fut in concurrent.futures.as_completed(futures):
            res = fut.result()
            if res:
                param, url, code, length = res
                print(green(f"[+] {param} → [{code}] len={length}"))
                found.append({"param": param, "url": url, "code": code, "length": length})

    print(yellow(f"\n[*] Done. Potential params: {len(found)}"))
    return found

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python paramdiscover.py <url>")
        sys.exit(1)
    run(sys.argv[1])
