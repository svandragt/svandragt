#!/usr/bin/env python3
"""Write releases.atom: one Atom feed with recent releases across all public,
non-fork repos owned by the user, with full release notes as HTML content.
Uses the `gh` CLI (already authenticated in the GitHub Actions runner).
"""
import json
import subprocess
from datetime import datetime, timezone
from xml.sax.saxutils import escape

USER = "svandragt"
OUT = "releases.atom"
FEED_URL = f"https://raw.githubusercontent.com/{USER}/{USER}/main/{OUT}"
PER_REPO = 10
MAX_ENTRIES = 50

QUERY = """
query($login: String!, $after: String) {
  user(login: $login) {
    repositories(first: 50, after: $after, ownerAffiliations: OWNER,
                 isFork: false, privacy: PUBLIC) {
      pageInfo { hasNextPage endCursor }
      nodes {
        name
        releases(first: %d, orderBy: {field: CREATED_AT, direction: DESC}) {
          nodes { name tagName url publishedAt createdAt descriptionHTML isDraft }
        }
      }
    }
  }
}
""" % PER_REPO


def fetch_repos():
    after = None
    while True:
        args = ["gh", "api", "graphql", "-f", f"query={QUERY}", "-f", f"login={USER}"]
        if after:
            args += ["-f", f"after={after}"]
        out = subprocess.run(args, check=True, capture_output=True, text=True).stdout
        repos = json.loads(out)["data"]["user"]["repositories"]
        yield from repos["nodes"]
        if not repos["pageInfo"]["hasNextPage"]:
            break
        after = repos["pageInfo"]["endCursor"]


def main():
    releases = []
    for repo in fetch_repos():
        for rel in repo["releases"]["nodes"]:
            if rel["isDraft"]:
                continue
            rel["date"] = rel["publishedAt"] or rel["createdAt"]
            releases.append((repo["name"], rel))
    releases.sort(key=lambda r: r[1]["date"], reverse=True)
    releases = releases[:MAX_ENTRIES]

    updated = releases[0][1]["date"] if releases else datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    parts = [
        '<?xml version="1.0" encoding="utf-8"?>',
        '<feed xmlns="http://www.w3.org/2005/Atom">',
        f"  <title>{USER} — releases</title>",
        f"  <subtitle>Releases across all of {USER}'s GitHub repositories</subtitle>",
        f'  <link rel="self" href="{FEED_URL}"/>',
        f'  <link rel="alternate" href="https://github.com/{USER}"/>',
        f"  <id>{FEED_URL}</id>",
        f"  <updated>{updated}</updated>",
        f"  <author><name>{USER}</name></author>",
    ]
    for name, rel in releases:
        title = f"{name} {rel['name'] or rel['tagName']}"
        if rel["name"] and rel["tagName"] not in rel["name"]:
            title += f" ({rel['tagName']})"
        parts += [
            "  <entry>",
            f"    <title>{escape(title)}</title>",
            f'    <link rel="alternate" href="{escape(rel["url"])}"/>',
            f"    <id>{escape(rel['url'])}</id>",
            f"    <published>{rel['date']}</published>",
            f"    <updated>{rel['date']}</updated>",
            f'    <content type="html">{escape(rel["descriptionHTML"] or "")}</content>',
            "  </entry>",
        ]
    parts.append("</feed>")

    with open(OUT, "w", encoding="utf-8") as f:
        f.write("\n".join(parts) + "\n")
    print(f"Wrote {len(releases)} entries to {OUT}")


if __name__ == "__main__":
    main()
