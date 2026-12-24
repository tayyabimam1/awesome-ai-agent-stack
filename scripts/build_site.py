#!/usr/bin/env python3
"""Turn README.md + categories/*.md into the data the React site in web/ renders.

The full list lives in categories/<slug>.md, one file per README section; it is
the source of truth for entries. README.md keeps every heading, but GitHub only
renders its first 500 KiB, so each category there is cut to its top entries by
stars plus a "View all" link. This script rewrites those README blocks
(sync_readme) and builds the site from the full category files.

Writes into web/public/ (Vite copies it to docs/ on build):
  - data.json     tiers, sections, groups and entries (descriptions as safe HTML)
  - sitemap.xml, robots.txt

Star counts come from site-data/stars.json when present.
Run from anywhere: `python scripts/build_site.py`, then `npm run build` in web/.
"""
import datetime
import html
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[1]
README = ROOT / "README.md"
CATEGORIES = ROOT / "categories"
TOP_N = 10  # entries per category kept in README.md
PUBLIC = ROOT / "web" / "public"
STARS_FILE = ROOT / "site-data" / "stars.json"

REPO = "tayyabimam1/awesome-ai-agent-stack"
REPO_URL = f"https://github.com/{REPO}"
EDIT_URL = f"{REPO_URL}/tree/main/categories"
SITE_URL = f"https://{REPO.split('/')[0]}.github.io/{REPO.split('/')[1]}/"
TAGLINE = ("A curated, layer-by-layer map of open-source tools for building "
           "AI agents, from the coding agent in your terminal down to the "
           "model serving the tokens.")

SKIP_SECTIONS = {"Contents", "License", "Footnotes"}

# The stack map. Sections not listed here land in the last tier, so a new
# README section always shows up somewhere.
TIERS = [
    ("How you build", ["start-here-one-pick-per-layer",
                       "prompts-agent-skill-for-claude-code-codex-and-cursor",
                       "coding-agents-harnesses",
                       "skills-plugins-context-engineering", "learning-path",
                       "developer-tools-utilities"]),
    ("What you build with", ["agent-frameworks-orchestration", "memory-persistent-context",
                             "rag-retrieval", "mcp-servers-tool-integration",
                             "structured-output-guardrails-safety"]),
    ("What agents act on", ["sandboxes-browsers-computer-use", "computer-use-gui-agents",
                            "document-processing-data-ingestion", "workflow-automation",
                            "voice-speech-audio", "vision-multimodal",
                            "image-video-creative-generation", "data-datasets-synthetic-data"]),
    ("Where tokens come from", ["model-gateways-routing", "free-llm-apis-free-tiers",
                                "local-models-inference-hardware"]),
    ("How you ship", ["evaluation-observability-code-review",
                      "production-architectures-reference-systems",
                      "deployment-serving-mlops", "ui-application-layer",
                      "chat-uis-application-layer"]),
    ("Ready-made agents", ["assistants-copilots-personal-agents",
                           "domain-agents-finance-healthcare-research-more"]),
    ("Further reading", []),
]
NOT_IN_MAP = {"contributing"}

ENTRY_RE = re.compile(r"^\s*-\s*\[([^\]]+)\]\(([^)]+)\)\s*-?\s*(.*)$")
GITHUB_RE = re.compile(r"https?://github\.com/([^/]+)/([^/#?]+)")


def slugify(title: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-") or "section"


def esc(s: str) -> str:
    return html.escape(s or "", quote=True)


def md_inline(s: str) -> str:
    """Escape, then render the inline markdown the README uses."""
    s = esc(s)
    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", lambda m: '<a href="%s">%s</a>' % (
        m.group(2) if re.match(r"https?:|#", m.group(2))
        else f"{REPO_URL}/blob/main/{m.group(2)}", m.group(1)), s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)\*(?!\w)", r"<em>\1</em>", s)
    return re.sub(r"`([^`]+)`", r"<code>\1</code>", s)


def parse_sections(text: str):
    chunks = re.split(r"(?m)^## (.+?)\s*$", text)
    out = []
    for i in range(1, len(chunks), 2):
        title = chunks[i].strip()
        body = chunks[i + 1] if i + 1 < len(chunks) else ""
        if title not in SKIP_SECTIONS:
            out.append((title, body.strip("\n")))
    return out


