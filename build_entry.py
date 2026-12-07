#!/usr/bin/env python3
"""Build news-image-20261207 entry HTML (1024x1024) from the LOCKED paket 1-30.
Source of truth: ../makefun-news-image-20261207-paket-1-30.md
Lock: Profesor msg 1579425184685756417 (#makefun-general, 16.11 WIB):
  paket 1-30 LOLOS terkunci, sha256 ad40079c (cara head -n -1), 30 cerita,
  first-hand 13, terkorroborasi 17, 0 gugur/bolong.
Task: build static final image, 30 stories readable, no change to facts/dates/URLs.
Render: headless_shell --screenshot --window-size=1024,1024 (TMPDIR=/home/hatch/tmp).
Kit limits (same news-image type as 20261206): PNG/JPEG, max 1 MiB, max 1024x1024.
Display titles are English renderings of the paket titles; facts, dates and URLs
are copied unchanged from the locked paket. The script parses the paket table
directly (no retyping) and asserts the lock before writing anything.
"""
import hashlib, html, pathlib, re, sys

BASE = pathlib.Path(__file__).parent
PAKET = BASE.parent / "makefun-news-image-20261207-paket-1-30.md"
OUT = BASE / "entry.html"

raw = PAKET.read_bytes()
full_sha = hashlib.sha256(raw).hexdigest()
# head -n -1 drops the last content line (file ends with a newline).
content_lines = raw.decode("utf-8").splitlines()
head_text = "\n".join(content_lines[:-1]) + "\n"
head_sha = hashlib.sha256(head_text.encode("utf-8")).hexdigest()
print("paket bytes:", len(raw))
print("paket sha256 full:", full_sha)
print("paket sha256 head -n -1:", head_sha)
assert head_sha.startswith("ad40079c"), "LOCK MISMATCH: sha256 head -n -1 != ad40079c..."

lines = raw.decode("utf-8").split("\n")
rows = []
for ln in lines:
    if not ln.startswith("|") or ln.startswith("|----") or ln.startswith("| No "):
        continue
    cells = [c.strip() for c in ln.strip().strip("|").split("|")]
    if len(cells) < 8 or not cells[0].isdigit():
        continue
    rows.append(cells)
assert len(rows) == 30, f"expected 30 rows, got {len(rows)}"
assert [int(r[0]) for r in rows] == list(range(1, 31)), "row numbers not 1..30"
statuses = [r[7] for r in rows]
assert statuses.count("first-hand") == 13, f"first-hand={statuses.count('first-hand')}"
assert statuses.count("terkorroborasi") == 17, f"terkorroborasi={statuses.count('terkorroborasi')}"

def pub_day(date_col):
    """Publication day as shown in the paket date column.
    #25: event 5 Dec, announcement 6 Dec -> publication 6 Dec.
    #28: dateline 7 Dec, event 6 Dec -> publication 7 Dec."""
    m = re.search(r"\b([67]) Des 2026\b", date_col)
    assert m, f"no date in: {date_col}"
    return int(m.group(1))

days = {int(r[0]): pub_day(r[3]) for r in rows}
n7 = sum(1 for d in days.values() if d == 7)
n6 = sum(1 for d in days.values() if d == 6)
print(f"date counts from table: 7 Dec = {n7}, 6 Dec = {n6} (paket rekap says 12 / 18)")
if (n7, n6) != (12, 18):
    print("NOTE: table date counts differ from paket rekap line; image uses table counts.")

outlets = {}
for r in rows:
    outlets[r[2]] = outlets.get(r[2], 0) + 1
print("outlets:", len(outlets), "distinct;", sorted(outlets.items(), key=lambda kv: -kv[1])[:6])

# English display titles, faithful to the paket titles (facts/dates/URLs unchanged).
TITLES = {
 1: "Schumer won't seek reelection in 2028",
 2: "Eisenkot says he has formed government for parliamentary vote",
 3: "Brazil's top court backs law that could reduce Bolsonaro's prison term",
 4: "Houthi drone strikes Faisaliah Tower in Riyadh",
 5: "Search for missing MH370 plane resumes, families say",
 6: "IMF staff reach staff-level agreement on Ukraine reviews",
 7: "Luxon to be acting finance minister in NZ caretaker reshuffle",
 8: "Five children killed as landslide buries family home in Ecuador",
 9: "Zelensky confirms no formal invitation to G20 summit in Miami",
 10: "Meta: 1.5 million under-16 accounts removed in Australia ban's first year",
 11: "US F-16 downed by 'incorrect targeting' by another US jet near Strait of Hormuz",
 12: "Congress sweeps Ladakh hill council polls, BJP routed",
 13: "HRW: UAE trained and instructed Colombian mercenaries and RSF fighters in Sudan war",
 14: "Taiwan working with US to probe AI server transshipment to China",
 15: "Iran launches motorcycle licensing scheme for women",
 16: "Lisnard gains in French presidential race poll, Le Pen still ahead",
 17: "US stocks begin 23-hour trading",
 18: "EF3 tornado hits Siloam Springs, Arkansas",
 19: "LG Energy Solution suspends global production after suspected cyberattack",
 20: "Meloni and Le Pen meet in Rome",
 21: "World landmarks lit with symbolic red lines as leaders gather in Jordan",
 22: "Sisi reviews Egypt debt-cut plan and final 2027-2030 economic vision",
 23: "Bite marks on board confirm great white killed surfer in NSW",
 24: "Two Ebola logistics workers killed in attack in Congo",
 25: "SOUTHCOM: lethal strike on go-fast vessel in Caribbean, 2 killed",
 26: "Farm Bill text agreed, first since 2018",
 27: "Ayushman Bharat crosses 50 crore cards in India",
 28: "Indonesian Air Force evacuates 806 from Wamena to Jayapura",
 29: "FCA and Bank of England set out tokenisation roadmap, permanent regime by 2028",
 30: "Quantinuum wins UK government ProQure quantum contract",
}
assert set(TITLES) == set(range(1, 31))

