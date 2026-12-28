# Second-feed replacement for pdf/fetch.py, rep/fetch_consensus.py and rep/fetch_targets.py while Nasdaq is down.
# Writes pdf/hist.json, rep/consensus.json, rep/consensus_pt.json in the same formats. Run from reports/builder.
import json, sys, time, datetime as dt
from concurrent.futures import ThreadPoolExecutor
import sf
L = json.load(open("rep/lists_db.json"))
T = [t for l in L["lists"] for t in l["tickers"]]
ETF = {"LYTE", "DRAM", "NCLD", "EWT"}
def r(x):
    return (x or {}).get("raw") if isinstance(x, dict) else x
def one(t):
    o = {"t": t}
    try:
        o["hist"] = sf.closes(t)
    except Exception as e:
        o["herr"] = str(e)[:100]
    if t in ETF:
        return o
    try:
        s = sf.summary(t)
        f = s.get("financialData") or {}
        rt = [x for x in (s.get("recommendationTrend") or {}).get("trend", []) if x.get("period") == "0m"]
        rt = rt[0] if rt else {}
        if r(f.get("targetMeanPrice")):
            o["pt"] = {"lowPriceTarget": r(f.get("targetLowPrice")), "highPriceTarget": r(f.get("targetHighPrice")),
                       "priceTarget": round(r(f.get("targetMeanPrice")), 2), "buy": (rt.get("strongBuy") or 0) + (rt.get("buy") or 0),
                       "hold": rt.get("hold") or 0, "sell": (rt.get("sell") or 0) + (rt.get("strongSell") or 0), "n": r(f.get("numberOfAnalystOpinions"))}
        ce = (s.get("calendarEvents") or {}).get("earnings") or {}
        tr = [x for x in (s.get("earningsTrend") or {}).get("trend", []) if x.get("period") == "0q"]
        tr = tr[0] if tr else {}
        ee = tr.get("earningsEstimate") or {}
        ed = ce.get("earningsDate") or []
        ann, tm = "", ""
        if ed:
            ts = r(ed[0]); d = dt.datetime.utcfromtimestamp(ts)
            ann = d.strftime("%b %-d, %Y")
            if not ce.get("isEarningsDateEstimate"):
                tm = "AMC" if d.hour >= 20 else "BMO" if 10 <= d.hour <= 14 else ""
        eps = r(ee.get("avg")) or r(ce.get("earningsAverage"))
        o["cons"] = {"ann": ann, "eps": f"{eps:.2f}" if eps is not None else None, "n": str(r(ee.get("numberOfAnalysts")) or "") or None,
                     "time": tm, "status": "expected" if ann else "", "prior": f"{r(ee.get('yearAgoEps')):.2f}" if r(ee.get("yearAgoEps")) is not None else None,
                     "est": bool(ce.get("isEarningsDateEstimate")), "qend": tr.get("endDate")}
    except Exception as e:
        o["serr"] = str(e)[:100]
    return o
H, K, P = {}, {}, {}
with ThreadPoolExecutor(5) as ex:
    for o in ex.map(one, T):
        t = o["t"]
        if "hist" in o: H[t] = o["hist"]
        if "cons" in o: K[t] = o["cons"]
        P[t] = o.get("pt")
        print(t, len(o.get("hist", [])), o.get("hist", [[None]])[-1], o.get("cons"), o.get("pt"), o.get("herr", ""), o.get("serr", ""))
json.dump(H, open("pdf/hist.json", "w"))
json.dump(K, open("rep/consensus.json", "w"), indent=1)
json.dump(P, open("rep/consensus_pt.json", "w"), indent=1)
