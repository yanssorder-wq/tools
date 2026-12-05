#!/usr/bin/env python3
# modules/recon/dirbrute.py - Directory / file bruteforcer

import concurrent.futures
from pathlib import Path
from utils.color import green, red, yellow, cyan
from utils.http import get, head

WORDLIST = Path(__file__).resolve().parents[2] / "wordlists" / "dirs.txt"

def check(url, path, method="GET"):
    full = url.rstrip("/") + "/" + path.lstrip("/")
    try:
        if method.upper() == "HEAD":
            r = head(full, timeout=7)
        else:
            r = get(full, timeout=7, allow_redirects=False)
        if r is None:
            return None
        if r.status_code in (200, 201, 204, 301, 302, 307, 308, 401, 403):
            return full, r.status_code, len(r.content)
    except Exception:
        pass
    return None

def run(target, threads=25, wordlist=None, extensions=None):
    print(cyan(f"\n[+] Dirbrute → {target}"))
    wl = Path(wordlist) if wordlist else WORDLIST
    if not wl.exists():
        print(red(f"[-] Wordlist not found: {wl}"))
        return []

    words = [line.strip() for line in wl.read_text().splitlines() if line.strip() and not line.startswith("#")]
    if extensions:
        extra = []
        for w in words:
            for ext in extensions:
                if not w.endswith(ext):
                    extra.append(w + ext)
        words.extend(extra)

    found = []

    def worker(path):
        return check(target, path)

    with concurrent.futures.ThreadPoolExecutor(max_workers=threads) as exe:
        futures = {exe.submit(worker, w): w for w in words}
        for fut in concurrent.futures.as_completed(futures):
            res = fut.result()
            if res:
                url, code, length = res
                color = green if code == 200 else yellow
                print(color(f"[{code}] {url}  ({length} bytes)"))
                found.append({"url": url, "code": code, "length": length})

    print(yellow(f"\n[*] Done. Found {len(found)} interesting paths."))
    return found

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python dirbrute.py <url> [ext1,ext2]")
        sys.exit(1)
    exts = sys.argv[2].split(",") if len(sys.argv) > 2 else None
    run(sys.argv[1], extensions=exts)
