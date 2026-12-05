#!/usr/bin/env python3
# modules/api/rest_fuzzer.py - Simple REST API fuzzer

from utils.color import green, red, yellow, cyan
from utils.http import get, post
import json

COMMON_PATHS = [
    "/api",
    "/api/v1",
    "/api/v2",
    "/api/users",
    "/api/user",
    "/api/admin",
    "/api/login",
    "/api/auth",
    "/api/token",
    "/api/config",
    "/api/settings",
    "/api/debug",
    "/api/health",
    "/api/status",
    "/api/docs",
    "/api/swagger",
    "/api/graphql",
    "/users",
    "/user",
    "/admin",
    "/login",
    "/register",
    "/me",
    "/profile",
]

def run(base):
    print(cyan(f"\n[+] REST fuzzer → {base}"))
    base = base.rstrip("/")
    found = []

    for path in COMMON_PATHS:
        url = base + path
        r = get(url, timeout=6)
        if r is None:
            continue
        if r.status_code < 400 or r.status_code in (401, 403):
            print(green(f"[{r.status_code}] {url}  len={len(r.content)}"))
            found.append({"url": url, "code": r.status_code})
            # try OPTIONS
            # try common methods mentally noted

    print(yellow(f"\n[*] Found {len(found)} interesting endpoints"))
    return found

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python rest_fuzzer.py <base_url>")
        sys.exit(1)
    run(sys.argv[1])
