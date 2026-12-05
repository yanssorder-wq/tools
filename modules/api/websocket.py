#!/usr/bin/env python3
# modules/api/websocket.py - WebSocket basic tester

from utils.color import green, red, yellow, cyan

def run(url=None):
    print(cyan("\n[+] WebSocket notes & basic test"))
    print(yellow("[*] Install: pip install websocket-client"))
    print(yellow("[*] Example usage:"))
    print(green("""
import websocket

def on_message(ws, message):
    print(message)

def on_open(ws):
    ws.send('{"type":"ping"}')

ws = websocket.WebSocketApp("wss://target/ws",
                            on_message=on_message,
                            on_open=on_open)
ws.run_forever()
"""))

    print(yellow("\n[*] Common issues to test"))
    print(green("  - no origin check"))
    print(green("  - auth via query string (token leak)"))
    print(green("  - message injection / XSS via ws"))
    print(green("  - cross-site websocket hijacking"))
    print(green("  - lack of rate limit on messages"))

if __name__ == "__main__":
    run()
