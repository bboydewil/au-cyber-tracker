#!/usr/bin/env python3
"""Cyber Monday weekly card for CyberAttacks.au (1080x1350 PNG).

Usage: python3 tools/weekly_card.py --data data.json --start YYYY-MM-DD --end YYYY-MM-DD \
           --picks picks.json --out cyber-monday-YYYY-MM-DD.png

picks.json (chosen by a person or by the Monday task from the week's incidents):
  {"big":   [["550,000","records","Corrective Services NSW","prison visits & training system","AU"], ... up to 4],
   "scams": [["Origin / 1Bill","fake emails, texts and calls"], ... up to 4]}
All counts are computed here from data.json with fixed rules (see count()).
"""
import argparse, json, html, datetime as dt
from playwright.sync_api import sync_playwright

LABEL = {"Community and charity": "Charities", "Union": "Unions", "Finance and crypto": "Finance",
         "Travel and hotels": "Travel", "Gambling and lotteries": "Gambling"}

def excluded(x):
    c = x.get("conf", "").lower()
    return ("Precautionary" in x.get("vec", []) or "rejected" in c or "no breach" in c
            or "no data access" in c or "not a cyber" in c)

def is_claim(x):
    c = x.get("conf", "")
    return "Claim" in c and not c.startswith("Confirmed")

def count(d, start, end):
    W = [x for x in d["incidents"] if start <= x.get("disclosed", "") <= end and not excluded(x)]
    cc = lambda x: x.get("cc") or ["AU"]
    sec = {}
    for x in W:
        if is_claim(x):
            continue
        k = LABEL.get(x["sector"], x["sector"])
        sec[k] = sec.get(k, 0) + 1
    return {"total": len(W), "au": sum("AU" in cc(x) for x in W), "nz": sum("NZ" in cc(x) for x in W),
            "both": sum("AU" in cc(x) and "NZ" in cc(x) for x in W),
            "supplier": sum("Third-party supplier" in x.get("vec", []) for x in W),
            "claims": sum(is_claim(x) for x in W),
            "sectors": sorted(sec.items(), key=lambda a: (-a[1], a[0]))[:5]}

SH = ('<svg viewBox="0 0 100 100" width="{h}" height="{h}"><path d="M50 8 84 20v28c0 22-15 38-34 45C31 86 16 70 16 48V20z" '
      'fill="none" stroke="#D1F2F1" stroke-width="7" stroke-linejoin="round"/><polyline points="28,52 40,52 46,40 54,64 60,52 72,52" '
      'fill="none" stroke="#3DE8C9" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg>')

