#!/usr/bin/env python3
"""Buyer-style static test for LocalBiz template (webapp-testing skill, static branch).
Stdlib only — Playwright/Chromium too heavy for this box; static HTML needs no server.
Usage: python3 test_template_static.py [path-to-index.html]
Exit 0 = all pass, 1 = flaws found (report lists them)."""
import re, sys
from html.parser import HTMLParser
from pathlib import Path

class P(HTMLParser):
    def __init__(self):
        super().__init__(); self.tags=[]; self.links=[]; self.imgs=[]; self.metas=[]; self.title=""; self._t=False; self.h1=0; self.text=[]
    def handle_starttag(self, tag, attrs):
        d=dict(attrs); self.tags.append(tag)
        if tag=="a": self.links.append(d.get("href",""))
        if tag=="img": self.imgs.append(d)
        if tag=="meta": self.metas.append(d)
        if tag=="h1": self.h1+=1
        if tag=="title": self._t=True
    def handle_endtag(self, tag):
        if tag=="title": self._t=False
    def handle_data(self, data):
        if self._t: self.title+=data
        self.text.append(data)

def main():
    path = Path(sys.argv[1] if len(sys.argv)>1 else Path(__file__).parent.parent/"template"/"index.html")
    html = path.read_text(encoding="utf-8", errors="replace")
    p=P(); p.feed(html)
    checks=[]
    def chk(name, ok, detail=""): checks.append((name, bool(ok), detail))
    chk("title present & specific", len(p.title.strip())>=10, repr(p.title.strip()[:60]))
    chk("viewport meta (mobile buyer)", any(m.get("name")=="viewport" for m in p.metas))
    chk("html lang set", bool(re.search(r'<html[^>]+lang=', html, re.I)))
    chk("exactly one h1", p.h1==1, f"h1={p.h1}")
    chk("WhatsApp CTA present", any("wa.me" in h for h in p.links))
    chk("tap-to-call present", any(h.startswith("tel:") for h in p.links))
    chk("all imgs have alt", all("alt" in i for i in p.imgs), f"imgs={len(p.imgs)}")
    placeholders = re.findall(r"X{4,}|Your\+Business|Lorem ipsum|TODO", html)
    chk("no buyer-blocking placeholders left", not placeholders, f"{len(placeholders)} found: {placeholders[:3]}")
    chk("no empty hrefs", all(h.strip() for h in p.links), f"links={len(p.links)}")
    failed=[c for c in checks if not c[1]]
    for n,ok,d in checks: print(f"{'PASS' if ok else 'FAIL'}  {n}  {d}")
    print(f"RESULT: {len(checks)-len(failed)}/{len(checks)} pass · {len(failed)} flaws · file={path.name} ({path.stat().st_size} bytes)")
    return 1 if failed else 0

if __name__=="__main__": sys.exit(main())
