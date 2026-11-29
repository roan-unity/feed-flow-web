"""One-time setup of the tap counter's storage (WEBSITE_TOOLS.md section 4): a Cloudflare KV namespace
("feedflow-web-taps") bound to the Pages project feed-flow-web as TAP_COUNTS, for production and previews.
Token: Keychain agent.cf-pages-token. Safe to run again. A deploy after it switches the binding on."""
import json, subprocess, urllib.error, urllib.request
from pathlib import Path

API = "https://api.cloudflare.com/client/v4"
TITLE, PROJECT, BINDING = "feedflow-web-taps", "feed-flow-web", "TAP_COUNTS"
ACCOUNT_FILE = Path.home() / "Developer/feedflow-gtm/projects/feedflow-metrics/cf_account.txt"


def token():
    return subprocess.run(["security", "find-generic-password", "-s", "agent.cf-pages-token", "-w"],
                          capture_output=True, text=True, check=True).stdout.strip()


def call(method, path, tok, body=None):
    r = urllib.request.Request(API + path, data=None if body is None else json.dumps(body).encode(), method=method)
    r.add_header("Authorization", "Bearer " + tok)
    r.add_header("Content-Type", "application/json")
    try:
        return json.loads(urllib.request.urlopen(r, timeout=60).read())["result"]
    except urllib.error.HTTPError as e:
        raise SystemExit(f"{method} {path.split('/', 3)[-1]}: HTTP {e.code}. {e.read().decode()[:200]}")


def main():
    tok, acc = token(), ACCOUNT_FILE.read_text().strip()
    before = call("GET", f"/accounts/{acc}/pages/projects/{PROJECT}", tok)["deployment_configs"]
    spaces = call("GET", f"/accounts/{acc}/storage/kv/namespaces?per_page=100", tok)
    ns = next((n for n in spaces if n["title"] == TITLE), None) or call(
        "POST", f"/accounts/{acc}/storage/kv/namespaces", tok, {"title": TITLE})
    bind = {"kv_namespaces": {BINDING: {"namespace_id": ns["id"]}}}
    call("PATCH", f"/accounts/{acc}/pages/projects/{PROJECT}", tok,
         {"deployment_configs": {"production": bind, "preview": bind}})
    after = call("GET", f"/accounts/{acc}/pages/projects/{PROJECT}", tok)["deployment_configs"]
    for env in ("production", "preview"):
        was, now = sorted((before[env].get("env_vars") or {})), sorted((after[env].get("env_vars") or {}))
        assert was == now, f"{env}: environment variable names changed: {was} -> {now}"
        print(env, "bindings:", sorted((after[env].get("kv_namespaces") or {})), "| variables kept:", len(now))


if __name__ == "__main__":
    main()