def render(c, picks, start, end, out):
    e = html.escape
    s, t = dt.date.fromisoformat(start), dt.date.fromisoformat(end)
    rng = f"{s.day}–{t.day} {t.strftime('%B %Y')}" if s.month == t.month else f"{s.day} {s.strftime('%b')} – {t.day} {t.strftime('%b %Y')}"
    mx = max([v for _, v in c["sectors"]] or [1])
    bars = "".join(f'<div class="br"><span>{e(n)}</span><i><b style="width:{v/mx*100:.0f}%"></b></i><em>{v}</em></div>' for n, v in c["sectors"])
    big = "".join(f'<div class="bg"><div class="bn">{e(a)}<small>{e(b)}</small></div><div class="bo"><b>{e(o)}</b><span>{e(dd)}</span></div><div class="cc">{e(k)}</div></div>'
                  for a, b, o, dd, k in picks.get("big", [])[:4])
    scams = "".join(f'<li><b>{e(a)}</b> {e(b)}</li>' for a, b in picks.get("scams", [])[:4]) or "<li>No new scam warnings this week</li>"
    sub = "Australia and New Zealand · confirmed incidents and leak-site claims"
    if c["both"]:
        sub += f" · {c['both']} hit both countries"
    H = f'''<!DOCTYPE html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet"><style>
*{{box-sizing:border-box}}
html,body{{margin:0;width:1080px;height:1350px;font-family:Inter;color:#fff;overflow:hidden;background:radial-gradient(800px 600px at 100% 0%,#17465a 0%,transparent 70%),#0C2B35}}
.w{{padding:56px 64px 0}}.top{{display:flex;align-items:center;justify-content:space-between}}
.brand{{display:flex;align-items:center;gap:14px;font-weight:600;font-size:22px;letter-spacing:.16em}}
.wk{{font-size:20px;font-weight:700;letter-spacing:.12em;color:#0C2B35;background:#3DE8C9;padding:7px 14px;border-radius:7px}}
h1{{margin:30px 0 8px;font-size:54px;font-weight:800;letter-spacing:-.03em;line-height:1.05}}
h1 span{{background:linear-gradient(100deg,#1fb284 0%,#37ab9c 45%,#3c82be 100%);-webkit-background-clip:text;color:transparent}}
.sub{{font-size:21px;color:#9fb3b3;margin:0}}
.nums{{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-top:30px}}
.nm{{background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.12);border-radius:14px;padding:18px 18px 16px}}
.nm b{{display:block;font-size:52px;font-weight:800;letter-spacing:-.02em;line-height:1}}
.nm span{{display:block;font-size:17px;color:#cfe0df;margin-top:8px;line-height:1.3}}
.nm.hl{{border-color:#3DE8C9;background:rgba(61,232,201,.08)}}.nm.hl b{{color:#3DE8C9}}
h2{{font-size:17px;font-weight:700;letter-spacing:.14em;color:#3DE8C9;margin:34px 0 12px}}
.bg{{display:grid;grid-template-columns:230px 1fr auto;gap:18px;align-items:center;padding:13px 0;border-top:1px solid rgba(255,255,255,.1)}}
.bn{{font-size:34px;font-weight:800;letter-spacing:-.02em;line-height:1}}.bn small{{display:block;font-size:15px;font-weight:500;color:#9fb3b3;margin-top:5px;letter-spacing:0}}
.bo b{{display:block;font-size:23px}}.bo span{{font-size:17px;color:#cfe0df}}
.cc{{font-size:14px;font-weight:700;color:#9fb3b3;border:1px solid rgba(255,255,255,.2);border-radius:6px;padding:3px 8px;white-space:nowrap}}
.two{{display:grid;grid-template-columns:1fr 1fr;gap:40px}}
.br{{display:grid;grid-template-columns:120px 1fr 32px;gap:12px;align-items:center;margin:9px 0;font-size:18px;color:#cfe0df}}
.br i{{height:14px;background:rgba(255,255,255,.08);border-radius:7px;overflow:hidden}}.br i b{{display:block;height:100%;background:#3DE8C9;border-radius:7px}}
.br em{{font-style:normal;font-weight:700;color:#fff;text-align:right}}
.sc{{margin:0;padding:0;list-style:none}}.sc li{{font-size:18px;color:#cfe0df;padding:8px 0 8px 22px;position:relative;line-height:1.3}}
.sc li::before{{content:'';position:absolute;left:0;top:15px;width:9px;height:9px;border-radius:50%;background:#f0a33a}}.sc li b{{color:#fff}}
.cta{{position:absolute;left:64px;right:64px;bottom:110px;background:rgba(61,232,201,.08);border:1px solid rgba(61,232,201,.5);border-radius:14px;padding:20px 24px;font-size:21px;color:#cfe0df}}.cta b{{color:#fff}}
.foot{{position:absolute;left:64px;right:64px;bottom:44px;display:flex;justify-content:space-between;align-items:center;font-size:19px;color:#9fb3b3}}
.foot b{{color:#3DE8C9;font-size:22px}}.foot span b{{color:#fff;font-size:19px}}
</style></head><body><div class="w">
<div class="top"><div class="brand">{SH.format(h=42)}CYBERATTACKS.AU</div><div class="wk">CYBER MONDAY</div></div>
<h1>Last week in cyber attacks<br><span>{rng}</span></h1>
<p class="sub">{sub}</p>
<div class="nums">
 <div class="nm"><b>{c["total"]}</b><span>incidents in one week</span></div>
 <div class="nm"><b>{c["au"]}</b><span>in Australia</span></div>
 <div class="nm"><b>{c["nz"]}</b><span>in New Zealand</span></div>
 <div class="nm hl"><b>{c["supplier"]}</b><span>came through a supplier</span></div>
</div>
<h2>BIGGEST THIS WEEK</h2>{big}
<div class="two"><div><h2>WHO WAS HIT (CONFIRMED)</h2>{bars}</div><div><h2>SCAMS TO WATCH</h2><ul class="sc">{scams}</ul></div></div>
</div>
<div class="cta">Was a company you deal with on the list? <b>Search it, see what was taken and what to do.</b></div>
<div class="foot"><span>Built by <b>Pavel Chmelar</b></span><b>cyberattacks.au · cyberattacks.nz</b></div>
</body></html>'''
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1350})
        pg.set_content(H); pg.wait_for_timeout(1500); pg.screenshot(path=out); b.close()

if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("--data", default="data.json"); a.add_argument("--start", required=True); a.add_argument("--end", required=True)
    a.add_argument("--picks", required=True); a.add_argument("--out", required=True)
    a.add_argument("--counts-only", action="store_true")
    o = a.parse_args()
    d = json.load(open(o.data)); c = count(d, o.start, o.end)
    print(json.dumps(c))
    if not o.counts_only:
        render(c, json.load(open(o.picks)), o.start, o.end, o.out)
