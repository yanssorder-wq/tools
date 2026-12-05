#!/usr/bin/env python3
# modules/auth/session.py - Session / token helpers

from utils.color import green, cyan, yellow
import hashlib
import time
import random
import string

def run():
    print(cyan("\n[+] Session & Token helpers"))

    print(yellow("\n[*] Predictable session patterns"))
    print(green("  - sequential IDs"))
    print(green("  - timestamp based"))
    print(green("  - weak random (mt_rand, etc)"))
    print(green("  - username + timestamp hash"))

    print(yellow("\n[*] Common weak generators"))
    ts = int(time.time())
    print(green(f"  md5(username + ts) example: {hashlib.md5(f'admin{ts}'.encode()).hexdigest()}"))
    print(green(f"  sha1(ts) example: {hashlib.sha1(str(ts).encode()).hexdigest()}"))

    print(yellow("\n[*] Session fixation test idea"))
    print(green("  1. get sessionid before login"))
    print(green("  2. force that sessionid into victim"))
    print(green("  3. login with attacker sessionid"))
    print(green("  4. check if still valid after login"))

    print(yellow("\n[*] Cookie flags check"))
    print(green("  - Secure"))
    print(green("  - HttpOnly"))
    print(green("  - SameSite=Strict/Lax"))
    print(green("  - Domain / Path scope"))

if __name__ == "__main__":
    run()
