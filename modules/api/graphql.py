#!/usr/bin/env python3
# modules/api/graphql.py - GraphQL introspection & abuse

from utils.color import green, red, yellow, cyan
from utils.http import post
import json

INTROSPECTION = {
    "query": """
    query IntrospectionQuery {
      __schema {
        queryType { name }
        mutationType { name }
        types {
          name
          kind
          fields {
            name
            args { name type { name kind ofType { name kind } } }
            type { name kind ofType { name kind } }
          }
        }
      }
    }
    """
}

def run(url):
    print(cyan(f"\n[+] GraphQL → {url}"))
    r = post(url, json=INTROSPECTION, timeout=12)
    if r is None:
        print(red("[-] Request failed"))
        return

    try:
        data = r.json()
    except Exception:
        print(red("[-] Not JSON / not GraphQL"))
        print(r.text[:300])
        return

    if "errors" in data:
        print(yellow("[*] Introspection may be disabled"))
        print(json.dumps(data["errors"], indent=2)[:500])
        return

    schema = data.get("data", {}).get("__schema", {})
    print(green("[+] Introspection successful"))
    qtype = schema.get("queryType", {}).get("name")
    mtype = schema.get("mutationType", {}).get("name")
    print(yellow(f"  QueryType: {qtype}"))
    print(yellow(f"  MutationType: {mtype}"))

    types = schema.get("types", [])
    interesting = [t for t in types if t.get("fields") and not t["name"].startswith("__")]
    for t in interesting[:15]:
        print(green(f"\n  Type: {t['name']}"))
        for f in (t.get("fields") or [])[:8]:
            print(f"    - {f['name']}")

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python graphql.py <graphql_endpoint>")
        sys.exit(1)
    run(sys.argv[1])
