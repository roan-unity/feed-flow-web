"""Print App Store button presses counted on the site (functions/tap.js), newest day first.
Usage: python3 scripts/tap_counts.py [days, default 14] [--delete KEY]"""
import json, sys, urllib.parse, urllib.request
from collections import defaultdict
from datetime import date, timedelta
from setup_tap_storage import API, TITLE, ACCOUNT_FILE, call, token


def main():
    tok, acc = token(), ACCOUNT_FILE.read_text().strip()
    ns = next(n for n in call("GET", f"/accounts/{acc}/storage/kv/namespaces?per_page=100", tok) if n["title"] == TITLE)
    base = f"/accounts/{acc}/storage/kv/namespaces/{ns['id']}"
    if "--delete" in sys.argv:
        key = sys.argv[sys.argv.index("--delete") + 1]
        call("DELETE", f"{base}/values/{urllib.parse.quote(key, safe='')}", tok)
        return print("deleted", key)
    days = int(sys.argv[1]) if len(sys.argv) > 1 else 14
    since = (date.today() - timedelta(days=days)).isoformat()
    keys = [k["name"] for k in call("GET", f"{base}/keys?limit=1000", tok) if k["name"][:10] >= since]
    per_day, total = defaultdict(list), 0
    for key in sorted(keys, reverse=True):
        r = urllib.request.Request(f"{API}{base}/values/{urllib.parse.quote(key, safe='')}")
        r.add_header("Authorization", "Bearer " + tok)
        n = int(urllib.request.urlopen(r, timeout=30).read().decode() or 0)
        day, path, button = key.split("|", 2)  # a button label can hold a "|"
        per_day[day].append((n, path, button)); total += n
    for day, rows in per_day.items():
        print(day, sum(n for n, _, _ in rows))
        for n, path, button in sorted(rows, reverse=True):
            print(f"  {n:4d}  {path}  {button}")
    print(f"total presses, last {days} days: {total}")


if __name__ == "__main__":
    main()
