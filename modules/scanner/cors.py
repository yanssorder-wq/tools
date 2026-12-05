#!/usr/bin/env python3
# modules/scanner/cors.py - CORS misconfiguration checker

from utils.color import green, red, yellow, cyan
from utils.http import get

def run(url):
    print(cyan(f"\n[+] CORS checker → {url}"))
    evil = "https://evil.com"

    r = get(url, headers={"Origin": evil}, timeout=10)
    if r is None:
        print(red("[-] Request failed"))
        return []

    acao = r.headers.get("Access-Control-Allow-Origin", "")
    acac = r.headers.get("Access-Control-Allow-Credentials", "")

    issues = []
    if acao == "*":
        print(green("[+] ACAO: *  (wildcard)"))
        issues.append({"issue": "wildcard_acao", "acao": acao})
    elif acao == evil:
        print(green(f"[+] ACAO reflects Origin: {acao}"))
        issues.append({"issue": "reflected_origin", "acao": acao})
    if acac.lower() == "true" and (acao == "*" or acao == evil):
        print(green("[+] ACAC: true + dangerous ACAO → credential theft possible"))
        issues.append({"issue": "credentials_with_dangerous_acao", "acac": acac, "acao": acao})

    if not issues:
        print(yellow("[*] No obvious CORS misconfiguration"))
        print(f"    ACAO: {acao or 'none'}")
        print(f"    ACAC: {acac or 'none'}")
    return issues

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python cors.py <url>")
        sys.exit(1)
    run(sys.argv[1])
