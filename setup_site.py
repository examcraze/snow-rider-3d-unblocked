#!/usr/bin/env python3
"""Configure deployed URLs and optional contact email before uploading to GitHub."""
import argparse
import html
import json
import re
from pathlib import Path
from urllib.parse import quote, urlsplit
from xml.etree import ElementTree as ET

root = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("website_url", help="Actual public HTTPS URL, including any repository path")
parser.add_argument("--email", help="Public contact email (optional)")
args = parser.parse_args()
url = args.website_url.strip().rstrip("/") + "/"
parts = urlsplit(url)
if parts.scheme not in ("https", "http") or not parts.netloc or parts.query or parts.fragment or parts.username:
    parser.error("Enter a public URL such as https://your-account.github.io/your-repository/")
if args.email and not re.fullmatch(r"[^\s<>@]+@[^\s<>@]+\.[^\s<>@]+", args.email):
    parser.error("Enter a valid public email address.")
pages = sorted(root.rglob("*.html"))
ns = "http://www.sitemaps.org/schemas/sitemap/0.9"
ET.register_namespace("", ns)
sitemap = ET.Element(f"{{{ns}}}urlset")
for page in pages:
    rel = page.relative_to(root).as_posix()
    duplicate = rel == "play/snow-rider-3d.html"
    canonical = url if rel == "index.html" or duplicate else url + quote(rel, safe="/")
    text = page.read_text(encoding="utf-8")
    text = re.sub(r'\s*<link rel="canonical"[^>]*>', "", text)
    text = re.sub(r'\s*<meta property="og:url"[^>]*>', "", text)
    text = text.replace("</head>", f'<link rel="canonical" href="{html.escape(canonical, quote=True)}">\n<meta property="og:url" content="{html.escape(canonical, quote=True)}">\n</head>', 1)
    if rel == "index.html":
        def add_url(m):
            data = json.loads(m.group(1))
            data["url"] = url
            return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + "</script>"
        text = re.sub(r'<script type="application/ld\+json">(.*?)</script>', add_url, text, flags=re.S, count=1)
    if rel == "contact-us.html" and args.email:
        email = html.escape(args.email, quote=True)
        text = re.sub(r'<p id="contact-details">.*?</p>', f'<p id="contact-details">Email: <a href="mailto:{email}">{email}</a></p>', text, flags=re.S)
    page.write_text(text, encoding="utf-8")
    if not duplicate:
        entry = ET.SubElement(sitemap, f"{{{ns}}}url")
        ET.SubElement(entry, f"{{{ns}}}loc").text = canonical
ET.indent(sitemap, space="  ")
ET.ElementTree(sitemap).write(root / "sitemap.xml", encoding="utf-8", xml_declaration=True)
(root / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {url}sitemap.xml\n", encoding="utf-8")
print(f"Configured {len(pages)} pages, sitemap and robots.txt.")