def parse_body(body: str, stars: dict):
    """Split a section body into a tagline and ordered blocks.

    Blocks are ("group", title, entries), ("table", rows) or ("p", text).
    A bold-only line (**Title**) starts a new group.
    """
    tagline, blocks, group, table = "", [], None, None
    for line in body.splitlines():
        s = line.strip()
        if table is not None and not s.startswith("|"):
            blocks.append(("table", table))
            table = None
        m = ENTRY_RE.match(line)
        if m:
            name, url, desc = (g.strip() for g in m.groups())
            if url.startswith("#"):
                continue  # TOC-style anchor link, not a tool
            if group is None:
                group = ("group", "", [])
                blocks.append(group)
            gm = GITHUB_RE.match(url)
            key = f"{gm.group(1)}/{gm.group(2)}".rstrip("/").lower() if gm else ""
            group[2].append({"name": name, "url": url, "desc": desc,
                             "stars": stars.get(key, 0) or 0,
                             "owner": gm.group(1) if gm else ""})
        elif re.fullmatch(r"\*\*(.+)\*\*", s):
            group = ("group", s[2:-2].strip(), [])
            blocks.append(group)
        elif re.fullmatch(r"\*(.+)\*", s) and not tagline and not blocks:
            tagline = s[1:-1].strip()
        elif s.startswith(("<", "#")):
            continue  # raw HTML (images, charts) and sub-headings are README-only
        elif s.startswith("|"):
            cells = [c.strip() for c in s.strip("|").split("|")]
            if all(re.fullmatch(r":?-+:?", c) for c in cells if c):
                continue  # header separator row
            table = (table or []) + [cells]
        elif s:
            blocks.append(("p", s))
    if table is not None:
        blocks.append(("table", table))
    return tagline, [b for b in blocks if b[0] != "group" or b[2]]


def read_categories() -> dict:
    """slug -> (title, body) for every categories/<slug>.md file."""
    out = {}
    for f in sorted(CATEGORIES.glob("*.md")):
        for title, body in parse_sections(f.read_text(encoding="utf-8")):
            out[slugify(title)] = (title, body)
    return out


def view_all_line(title: str, slug: str) -> str:
    return f"**[View all {title} tools →](categories/{slug}.md)**"


def sync_readme(cats: dict, stars: dict) -> str:
    """Rewrite each category's README block as tagline + top entries + link.

    Refuses to drop an entry that is only in README.md (someone edited the
    short list instead of the category file), so no contribution is lost.
    """
    text = README.read_text(encoding="utf-8")
    parts = re.split(r"(?m)^(## .+?)\s*$", text)
    for i in range(1, len(parts), 2):
        title = parts[i][3:].strip()
        slug = slugify(title)
        if slug not in cats:
            continue
        full = cats[slug][1]
        missing = [m.group(2) for m in map(ENTRY_RE.match, parts[i + 1].splitlines())
                   if m and m.group(2).startswith("http") and m.group(2) not in full]
        if missing:
            raise SystemExit(f"README.md '{title}' has entries missing from categories/{slug}.md: "
                             f"{', '.join(missing)}. Add them to the category file.")
        tagline, lines, seen = "", [], set()
        for line in full.splitlines():
            if not tagline and not lines and re.fullmatch(r"\*(.+)\*", line.strip()):
                tagline = line.strip()
            m = ENTRY_RE.match(line)
            if m and m.group(2).startswith("http") and m.group(2) not in seen:
                seen.add(m.group(2))
                gm = GITHUB_RE.match(m.group(2))
                key = f"{gm.group(1)}/{gm.group(2)}".rstrip("/").lower() if gm else ""
                lines.append((-(stars.get(key) or 0), len(lines), line.strip()))
        top = [l for *_, l in sorted(lines)[:TOP_N]]
        block = [tagline, "\n".join(top), view_all_line(title, slug)]
        parts[i + 1] = "\n\n" + "\n\n".join(x for x in block if x) + "\n\n"
    new = "".join(parts)
    if new != text:
        README.write_text(new, encoding="utf-8", newline="\n")
    return new


