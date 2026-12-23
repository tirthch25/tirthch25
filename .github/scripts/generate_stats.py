"""Generate control-room themed GitHub stats & top-languages SVGs.

Uses GitHub GraphQL API when GITHUB_TOKEN (or GH_TOKEN) is present so commit,
PR, issue, and 12-week contribution sparkline metrics are accurate. Falls back
to the public REST API when no token is available.
"""

from __future__ import annotations

import datetime as dt
import html
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

USERNAME = os.environ.get("GH_USERNAME", "tirthch25")
TOKEN = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN") or ""
OUT_DIR = Path(os.environ.get("OUT_DIR", "assets"))

# Control-room palette
BG = "#08191c"
PANEL = "#0f2e33"
BORDER = "#1e535b"
TEAL = "#2dd4bf"
AMBER = "#ffb454"
TEXT = "#e6f4f1"
MUTED = "#8fbcb5"
DIM = "#4f828a"

# Distinct colors within the control-room theme for language bars/dots
LANG_COLORS = [
    "#2dd4bf",  # teal
    "#ffb454",  # amber
    "#38bdf8",  # sky cyan
    "#7dd3c8",  # soft mint
    "#f59e0b",  # warm gold
    "#64748b",  # slate
    "#94a3b8",  # cool grey
    "#14b8a6",  # deep teal
]

GRAPHQL_QUERY = """
query($login: String!) {
  user(login: $login) {
    followers { totalCount }
    repositories(ownerAffiliations: OWNER, isFork: false, first: 100, privacy: PUBLIC) {
      totalCount
      nodes {
        name
        stargazerCount
        forkCount
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
          edges {
            size
            node { name }
          }
        }
      }
    }
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      totalIssueContributions
      restrictedContributionsCount
      contributionCalendar {
        totalContributions
        weeks {
          contributionDays {
            date
            contributionCount
          }
        }
      }
    }
  }
}
"""


def _request_json(url: str, data: bytes | None = None, headers: dict | None = None) -> dict | list:
    hdrs = {
        "User-Agent": f"{USERNAME}-stats-generator",
        "Accept": "application/vnd.github+json",
    }
    if TOKEN:
        hdrs["Authorization"] = f"Bearer {TOKEN}"
    if headers:
        hdrs.update(headers)
    req = urllib.request.Request(url, data=data, headers=hdrs)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_graphql() -> dict:
    payload = json.dumps({"query": GRAPHQL_QUERY, "variables": {"login": USERNAME}}).encode("utf-8")
    res = _request_json("https://api.github.com/graphql", data=payload)
    if "errors" in res:
        raise RuntimeError(f"GraphQL errors: {res['errors']}")
    user = res["data"]["user"]
    repos = user["repositories"]
    nodes = repos["nodes"] or []

    stars = sum(n["stargazerCount"] for n in nodes)
    forks = sum(n["forkCount"] for n in nodes)
    lang_bytes: dict[str, int] = {}
    for n in nodes:
        for edge in n["languages"]["edges"] or []:
            lname = edge["node"]["name"]
            lang_bytes[lname] = lang_bytes.get(lname, 0) + int(edge["size"])

    cc = user["contributionsCollection"]
    cal = cc["contributionCalendar"]
    weekly_totals = [
        sum(d["contributionCount"] for d in w["contributionDays"])
        for w in cal["weeks"][-16:]
    ]

    commits = cc["totalCommitContributions"] + cc["restrictedContributionsCount"]
    return {
        "mode": "graphql",
        "username": USERNAME,
        "commits_12m": commits,
        "contributions_12m": cal["totalContributions"],
        "prs": cc["totalPullRequestContributions"],
        "issues": cc["totalIssueContributions"],
        "stars": stars,
        "forks": forks,
        "public_repos": repos["totalCount"],
        "followers": user["followers"]["totalCount"],
        "weekly": weekly_totals,
        "languages": lang_bytes,
    }


def fetch_rest() -> dict:
    user = _request_json(f"https://api.github.com/users/{USERNAME}")
    repos = _request_json(f"https://api.github.com/users/{USERNAME}/repos?per_page=100&type=owner")
    own = [r for r in repos if not r.get("fork")]
    stars = sum(int(r.get("stargazers_count", 0)) for r in own)
    forks = sum(int(r.get("forks_count", 0)) for r in own)
    lang_bytes: dict[str, int] = {}
    for r in own:
        try:
            langs = _request_json(r["languages_url"])
            for k, v in langs.items():
                lang_bytes[k] = lang_bytes.get(k, 0) + int(v)
        except Exception:
            continue

    return {
        "mode": "rest",
        "username": USERNAME,
        "commits_12m": None,
        "contributions_12m": None,
        "prs": None,
        "issues": None,
        "stars": stars,
        "forks": forks,
        "public_repos": int(user.get("public_repos", len(own))),
        "followers": int(user.get("followers", 0)),
        "weekly": [],
        "languages": lang_bytes,
    }


