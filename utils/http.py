#!/usr/bin/env python3
# utils/http.py - HTTP helper for Termux

import requests
from requests.packages.urllib3.exceptions import InsecureRequestWarning
requests.packages.urllib3.disable_warnings(InsecureRequestWarning)

DEFAULT_HEADERS = {
    "User-Agent": "Mozilla/5.0 (Linux; Android 13) AppleWebKit/537.36 Chrome/120.0.0.0 Mobile Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.5",
    "Connection": "close",
}

def get(url, timeout=10, headers=None, allow_redirects=True, verify=False):
    h = DEFAULT_HEADERS.copy()
    if headers:
        h.update(headers)
    try:
        r = requests.get(url, headers=h, timeout=timeout, allow_redirects=allow_redirects, verify=verify)
        return r
    except Exception:
        return None

def post(url, data=None, json=None, timeout=10, headers=None, verify=False):
    h = DEFAULT_HEADERS.copy()
    if headers:
        h.update(headers)
    try:
        r = requests.post(url, data=data, json=json, headers=h, timeout=timeout, verify=verify)
        return r
    except Exception:
        return None

def head(url, timeout=8, headers=None, verify=False):
    h = DEFAULT_HEADERS.copy()
    if headers:
        h.update(headers)
    try:
        r = requests.head(url, headers=h, timeout=timeout, allow_redirects=False, verify=verify)
        return r
    except Exception:
        return None
