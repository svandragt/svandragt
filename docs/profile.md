# Profile

The root `README.md` is shown on [github.com/svandragt](https://github.com/svandragt). It contains an intro, the latest 5 releases (with a link to the [releases page](releases-feed.md)), the latest 5 blog posts, the "What I'm building" diagram and lists, stats and a sponsor link.

## Generated sections

These blocks are rewritten every day by [automation](automation.md). Don't edit them by hand:

| Block | Source | Script |
| --- | --- | --- |
| `<!-- RELEASES-LIST:START/END -->` | Latest release per public, non-fork repo (GitHub GraphQL) | `scripts/update_releases.py` |
| `<!-- BLOG-POST-LIST:START/END -->` | [vandragt.com/feed](https://vandragt.com/feed) (Atom, falls back to RSS) | `scripts/update_blog_posts.py` |

Blog posts without a title (micro.blog status updates) use a trimmed excerpt of the body instead.

Everything else in the README is written by hand.
