# Second-feed replacement for iv/fetch_iv.py while Nasdaq is down: same computation, same iv/iv.json format.
# Quotes are the second feed's last bid/ask (the last close). Run from reports/builder: python3 alt_iv.py
import json, math, sys, datetime as dt
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, "iv"); sys.argv = [sys.argv[0], "."]
import sf
L = json.load(open("rep/lists_db.json")); T = [t for l in L["lists"] for t in l["tickers"]]
H = json.load(open("pdf/hist.json"))
PX = {t["ticker"]: t for t in json.load(open("p2/final/prices/latest.json"))["tickers"]}
K = json.load(open("rep/consensus.json"))
ASOF = dt.date.fromisoformat(max(r[-1][0] for r in H.values()))
R = 0.0385
def ncdf(x): return 0.5 * (1 + math.erf(x / math.sqrt(2)))
def bs(S, K_, T_, s, call):
    d1 = (math.log(S / K_) + (R + s * s / 2) * T_) / (s * math.sqrt(T_)); d2 = d1 - s * math.sqrt(T_)
    return S * ncdf(d1) - K_ * math.exp(-R * T_) * ncdf(d2) if call else K_ * math.exp(-R * T_) * ncdf(-d2) - S * ncdf(-d1)
def iv(price, S, K_, T_, call):
    lo, hi = 0.01, 5.0
    if price <= bs(S, K_, T_, lo, call) or price >= bs(S, K_, T_, hi, call): return None
    for _ in range(100):
        m = (lo + hi) / 2
        if bs(S, K_, T_, m, call) > price: hi = m
        else: lo = m
    return (lo + hi) / 2
def hv20(t):
    c = [r[1] for r in H[t]][-21:]; r = [math.log(c[i] / c[i - 1]) for i in range(1, len(c))]; m = sum(r) / len(r)
    return math.sqrt(sum((x - m) ** 2 for x in r) / (len(r) - 1)) * math.sqrt(252)
def run(t):
    S = H[t][-1][1]
    try:
        exps, _ = sf.expiries(t)
    except Exception as e:
        return t, None, f"FAIL {e}"
    res = {}
    for e in exps:
        if not (ASOF < e <= ASOF + dt.timedelta(days=62)): continue
        try:
            calls, puts = sf.chain(t, e)
        except Exception:
            continue
        P = {p["strike"]: p for p in puts}
        rows = []
        for c in calls:
            p = P.get(c["strike"])
            if not p: continue
            cb, ca, pb, pa = c.get("bid"), c.get("ask"), p.get("bid"), p.get("ask")
            if None in (cb, ca, pb, pa) or ca <= 0 or pa <= 0: continue
            rows.append(dict(k=c["strike"], c=(cb + ca) / 2, p=(pb + pa) / 2, cs=ca - cb, ps=pa - pb))
        if not rows: continue
        a = min(rows, key=lambda x: abs(x["k"] - S)); T_ = (e - ASOF).days / 365
        ivs = [x for x in (iv(a["c"], S, a["k"], T_, True), iv(a["p"], S, a["k"], T_, False)) if x]
        res[e.isoformat()] = dict(k=a["k"], c=round(a["c"], 2), p=round(a["p"], 2), straddle=round(a["c"] + a["p"], 2),
                                  move=round((a["c"] + a["p"]) / S * 100, 1), iv=round(sum(ivs) / len(ivs) * 100, 1) if ivs else None,
                                  spread=round((a["cs"] + a["ps"]) / (a["c"] + a["p"]) * 100, 1), dte=(e - ASOF).days)
    if not res: return t, None, "NO EXPIRIES"
    good = {e: v for e, v in res.items() if v["iv"]}
    bench = min(good, key=lambda e: abs(good[e]["dte"] - 30)) if good else None
    hv = hv20(t); nxt = PX[t].get("earn"); last = PX[t].get("earnLast"); tm = K.get(t, {}).get("time") or ""
    post = None
    if nxt:
        nd = dt.date.fromisoformat(nxt)
        for e in sorted(res):
            ed = dt.date.fromisoformat(e)
            if ed > nd or (ed == nd and tm == "BMO"): post = e; break
    hv_has_earn = bool(last) and dt.date.fromisoformat(last) >= dt.date.fromisoformat(H[t][-21][0])
    b = good.get(bench) if bench else None
    ratio = round(b["iv"] / (hv * 100), 2) if b else None
    verdict = None if ratio is None else ("Cheap" if ratio < 1.0 else "Normal" if ratio < 1.5 else "Expensive")
    o = dict(S=S, hv=round(hv * 100, 1), bench=bench, bench_iv=b["iv"] if b else None, bench_dte=b["dte"] if b else None,
             ratio=ratio, verdict=verdict, bench_has_earn=bool(nxt and bench and dt.date.fromisoformat(bench) >= dt.date.fromisoformat(nxt)),
             hv_has_earn=hv_has_earn, post=post, post_move=res[post]["move"] if post else None,
             post_straddle=res[post]["straddle"] if post else None, post_k=res[post]["k"] if post else None, lastTrade=f"{ASOF} close (single feed)", exps=res)
    return t, o, f"{t:5} S={S} HV={o['hv']} IV({bench})={o['bench_iv']} r={ratio} {verdict} post={post} move={o['post_move']}"
out = {}
with ThreadPoolExecutor(5) as ex:
    for t, o, msg in ex.map(run, T):
        print(msg, flush=True)
        if o: out[t] = o
json.dump(out, open("iv/iv.json", "w"), indent=1); print("done", len(out))
