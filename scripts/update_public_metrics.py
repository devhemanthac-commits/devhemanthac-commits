"""Refresh a public-only GitHub terminal card, retaining the previous file on errors."""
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
        x, y = 24 + i % 3 * 206, 64 + i // 3 * 66
        cells.append(f'<text x="{x}" y="{y}" fill="#a9b1d6" font-size="11">{escape(label)}</text><text x="{x}" y="{y+30}" fill="#7aa2f7" font-size="26" font-weight="bold">{int(value)}</text>')
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="640" height="205" viewBox="0 0 640 205" role="img" aria-labelledby="title"><title id="title">GitHub public metrics, {date}</title>'
        '<rect x="1" y="1" width="638" height="203" rx="12" fill="#16161e" stroke="#414868"/><g font-family="monospace">'
        '<text x="24" y="27" fill="#9ece6a" font-size="14">$ neofetch --public</text>'
        f'<text x="616" y="27" text-anchor="end" fill="#a9b1d6" font-size="11">AS OF {date}</text><path d="M24 39H616" stroke="#414868"/>'
        + "".join(cells) +
        '<text x="24" y="190" fill="#a9b1d6" font-size="10">GitHub public profile and public contribution search • daily refresh</text></g></svg>\n'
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
    out = Path("assets/public-terminal-metrics.svg")
    date = dt.datetime.now(dt.timezone(dt.timedelta(hours=5, minutes=30))).date().isoformat()
    out.write_text(svg(data, date), encoding="utf-8")
    print("Public metric card refreshed.")

if __name__ == "__main__":
    main()
