# Contributing

Thanks for helping keep this list useful.

## Rules for a new entry

- You have personally used the tool, or can vouch for it. This is a curation, not a directory.
- The project has 1,000+ GitHub stars.
- The project is actively maintained (commit in the last 12 months) and has a README that explains what it does.
- It fits an existing layer of the stack. If it needs a new section, open an issue first.
- One entry per pull request, unless you are adding a whole new section.

## Format

```
- [owner/repo](https://github.com/owner/repo) - One-line description ending in a period.
```

- Keep descriptions under ~100 characters and say what it *does*, not how great it is.
- Add the entry to its category's file in [`categories/`](categories/), in the sub-group where it fits; no need to sort alphabetically. Don't edit the category lists in `README.md`: they show each category's 10 most-starred tools and are regenerated from `categories/` by `python scripts/build_site.py`.
- No star counts, badges, or emoji in entries.
- Run a spell check.

## Removals

Open a PR titled `Remove owner/repo` and say why (archived, unmaintained, replaced by something better).
