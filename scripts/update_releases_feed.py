#!/usr/bin/env python3
"""Write releases.atom: one Atom feed with recent releases across all public,
non-fork repos owned by the user, with full release notes as HTML content.
Uses the `gh` CLI (already authenticated in the GitHub Actions runner).
"""
import json
import re
import subprocess
import sys
from datetime import datetime, timezone
from xml.sax.saxutils import escape, quoteattr

USER = "svandragt"
OUT = "releases.atom"
FEED_URL = f"https://{USER}.github.io/{USER}/{OUT}"
MAX_ENTRIES = 50

# Fetch MAX_ENTRIES per repo so one busy repo can't push its own recent
# releases out of the global top MAX_ENTRIES.
QUERY = """
query($login: String!, $after: String) {
  user(login: $login) {
    repositories(first: 20, after: $after, ownerAffiliations: OWNER,
                 isFork: false, privacy: PUBLIC) {
      pageInfo { hasNextPage endCursor }
      nodes {
        name
        description
        releases(first: %d, orderBy: {field: CREATED_AT, direction: DESC}) {
          nodes { name tagName url publishedAt createdAt updatedAt descriptionHTML isDraft }
        }
      }
    }
  }
}
""" % MAX_ENTRIES

# Uploaded images render as short-lived signed URLs; swap them for the stable
# user-attachments URL, which redirects to a fresh signed one.
SIGNED_IMG = re.compile(
    r"https://private-user-images\.githubusercontent\.com/\d+/\d+-"
    r"([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})\.\w+\?jwt=[^\"'\s<>]*"
)
# GitHub-only <g-emoji> wrapper; keep the emoji, drop the tag.
G_EMOJI = re.compile(r"</?g-emoji[^>]*>")
# Characters not allowed in XML 1.0.
INVALID_XML = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\ufffe\uffff]")


def clean(s):
    return INVALID_XML.sub("", s or "")


def fetch_repos():
    after = None
    while True:
        args = ["gh", "api", "graphql", "-f", f"query={QUERY}", "-f", f"login={USER}"]
        if after:
            args += ["-f", f"after={after}"]
        out = subprocess.run(args, check=True, capture_output=True, text=True).stdout
        resp = json.loads(out)
        user = (resp.get("data") or {}).get("user")
        if resp.get("errors") or not user:
            sys.exit(f"GraphQL error: {resp.get('errors')}")
        repos = user["repositories"]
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
            rel["repo_desc"] = repo["description"]
            releases.append((repo["name"], rel))
    releases.sort(key=lambda r: r[1]["date"], reverse=True)
    releases = releases[:MAX_ENTRIES]

    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    updated = max((r["updatedAt"] or r["date"] for _, r in releases), default=now)
    parts = [
        '<?xml version="1.0" encoding="utf-8"?>',
        '<?xml-stylesheet type="text/xsl" href="releases.xsl"?>',
        '<feed xmlns="http://www.w3.org/2005/Atom">',
        f"  <title>{USER} — releases</title>",
        f"  <subtitle>Releases across all of {USER}'s GitHub repositories</subtitle>",
        f"  <link rel=\"self\" href={quoteattr(FEED_URL)}/>",
        f"  <link rel=\"alternate\" href={quoteattr('https://github.com/' + USER)}/>",
        f"  <id>{FEED_URL}</id>",
        f"  <updated>{updated}</updated>",
        f"  <author><name>{USER}</name></author>",
    ]
    for name, rel in releases:
        title = f"{name} {rel['name'] or rel['tagName']}"
        if rel["name"] and rel["tagName"] not in rel["name"]:
            title += f" ({rel['tagName']})"
        body = SIGNED_IMG.sub(
            r"https://github.com/user-attachments/assets/\1", rel["descriptionHTML"] or ""
        )
        body = G_EMOJI.sub("", body)
        parts += [
            "  <entry>",
            f"    <title>{escape(clean(title))}</title>",
            f"    <link rel=\"alternate\" href={quoteattr(rel['url'])}/>",
            f"    <id>{escape(rel['url'])}</id>",
            f"    <published>{rel['date']}</published>",
            f"    <updated>{rel['updatedAt'] or rel['date']}</updated>",
        ]
        if rel["repo_desc"]:
            parts.append(f"    <summary>{escape(clean(rel['repo_desc']))}</summary>")
        parts += [
            f"    <content type=\"html\">{escape(clean(body))}</content>",
            "  </entry>",
        ]
    parts.append("</feed>")

    with open(OUT, "w", encoding="utf-8") as f:
        f.write("\n".join(parts) + "\n")
    print(f"Wrote {len(releases)} entries to {OUT}")


if __name__ == "__main__":
    main()
