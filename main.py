#!/usr/bin/env python3
# main.py - WEB-RETAS launcher
# Termux ready

import sys
import os

# add project root
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from utils.banner import show_banner
from utils.color import cyan, yellow, green, red, bold

def menu():
    show_banner()
    print(bold(cyan("  [ RECON ]")))
    print("  1. subdomain enum")
    print("  2. tech detect")
    print("  3. dirbrute")
    print("  4. param discover")
    print("  5. js endpoint extractor")
    print("  6. wayback + live")
    print()
    print(bold(cyan("  [ SCANNER ]")))
    print("  7. sqli scanner")
    print("  8. xss scanner")
    print("  9. ssrf / lfi")
    print("  10. open redirect")
    print("  11. cors check")
    print("  12. request smuggling probe")
    print()
    print(bold(cyan("  [ EXPLOIT ]")))
    print("  13. sqlmap-lite")
    print("  14. xss payload gen")
    print("  15. lfi → rce helpers")
    print("  16. ssrf cloud metadata")
    print("  17. upload bypass")
    print("  18. jwt attack")
    print()
    print(bold(cyan("  [ AUTH ]")))
    print("  19. login brute")
    print("  20. session helpers")
    print("  21. 2fa bypass patterns")
    print()
    print(bold(cyan("  [ API ]")))
    print("  22. graphql introspection")
    print("  23. rest fuzzer")
    print("  24. websocket notes")
    print()
    print(bold(cyan("  [ POST ]")))
    print("  25. reverse shell gen")
    print("  26. webshells")
    print("  27. persistence ideas")
    print()
    print(bold(cyan("  [ PRIVACY ]")))
    print("  28. NIK format checker (local)")
    print()
    print("  0. exit")
    print()

def main():
    while True:
        menu()
        choice = input(yellow("pilih > ")).strip()

        if choice == "0":
            print(green("bye."))
            break

        try:
            if choice == "1":
                from modules.recon.subdomain import run
                domain = input("domain: ").strip()
                run(domain)
            elif choice == "2":
                from modules.recon.techdetect import detect
                url = input("url: ").strip()
                detect(url)
            elif choice == "3":
                from modules.recon.dirbrute import run
                url = input("url: ").strip()
                run(url)
            elif choice == "4":
                from modules.recon.paramdiscover import run
                url = input("url: ").strip()
                run(url)
            elif choice == "5":
                from modules.recon.jsendpoint import run
                url = input("url: ").strip()
                run(url)
            elif choice == "6":
                from modules.recon.wayback import run
                domain = input("domain: ").strip()
                run(domain)
            elif choice == "7":
                from modules.scanner.sqli import run
                url = input("url with params: ").strip()
                run(url)
            elif choice == "8":
                from modules.scanner.xss import run
                url = input("url with params: ").strip()
                run(url)
            elif choice == "9":
                from modules.scanner.ssrf_lfi import run
                url = input("url with params: ").strip()
                run(url)
            elif choice == "10":
                from modules.scanner.openredirect import run
                url = input("url: ").strip()
                run(url)
            elif choice == "11":
                from modules.scanner.cors import run
                url = input("url: ").strip()
                run(url)
            elif choice == "12":
                from modules.scanner.smuggling import run
                url = input("url: ").strip()
                run(url)
            elif choice == "13":
                from modules.exploit.sqlmap_lite import run
                url = input("url with params: ").strip()
                run(url)
            elif choice == "14":
                from modules.exploit.xssgen import run
                run()
            elif choice == "15":
                from modules.exploit.lfi_rce import run
                run()
            elif choice == "16":
                from modules.exploit.ssrf_cloud import run
                run()
            elif choice == "17":
                from modules.exploit.upload_bypass import run
                run()
            elif choice == "18":
                from modules.exploit.jwt_attack import run
                token = input("jwt: ").strip()
                wl = input("wordlist (enter skip): ").strip() or None
                run(token, wl)
            elif choice == "19":
                from modules.auth.brute import run
                url = input("login url: ").strip()
                user = input("username [admin]: ").strip() or "admin"
                run(url, user=user)
            elif choice == "20":
                from modules.auth.session import run
                run()
            elif choice == "21":
                import importlib.util
                spec = importlib.util.spec_from_file_location("twofa_bypass", os.path.join(os.path.dirname(__file__), "modules", "auth", "2fa_bypass.py"))
                module = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(module)
                module.run()
            elif choice == "22":
                from modules.api.graphql import run
                url = input("graphql endpoint: ").strip()
                run(url)
            elif choice == "23":
                from modules.api.rest_fuzzer import run
                url = input("base url: ").strip()
                run(url)
            elif choice == "24":
                from modules.api.websocket import run
                run()
            elif choice == "25":
                from modules.post.shellgen import run
                ip = input("ip [127.0.0.1]: ").strip() or "127.0.0.1"
                port = input("port [4444]: ").strip() or "4444"
                run(ip, int(port))
            elif choice == "26":
                from modules.post.webshell import run
                run()
            elif choice == "27":
                from modules.post.persist import run
                run()
            elif choice == "28":
                from modules.privacy.nik_parser import run
                run()
            else:
                print(red("pilihan tidak ada"))
        except KeyboardInterrupt:
            print("\n" + yellow("interrupted"))
        except Exception as e:
            print(red(f"error: {e}"))

        input(yellow("\ntekan enter..."))

if __name__ == "__main__":
    main()
