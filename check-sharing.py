"""Validate the static HTML that crawlers receive, without a JS runtime."""
import json
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit


class Head(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.tags = {}
        self.schema = []
        self.reading = False
        self.in_title = False
        self.title = ""
        self.feed(path.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if tag == "title":
            self.in_title = True
        elif tag == "meta":
            key = values.get("property") or values.get("name")
            if key:
                self.tags[key] = values.get("content")
        elif tag == "link" and values.get("rel") == "canonical":
            self.tags["canonical"] = values["href"]
        elif tag == "script":
            self.reading = values.get("type") == "application/ld+json"

    def handle_data(self, data):
        if self.in_title:
            self.title += data
        if self.reading:
            self.schema.append(json.loads(data))

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False
        elif tag == "script":
            self.reading = False


site = Path(sys.argv[1] if len(sys.argv) > 1 else "site")
base = "https://streamarr.luebke.dev/"
assert f"Sitemap: {base}sitemap.xml" in (site / "robots.txt").read_text()
descriptions = set()
titles = {}
social_titles = {}
for loc in ET.parse(site / "sitemap.xml").iterfind(".//{*}loc"):
    url = loc.text
    assert url.startswith(base), url
    page = site / url.removeprefix(base) / "index.html"
    assert page.read_text().count('src="/assets/analytics.js"') == 1, url
    head = Head(page)
    tags = head.tags
    for seen, value in ((titles, head.title), (social_titles, tags["og:title"])):
        key = " ".join(value.split()).casefold()
        assert key, f"Missing title on {url}"
        assert key not in seen, f"Duplicate title {value!r} on {url} and {seen[key]}"
        seen[key] = url
    assert url == tags["canonical"] == tags["og:url"], url
    assert tags["og:title"] == tags["twitter:title"] and "Streamarr" in tags["og:title"], url
    assert tags["description"] == tags["og:description"] == tags["twitter:description"], url
    assert tags["description"] and tags["description"] not in descriptions, url
    descriptions.add(tags["description"])
    image = tags["og:image"]
    assert image.startswith(base) and image == tags["twitter:image"], url
    assert (site / urlsplit(image).path.lstrip("/")).is_file(), image
    if url == base:
        graph = {obj["@type"]: obj for obj in head.schema[0]["@graph"]}
        assert set(graph) == {"WebSite", "SoftwareApplication"}
        for screenshot in graph["SoftwareApplication"]["screenshot"]:
            assert screenshot.startswith(base + "assets/screenshots/"), screenshot
            assert (site / screenshot.removeprefix(base)).is_file(), screenshot
assert descriptions
print(f"Verified sharing metadata on {len(descriptions)} pages")
