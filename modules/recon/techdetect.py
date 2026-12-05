#!/usr/bin/env python3
# modules/recon/techdetect.py - Simple tech stack detector

import re
from utils.color import green, yellow, cyan, red
from utils.http import get

SIGNATURES = {
    "WordPress": [r"wp-content", r"wp-includes", r"wordpress", r"/wp-json/"],
    "Laravel": [r"laravel_session", r"XSRF-TOKEN", r"/vendor/laravel"],
    "Django": [r"csrfmiddlewaretoken", r"django", r"__admin"],
    "Flask": [r"Werkzeug", r"flask"],
    "Express": [r"X-Powered-By: Express", r"connect.sid"],
    "Nginx": [r"Server: nginx", r"nginx"],
    "Apache": [r"Server: Apache", r"Apache"],
    "IIS": [r"Server: Microsoft-IIS", r"X-Powered-By: ASP.NET"],
    "PHP": [r"X-Powered-By: PHP", r"\.php"],
    "ASP.NET": [r"X-Powered-By: ASP.NET", r"ASP.NET", r"__VIEWSTATE"],
    "Joomla": [r"joomla", r"/media/jui/", r"option=com_"],
    "Drupal": [r"Drupal", r"sites/default", r"X-Generator: Drupal"],
    "React": [r"react", r"_next", r"__NEXT_DATA__"],
    "Vue": [r"vue", r"data-v-", r"__vue"],
    "Angular": [r"ng-version", r"angular", r"ng-app"],
    "jQuery": [r"jquery", r"jQuery"],
    "Bootstrap": [r"bootstrap", r"btn btn-"],
    "Cloudflare": [r"cf-ray", r"cloudflare", r"__cfduid"],
    "AWS": [r"x-amz-", r"amazonaws", r"s3.amazonaws"],
    "Google Analytics": [r"google-analytics", r"gtag", r"UA-\d+-\d+", r"G-[A-Z0-9]+"],
    "GraphQL": [r"graphql", r"/graphql", r"__schema"],
}

def detect(url):
    print(cyan(f"\n[+] Tech detect → {url}"))
    r = get(url, timeout=12)
    if r is None:
        print(red("[-] Failed to fetch target"))
        return []

    body = r.text.lower()
    headers = {k.lower(): v for k, v in r.headers.items()}
    header_str = "\n".join(f"{k}: {v}" for k, v in headers.items()).lower()
    combined = body + "\n" + header_str

    found = []
    for tech, patterns in SIGNATURES.items():
        for pat in patterns:
            if re.search(pat, combined, re.I):
                found.append(tech)
                break

    # header based extras
    server = headers.get("server", "")
    powered = headers.get("x-powered-by", "")
    if server:
        found.append(f"Server: {server}")
    if powered:
        found.append(f"X-Powered-By: {powered}")

    found = sorted(set(found))
    if found:
        for t in found:
            print(green(f"[+] {t}"))
    else:
        print(yellow("[*] No strong signatures found"))

    print(yellow(f"\n[*] Status: {r.status_code} | Length: {len(r.content)}"))
    return found

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python techdetect.py <url>")
        sys.exit(1)
    detect(sys.argv[1])