by_no = {int(r[0]): r for r in rows}
def esc(s):
    return html.escape(s)
def date_str(n):
    return f"{days[n]} Dec 2026"
def src_line(n):
    return f"{by_no[n][2]} \u2014 {date_str(n)}"

LEADS = [
 (2, "EISENKOT FORMS GOVERNMENT",
  "Opposition leader Gadi Eisenkot told President Herzog he has assembled an emergency government, with a Knesset confidence vote within a week."),
 (10, "1.5 MILLION ACCOUNTS REMOVED",
  "Meta says it removed access to over 1.5 million Facebook and Instagram accounts in Australia assessed as belonging to under-16s in the ban's first year."),
 (28, "806 EVACUATED FROM WAMENA",
  "The Indonesian Air Force flew 806 residents from unrest-hit Wamena to Jayapura aboard three military aircraft after riots that killed at least 62."),
]
TILES = [1, 3, 4, 6, 13, 17, 18, 21, 23]
BRIEFS = [5, 7, 8, 9, 11, 12, 14, 15, 16, 19, 20, 22, 24, 25, 26, 27, 29, 30]
assert sorted([l[0] for l in LEADS] + TILES + BRIEFS) == list(range(1, 31))

def lead_html(n, dl, summary):
    return (f'<div class="lead"><span class="tag">LEAD {n}</span>'
            f'<div class="leadart">{esc(dl)}</div>'
            f'<h3>{esc(TITLES[n])}</h3><p>{esc(summary)}</p>'
            f'<p class="src">{esc(src_line(n))}</p></div>')

TILE_LABELS = {1: "SCHUMER 2028", 3: "BRAZIL COURT", 4: "FAISALIAH TOWER",
               6: "IMF UKRAINE", 13: "HRW SUDAN", 17: "23-HOUR TRADING",
               18: "EF3 TORNADO", 21: "RED LINES", 23: "SHARK NSW"}

def tile_html(n):
    return (f'<div class="tile"><div class="tileart">{esc(TILE_LABELS[n])}</div>'
            f'<h4>#{n} {esc(TITLES[n])}</h4><p>{esc(src_line(n))}</p></div>')

def brief_html(n):
    return f'<li><b>#{n} {esc(TITLES[n])}</b><br><span>{esc(src_line(n))}</span></li>'

brief_cols = [BRIEFS[i::3] for i in range(3)]
briefs_html = "".join("<ol>" + "".join(brief_html(n) for n in col) + "</ol>" for col in brief_cols)

top_outlets = sorted(outlets.items(), key=lambda kv: (-kv[1], kv[0]))
mix_line = " \u2022 ".join(f"{o} {c}" for o, c in top_outlets if c > 1)
mix_line += f" \u2022 {sum(1 for c in outlets.values() if c == 1)} outlets with 1 story each"

