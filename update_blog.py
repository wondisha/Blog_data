import json
import re
import urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
from pathlib import Path

RSS_URL = "https://medium.com/feed/@wondts"
OUTPUT_FILE = Path("posts.json")
README_FILE = Path("README.md")

LATEST_START = "<!-- MEDIUM-POSTS:START -->"
LATEST_END = "<!-- MEDIUM-POSTS:END -->"
RELATED_START = "<!-- RELATED-POSTS:START -->"
RELATED_END = "<!-- RELATED-POSTS:END -->"

MAX_LATEST_POSTS = 5
MAX_RELATED_POSTS = 3


def extract_image(html_content):
    if not html_content:
        return None
    match = re.search(r'<img[^>]+src="([^">]+)"', html_content)
    return match.group(1) if match else None


def load_existing_posts():
    if not OUTPUT_FILE.exists():
        return []
    try:
        return json.loads(OUTPUT_FILE.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return []


def fetch_and_merge_posts():
    req = urllib.request.Request(RSS_URL, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req) as response:
        xml_data = response.read()

    root = ET.fromstring(xml_data)
    ns = {"content": "http://purl.org/rss/1.0/modules/content/"}

    # Use link as a unique key to preserve older posts in the archive
    merged = {p["link"]: p for p in load_existing_posts() if p.get("link")}

    for item in root.findall("./channel/item"):
        title = item.findtext("title", default="").strip()
        link = item.findtext("link", default="").strip()
        pub_date_raw = item.findtext("pubDate", default="")

        try:
            pub_date = parsedate_to_datetime(pub_date_raw).strftime("%Y-%m-%d")
        except Exception:
            pub_date = pub_date_raw

        content_encoded = item.findtext("content:encoded", default="", namespaces=ns)
        thumbnail = extract_image(content_encoded)
        categories = [cat.text.strip().lower() for cat in item.findall("category") if cat.text]

        merged[link] = {
            "title": title,
            "link": link,
            "published": pub_date,
            "thumbnail": thumbnail,
            "tags": categories,
        }

    # Sort newest first
    posts = sorted(merged.values(), key=lambda x: x.get("published", ""), reverse=True)
    OUTPUT_FILE.write_text(json.dumps(posts, indent=2, ensure_ascii=False), encoding="utf-8")
    return posts


def get_related_older_posts(posts):
    if len(posts) <= MAX_LATEST_POSTS:
        return []

    latest_tags = set(posts[0].get("tags", []))
    older_posts = posts[MAX_LATEST_POSTS:]

    # Score older posts by how many tags they share with the newest article
    scored = []
    for post in older_posts:
        overlap = len(latest_tags.intersection(set(post.get("tags", []))))
        scored.append((overlap, post.get("published", ""), post))

    scored.sort(key=lambda x: (x[0], x[1]), reverse=True)
    return [item[2] for item in scored[:MAX_RELATED_POSTS]]


def replace_section(content, start_marker, end_marker, lines):
    if start_marker not in content or end_marker not in content:
        return content
    new_block = f"{start_marker}\n" + "\n".join(lines) + f"\n{end_marker}"
    pattern = re.compile(re.escape(start_marker) + r".*?" + re.escape(end_marker), re.DOTALL)
    return pattern.sub(new_block, content)


def update_readme(posts):
    if not README_FILE.exists():
        return

    content = README_FILE.read_text(encoding="utf-8")

    # 1. Latest posts block
    latest_lines = [
        f"- [{post['title']}]({post['link']}) — *{post['published']}*"
        for post in posts[:MAX_LATEST_POSTS]
    ]
    content = replace_section(content, LATEST_START, LATEST_END, latest_lines)

    # 2. Suggested older posts block (matches tags with the newest post)
    related_posts = get_related_older_posts(posts)
    if related_posts:
        related_lines = [
            f"- [{post['title']}]({post['link']}) — *{post['published']}*"
            for post in related_posts
        ]
    else:
        related_lines = ["*More related posts will appear here automatically as your archive grows.*"]

    content = replace_section(content, RELATED_START, RELATED_END, related_lines)
    README_FILE.write_text(content, encoding="utf-8")


if __name__ == "__main__":
    all_posts = fetch_and_merge_posts()
    update_readme(all_posts)
