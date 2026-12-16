#!/usr/bin/env python3
"""Read-only public technical SEO smoke test; does not access Search Console."""
import argparse
import json
import sys
import urllib.request
import urllib.error
import urllib.parse
import xml.etree.ElementTree as ET
from html.parser import HTMLParser

BASE = "https://averagerentalyielddubai.com"
REDIRECTS = {
    "/average-rental-yield-dubai-roi-guide/": "/blogs/rental-yield-vs-roi-dubai/",
    "/best-average-rental-yield-areas-in-uae/": "/blogs/dubai-rental-yield-by-area/#dubai-vs-uae-rental-yields",
    "/highest-rental-yield-areas-in-dubai/": "/blogs/dubai-rental-yield-by-area/#highest-rental-yield-areas-in-dubai",
    "/dubai-sports-city-average-rental-yield/": "/blogs/dubai-rental-yield-by-area/#dubai-sports-city",
}

class Head(HTMLParser):
    def __init__(self):
        super().__init__()
        self.canonical = []
        self.robots = []
        self.title = []
        self.in_title = False
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "link" and "canonical" in (a.get("rel") or "").lower().split():
            self.canonical.append(a.get("href", ""))
        if tag == "meta" and (a.get("name") or "").lower() in ("robots", "googlebot"):
            self.robots.append(a.get("content") or "")
        if tag == "title":
            self.in_title = True
    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False
    def handle_data(self, data):
        if self.in_title:
            self.title.append(data)
    def noindex(self, header=""):
        return "noindex" in " ".join(self.robots + [header]).lower()

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None

OPENER = urllib.request.build_opener(NoRedirect)

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Public-SEO-Portfolio-Audit/1.0"})
    try:
        with OPENER.open(req, timeout=20) as response:
            return response.status, response.headers, response.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as exc:
        return exc.code, exc.headers, ""

def inspect(url):
    status, headers, body = fetch(url)
    doc = Head()
    doc.feed(body)
    canon = [urllib.parse.urljoin(url, c) for c in doc.canonical]
    return {"url": url, "status": status, "canonical": canon,
            "noindex": doc.noindex(headers.get("X-Robots-Tag", "")),
            "title": "".join(doc.title).strip(),
            "passed": status == 200 and canon == [url]
            and not doc.noindex(headers.get("X-Robots-Tag", ""))
            and bool("".join(doc.title).strip())}

def audit():
    status, _, xml = fetch(BASE + "/sitemap.xml")
    if status != 200:
        raise ValueError(f"sitemap status {status}")
    root = ET.fromstring(xml)
    urls = [el.text for el in root.findall("{*}url/{*}loc") if el.text]
    if any(urllib.parse.urlsplit(url).netloc != urllib.parse.urlsplit(BASE).netloc
           or urllib.parse.urlsplit(url).scheme != "https" for url in urls):
        raise ValueError("unexpected sitemap host or scheme")
    status_robots, _, robots = fetch(BASE + "/robots.txt")
    pages = [inspect(url) for url in urls]
    redirects = []
    for old, expected in REDIRECTS.items():
        status, headers, _ = fetch(BASE + old)
        target = urllib.parse.urljoin(BASE + old, headers.get("Location", ""))
        destination = urllib.parse.urldefrag(target)[0]
        expected_url = BASE + expected
        final_status = fetch(destination)[0] if target == expected_url else None
        redirects.append({"source": BASE + old, "status": status, "destination": target,
                          "final_status": final_status,
                          "passed": status == 301 and target == expected_url and final_status == 200})
    passed = len(urls) == 8 and len(set(urls)) == 8 and status_robots == 200
    passed = passed and BASE + "/sitemap.xml" in robots
    passed = passed and all(p["passed"] for p in pages + redirects)
    return {"sitemap_count": len(urls), "robots_status": status_robots,
            "pages": pages, "redirects": redirects, "passed": passed,
            "scope": "four explicitly recorded article redirects; two historical sitemap redirects are not in this script"}

def self_test():
    h = Head()
    h.feed('<title>Example</title><link rel="canonical" href="https://example.com/"><meta name="robots" content="index,follow">')
    assert h.canonical == ["https://example.com/"]
    assert "".join(h.title) == "Example"
    assert not h.noindex()
    assert h.noindex("noindex")
    h.feed('<meta name="Googlebot" content="NOINDEX">')
    assert h.noindex()
    print("4 parser checks plus header check passed; offline self-test, not a live audit.")

if __name__ == "__main__":
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("--self-test", action="store_true")
    if args.parse_args().self_test:
        self_test()
    else:
        try:
            result = audit()
            print(json.dumps(result, indent=2))
            sys.exit(0 if result["passed"] else 1)
        except (OSError, ValueError, ET.ParseError) as exc:
            print(json.dumps({"error": str(exc), "passed": False}))
            sys.exit(2)