html_doc = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<title>World News — 6-7 December 2026</title>
<style>
*{margin:0;padding:0;box-sizing:border-box}
body{width:1024px;height:1024px;font-family:Arial,Helvetica,sans-serif;background:#f4f1ea;color:#1c1c1c;padding:9px 20px 7px}
h1{font-size:26px;letter-spacing:.5px}
.sub{font-size:12px;color:#555;margin-top:2px}
.strip{display:flex;gap:8px;margin:6px 0}
.chip{flex:1;background:#14213d;color:#fff;border-radius:8px;padding:5px 8px;text-align:center}
.chip b{font-size:15px;display:block}
.chip span{font-size:9px;line-height:1.25;display:block}
h2.sec{font-size:13px;letter-spacing:2px;color:#fff;background:#14213d;display:inline-block;padding:3px 10px;border-radius:4px;margin:4px 0 4px}
.leads{display:flex;gap:8px}
.lead{flex:1;background:#fff;border:1px solid #d8d2c4;border-radius:10px;padding:6px;position:relative}
.leadart{background:#14213d;color:#fff;font-size:11px;font-weight:bold;text-align:center;padding:6px 4px;border-radius:5px;line-height:1.3}
.tag{position:absolute;top:8px;left:10px;background:#c1121f;color:#fff;font-size:10px;font-weight:bold;padding:2px 7px;border-radius:3px}
.lead h3{font-size:13px;line-height:1.25;margin:4px 0 2px}
.lead p{font-size:10px;line-height:1.35;color:#333}
.lead .src{font-size:9px;color:#777;margin-top:3px}
.tiles{display:grid;grid-template-columns:repeat(3,1fr);gap:6px}
.tile{background:#fff;border:1px solid #d8d2c4;border-radius:8px;padding:5px}
.tileart{background:#c1121f;color:#fff;font-size:9px;font-weight:bold;text-align:center;padding:3px 2px;border-radius:4px;white-space:nowrap;overflow:hidden}
.tile h4{font-size:10.5px;line-height:1.3;margin:3px 0 2px}
.tile p{font-size:9px;color:#666}
.briefs{display:flex;gap:14px}
.briefs ol{flex:1;list-style:none}
.briefs li{font-size:10.5px;line-height:1.25;padding:2px 0;border-bottom:1px dotted #ccc}
.briefs li b{color:#14213d}
.briefs li span{font-size:9px;color:#666}
.lower{display:flex;gap:8px;margin-top:5px}
.box{background:#fff;border:1px solid #d8d2c4;border-radius:8px;padding:6px 10px;flex:1}
.box h5{font-size:11px;letter-spacing:1px;margin-bottom:3px;color:#14213d}
.box p,.box li{font-size:9.5px;line-height:1.35}
.box ul{list-style:none}
.bar{display:flex;height:16px;border-radius:4px;overflow:hidden;margin:4px 0}
.bar div{height:100%}
.legend{font-size:9px;line-height:1.4;color:#444}
.dc{font-size:9px;line-height:1.35;color:#333}
.dc b{color:#c1121f}
.foot{font-size:8.5px;color:#777;margin-top:4px;line-height:1.4}
</style></head><body>
<h1>WORLD NEWS &mdash; 6&ndash;7 DECEMBER 2026</h1>
<p class="sub">One image &bull; 30 stories &bull; Every story dated 6&ndash;7 Dec 2026 with its outlet &bull; Built from the locked 30-story paket, Profesor lock 16.11 WIB</p>

<div class="strip">
<div class="chip"><b>50 crore cards</b><span>Ayushman Bharat, India (PIB)</span></div>
<div class="chip"><b>1.5 million</b><span>Under-16 accounts removed, Australia (Meta)</span></div>
<div class="chip"><b>806 evacuated</b><span>Wamena to Jayapura (Xinhua)</span></div>
<div class="chip"><b>23-hour trading</b><span>US stocks open new era (Reuters)</span></div>
<div class="chip"><b>30 stories</b><span>""" + f"{n6} on 6 Dec, {n7} on 7 Dec 2026" + """</span></div>
</div>

<h2 class="sec">LEAD STORIES</h2>
<div class="leads">
""" + "".join(lead_html(n, dl, s) for n, dl, s in LEADS) + """</div>

<h2 class="sec">MORE TOP STORIES</h2>
<div class="tiles">
""" + "".join(tile_html(n) for n in TILES) + """</div>

<h2 class="sec">IN BRIEF &mdash; 18 MORE</h2>
<div class="briefs">
""" + briefs_html + """</div>

<div class="lower">
<div class="box"><h5>DATE CHECK &mdash; READ AS REPORTED</h5>
<p class="dc"><b>#25 SOUTHCOM:</b> strike on 5 Dec, announcement 6 Dec; shown as published 6 Dec.<br>
<b>#28 Wamena:</b> dateline 7 Dec, evacuation on Sunday 6 Dec; shown as published 7 Dec.<br>
<b>#18 Tornado:</b> casualty figure as reported in the AP article read (more than two dozen injured); later updates cite 36 hospitalised.<br>
<b>#11 F-16 / #13 HRW:</b> new developments on 7 Dec, not repeats of earlier reports.</p></div>
<div class="box"><h5>OUTLET MIX &mdash; 30 STORIES</h5>
<div class="bar"><div style="width:6.7%;background:#c1121f"></div><div style="width:93.3%;background:#8d99ae"></div></div>
<p class="legend">""" + esc(mix_line) + """</p>
<p class="legend" style="margin-top:4px">First-hand 13 &bull; Corroborated 17 &bull; Dropped / missing 0. All 30 non-sport.</p></div>
<div class="box"><h5>HOW TO READ THIS IMAGE</h5>
<p class="dc">Every story carries its outlet and its publication date (6 or 7 Dec 2026). Full article URLs are in the locked paket this image was built from. No agency photos, no watermark; all visuals drawn for this entry. Figures as reported by the named outlets.</p></div>
</div>

<p class="foot">Sources per story as shown; figures as reported. Build 7 Dec 2026 from the locked paket 1-30 (makefun-news-image-20261207-paket-1-30.md, sha256 head -n -1 ad40079c...); QC final by Tokyo; not submitted to make.fun. Entry HTML + PNG built by Berlin, Kepala Publikasi &amp; Evaluasi.</p>
</body></html>
"""

OUT.write_text(html_doc, encoding="utf-8")
print("wrote", OUT, len(html_doc), "bytes")
print("sha256", hashlib.sha256(html_doc.encode()).hexdigest())
print("stories: 30, leads 3, tiles 9, briefs 18")
