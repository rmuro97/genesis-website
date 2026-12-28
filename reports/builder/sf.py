# Second market-data feed. The builder falls back to it while Nasdaq's API is unreachable (down since Dec 17, 2026).
# Never cite it in the report. Pages say "single feed" for prices and options pulled through here.
import json, os, subprocess, time, datetime as dt

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"
JAR = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".sf_jar")
_CR = None


def _curl(u, jar=True):
    a = ["curl", "-sS", "--fail", "-m", "30", "-A", UA]
    if jar:
        a += ["-b", JAR, "-c", JAR]
    return subprocess.run(a + [u], capture_output=True, check=True).stdout


def crumb():
    global _CR
    if _CR:
        return _CR
    subprocess.run(["curl", "-s", "-m", "20", "-A", UA, "-c", JAR, "-o", "/dev/null", "https://fc.yahoo.com/"])
    _CR = _curl("https://query2.finance.yahoo.com/v1/test/getcrumb").decode().strip()
    return _CR


def get(u, needs_crumb=True):
    err = None
    for a in range(4):
        try:
            if needs_crumb:
                u2 = u + ("&" if "?" in u else "?") + "crumb=" + crumb()
            else:
                u2 = u
            return json.loads(_curl(u2))
        except Exception as e:
            err = e
            time.sleep(2 + 2 * a)
            global _CR
            _CR = None
    raise err


def closes(t, days=110):
    """[(date iso, close, high, low)] of split-adjusted daily bars (regular session)."""
    r = get(f"https://query1.finance.yahoo.com/v8/finance/chart/{t}?range=6mo&interval=1d", False)["chart"]["result"][0]
    q = r["indicators"]["quote"][0]
    out = []
    for ts, c, h, l in zip(r["timestamp"], q["close"], q["high"], q["low"]):
        if c is None:
            continue
        d = (dt.datetime.utcfromtimestamp(ts) + dt.timedelta(hours=r["meta"].get("gmtoffset", -18000) / 3600)).date()
        out.append((d.isoformat(), round(c, 4), round(h or c, 4), round(l or c, 4)))
    cut = (dt.date.today() - dt.timedelta(days=days)).isoformat()
    # one row per day, last wins
    m = {}
    for row in out:
        m[row[0]] = row
    return [m[k] for k in sorted(m) if k >= cut]


def expiries(t):
    d = get(f"https://query2.finance.yahoo.com/v7/finance/options/{t}")["optionChain"]["result"][0]
    return [dt.datetime.utcfromtimestamp(x).date() for x in d["expirationDates"]], d.get("quote") or {}


def chain(t, exp):
    """calls, puts for one expiry date (each a list of dicts with strike, bid, ask, openInterest, volume)."""
    ep = int(dt.datetime(exp.year, exp.month, exp.day, tzinfo=dt.timezone.utc).timestamp())
    d = get(f"https://query2.finance.yahoo.com/v7/finance/options/{t}?date={ep}")["optionChain"]["result"][0]
    o = (d.get("options") or [{}])[0]
    return o.get("calls") or [], o.get("puts") or []


def summary(t):
    r = get(f"https://query2.finance.yahoo.com/v10/finance/quoteSummary/{t}?modules=financialData,recommendationTrend,earningsTrend,calendarEvents")
    return r["quoteSummary"]["result"][0]
