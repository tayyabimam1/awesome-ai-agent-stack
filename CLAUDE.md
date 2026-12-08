# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

A curated "awesome list" of AI agent tooling. **`categories/<slug>.md` is the source of truth for entries** (one file per category, starting with its `## Title`). `README.md` holds the intro, the section order, and each category's top 10 tools by stars, which `build_site.py` regenerates (GitHub renders only the first 500 KiB of a README, so the full list can't live there). It refuses to run if the README lists a tool its category file doesn't, so edits to the short lists are never silently dropped. The website is generated from it and published to GitHub Pages at https://tayyabimam1.github.io/awesome-ai-agent-stack/.

## Commands

```sh
python scripts/build_site.py      # sync README top-10s from categories/, then -> web/public/data.json (+ sitemap, robots, llms.txt, <slug>.md per category); stdlib only
python scripts/find_trending.py   # trending AI repos not yet listed, as a Markdown checklist; needs `gh`
cd web && npm install             # once
cd web && npm run dev             # local dev server at http://localhost:5173/awesome-ai-agent-stack/
cd web && npm run build           # typecheck + build the site into web/dist/ (gitignored)
```

Run the Python step before `dev` or `build`: the generated files in `web/public/` are gitignored. There are no tests. `npm run build` runs `tsc --noEmit`, so a clean build means it typechecks.

## Architecture

Two stages: Python parses, React renders.

- `scripts/build_site.py` takes the section order from README.md and each section's full body from `categories/<slug>.md`, and writes `web/public/data.json`:
  - Every `## Heading` becomes a section (a "layer"), except those in `SKIP_SECTIONS`. Its slug (`slugify(title)`) is also its page URL, `<slug>.html`.
  - An entry is any line matching `- [name](url) - description`. A bold-only line (`**Title**`) starts a new group of entries. Markdown tables and plain paragraphs are kept as blocks too.
  - Inline markdown (links, bold, italics, code) is turned into HTML by `md_inline`, which escapes first and only allows http(s)/`#` links. The React side renders that HTML with `dangerouslySetInnerHTML`. Keep all HTML generation in `md_inline`.
  - `TIERS` groups categories into tiers, which become the headings in the sidebar. A slug that isn't listed lands in the last tier, "Further reading". Add a new section's slug to the right tier.
  - Star counts come from `site-data/stars.json` (`owner/repo` -> count, looked up case-insensitively). No script in the repo updates it.
- `web/` is a Vite + React + TypeScript + Tailwind v4 + Motion app:
  - `src/data.ts` fetches `data.json` once and holds the shared types, search ranking and star ranking (`topRepos`).
  - UI pieces in `src/components/ui.tsx` are ports of Magic UI (MagicCard, Marquee, BorderBeam, AnimatedShinyText, BlurFade, DotPattern) and a trimmed shadcn Button, recoloured to the Primer tokens. Add new ones there rather than pulling in a component library.
  - `src/components/`: `Layout` (header, theme toggle, and the category sidebar: a header button opens and closes it on every page (shut by default on home, remembered in localStorage elsewhere), a drawer on mobile), `Sidebar` (the category list), `Home` (hero with search, a marquee of the most-starred repos, and the stack: one band per tier with its category cards), `Layer` (one category, ranked by stars by default or in the README's curated order, with sub-group filter chips), `RepoList` (the GitHub-style repo row), `CommandPalette` (Ctrl K or `/` searches every tool), `ui` (animated primitives).
  - The site is star-driven: rankings come from `site-data/stars.json`, so refreshing that file reorders the site.
  - Routing uses `BrowserRouter` with base `/awesome-ai-agent-stack/`. GitHub Pages has no SPA rewrites, so the `perPageHtml` plugin in `vite.config.ts` writes one `<slug>.html` per layer plus `404.html`. Each gets its own title, description, Open Graph/Twitter tags, canonical URL and JSON-LD, and the category's tools as plain HTML inside `#root` (for crawlers; React replaces it on load). `?q=` on any URL opens search with that query (the JSON-LD SearchAction target).
  - Colours are GitHub Primer values, set as CSS variables in `src/index.css` and switched by the `.dark` class. The font is Mona Sans.
- `.github/workflows/trending.yml` runs `find_trending.py` every Monday and opens a `trending` issue with the candidates. It scrapes trendshift.io and GitHub Trending (robots.txt allows both; 1 request/second) and never edits the README.
- `.github/workflows/site.yml` runs the Python step and `npm run build` on every push to `main` that touches README, the script, stars.json or `web/`, then deploys `web/dist/` with `actions/deploy-pages`. Pages' source is set to "GitHub Actions"; nothing built is committed.

## Agent skill, plugin marketplace, prompts

- `skills/ai-agent-stack/SKILL.md` is an installable agent skill that recommends tools from the list. It reads `llms.txt` and the per-category `<slug>.md` files on the live site, so keep their URLs stable.
- `.claude-plugin/marketplace.json` + `plugin.json` make the repo a Claude Code plugin marketplace (`/plugin marketplace add tayyabimam1/awesome-ai-agent-stack`). Bump `version` in `plugin.json` when the skill changes.
- `PROMPTS.md` holds copy-paste prompts; the README section `## Prompts & Agent Skill...` links to its anchors. Don't use code fences in README sections: `build_site.py` turns their lines into stray paragraphs.

## README conventions (from CONTRIBUTING.md)

- Entry format: `- [owner/repo](https://github.com/owner/repo) - One-line description ending in a period.` Keep descriptions under about 100 characters. Say what the tool does. Don't add star counts, badges, or emoji.
- Every entry sits in a bold sub-group (`**Title**`) inside its section; there is no `**More**` list. Entries must pass the bar in the README intro (public, not archived, pushed in the last 12 months, 1,000+ stars for new additions).
- Entries don't need to be alphabetical; put them where they fit. Add them to `categories/<slug>.md`, never to the README's short lists.
- A new section needs an issue first: a `## Title` heading in README.md (in the stack order), a matching `## Contents` line, its `categories/<slug>.md` file, and its slug in `TIERS`.
