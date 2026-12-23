import json
import re
import urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
from pathlib import Path

RSS_URL = "https://medium.com/feed/@wondts"
OUTPUT_FILE = Path("posts.json")
README_FILE = Path("README.md")
START_MARKER = "<!-- MEDIUM-POSTS:START -->"
END_MARKER = "<!-- MEDIUM-POSTS:END -->"
MAX_README_POSTS = 5  # Number of latest articles to display in README.md


def extract_image(html_content):
    if not html_content:
        return None
    match = re.search(r'<img[^>]+src="([^">]+)"', html_content)
    return match.group(1) if match else None


def fetch_medium_posts():
    req = urllib.request.Request(RSS_URL, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req) as response:
        xml_data = response.read()

    root = ET.fromstring(xml_data)
    ns = {"content": "http://purl.org/rss/1.0/modules/content/"}
    posts = []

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
        categories = [cat.text for cat in item.findall("category") if cat.text]

        posts.append({
            "title": title,
            "link": link,
            "published": pub_date,
            "thumbnail": thumbnail,
            "tags": categories
        })

    OUTPUT_FILE.write_text(json.dumps(posts, indent=2, ensure_ascii=False), encoding="utf-8")
    return posts


def update_readme(posts):
    if not README_FILE.exists():
        print(f"{README_FILE} not found, skipping README update.")
        return

    content = README_FILE.read_text(encoding="utf-8")
    if START_MARKER not in content or END_MARKER not in content:
        print("Markers not found in README.md, skipping README update.")
        return

    lines = [
        f"- [{post['title']}]({post['link']}) — *{post['published']}*"
        for post in posts[:MAX_README_POSTS]
    ]
    new_block = f"{START_MARKER}\n" + "\n".join(lines) + f"\n{END_MARKER}"

    pattern = re.compile(
        re.escape(START_MARKER) + r".*?" + re.escape(END_MARKER),
        re.DOTALL
    )
    updated_content = pattern.sub(new_block, content)
    README_FILE.write_text(updated_content, encoding="utf-8")


if __name__ == "__main__":
    posts = fetch_medium_posts()
    update_readme(posts)
