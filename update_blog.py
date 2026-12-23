import json
import re
import urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime

RSS_URL = "https://medium.com/feed/@wondts"
OUTPUT_FILE = "posts.json"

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

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(posts, f, indent=2, ensure_ascii=False)

if __name__ == "__main__":
    fetch_medium_posts()