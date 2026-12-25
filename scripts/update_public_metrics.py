"""Refresh the public-only GitHub activity card, retaining the previous file on errors."""
import datetime as dt
import json
import os
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import quote
from urllib.request import Request, urlopen
from xml.sax.saxutils import escape

USER = "devhemanthac-commits"
API = "https://api.github.com"
TOKEN = os.getenv("GITHUB_TOKEN")
def request(path):
    base = {"Accept": "application/vnd.github+json", "User-Agent": "hemanth-profile-metrics"}
    for token in ([TOKEN, None] if TOKEN else [None]):
        headers = {**base}
        if token:
            headers["Authorization"] = "Bearer " + token
        try:
            with urlopen(Request(API + path, headers=headers), timeout=25) as response:
                return json.load(response)
        except HTTPError as err:
            if token and err.code in (403, 404):
                continue
            raise
    raise RuntimeError("Public GitHub API unavailable")

def count(q):
    result = request("/search/issues?q=" + quote(q) + "&per_page=1")
    if result.get("incomplete_results"):
        raise RuntimeError("Incomplete search results")
    return result["total_count"]

def svg(values, date):
    cells = []
    for i, (label, value) in enumerate(values):
        x, y = 20 + i % 3 * 220, 57 + i // 3 * 83
        cells.append(f'<rect x="{x}" y="{y}" width="208" height="73" rx="11" fill="#19243a" stroke="#334663"/><text x="{x+14}" y="{y+22}" fill="#afbdd2" font-size="11" font-weight="bold" letter-spacing=".7">{escape(label)}</text><text x="{x+14}" y="{y+53}" fill="#92e1e0" font-size="29" font-weight="bold">{int(value)}</text>')
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="700" height="247" viewBox="0 0 700 247" role="img" aria-labelledby="title"><title id="title">GitHub activity at a glance, {date}</title>'
        '<rect x="1" y="1" width="698" height="245" rx="16" fill="#101827" stroke="#40506c"/><g font-family="Arial,sans-serif">'
        '<text x="20" y="32" font-size="20" fill="#eef4ff" font-weight="bold">Activity at a glance</text>'
        f'<text x="680" y="32" text-anchor="end" fill="#c3cae1" font-size="11">AS OF {date}</text>'
        + "".join(cells) +
        '<text x="20" y="232" fill="#9eaec8" font-size="10">Public GitHub profile &amp; contributions · Refreshed daily</text></g></svg>\n'
    )

def main():
    user = request("/users/" + USER)
    q = "author:" + USER + " is:public "
    data = [
        ("PUBLIC REPOS", user["public_repos"]),
        ("FOLLOWERS", user["followers"]),
        ("FOLLOWING", user["following"]),
        ("PUBLIC PRs", count(q + "is:pr")),
        ("MERGED PRs", count(q + "is:pr is:merged")),
        ("PUBLIC ISSUES", count(q + "is:issue")),
    ]
    out = Path("assets/profile-activity.svg")
    date = dt.datetime.now(dt.timezone(dt.timedelta(hours=5, minutes=30))).date().isoformat()
    out.write_text(svg(data, date), encoding="utf-8")
    print("Public metric card refreshed.")

if __name__ == "__main__":
    main()
