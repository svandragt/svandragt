# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

GitHub profile README repo (`svandragt/svandragt`) — the special repo whose `README.md` renders on the GitHub profile page. There is no app or build; the only logic is a script that keeps the "Latest from my blog" section fresh.

## Architecture

- `README.md` — the profile page content. Two blocks are generated, not hand-edited: `<!-- RELEASES-LIST:START/END -->` and `<!-- BLOG-POST-LIST:START/END -->`.
- `scripts/update_releases.py` — queries the GitHub GraphQL API (via `gh api graphql`) for the latest release across all public, non-fork repos owned by `svandragt`, takes the 5 most recent, and rewrites the releases block in place.
- `scripts/update_releases_feed.py` — same GraphQL source, but fetches up to 50 releases per repo (with `descriptionHTML`) and writes the 50 most recent to `releases.atom` — one Atom feed across all repos with full release notes as content and the repo description as summary. Served via GitHub Pages (main branch, root) at https://svandragt.github.io/svandragt/releases.atom and linked from the README.
- `releases.html` — static page that fetches `releases.atom` client-side and renders it with basic styles, for browsers without a feed reader (e.g. iOS Safari). Has an Atom autodiscovery `<link>`; the README badge points here.
- `releases.xsl` — XSLT stylesheet referenced by `releases.atom`, so browsers that still support XSLT (Chrome removed it) show the same styled page when opening the feed directly.
- `scripts/update_blog_posts.py` — fetches `https://vandragt.com/feed` (Atom, falls back to RSS), takes the latest 5 entries, and rewrites the blog block in place. For posts without a title (micro.blog status updates), it falls back to a trimmed excerpt of the body text.
- GitHub Pages (main branch, root, default Primer theme) renders `README.md` as https://svandragt.github.io/svandragt/. `<details markdown="1">` / `<summary markdown="span">` in README make kramdown render their markdown (GitHub ignores the attributes). `_config.yml` assigns README the `_layouts/profile.html` layout, which adds a GitHub link after the micro.blog link (Pages only — keep the micro.blog link markup in README in sync with the layout's `replace`). `_config.yml` also sets the site title/description/share image. `_includes/head-custom.html` adds favicon, feed autodiscovery, dark-mode CSS, client-side mermaid rendering, and hides the Stats section if its third-party images fail.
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
