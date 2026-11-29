# About this repo

`svandragt/svandragt` is GitHub's special profile repo: its `README.md` is shown on [github.com/svandragt](https://github.com/svandragt). This file explains what else lives here.

## 1. GitHub profile — `README.md`

Intro, latest 5 releases (plus a link to the releases page), latest 5 blog posts, "What I'm building" diagram and lists, stats and a sponsor link.

The releases and blog lists are generated between `<!-- RELEASES-LIST:START/END -->` and `<!-- BLOG-POST-LIST:START/END -->` — don't edit those by hand.

## 2. Releases feed — GitHub Pages

One Atom feed with every release across my public, non-fork repos, including the full release notes.

| File | What it is |
| --- | --- |
| [`releases.atom`](https://svandragt.github.io/svandragt/releases.atom) | The feed: 50 most recent releases. Subscribe to this. |
| [`releases.html`](https://svandragt.github.io/svandragt/releases.html) | Styled page that renders the feed in any browser (e.g. iOS Safari). |
| `releases.xsl` | Styles the feed itself in browsers that still support XSLT. |

The Pages homepage (`svandragt.github.io/svandragt/`) redirects to [vandragt.com](https://vandragt.com) via `_config.yml` and `_layouts/redirect.html`.

## 3. Automation

| Script | Updates |
| --- | --- |
| `scripts/update_releases.py` | README releases list |
| `scripts/update_blog_posts.py` | README blog list (from vandragt.com's feed) |
| `scripts/update_releases_feed.py` | `releases.atom` |

`.github/workflows/blog-post-workflow.yml` runs all three daily at 06:00 UTC (or manually via *Run workflow*) and commits any changes. Dependabot keeps the workflow's actions up to date and auto-merges its own PRs.

The scripts are single-file, standard-library Python. To run one locally (the releases scripts need an authenticated [`gh`](https://cli.github.com/) CLI):

```bash
python3 scripts/update_releases_feed.py
git diff
```
