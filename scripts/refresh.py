#!/usr/bin/env python3
"""Refresh star counts in apps.json, re-embed the data in index.html and
write report.md listing dead/archived repos and broken thumbnails.

Env: GITHUB_TOKEN (optional but strongly recommended to avoid rate limits).
"""
import json, os, re, sys, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor

TOKEN = os.environ.get("GITHUB_TOKEN", "")
STALE_DAYS = 365


def api(path):
    req = urllib.request.Request(
        "https://api.github.com/" + path,
        headers={"Accept": "application/vnd.github+json", "User-Agent": "awesome-rust-apps-refresh",
                 **({"Authorization": "Bearer " + TOKEN} if TOKEN else {})},
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, json.load(r)
    except urllib.error.HTTPError as e:
        return e.code, None
    except Exception:
        return 0, None


def img_ok(url):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.headers.get("Content-Type", "").lower().startswith("image/")
    except Exception:
        return False


def check(a):
    res = {"name": a["name"], "url": a["url"], "problems": []}
    repo = a.get("repo")
    if repo:
        code, j = api(f"repos/{repo}")
        if code == 200:
            res["stars"] = j["stargazers_count"]
            if j.get("archived"):
                res["problems"].append("repository is archived")
            if j.get("full_name", repo).lower() != repo.lower():
                res["moved_to"] = j["full_name"]  # auto-fixed in main()
            pushed = j.get("pushed_at", "")
            if pushed:
                from datetime import datetime, timezone
                age = (datetime.now(timezone.utc) - datetime.fromisoformat(pushed.replace("Z", "+00:00"))).days
                if age > STALE_DAYS:
                    res["problems"].append(f"no push for {age} days")
        elif code in (404, 410, 451):
            res["problems"].append(f"repository not found (HTTP {code})")
        else:
            res["transient"] = True  # rate limit / network: keep old data
    if a.get("img") and not img_ok(a["img"]):
        res["problems"].append(f"thumbnail no longer loads: {a['img']}")
        res["bad_img"] = True
    return res


def main():
    apps = json.load(open("apps.json", encoding="utf-8"))
    with ThreadPoolExecutor(8) as ex:
        results = list(ex.map(check, apps))
    changed = 0
    for a, r in zip(apps, results):
        if "stars" in r and a.get("stars") != r["stars"]:
            a["stars"] = r["stars"]; changed += 1
        if r.get("moved_to"):
            a["repo"] = r["moved_to"]; a["url"] = "https://github.com/" + r["moved_to"]; changed += 1
        if r.get("bad_img"):
            a.pop("img", None); changed += 1  # site falls back to a letter tile
    json.dump(apps, open("apps.json", "w", encoding="utf-8", newline="\n"), indent=1, ensure_ascii=False)

    html = open("index.html", encoding="utf-8").read()
    html, n = re.subn(r"const APPS=\[.*?\];\n", lambda m: "const APPS=" + json.dumps(apps, ensure_ascii=False) + ";\n",
                      html, count=1, flags=re.S)
    if n != 1:
        sys.exit("could not find APPS in index.html")
    open("index.html", "w", encoding="utf-8", newline="\n").write(html)

    bad = [r for r in results if r["problems"]]
    transient = sum(1 for r in results if r.get("transient"))
    lines = []
    if bad:
        lines.append(f"Automated check found {len(bad)} app(s) that need attention:\n")
        for r in bad:
            lines.append(f"- [{r['name']}]({r['url']}): " + "; ".join(r["problems"]))
    if transient:
        lines.append(f"\n_{transient} repo(s) could not be checked this run (rate limit or network); they were skipped._")
    open("report.md", "w", encoding="utf-8").write("\n".join(lines))
    print(f"apps={len(apps)} data_changes={changed} problems={len(bad)} transient={transient}")


main()