def fmt_num(val: int | None) -> str:
    return f"{val:,}" if isinstance(val, int) else "—"


def render_stats_svg(data: dict, updated: str) -> str:
    w, h = 540, 224
    username = html.escape(data["username"])
    stats = [
        ("COMMITS (1Y)", fmt_num(data["commits_12m"]), TEAL),
        ("PULL REQUESTS", fmt_num(data["prs"]), TEXT),
        ("ISSUES", fmt_num(data["issues"]), TEXT),
        ("REPOSITORIES", fmt_num(data["public_repos"]), AMBER),
        ("STARS EARNED", fmt_num(data["stars"]), AMBER),
        ("FOLLOWERS", fmt_num(data["followers"]), TEAL),
    ]

    tiles = []
    cols = 3
    tile_w, tile_h = 160, 50
    gap_x, gap_y = 10, 10
    start_x, start_y = 20, 48
    for idx, (label, value, color) in enumerate(stats):
        col = idx % cols
        row = idx // cols
        x = start_x + col * (tile_w + gap_x)
        y = start_y + row * (tile_h + gap_y)
        tiles.append(
            f'<g transform="translate({x},{y})">'
            f'<rect width="{tile_w}" height="{tile_h}" rx="7" fill="{PANEL}" stroke="{BORDER}" stroke-width="1"/>'
            f'<text x="12" y="18" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" '
            f'font-size="9.5" letter-spacing="0.9" fill="{MUTED}">{html.escape(label)}</text>'
            f'<text x="12" y="40" font-family="-apple-system, BlinkMacSystemFont, \'Segoe UI\', Roboto, sans-serif" '
            f'font-size="19" font-weight="700" fill="{color}">{html.escape(value)}</text>'
            f'</g>'
        )

    weekly = data.get("weekly") or []
    spark_y = 166
    spark_w = 500
    spark_h = 26
    spark_svg = ""
    if weekly:
        max_v = max(max(weekly), 1)
        bar_gap = 4
        bar_w = (spark_w - bar_gap * (len(weekly) - 1)) / max(len(weekly), 1)
        bars = []
        for i, count in enumerate(weekly):
            bh = max(3, (count / max_v) * (spark_h - 4))
            bx = 20 + i * (bar_w + bar_gap)
            by = spark_y + spark_h - bh
            col = AMBER if count == max_v and count > 0 else TEAL
            op = 0.28 if count == 0 else (0.95 if col == AMBER else 0.72)
            bars.append(
                f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bar_w:.1f}" height="{bh:.1f}" '
                f'rx="2" fill="{col}" fill-opacity="{op}"/>'
            )
        spark_svg = (
            f'<text x="20" y="164" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" '
            f'font-size="8.5" letter-spacing="0.9" fill="{DIM}">16-WEEK ACTIVITY PULSE</text>'
            + "".join(bars)
        )
    else:
        spark_svg = (
            f'<rect x="20" y="{spark_y + 4}" width="{spark_w}" height="18" rx="4" fill="{PANEL}" stroke="{BORDER}" stroke-width="0.8"/>'
            f'<text x="270" y="{spark_y + 16}" text-anchor="middle" '
            f'font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" '
            f'font-size="9" letter-spacing="0.8" fill="{MUTED}">RUN GITHUB ACTION FOR FULL 1-YEAR GRAPHQL STATS</text>'
        )

    alt_summary = (
        f"GitHub stats for {username}: {fmt_num(data['commits_12m'])} commits in the last year, "
        f"{fmt_num(data['public_repos'])} public repositories, {fmt_num(data['stars'])} stars."
    )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-labelledby="stats-title stats-desc">
  <title id="stats-title">{username} GitHub Activity</title>
  <desc id="stats-desc">{html.escape(alt_summary)}</desc>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="12" fill="{BG}" stroke="{BORDER}" stroke-width="1.5"/>
  <circle cx="24" cy="24" r="3.6" fill="{TEAL}"/>
  <text x="36" y="28" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="11.5" font-weight="600" letter-spacing="1.4" fill="{TEXT}">TELEMETRY // GITHUB ACTIVITY</text>
  <text x="{w - 20}" y="28" text-anchor="end" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="10" fill="{MUTED}">@{username}</text>
  {"".join(tiles)}
  {spark_svg}
  <text x="{w - 20}" y="{h - 12}" text-anchor="end" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="9" fill="{DIM}">UPDATED {html.escape(updated)} UTC</text>
