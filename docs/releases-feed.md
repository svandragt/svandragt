# Releases feed

One Atom feed with every release across my public, non-fork repos, including the full release notes. It's served by GitHub Pages from the `main` branch root.

| File | What it is |
| --- | --- |
| [`releases.atom`](https://svandragt.github.io/svandragt/releases.atom) | The feed: the 50 most recent releases. Subscribe to this. |
| [`releases.html`](https://svandragt.github.io/svandragt/releases.html) | Styled page that renders the feed in any browser, e.g. iOS Safari. The profile badge links here. |
| `releases.xsl` | Styles the feed file itself in browsers that still support XSLT (Chrome has removed it). |

## Entries

- **Title:** the repo name followed by the release name or tag.
- **Link:** the release page on GitHub.
- **Summary:** the repo description.
- **Content:** the full release notes as HTML.
- Drafts are skipped. Entries are sorted by publish date.

## Clean-up applied to release notes

`scripts/update_releases_feed.py` cleans the HTML that GitHub returns:

- Signed image URLs (`private-user-images…?jwt=…`) expire within minutes. They're rewritten to stable `github.com/user-attachments/assets/<uuid>` links.
- GitHub-only `<g-emoji>` tags are removed and the emoji are kept.
- Characters that aren't allowed in XML are removed.

## Pages site

- `_config.yml` keeps `CLAUDE.md`, `docs/` and `scripts/` off the site.
- The homepage (`svandragt.github.io/svandragt/`) redirects to [vandragt.com](https://vandragt.com) through `_layouts/redirect.html`.
- The feed files are served as-is.
