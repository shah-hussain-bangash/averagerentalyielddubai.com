#!/usr/bin/env python3
"""Read-only JSON-LD syntax and type inventory on the canonical sitemap.

This is not Google's Rich Results Test or full Schema.org validation.
"""
import json
import sys
from html.parser import HTMLParser
from urllib.parse import urlsplit
import xml.etree.ElementTree as ET
from audit_site import BASE, fetch

class JSONLD(HTMLParser):
    def __init__(self):
        super().__init__()
        self.active = False
        self.buffer = []
        self.blocks = []
    def handle_starttag(self, tag, attrs):
        if tag == "script" and (dict(attrs).get("type") or "").lower().strip() == "application/ld+json":
            self.active = True
            self.buffer = []
    def handle_data(self, data):
        if self.active:
            self.buffer.append(data)
    def handle_endtag(self, tag):
        if tag == "script" and self.active:
            self.blocks.append("".join(self.buffer))
            self.active = False

def types(value):
    if isinstance(value, dict):
        raw = value.get("@type", [])
        if isinstance(raw, str):
            yield raw
        elif isinstance(raw, list):
            yield from (t for t in raw if isinstance(t, str))
        for child in value.values():
            yield from types(child)
    elif isinstance(value, list):
        for child in value:
            yield from types(child)

def summarize(body):
    p = JSONLD()
    p.feed(body)
    ts, errors = set(), []
    for idx, block in enumerate(p.blocks, 1):
        try:
            obj = json.loads(block)
            if not isinstance(obj, (dict, list)):
                raise ValueError("JSON-LD root is not an object or array")
            ts.update(types(obj))
        except ValueError as exc:
            errors.append({"block": idx, "error": str(exc)})
    return {"blocks": len(p.blocks), "types": sorted(ts), "json_errors": errors,
            "passed": bool(p.blocks and ts and not errors)}

def audit():
    status, _, xml = fetch(BASE + "/sitemap.xml")
    if status != 200:
        raise ValueError("Sitemap request failed")
    urls = [x.text for x in ET.fromstring(xml).findall("{*}url/{*}loc") if x.text]
    if not urls or any(urlsplit(u).scheme != "https" or urlsplit(u).netloc != urlsplit(BASE).netloc for u in urls):
        raise ValueError("Unexpected sitemap host or scheme")
    results = []
    for u in urls:
        status, _, body = fetch(u)
        row = summarize(body)
        row.update(url=u, http_status=status, passed=status == 200 and row["passed"])
        results.append(row)
    return {"scope": "Raw HTML JSON-LD syntax and type inventory; not Google rich results eligibility",
            "pages": results, "passed": len(urls) == 8 and len(set(urls)) == 8 and all(x["passed"] for x in results)}

if __name__ == "__main__":
    if "--self-test" in sys.argv:
        a = summarize('<script type="application/ld+json">{"@graph":[{"@type":"WebPage"},{"@type":["Thing","Article"]}]}</script>')
        assert a["passed"] and a["types"] == ["Article", "Thing", "WebPage"]
        assert not summarize('<script type="application/ld+json">broken</script>')["passed"]
        assert not summarize("<title>Empty</title>")["passed"]
        print("3 fixture checks passed")
    else:
        try:
            result = audit()
            print(json.dumps(result, indent=2))
            sys.exit(0 if result["passed"] else 1)
        except (OSError, ValueError, ET.ParseError) as exc:
            print(json.dumps({"error": str(exc), "passed": False}))
            sys.exit(2)
