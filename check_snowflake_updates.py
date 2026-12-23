import hashlib
import json
import os
import re
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

RELEASE_NOTES_URL = "https://docs.snowflake.com/en/release-notes/all-release-notes"
STATE_FILE = Path("snowflake_state.json")
POSTS_FILE = Path("posts.json")
GITHUB_TOKEN = os.environ.get("GITHUB_TOKEN")
GITHUB_REPO = os.environ.get("GITHUB_REPOSITORY")  # e.g., wondisha/Blog_data


class HeadingParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_heading = False
        self.current = []
        self.headings = []

    def handle_starttag(self, tag, attrs):
        if tag in ("h2", "h3"):
            self.in_heading = True
            self.current = []

    def handle_data(self, data):
        if self.in_heading:
            self.current.append(data)

    def handle_endtag(self, tag):
        if tag in ("h2", "h3") and self.in_heading:
            self.in_heading = False
            text = " ".join("".join(self.current).split()).strip()
            if text and len(text) > 6:
                self.headings.append(text)


def fetch_release_headings():
    req = urllib.request.Request(
        RELEASE_NOTES_URL,
        headers={"User-Agent": "Mozilla/5.0"}
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        html_text = resp.read().decode("utf-8", errors="replace")

    parser = HeadingParser()
    parser.feed(html_text)
    return parser.headings[:40]


def load_state():
    if not STATE_FILE.exists():
        return {"seen_hashes": []}
    try:
        return json.loads(STATE_FILE.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return {"seen_hashes": []}


def find_related_posts(heading):
    if not POSTS_FILE.exists():
        return []
    posts = json.loads(POSTS_FILE.read_text(encoding="utf-8"))
    words = set(re.findall(r"[a-z0-9]{4,}", heading.lower()))
    stop_words = {
        "with", "from", "that", "this", "snowflake", "release", "notes",
        "update", "feature", "general", "availability", "preview"
    }
    keywords = words - stop_words

    matches = []
    for post in posts:
        haystack = (post.get("title", "") + " " + " ".join(post.get("tags", []))).lower()
        overlap = [kw for kw in keywords if kw in haystack]
        if overlap:
            matches.append((len(overlap), post))
    matches.sort(key=lambda x: x[0], reverse=True)
    return [p for _, p in matches[:3]]


def open_github_issue(title, body):
    if not GITHUB_TOKEN or not GITHUB_REPO:
        print(f"[DRY RUN] Would open issue: {title}")
        return

    url = f"https://api.github.com/repos/{GITHUB_REPO}/issues"
    payload = json.dumps({"title": title, "body": body}).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=payload,
        method="POST",
        headers={
            "Authorization": f"Bearer {GITHUB_TOKEN}",
            "Accept": "application/vnd.github+json",
            "Content-Type": "application/json",
            "User-Agent": "BlogData-Snowflake-Watcher",
        },
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        print(f"Created issue (HTTP {resp.status}): {title}")


def main():
    headings = fetch_release_headings()
    state = load_state()
    seen = set(state.get("seen_hashes", []))

    new_items = []
    for h in headings:
        digest = hashlib.sha256(h.encode("utf-8")).hexdigest()[:12]
        if digest not in seen:
            new_items.append((digest, h))

    # First run seeds the state file without flooding you with old issues
    if not seen:
        state["seen_hashes"] = [hashlib.sha256(h.encode("utf-8")).hexdigest()[:12] for h in headings]
        STATE_FILE.write_text(json.dumps(state, indent=2), encoding="utf-8")
        print(f"Seeded {len(headings)} existing Snowflake release headings.")
        return

    if not new_items:
        print("No new Snowflake release updates found.")
        return

    lines = [
        "New updates appeared on [Snowflake All Release Notes](https://docs.snowflake.com/en/release-notes/all-release-notes):",
        "",
    ]
    for _, heading in new_items:
        related = find_related_posts(heading)
        lines.append(f"### {heading}")
        if related:
            lines.append("Possibly related older blog posts to review/update:")
            for post in related:
                lines.append(f"- [{post['title']}]({post['link']}) (*{post.get('published', '')}*)")
        else:
            lines.append("- *No direct match in current `posts.json` archive.*")
        lines.append("")

    open_github_issue(
        title=f"Snowflake Release Update ({len(new_items)} new item{'s' if len(new_items) != 1 else ''})",
        body="\n".join(lines),
    )

    state["seen_hashes"] = list(seen.union(d for d, _ in new_items))
    STATE_FILE.write_text(json.dumps(state, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()