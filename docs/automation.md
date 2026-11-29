# Automation

## Scripts

All scripts are single-file, standard-library Python with no dependencies.

| Script | Updates | Needs |
| --- | --- | --- |
| `scripts/update_releases.py` | [Profile](profile.md) releases list | `gh` CLI |
| `scripts/update_blog_posts.py` | [Profile](profile.md) blog list | — |
| `scripts/update_releases_feed.py` | [`releases.atom`](releases-feed.md) | `gh` CLI |

To run one locally (`gh` must be logged in), then review the changes:

```bash
python3 scripts/update_releases_feed.py
git diff
```

## Workflows

- **`.github/workflows/blog-post-workflow.yml`** runs all three scripts daily at 06:00 UTC, or on demand with **Run workflow**. It commits any changes to `README.md` and `releases.atom`. The feed step uses `continue-on-error`, so a feed failure doesn't stop the README update. `GH_TOKEN` comes from `secrets.GITHUB_TOKEN`.
- **Dependabot** (`.github/dependabot.yml`) checks the GitHub Actions versions weekly. `.github/workflows/dependabot-auto-merge.yml` auto-merges its PRs with a squash merge.
