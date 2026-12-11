#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.12"
# dependencies = ["markdown", "jinja2"]
# ///
"""Static site generator for consciousagency.io.

Deliberately minimal (cold-blooded software): markdown in, HTML out.
Everything the site publishes for AI agents (llms.txt, markdown copies,
full-text RSS) is a first-class output of this script, not a plugin.

Usage:
    ./build.py          # build posts/ + pages/ into docs/
    ./build.py --serve  # build, then serve docs/ on localhost:8000
    ./build.py --serve --port 8101  # other port (design previews side by side)
"""

import re
import shutil
import sys
from datetime import date, datetime, timezone
from html import escape
from pathlib import Path

import markdown
from jinja2 import Environment, FileSystemLoader, select_autoescape

ROOT = Path(__file__).parent
SITE = {
    "title": "Conscious Agency",
    "url": "https://consciousagency.io",
    "description": "Research, experiments, and reflections by Peter Sauer.",
    "author": "Peter Sauer",
    "accent": "#059669",
}
# Math notation policy: Unicode symbols directly in Markdown (ε, δ, √2, ℵ₀, …) —
# zero-dependency, flows through RSS/llms.txt/.md copies unchanged.
# Future option (only when a post needs real display formulas): render LaTeX to
# native MathML at build time via `latex2mathml` (still 0 JS client-side).
MD_EXTENSIONS = ["fenced_code", "tables", "footnotes", "smarty"]


def parse_front_matter(text: str) -> tuple[dict, str]:
    """Parse a minimal `key: value` front matter block. No YAML dependency."""
    meta: dict[str, str] = {}
    if text.startswith("---"):
        head, _, body = text[3:].partition("\n---")
        for line in head.strip().splitlines():
            if ":" in line:
                key, _, value = line.partition(":")
                meta[key.strip()] = value.strip()
        return meta, body.lstrip("\n")
    return meta, text


def load_post(path: Path) -> dict:
    meta, body = parse_front_matter(path.read_text(encoding="utf-8"))
    slug = meta.get("slug") or re.sub(r"^\d{4}-\d{2}-\d{2}-", "", path.stem)
    post_date = date.fromisoformat(meta.get("date") or path.stem[:10])
    return {
        "slug": slug,
        "title": meta.get("title", slug),
        "description": meta.get("description", ""),
        "date": post_date,
        # Tiebreak for posts sharing a date (e.g. a series dropped in one day):
        # lower `order` reads first. Absent -> 0, so standalone posts are unaffected.
        "order": int(meta.get("order", 0) or 0),
        # Optional series name (front matter `series:`); `order` is the part number.
        "series": meta.get("series", ""),
        # Optional `builds_on: 3, 6` (part numbers of the same series this part gains from).
        "builds_on_nos": [int(n) for n in re.findall(r"\d+", meta.get("builds_on", ""))],
        # Link targets are not prose: `[part 6](/posts/how-tall-can-a-step-be/)` counts 2 words.
        "words": len(re.findall(r"[A-Za-z0-9\u00C0-\u024F']+",
                                re.sub(r"<[^>]+>", " ", re.sub(r"\]\([^)]*\)", "]", body)))),
        "markdown": body,
        "html": markdown.markdown(body, extensions=MD_EXTENSIONS),
        "url": f"{SITE['url']}/posts/{slug}/",
    }


# Cross-references inside a series: a part that mentions another part ("part 6",
# "parts 2", "part six") must link it. "part 20 of 23" / "Part 4 of five" is a position, not a mention.
NUMBER_WORDS = ("one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|"
                "fifteen|sixteen|seventeen|eighteen|nineteen|twenty(?:-[a-z]+)?")
PART_MENTION = re.compile(rf"\b[Pp]arts? (?:\d+|{NUMBER_WORDS})\b(?! of (?:\d|{NUMBER_WORDS}))")


def unlinked_part_mentions(markdown_text: str) -> list[str]:
    """Part mentions outside any markdown link or inline SVG, e.g. ['part 6']."""
    text = re.sub(r"<svg.*?</svg>", " ", markdown_text, flags=re.S)
    text = re.sub(r"\[[^\]]*\]\([^)]*\)", " ", text)
    return [m.group(0) for m in PART_MENTION.finditer(text)]


def nums(text: str) -> list[int]:
    return [int(n) for n in re.findall(r"\d+", text or "")]


