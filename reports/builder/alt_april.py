# Second-feed version of iv/april.py while Nasdaq is down. Same screen and same output lines.
# Usage: python3 alt_april.py TICKER ... > iv/april.jsonl   (run from reports/builder)
import json, sys, datetime as dt
from concurrent.futures import ThreadPoolExecutor
import sf
src = open("iv/april.py").read().split("with ThreadPoolExecutor")[0]
G = {"__name__": "april_lib"}; exec(src, G)
H = json.load(open("pdf/hist.json")); PX = {t["ticker"]: t for t in json.load(open("p2/final/prices/latest.json"))["tickers"]}
TODAY = dt.date.fromisoformat(max(r[-1][0] for r in H.values()))  # quotes are the last close
G["TODAY"] = TODAY
def run(t):
    try:
        h = [(dt.date.fromisoformat(r[0]), r[1]) for r in H[t]]; S = h[-1][1]
        hv20, hv60 = G["hv"](h, 20), G["hv"](h, 60)
        exps, _ = sf.expiries(t)
        cand = [e for e in exps if dt.date(2027, 3, 1) <= e <= dt.date(2027, 5, 31)]
        by = {}
        for e in cand:
            calls, _ = sf.chain(t, e)
            for c in calls:
                b, a = c.get("bid"), c.get("ask")
                if not a or not b or a <= 0 or b <= 0: continue
                by.setdefault(e, []).append(dict(k=c["strike"], bid=b, ask=a, mid=(a + b) / 2, oi=int(c.get("openInterest") or 0), vol=int(c.get("volume") or 0)))
        if not by:
            return dict(t=t, verdict="No chain", close=round(S, 2), note="no listed calls between March and May 2027")
        EXP = G["EXP"]; LO, HI = G["LO"], G["HI"]
        apr = [e for e in by if e.month == 4]
        later = sorted(e for e in by if e > EXP and (e - EXP).days <= 45)
        exp = (EXP if EXP in by else apr[0]) if apr else (later[0] if later else max(e for e in by if e < EXP))
        rows = by[exp]; T = max((exp - TODAY).days, 1) / 365
        atm = min(rows, key=lambda x: abs(x["k"] - S)); atm_iv = G["iv"](atm["mid"], S, atm["k"], T)
        fit = [x for x in rows if LO <= x["ask"] <= HI]
        liquid = [x for x in fit if (x["ask"] - x["bid"]) / x["mid"] <= 0.15 and x["oi"] >= 100]
        pool = liquid or fit; otm = [x for x in pool if x["k"] >= S * 0.97]
        pick = min(otm or pool, key=lambda x: abs(x["k"] - S)) if pool else None
        o = dict(t=t, close=round(S, 2), exp=exp.isoformat(), april=exp == EXP, dte=(exp - TODAY).days, hv20=round(hv20, 1), hv60=round(hv60, 1),
                 atmStrike=atm["k"], atmIv=round(atm_iv * 100, 1) if atm_iv else None, atmCost=round(atm["ask"] * 100))
        if atm_iv:
            ratio = atm_iv * 100 / hv60
            o.update(ratio60=round(ratio, 2), ratio20=round(atm_iv * 100 / hv20, 2), verdict="Cheap" if ratio < 1 else "Normal" if ratio < 1.25 else "Expensive")
        else:
            o["verdict"] = "IV n/a"
        if pick:
            piv = G["iv"](pick["mid"], S, pick["k"], T); delta = G["bs"](S, pick["k"], T, piv)[1] if piv else None
            o["pick"] = dict(strike=pick["k"], ask=pick["ask"], bid=pick["bid"], cost=round(pick["ask"] * 100), breakeven=round(pick["k"] + pick["ask"], 2),
                             toBreakeven=round((pick["k"] + pick["ask"]) / S * 100 - 100, 1), otm=round(pick["k"] / S * 100 - 100, 1),
                             iv=round(piv * 100, 1) if piv else None, delta=round(delta, 2) if delta else None,
                             spread=round((pick["ask"] - pick["bid"]) / pick["mid"] * 100, 1), oi=pick["oi"], vol=pick["vol"], liquid=pick in liquid,
                             sizes=[n for n in range(G["NMIN"], G["NMAX"] + 1) if G["TMIN"] <= n * round(pick["ask"] * 100) <= G["TMAX"]])
        else:
            o["pick"] = None
            o["note"] = "ATM call costs ${:,.0f}; no strike between $100 and $1,000".format(atm["ask"] * 100) if atm["ask"] > HI else "no strike in budget"
        o["earn"] = None if t in G["ETF"] else PX[t].get("earn")
        o["spansEarnings"] = t not in G["ETF"]
        return o
    except Exception as e:
        return dict(t=t, verdict="Error", error=str(e)[:120])
with ThreadPoolExecutor(5) as ex:
    for o in ex.map(run, sys.argv[1:]):
        print(json.dumps(o)); sys.stdout.flush()
