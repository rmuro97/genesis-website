import json, sys, datetime, os

# Builds the scan document from /tmp/news.json (harvester) + /tmp/ideas.json (the analyst's draft) + verified prices.
# Lists come from the app DB: lists/conviction saved to $PDB/lists/conviction.json. Usage: python3 buildscan.py "<label>"
PDB = os.environ.get("PDB", "/tmp/pdb")
TMP = os.environ.get("TMP_DIR", "/tmp")
OUTLETS = {"MarketWatch", "Seeking Alpha", "Reuters", "Bloomberg", "CNBC", "WSJ", "Barron's", "FT", "Economist", "Fox Business",
           "NYTimes", "Washington Post", "Nikkei Asia", "Euronews", "Al Jazeera", "The National"}
CV = json.load(open(f"{PDB}/lists/conviction.json"))
CV = CV.get("data", CV) if isinstance(CV.get("data"), dict) else CV
LISTS = {l["key"]: l["tickers"] for l in CV["lists"]}
TOP5 = LISTS.get("top5", [])
DIPS = LISTS.get("dips", [])
STATUS = {"Intact", "Strengthening", "Watch", "Under pressure", "Broken"}
label = sys.argv[1]
news = json.load(open(f"{TMP}/news.json"))
draft = json.load(open(f"{TMP}/ideas.json"))
known = {i["url"] for i in news["items"]}
ok_url = lambda u: (u or "").startswith("https://") and "news.google." not in u
ideas, dropped = [], []
ONLIST = {t for l in LISTS.values() for t in l}
for x in draft.get("ideas", []):
    url = x.get("url") or ""
    if x.get("ticker") not in ONLIST:  # focus-v6: our names only; put peer news on the listed name as a read-through card
        dropped.append((x.get("ticker"), x.get("source"), "not on his lists: rewrite as a read-through card on the listed name"))
        continue
    if x.get("source") not in OUTLETS or not url.startswith("https://"):
        dropped.append((x.get("ticker"), x.get("source"), "source/url"))
        continue
    if "news.google." in url:
        dropped.append((x.get("ticker"), x.get("source"), "news-index link: WebSearch the exact headline on the outlet's site, put its own URL in /tmp/ideas.json, re-run"))
        continue
    x["in_wire"] = url in known
    ideas.append(x)
ideas.sort(key=lambda x: x.get("rank") or 99)
for i, x in enumerate(ideas, 1):
    x["rank"] = i
# verified prices (saved by ArtifactData "get" prices/latest with out_dir /tmp/pdb) fill the numbers, so none are typed by hand
px = {}
for p in (f"{PDB}/prices/latest.json", f"{TMP}/prices_doc.json"):
    if os.path.exists(p):
        d = json.load(open(p))
        d = d.get("data", d) if isinstance(d.get("data"), dict) else d
        px = {r["ticker"]: dict(r) for r in d.get("tickers", [])}
        break
# the app's price job can drop 52-week highs and earnings dates: fill them from lists/conviction meta
META = CV.get("meta", {})
for t, r in px.items():
    m = META.get(t, {})
    for k in ("hi", "hiDate", "earn", "earnLast"):
        if r.get(k) is None and m.get(k) is not None:
            r[k] = m[k]
    if r.get("offHi") is None and r.get("hi") and r.get("price"):
        r["offHi"] = round((r["price"] / r["hi"] - 1) * 100, 1)
# TOP 5 thesis check: one entry per Top 5 name, every scan, news or not
top5, missing = [], []
given = {(t.get("ticker") or "").upper(): t for t in draft.get("top5", [])}
for t in TOP5:
    e = given.get(t)
    if not e or not e.get("summary"):
        missing.append(t)
        continue
    e["ticker"] = t
    if e.get("status") not in STATUS:
        e["status"] = "Watch"
    e["sources"] = [s for s in e.get("sources", []) if s.get("source") in OUTLETS and ok_url(s.get("url"))][:4]
    r = px.get(t, {})
    for k in ("price", "chg", "v", "hi", "hiDate", "offHi", "earn", "earnLast"):
        if r.get(k) is not None:
            e[k] = r[k]
    top5.append(e)
