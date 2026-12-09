import json
import os
import urllib.request
import xml.etree.ElementTree as ET

WEBHOOK_URL = os.environ["WEBHOOK_URL"]
FEEDS = [
    ("BBC World", "http://feeds.bbci.co.uk/news/world/rss.xml"),
    ("Al Jazeera", "https://www.aljazeera.com/xml/rss/all.xml"),
]

lines = ["🌍 **Latest World News Update (MapSpill)**\n"]
for name, url in FEEDS:
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=15) as r:
        root = ET.fromstring(r.read())
    items = root.findall(".//item")[:3]
    lines.append(f"**📰 {name}:**")
    for item in items:
        title = item.findtext("title", "").strip()
        link = item.findtext("link", "").strip()
        lines.append(f"• {title}\n  <{link}>")
    lines.append("")

payload = json.dumps({"content": "\n".join(lines)[:1900]}).encode("utf-8")
req = urllib.request.Request(
    WEBHOOK_URL,
    data=payload,
    headers={"Content-Type": "application/json", "User-Agent": "Mozilla/5.0"},
)
urllib.request.urlopen(req, timeout=15)
print("Sent!")