def load_series(parts_by_name: dict[str, list[dict]]) -> dict[str, dict]:
    """Series landing data: `series/<slug>.md` front matter + intro, joined with the parts.

    Front matter keys: title (= the `series:` value of the posts), slug, description,
    start (part number), entries (part numbers readable without any other part),
    strands ("Label = 1 2 9; Other label = 3 4"). Series without a file still get a
    landing page with defaults (start at part 1, the parts without `builds_on` as entries).
    """
    meta_by_name = {}
    for path in sorted((ROOT / "series").glob("*.md")) if (ROOT / "series").exists() else []:
        meta, body = parse_front_matter(path.read_text(encoding="utf-8"))
        meta["intro_html"] = markdown.markdown(body, extensions=MD_EXTENSIONS) if body.strip() else ""
        meta.setdefault("slug", path.stem)
        meta_by_name[meta.get("title", path.stem)] = meta
    shelf = {}
    for name, parts in parts_by_name.items():
        meta = meta_by_name.get(name, {})
        slug = meta.get("slug") or re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
        by_no = {p["part"]: p for p in parts}
        entries = [by_no[n] for n in nums(meta.get("entries", "")) if n in by_no] or [
            p for p in parts if not p["builds_on_nos"]
        ]
        strands = []
        for chunk in (meta.get("strands", "") or "").split(";"):
            label, _, ns = chunk.partition("=")
            if label.strip() and ns.strip():
                strands.append({"label": label.strip(), "parts": [by_no[n] for n in nums(ns) if n in by_no]})
        info = {
            "name": name,
            "slug": slug,
            "path": f"/series/{slug}/",
            "url": f"{SITE['url']}/series/{slug}/",
            "description": meta.get("description", ""),
            "intro_html": meta.get("intro_html", ""),
            "parts": parts,
            "start": by_no.get((nums(meta.get("start", "")) or [1])[0], parts[0]),
            "entries": entries,
            "strands": strands,
            "minutes": sum(p["minutes"] for p in parts),
            "first_date": parts[0]["date"],
            "last_date": max(p["date"] for p in parts),
        }
        for i, post in enumerate(parts):
            post["s"] = info
            post["series_prev"] = parts[i - 1] if i > 0 else None
            post["series_next"] = parts[i + 1] if i + 1 < len(parts) else None
            post["builds_on"] = [by_no[n] for n in post["builds_on_nos"] if n in by_no]
            post["leads_to"] = [q for q in parts if post["part"] in q["builds_on_nos"]]
            post["is_entry"] = post in entries
            post["strand"] = next((st["label"] for st in strands if post in st["parts"]), "")
        shelf[name] = info
    return shelf


def rfc822(d: date) -> str:
    return datetime(d.year, d.month, d.day, tzinfo=timezone.utc).strftime(
        "%a, %d %b %Y %H:%M:%S +0000"
    )