def tier_of(slug: str) -> int:
    for i, (_, slugs) in enumerate(TIERS):
        if slug in slugs:
            return i
    return len(TIERS) - 1


def main() -> None:
    stars = {}
    if STARS_FILE.exists():
        stars = {k.lower(): v for k, v in
                 json.loads(STARS_FILE.read_text(encoding="utf-8")).items()}
    cats = read_categories()
    text = sync_readme(cats, stars)

    sections, total = [], 0
    for title, body in parse_sections(text):
        slug = slugify(title)
        body = cats.get(slug, (title, body))[1]  # the full list, not README's top entries
        tagline, blocks = parse_body(body, stars)
        out_blocks, i = [], 0
        for b in blocks:
            if b[0] == "p":
                out_blocks.append({"type": "p", "html": md_inline(b[1])})
            elif b[0] == "table":
                out_blocks.append({"type": "table",
                                   "rows": [[md_inline(c) for c in r] for r in b[1]]})
            else:
                entries = []
                for e in b[2]:
                    entries.append({"i": i, "n": e["name"], "u": e["url"], "d": e["desc"],
                                    "h": md_inline(e["desc"]), "s": e["stars"],
                                    "o": e["owner"]})
                    i += 1
                out_blocks.append({"type": "group", "title": b[1], "entries": entries})
        total += i
        sections.append({"title": title, "slug": slug, "tier": tier_of(slug),
                         "tagline": md_inline(tagline), "count": i,
                         "inMap": slug not in NOT_IN_MAP, "blocks": out_blocks})

    data = {"repo": REPO_URL, "edit": EDIT_URL, "tagline": TAGLINE, "total": total,
            "tiers": [t[0] for t in TIERS], "sections": sections}
    PUBLIC.mkdir(parents=True, exist_ok=True)
    # LF endings on every OS, so CI rebuilds don't rewrite every line
    write = lambda path, s: path.write_text(s, encoding="utf-8", newline="\n")  # noqa: E731
    write(PUBLIC / "data.json", json.dumps(data, separators=(",", ":")))
    write(PUBLIC / "robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}sitemap.xml\n")
    urls = [""] + [f"{s['slug']}.html" for s in sections]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    today = datetime.date.today().isoformat()
    sm += [f"  <url><loc>{SITE_URL}{u}</loc><lastmod>{today}</lastmod></url>" for u in urls]
    sm.append("</urlset>")
    write(PUBLIC / "sitemap.xml", "\n".join(sm) + "\n")

    # llms.txt (llmstxt.org) + one Markdown file per category, ranked by stars:
    # small enough for AI search and the agent skill in skills/ to fetch whole.
    llms = [f"# Awesome AI Agent Stack\n\n> {TAGLINE}\n\n"
            f"{total:,} open-source tools in {len(sections)} categories. Each link below is "
            "one category as Markdown, tools ranked by GitHub stars.\n\n## Categories\n"]
    for s in sections:
        if not s["count"]:
            continue
        md = [f"# {s['title']}\n"]
        for b in s["blocks"]:
            if b["type"] != "group":
                continue
            md.append(f"\n## {b['title'] or 'Tools'}\n")
            for e in sorted(b["entries"], key=lambda e: -e["s"]):
                md.append(f"- [{e['n']}]({e['u']}) - {e['d']}" + (f" ({e['s']:,} stars)" if e["s"] else ""))
        write(PUBLIC / f"{s['slug']}.md", "\n".join(md) + "\n")
        tag = re.sub(r"<[^>]+>", "", s["tagline"])
        llms.append(f"- [{s['title']}]({SITE_URL}{s['slug']}.md): {s['count']} tools. {html.unescape(tag)}".rstrip())
    llms.append(f"\n## Optional\n\n- [Full README]({REPO_URL}/blob/main/README.md)\n"
                f"- [Prompts for Claude Code, Codex and Cursor]({REPO_URL}/blob/main/PROMPTS.md)\n")
    write(PUBLIC / "llms.txt", "\n".join(llms))
    print(f"{len(sections)} sections | {total:,} entries -> web/public/data.json")


if __name__ == "__main__":
    main()
