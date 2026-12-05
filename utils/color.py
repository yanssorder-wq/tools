#!/usr/bin/env python3
# utils/color.py - Termux compatible colors

class C:
    R = "\033[91m"
    G = "\033[92m"
    Y = "\033[93m"
    B = "\033[94m"
    M = "\033[95m"
    C = "\033[96m"
    W = "\033[97m"
    D = "\033[0m"
    BOLD = "\033[1m"

def red(s): return f"{C.R}{s}{C.D}"
def green(s): return f"{C.G}{s}{C.D}"
def yellow(s): return f"{C.Y}{s}{C.D}"
def blue(s): return f"{C.B}{s}{C.D}"
def cyan(s): return f"{C.C}{s}{C.D}"
def magenta(s): return f"{C.M}{s}{C.D}"
def bold(s): return f"{C.BOLD}{s}{C.D}"