def build() -> Path:
    out = ROOT / "docs"
    shutil.rmtree(out, ignore_errors=True)
    (out / "posts").mkdir(parents=True)

    env = Environment(
        loader=FileSystemLoader(ROOT / "templates"),
        autoescape=select_autoescape(["html"]),
    )
    env.globals["site"] = SITE
    # Reading time of a whole series: minutes below 90, then hours to the half hour.
    env.filters["duration"] = lambda m: f"{m} minutes" if m < 90 else f"about {round(m / 30) / 2:g} hours"

    # Newest date first; within one date, lower `order` (earlier series part) first.
    posts = sorted(
        (load_post(p) for p in (ROOT / "posts").glob("*.md")),
        key=lambda p: (p["date"], -p["order"]),
        reverse=True,
    )

    # Reading time (~230 wpm) and series grouping for index + archive.
    for i, post in enumerate(posts):
        post["minutes"] = max(1, round(post["words"] / 230))
        post["no"] = len(posts) - i  # running entry number, oldest = 1
        post["newer"] = posts[i - 1] if i > 0 else None
        post["older"] = posts[i + 1] if i + 1 < len(posts) else None
    series: dict[str, list[dict]] = {}
    for post in sorted(posts, key=lambda p: (p["date"], p["order"])):
        if post["series"]:
            series.setdefault(post["series"], []).append(post)
    for name, parts in series.items():
        for i, post in enumerate(parts, 1):
            post["part"], post["parts"] = i, len(parts)
            for mention in unlinked_part_mentions(post["markdown"]):
                print(f"WARNING {post['slug']}: '{mention}' is not linked to that part")
    shelf = load_series(series)
    env.globals["shelf"] = shelf
    years: dict[int, list[dict]] = {}
    for post in posts:
        years.setdefault(post["date"].year, []).append(post)

    # Posts: HTML page + verbatim markdown copy (AI consumability).
    for post in posts:
        page_dir = out / "posts" / post["slug"]
        page_dir.mkdir(parents=True)
        (page_dir / "index.html").write_text(
            env.get_template("post.html").render(post=post, series=series), encoding="utf-8"
        )
        (out / "posts" / f"{post['slug']}.md").write_text(
            post["markdown"], encoding="utf-8"
        )

    # Series landing pages ("start here" for each series).
    for info in shelf.values():
        page_dir = out / "series" / info["slug"]
        page_dir.mkdir(parents=True)
        (page_dir / "index.html").write_text(
            env.get_template("series.html").render(s=info, posts=posts), encoding="utf-8"
        )

    # Optional site-wide entry page, if the design ships one.
    if (ROOT / "templates" / "start.html").exists():
        (out / "start").mkdir()
        (out / "start" / "index.html").write_text(
            env.get_template("start.html").render(posts=posts, series=series), encoding="utf-8"
        )

    # Standalone pages (about, ...).
    for page_path in (ROOT / "pages").glob("*.md"):
        meta, body = parse_front_matter(page_path.read_text(encoding="utf-8"))
        page_dir = out / page_path.stem
        page_dir.mkdir(parents=True)
        (page_dir / "index.html").write_text(
            env.get_template("page.html").render(
                title=meta.get("title", page_path.stem),
                content=markdown.markdown(body, extensions=MD_EXTENSIONS),
            ),
            encoding="utf-8",
        )

    # Index.
    (out / "index.html").write_text(
        env.get_template("index.html").render(posts=posts, series=series),
        encoding="utf-8",
    )

    # Archive: every post, by series and by year.
    (out / "archive").mkdir()
    (out / "archive" / "index.html").write_text(
        env.get_template("archive.html").render(
            posts=posts, series=series, years=years,
            total_words=sum(p["words"] for p in posts),
        ),
        encoding="utf-8",
    )

    # Static assets.
    shutil.copytree(ROOT / "static", out / "static")

    # RSS 2.0 with full-text content.
    items = "\n".join(
        f"""  <item>
    <title>{escape(p["title"])}</title>
    <link>{p["url"]}</link>
    <guid>{p["url"]}</guid>
    <pubDate>{rfc822(p["date"])}</pubDate>
    <description>{escape(p["html"])}</description>
  </item>"""
        for p in posts
    )
    (out / "feed.xml").write_text(
        f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0">
<channel>
  <title>{escape(SITE["title"])}</title>
  <link>{SITE["url"]}</link>
  <description>{escape(SITE["description"])}</description>
{items}
</channel>
</rss>
""",
        encoding="utf-8",
    )

    # Sitemap.
    urls = (
        [SITE["url"] + "/", SITE["url"] + "/archive/"]
        + ([SITE["url"] + "/start/"] if (out / "start").exists() else [])
        + [info["url"] for info in shelf.values()]
        + [p["url"] for p in posts]
    )
    (out / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(f"  <url><loc>{u}</loc></url>" for u in urls)
        + "\n</urlset>\n",
        encoding="utf-8",
    )

    # llms.txt: index for agents. llms-full.txt: complete content.
    (out / "llms.txt").write_text(
        f"# {SITE['title']}\n\n> {SITE['description']}\n\n## Posts\n\n"
        + "\n".join(
            f"- [{p['title']}]({SITE['url']}/posts/{p['slug']}.md): {p['description']}"
            for p in posts
        )
        + "\n",
        encoding="utf-8",
    )
    (out / "llms-full.txt").write_text(
        "\n\n---\n\n".join(
            f"# {p['title']}\n({p['date'].isoformat()}, {p['url']})\n\n{p['markdown']}"
            for p in posts
        )
        + "\n",
        encoding="utf-8",
    )

    (out / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\nSitemap: {SITE['url']}/sitemap.xml\n",
        encoding="utf-8",
    )

    # GitHub Pages plumbing: custom domain + no Jekyll processing.
    (out / "CNAME").write_text("consciousagency.io\n", encoding="utf-8")
    (out / ".nojekyll").write_text("", encoding="utf-8")

    print(f"built {len(posts)} post(s) -> {out}")
    return out


if __name__ == "__main__":
    out = build()
    if "--serve" in sys.argv:
        import http.server
        from functools import partial

        port = int(sys.argv[sys.argv.index("--port") + 1]) if "--port" in sys.argv else 8000
        print(f"serving on http://localhost:{port} (ctrl-c to stop)")
        http.server.test(
            HandlerClass=partial(
                http.server.SimpleHTTPRequestHandler, directory=str(out)
            ),
            port=port,
        )