</svg>
'''


def render_langs_svg(data: dict, updated: str) -> str:
    w, h = 540, 224
    username = html.escape(data["username"])
    raw_langs: dict[str, int] = data.get("languages") or {}
    total = sum(raw_langs.values())
    sorted_langs = sorted(raw_langs.items(), key=lambda kv: kv[1], reverse=True)

    if len(sorted_langs) > 6:
        top = sorted_langs[:5]
        other_sum = sum(v for _, v in sorted_langs[5:])
        if other_sum > 0:
            top.append(("Other", other_sum))
    else:
        top = sorted_langs

    # Stacked horizontal bar
    bar_x, bar_y, bar_w, bar_h = 20, 62, 500, 14
    bar_segments = []
    legend_items = []

    if total > 0 and top:
        cursor = float(bar_x)
        for i, (name, size) in enumerate(top):
            pct = (size / total) * 100.0
            seg_w = (size / total) * bar_w
            color = LANG_COLORS[i % len(LANG_COLORS)]
            bar_segments.append(
                f'<rect x="{cursor:.2f}" y="{bar_y}" width="{max(seg_w, 1.5):.2f}" height="{bar_h}" fill="{color}"/>'
            )
            cursor += seg_w

        # 2 columns × 3 rows legend
        col_w = 244
        row_h = 28
        leg_x, leg_y = 20, 102
        for i, (name, size) in enumerate(top):
            pct = (size / total) * 100.0
            col = i % 2
            row = i // 2
            lx = leg_x + col * (col_w + 12)
            ly = leg_y + row * row_h
            color = LANG_COLORS[i % len(LANG_COLORS)]
            legend_items.append(
                f'<g transform="translate({lx},{ly})">'
                f'<rect width="{col_w}" height="22" rx="5" fill="{PANEL}" stroke="{BORDER}" stroke-width="0.9"/>'
                f'<circle cx="13" cy="11" r="4" fill="{color}"/>'
                f'<text x="24" y="14.5" font-family="-apple-system, BlinkMacSystemFont, \'Segoe UI\', Roboto, sans-serif" '
                f'font-size="11.5" font-weight="600" fill="{TEXT}">{html.escape(name)}</text>'
                f'<text x="{col_w - 10}" y="14.5" text-anchor="end" '
                f'font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" '
                f'font-size="11" fill="{MUTED}">{pct:.1f}%</text>'
                f'</g>'
            )
        desc = ", ".join(f"{n} {(s / total) * 100:.1f}%" for n, s in top)
    else:
        desc = "No public language data available yet."
        legend_items.append(
            f'<text x="270" y="132" text-anchor="middle" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" '
            f'font-size="11" fill="{MUTED}">NO LANGUAGE DATA AVAILABLE</text>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-labelledby="langs-title langs-desc">
  <title id="langs-title">{username} Top Languages</title>
  <desc id="langs-desc">Top languages across public repositories: {html.escape(desc)}</desc>
  <defs>
    <clipPath id="lang-bar-clip">
      <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="7"/>
    </clipPath>
  </defs>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="12" fill="{BG}" stroke="{BORDER}" stroke-width="1.5"/>
  <circle cx="24" cy="24" r="3.6" fill="{AMBER}"/>
  <text x="36" y="28" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="11.5" font-weight="600" letter-spacing="1.4" fill="{TEXT}">SIGNAL MIX // TOP LANGUAGES</text>
  <text x="{w - 20}" y="28" text-anchor="end" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="10" fill="{MUTED}">PUBLIC REPOS</text>
  <text x="20" y="53" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="9" letter-spacing="0.9" fill="{DIM}">BYTE SHARE BY LANGUAGE</text>
  <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="7" fill="{PANEL}" stroke="{BORDER}" stroke-width="0.9"/>
  <g clip-path="url(#lang-bar-clip)">
    {"".join(bar_segments)}
  </g>
  {"".join(legend_items)}
  <text x="20" y="{h - 12}" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="9" fill="{DIM}">SOURCE: GITHUB API (NON-FORK REPOS)</text>
  <text x="{w - 20}" y="{h - 12}" text-anchor="end" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="9" fill="{DIM}">UPDATED {html.escape(updated)} UTC</text>
</svg>
'''


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    updated = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")

    data = None
    if TOKEN:
        try:
            data = fetch_graphql()
            print(f"Fetched stats via GraphQL for {USERNAME}")
        except Exception as exc:
            print(f"GraphQL failed ({exc}); falling back to REST API.", file=sys.stderr)

    if data is None:
        try:
            data = fetch_rest()
            print(f"Fetched stats via REST for {USERNAME}")
        except urllib.error.URLError as exc:
            print(f"Failed to fetch GitHub data: {exc}", file=sys.stderr)
            return 1

    (OUT_DIR / "stats.svg").write_text(render_stats_svg(data, updated), encoding="utf-8")
    (OUT_DIR / "top-langs.svg").write_text(render_langs_svg(data, updated), encoding="utf-8")
    print(f"Wrote {OUT_DIR / 'stats.svg'} and {OUT_DIR / 'top-langs.svg'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
