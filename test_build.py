#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.12"
# dependencies = ["markdown", "jinja2"]
# ///
"""Sanity checks on the generated site. Run after build.py."""

from pathlib import Path

from build import build, load_post
import re as _re

out = build()
posts = sorted((Path(__file__).parent / "posts").glob("*.md"))

checks = {
    "index exists": (out / "index.html").exists(),
    "feed exists and is rss": (out / "feed.xml").read_text().startswith('<?xml'),
    "sitemap exists": (out / "sitemap.xml").exists(),
    "start page in sitemap": not (out / "start").exists() or "/start/" in (out / "sitemap.xml").read_text(),
    "llms.txt exists": (out / "llms.txt").exists(),
    "llms-full.txt exists": (out / "llms-full.txt").exists(),
    "robots.txt exists": (out / "robots.txt").exists(),
    "CNAME pins domain": (out / "CNAME").read_text().strip() == "consciousagency.io",
    ".nojekyll present": (out / ".nojekyll").exists(),
    "css copied": (out / "static" / "style.css").exists(),
    "about page built": (out / "about" / "index.html").exists(),
    "archive page built": (out / "archive" / "index.html").exists(),
}

# One HTML page + one markdown copy per post.
for p in posts:
    slug = p.stem[11:]  # strip YYYY-MM-DD-
    checks[f"post html: {slug}"] = (out / "posts" / slug / "index.html").exists()
    checks[f"post md copy: {slug}"] = (out / "posts" / f"{slug}.md").exists()

# Every post appears in feed, llms.txt and index.
index_html = (out / "index.html").read_text()
feed = (out / "feed.xml").read_text()
llms = (out / "llms.txt").read_text()
for p in posts:
    slug = p.stem[11:]
    # Reachable from the home page: listed directly, or through its series page.
    series_name = load_post(p)["series"]
    series_slug = _re.sub(r"[^a-z0-9]+", "-", series_name.lower()).strip("-")
    checks[f"{slug} reachable from index"] = slug in index_html or (
        bool(series_name) and f"/series/{series_slug}/" in index_html)
    checks[f"{slug} in feed"] = slug in feed
    checks[f"{slug} in llms.txt"] = f"{slug}.md" in llms
    checks[f"{slug} in archive"] = slug in (out / "archive" / "index.html").read_text()

# Series: one landing page per series, every part links to it, prev/next stay inside the series.
series_posts = {}
for p in posts:
    post = load_post(p)
    if post["series"]:
        series_posts.setdefault(post["series"], []).append(post)
for name, parts in series_posts.items():
    slug = _re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    landing = out / "series" / slug / "index.html"
    checks[f"series page: {slug}"] = landing.exists()
    if landing.exists():
        text = landing.read_text()
        checks[f"series page {slug} lists all {len(parts)} parts"] = all(f"/posts/{q['slug']}/" in text for q in parts)
        checks[f"series page {slug} in sitemap"] = f"/series/{slug}/" in (out / "sitemap.xml").read_text()
    for q in parts:
        html = (out / "posts" / q["slug"] / "index.html").read_text()
        checks[f"{q['slug']} links its series page"] = f'href="/series/{slug}/"' in html

# efficient-web budget: no page heavier than 50 KB, zero <script src=...>.
for html in out.rglob("*.html"):
    kb = html.stat().st_size / 1024
    checks[f"{html.relative_to(out)} < 50 KB ({kb:.1f})"] = kb < 50
    checks[f"{html.relative_to(out)} has no external js"] = "<script src" not in html.read_text()

failed = [name for name, ok in checks.items() if not ok]
for name, ok in checks.items():
    print(("PASS" if ok else "FAIL"), name)
print(f"\n{len(checks) - len(failed)}/{len(checks)} checks passed")
raise SystemExit(1 if failed else 0)
