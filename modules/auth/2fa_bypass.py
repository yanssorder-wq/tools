#!/usr/bin/env python3
# modules/auth/2fa_bypass.py - Common 2FA bypass patterns

from utils.color import green, cyan, yellow

def run():
    print(cyan("\n[+] 2FA Bypass patterns"))

    print(yellow("\n[*] Response manipulation"))
    print(green("  - change \"success\":false → true"))
    print(green("  - remove 2FA step from flow"))
    print(green("  - status code 401 → 200"))

    print(yellow("\n[*] Direct endpoint access"))
    print(green("  - /dashboard after only password step"))
    print(green("  - /api/user without 2FA cookie"))

    print(yellow("\n[*] Code brute / leak"))
    print(green("  - 4-digit: 0000-9999"))
    print(green("  - 6-digit slower but possible with rate-limit bypass"))
    print(green("  - code in response / js / email preview"))

    print(yellow("\n[*] Race / reuse"))
    print(green("  - reuse old OTP"))
    print(green("  - concurrent requests with same OTP"))

    print(yellow("\n[*] Backup / recovery"))
    print(green("  - backup codes not rate limited"))
    print(green("  - security questions weak"))
    print(green("  - email/sms reset without 2FA"))

    print(yellow("\n[*] Header / IP tricks"))
    print(green("  - X-Forwarded-For to bypass IP binding"))
    print(green("  - missing 2FA header acceptance"))

if __name__ == "__main__":
    run()
