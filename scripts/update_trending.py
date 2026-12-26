#!/usr/bin/env python3
"""Collect GitHub's official weekly Trending repositories.

Fetches https://github.com/trending?since=weekly, then writes:
  - README.md            (latest weekly list)
  - archive/YYYY-Www.md  (dated snapshot for the current ISO week)
  - data/latest.json     (machine-readable copy of the latest list)

Standard library only, so it runs anywhere Python 3 does.
"""

import html
import json
import re
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

TRENDING_URL = "https://github.com/trending?since=weekly"
ROOT = Path(__file__).resolve().parent.parent


def fetch(url: str) -> str:
    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": "github-weekly-trending (weekly collector)",
            "Accept-Language": "en-US,en;q=0.9",
        },
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        return response.read().decode("utf-8", errors="replace")


def clean(fragment: str) -> str:
    text = re.sub(r"<[^>]+>", " ", fragment)
    return re.sub(r"\s+", " ", html.unescape(text)).strip()


def parse(page: str) -> list[dict]:
    repos = []
    articles = re.split(r'<article class="Box-row">', page)[1:]
    for article in articles:
        link = re.search(r'<h2[^>]*>\s*<a[^>]+href="/([^"/]+/[^"/]+)"', article)
        if not link:
            continue
        full_name = link.group(1)

        desc_match = re.search(r'<p class="col-9[^"]*"[^>]*>(.*?)</p>', article, re.S)
        description = clean(desc_match.group(1)) if desc_match else ""

        lang_match = re.search(
            r'<span itemprop="programmingLanguage">([^<]+)</span>', article
        )
        language = lang_match.group(1).strip() if lang_match else ""

        stars_match = re.search(
            r'href="/' + re.escape(full_name) + r'/stargazers"[^>]*>(.*?)</a>',
            article,
            re.S,
        )
        stars = clean(stars_match.group(1)) if stars_match else ""

        forks_match = re.search(
            r'href="/' + re.escape(full_name) + r'/forks"[^>]*>(.*?)</a>',
            article,
            re.S,
        )
        forks = clean(forks_match.group(1)) if forks_match else ""

        week_match = re.search(r"([\d,]+)\s+stars this week", clean(article))
        stars_this_week = week_match.group(1) if week_match else ""

        repos.append(
            {
                "full_name": full_name,
                "url": f"https://github.com/{full_name}",
                "description": description,
                "language": language,
                "stars": stars,
                "forks": forks,
                "stars_this_week": stars_this_week,
            }
        )
    return repos


def render_table(repos: list[dict]) -> str:
    lines = [
        "| # | 项目 | 简介 | 语言 | ⭐ 总 Star | 本周新增 |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for index, repo in enumerate(repos, start=1):
        description = repo["description"].replace("|", "\\|") or "—"
        language = repo["language"] or "—"
        stars = repo["stars"] or "—"
        weekly = f"+{repo['stars_this_week']}" if repo["stars_this_week"] else "—"
        lines.append(
            f"| {index} | [{repo['full_name']}]({repo['url']}) "
            f"| {description} | {language} | {stars} | {weekly} |"
        )
    return "\n".join(lines)


def main() -> int:
    now = datetime.now(timezone.utc)
    week_label = now.strftime("%G-W%V")
    updated = now.strftime("%Y-%m-%d %H:%M UTC")

    repos = parse(fetch(TRENDING_URL))
    if not repos:
        print("No repositories parsed from the trending page.", file=sys.stderr)
        return 1

    archive_dir = ROOT / "archive"
    archive_dir.mkdir(exist_ok=True)
    archive_file = archive_dir / f"{week_label}.md"
    archive_file.write_text(
        f"# GitHub 每周热门 · {week_label}\n\n"
        f"更新时间：{updated} · 数据来源：[GitHub Trending (weekly)]({TRENDING_URL})\n\n"
        f"{render_table(repos)}\n",
        encoding="utf-8",
    )

    archive_links = "\n".join(
        f"- [{path.stem}](archive/{path.name})"
        for path in sorted(archive_dir.glob("*.md"), reverse=True)
    )
    (ROOT / "README.md").write_text(
        "# GitHub 每周热门项目\n\n"
        "每周一自动收集 [GitHub 官方 Trending weekly 榜单]"
        f"({TRENDING_URL})，按周归档，方便回看每一周的热门项目。\n\n"
        "📱 [在线浏览（卡片流）](https://ryi-g.github.io/github-weekly-trending/)\n\n"
        f"**最新更新：{updated}（{week_label}）**\n\n"
        "## 本周热门\n\n"
        f"{render_table(repos)}\n\n"
        "## 历史归档\n\n"
        f"{archive_links}\n\n"
        "## 工作方式\n\n"
        "- `scripts/update_trending.py` 抓取官方 weekly 榜单，生成 README、"
        "当周归档和 `data/latest.json`。\n"
        "- `.github/workflows/weekly-update.yml` 每周一 09:00（北京时间）"
        "自动运行脚本并提交更新，也可以在 Actions 页手动触发。\n",
        encoding="utf-8",
    )

    payload = {"week": week_label, "updated_at": updated, "repositories": repos}
    for folder in ("data", "docs"):
        target_dir = ROOT / folder
        target_dir.mkdir(exist_ok=True)
        (target_dir / "latest.json").write_text(
            json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )

    print(f"Collected {len(repos)} repositories for {week_label}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
