# LocalBiz Kit v2 — buyer-style test report (15 Dec 2026, overnight)

Skill applied: webapp-testing (anthropics/skills, installed tonight via skillshub).
Branch used: static HTML (skill decision tree) — stdlib harness, no Playwright
(Chromium install too heavy for Altare small box; static file needs no server).
Harness: `tests/test_template_static.py` — exit 1 = flaws found.

## Result (actual run tonight)
```
PASS  title present & specific  'Your Business Name — honest local service in [Area]'
PASS  viewport meta (mobile buyer)
PASS  html lang set
PASS  exactly one h1  h1=1
PASS  WhatsApp CTA present
PASS  tap-to-call present
PASS  all imgs have alt  imgs=0
FAIL  no buyer-blocking placeholders left  4 found: XXXXXXXXXX x2, Your+Business
PASS  no empty hrefs  links=4
RESULT: 8/9 pass · 1 flaws · index.html (5426 bytes)
```

## Flaw → seller pre-delivery checklist (replace ALL before sale/delivery)
- `91XXXXXXXXXX` (wa.me, x2) → buyer's real WhatsApp number
- `+91XXXXXXXXXX` (tel:) → buyer's real phone
- `Your+Business+Name` (Google Maps q) → buyer's business name + area
- Title `[Area]` / “Your Business Name” → real name/area

Re-run after replacing: `python3 tests/test_template_static.py` → must be 9/9.

## Limits (honest)
- Static branch only: no JS-render, no screenshot, no link-liveness check.
- Dynamic/JS kits later: use with_server.py helper + Playwright on main Jarvis box.
Money: ₹0 · Sales: 0. No earning claimed.
