# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

GitHub profile README repo (`svandragt/svandragt`) — the special repo whose `README.md` renders on the GitHub profile page. It also publishes, via GitHub Pages, a combined Atom feed of all releases across `svandragt`'s repos (plus a styled HTML view of it); the Pages index just redirects to vandragt.com. There is no app or build step: a few stdlib-only Python scripts, run daily by a GitHub Actions workflow, keep the README's releases and blog sections and the releases feed fresh.

## Architecture

Human-facing docs live in `docs/` (one file per system: profile, releases feed, automation) — keep them in sync when the architecture below changes.


- `README.md` — the profile page content. Two blocks are generated, not hand-edited: `<!-- RELEASES-LIST:START/END -->` and `<!-- BLOG-POST-LIST:START/END -->`.
- `scripts/update_releases.py` — queries the GitHub GraphQL API (via `gh api graphql`) for the latest release across all public, non-fork repos owned by `svandragt`, takes the 5 most recent, and rewrites the releases block in place.
- `scripts/update_releases_feed.py` — same GraphQL source, but fetches up to 50 releases per repo (with `descriptionHTML`) and writes the 50 most recent to `releases.atom` — one Atom feed across all repos with full release notes as content and the repo description as summary. Served via GitHub Pages (main branch, root) at https://svandragt.github.io/svandragt/releases.atom and linked from the README.
- `releases.html` — static page that fetches `releases.atom` client-side and renders it with basic styles, for browsers without a feed reader (e.g. iOS Safari). Has an Atom autodiscovery `<link>`; the README badge points here.
- `releases.xsl` — XSLT stylesheet referenced by `releases.atom`, so browsers that still support XSLT (Chrome removed it) show the same styled page when opening the feed directly.
- `scripts/update_blog_posts.py` — fetches `https://vandragt.com/feed` (Atom, falls back to RSS), takes the latest 5 entries, and rewrites the blog block in place. For posts without a title (micro.blog status updates), it falls back to a trimmed excerpt of the body text.
- GitHub Pages (main branch, root) serves the releases feed files. The site index (`README.md`) uses `_layouts/redirect.html` via `_config.yml`, so https://svandragt.github.io/svandragt/ redirects to https://vandragt.com/.
- `.github/workflows/blog-post-workflow.yml` — runs all three scripts daily via cron (06:00 UTC) and on manual dispatch, then auto-commits any change to `README.md` / `releases.atom` via `stefanzweifel/git-auto-commit-action`. `update_releases.py` and `update_releases_feed.py` need `GH_TOKEN` set (from `secrets.GITHUB_TOKEN`) for the `gh` CLI.
- `.github/workflows/dependabot-auto-merge.yml` + `.github/dependabot.yml` — Dependabot watches GitHub Actions versions weekly; PRs from `dependabot[bot]` get auto-merged (squash) via `gh pr merge --auto`.

## Working on the scripts

Run locally to test against live data:

```bash
python3 scripts/update_releases.py    # needs `gh` authenticated locally
python3 scripts/update_blog_posts.py
python3 scripts/update_releases_feed.py  # writes releases.atom, needs `gh`
```

All are single-file, stdlib-only scripts (no dependencies to install, no test suite) that edit `README.md` (or `releases.atom`) directly, so check `git diff` after running one.

## Git workflow

Push straight to `main` — no PRs for changes in this repo.