dipflags = []
for t in DIPS:
    r = px.get(t, {})
    o = r.get("offHi")
    if o is None:
        continue
    if o <= -50:
        dipflags.append({"ticker": t, "flag": "past50", "offHi": o})
    elif o > -15:
        dipflags.append({"ticker": t, "flag": "recovered", "offHi": o})
now = datetime.datetime.now(datetime.timezone.utc)
wire = [{k: i.get(k) or [] if k in ("peers", "rt") else i[k] for k in ("source", "title", "url", "published", "tickers", "peers", "rt")}
        for i in news["items"] if i["tickers"] or i.get("peers")][:220]
events = news.get("events", [])[:40]
# FOCUS (focus-v6): every lead the harvester flagged must be addressed — an idea card, the Top 10 check, or a "checked" note
focus = news.get("focus", [])
checked = draft.get("checked", {}) or {}
covered = {x.get("ticker") for x in ideas} | {e["ticker"] for e in top5} | set(checked)
LEADSIG = ("LEAD", "DIVERGENCE", "UNEXPLAINED")
open_leads = [f["ticker"] for f in focus if f.get("signal") in LEADSIG and f["ticker"] not in covered]
for f in focus:
    f["addressed"] = f["ticker"] in covered
    if f["ticker"] in checked:
        f["checked"] = checked[f["ticker"]]
    r = px.get(f["ticker"], {})
    f["earn"] = f.get("earn") or r.get("earn")
    f["earnLast"] = f.get("earnLast") or r.get("earnLast")
    f["offHi"] = r.get("offHi")
doc = {"ts": now.strftime("%Y-%m-%dT%H:%M:%SZ"), "label": label, "live": True, "backdrop": draft["backdrop"],
       "top5": top5, "dipflags": dipflags, "ideas": ideas, "algo": news.get("algo", "v5"),
       "focus": [{k: f.get(k) for k in ("ticker", "list", "order", "priority", "signal", "move", "score", "n", "rt_n", "cats", "earn", "earnLast",
                                       "offHi", "addressed", "checked", "top")} for f in focus],
       "coverage": {"outlets": len(news["outlets"]), "headlines": news["headlines"], "since": news["window_start"],
                    "names": len(news["tickers"]), "peers": news.get("peers", {}), "by_outlet": news["outlets"]},
       "wire": wire, "events": events}
json.dump(doc, open(f"{TMP}/scan_doc.json", "w"))
print("DOC_ID", now.strftime("scan-%Y%m%d-%H%M"))
off = sorted({x.get("ticker") for x in ideas if x.get("wl") and x.get("ticker") not in px and x.get("ticker") not in {t for l in LISTS.values() for t in l}})
if off:
    print(f"FIX BEFORE WRITING: ideas marked wl:true for names not on his lists: {off} — set wl:false (key peer) or drop them, and re-run.")
if any("news-index" in d[2] for d in dropped):
    print("FIX BEFORE WRITING: some ideas carry a news-index link instead of the outlet's article URL — see dropped list; fix them and re-run this script.")
if open_leads:
    print(f"FIX BEFORE WRITING: focus leads not addressed: {open_leads} — give each an idea card (if a real catalyst) or a line in "
          f"ideas.json \"checked\": {{TICKER: 'what you checked and why no card'}}, and re-run.")
if missing:
    print(f"FIX BEFORE WRITING: Top 5 thesis check missing for {missing} — add a \"top5\" entry for every Top 5 name (even with no news) and re-run.")
if not px:
    print("NOTE: no prices file at /tmp/pdb/prices/latest.json — Top 5 numbers and dip flags left blank; save prices/latest there and re-run.")
print(f"focus {len(focus)} names · leads {[f['ticker'] for f in focus if f.get('signal') in LEADSIG]} · open {open_leads}")
print(f"top5 {len(top5)}/{len(TOP5)} ({', '.join(TOP5)}) · dip flags {[(f['ticker'], f['flag']) for f in dipflags]}")
print(f"ideas {len(ideas)} ({sum(1 for x in ideas if x.get('wl'))} watchlist, {sum(1 for x in ideas if x['in_wire'])} matched to the wire) · wire {len(wire)} · dropped {dropped}")
