import json, re, subprocess, datetime, html, sys, os
from concurrent.futures import ThreadPoolExecutor
from email.utils import parsedate_to_datetime
from urllib.parse import quote
from zoneinfo import ZoneInfo

# FOCUS ALGORITHM v6 (Dec 21 2026, Ricky: "focus on OUR choices, not the market's"): the harvest is driven by his 43 names,
# not by market headlines. Every name gets its own searches (Top 10: 3 per name, others 2), outlet feeds are kept only where
# they mention a listed name, a key peer, or a Rule-3/policy macro item, and every headline is scored:
#   score = list weight (Top 10 3.0 · 2026 Portfolio 2.0 · Dip 1.6; read-through 0.5x) x catalyst weight (earnings/guidance 3.0,
#   deal/contract 2.8, analyst 2.5, regulatory/policy 2.5, company event 2.2, product 1.6, insider 1.4, price-move story 1.2,
#   other 1.0; market wraps x0.4) x specificity (named in headline 1.0, only in text 0.5; / sqrt(names tagged)) x freshness
#   (half-life 8h) x outlet weight (wire/primary 1.0, MarketWatch/Seeking Alpha 0.9, others 0.8).
# Each name then gets a LEAD SIGNAL by comparing its news with its price move (prices/latest):
#   LEAD = material news (catalyst >= 2.5, name in headline, summed score >= 2) but the stock has moved < 1.5%: not priced in yet, research first.
#   DIVERGENCE = good news and the stock fell >= 2%, or bad news and it rose >= 2%.
#   UNEXPLAINED = moved >= 3% with no material headline: find the cause.
#   PRICED = news and move agree. QUIET = no headline (Top 10 still gets a manual search).
# The FOCUS table ranks all 43 names by priority (score x 1.5 for LEAD / DIVERGENCE / UNEXPLAINED); the scan must
# address every lead. Original harvester notes:
# News harvester for Muro's Investing Analysis: pulls all 16 outlets' live feeds plus per-ticker searches restricted
# to them, keeps headlines since the previous session's 4 PM ET close and tags each with watchlist names, key peers
# (with their read-through watchlist names) and macro themes. The watchlist (tickers, names, news aliases) comes from
# the app DB: lists/conviction saved to $PDB/lists/conviction.json.
PDB = os.environ.get("PDB", "/tmp/pdb")
CV = json.load(open(f"{PDB}/lists/conviction.json"))
CV = CV.get("data", CV) if isinstance(CV.get("data"), dict) else CV
META = CV.get("meta", {})
ORDER = list(dict.fromkeys(t for l in CV["lists"] for t in l["tickers"]))

ET = ZoneInfo("America/New_York")
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36"
CN = "https://search.cnbc.com/rs/search/combinedcms/view.xml?partnerId=wrss01&id="
DJ = "https://feeds.content.dowjones.io/public/rss/"
FEEDS = [
    ("MarketWatch", DJ + "mw_topstories"), ("MarketWatch", DJ + "mw_realtimeheadlines"), ("MarketWatch", DJ + "mw_bulletins"),
    ("WSJ", DJ + "RSSMarketsMain"), ("WSJ", DJ + "RSSWSJD"), ("WSJ", DJ + "RSSWorldNews"), ("WSJ", DJ + "WSJcomUSBusiness"),
    ("Seeking Alpha", "https://seekingalpha.com/market_currents.xml"),
    ("CNBC", CN + "100003114"), ("CNBC", CN + "19854910"), ("CNBC", CN + "10001147"), ("CNBC", CN + "20910258"),
    ("CNBC", CN + "15839135"), ("CNBC", CN + "100727362"), ("CNBC", CN + "10000664"),
    ("FT", "https://www.ft.com/markets?format=rss"), ("FT", "https://www.ft.com/companies?format=rss"),
    ("FT", "https://www.ft.com/technology?format=rss"), ("FT", "https://www.ft.com/world?format=rss"),
    ("Bloomberg", "https://feeds.bloomberg.com/markets/news.rss"), ("Bloomberg", "https://feeds.bloomberg.com/technology/news.rss"),
    ("Bloomberg", "https://feeds.bloomberg.com/economics/news.rss"), ("Bloomberg", "https://feeds.bloomberg.com/politics/news.rss"),
    ("Reuters", "https://www.reuters.com/arc/outboundfeeds/news-sitemap/?outputType=xml"),
    ("Fox Business", "https://moxie.foxbusiness.com/google-publisher/markets.xml"),
    ("Fox Business", "https://moxie.foxbusiness.com/google-publisher/technology.xml"),
    ("Fox Business", "https://moxie.foxbusiness.com/google-publisher/economy.xml"),
    ("NYTimes", "https://rss.nytimes.com/services/xml/rss/nyt/Business.xml"),
    ("NYTimes", "https://rss.nytimes.com/services/xml/rss/nyt/Technology.xml"),
    ("NYTimes", "https://rss.nytimes.com/services/xml/rss/nyt/Economy.xml"),
    ("Washington Post", "https://feeds.washingtonpost.com/rss/business"),
    ("Washington Post", "https://feeds.washingtonpost.com/rss/business/technology"),
    ("Economist", "https://www.economist.com/finance-and-economics/rss.xml"),
    ("Economist", "https://www.economist.com/business/rss.xml"),
    ("Economist", "https://www.economist.com/science-and-technology/rss.xml"),
    ("Nikkei Asia", "https://asia.nikkei.com/rss/feed/nar"),
    ("Euronews", "https://www.euronews.com/rss?level=vertical&name=business"),
    ("Al Jazeera", "https://www.aljazeera.com/xml/rss/all.xml"),
    ("The National", "https://www.thenationalnews.com/arc/outboundfeeds/rss/category/business/?outputType=xml"),
    # news sitemaps: direct article links (so Barron's, Nikkei, etc. aren't left with news-index redirect links)
    ("Barron's", "https://www.barrons.com/bol_news_sitemap.xml"), ("Barron's", "https://www.barrons.com/bol_live_news_sitemap.xml"),
    ("Bloomberg", "https://www.bloomberg.com/sitemaps/news/latest.xml"), ("Seeking Alpha", "https://seekingalpha.com/sitemap_news.xml"),
    ("MarketWatch", "https://www.marketwatch.com/mw_news_sitemap.xml"),
]
DOMAINS = {"marketwatch.com": "MarketWatch", "seekingalpha.com": "Seeking Alpha", "reuters.com": "Reuters",
           "bloomberg.com": "Bloomberg", "cnbc.com": "CNBC", "wsj.com": "WSJ", "barrons.com": "Barron's", "ft.com": "FT",
           "economist.com": "Economist", "foxbusiness.com": "Fox Business", "nytimes.com": "NYTimes",
           "washingtonpost.com": "Washington Post", "asia.nikkei.com": "Nikkei Asia", "euronews.com": "Euronews",
           "aljazeera.com": "Al Jazeera", "thenationalnews.com": "The National"}
OUTLET_NAMES = {v.lower(): v for v in DOMAINS.values()} | {"the wall street journal": "WSJ", "financial times": "FT",
    "the new york times": "NYTimes", "the washington post": "Washington Post", "the economist": "Economist",
    "fox business": "Fox Business", "barron's": "Barron's", "barrons": "Barron's", "nikkei asia": "Nikkei Asia"}
WL = {t: META.get(t, {}).get("a") or [META.get(t, {}).get("n", t)] for t in ORDER}
QUERY = {t: META.get(t, {}).get("q") or META.get(t, {}).get("n", t) for t in ORDER}
MACRO = ["Fed ", "Federal Reserve", "FOMC", "Warsh", "rate hike", "rate cut", "inflation", "CPI", "PCE", "payroll", "jobs report",
         "unemployment", "Treasury", "yield", "tariff", "export control", "China", "Beijing", "Xi ", "Hormuz", "Iran", "oil price",
         "crude", "OPEC", "recession", "GDP", "ISM", "semiconductor", "chipmaker", "chip stocks", "AI data center", "data centre",
         "nuclear", "power grid", "electricity", "bitcoin", "crypto", "S&P 500", "Nasdaq", "Wall Street", "stocks", "shutdown",
         "earnings", "guidance", "downgrade", "upgrade", "price target", "consumer spending", "retail sales"]
# Key peers: their news is a read-through for watchlist names (Marvell's Oct 6 investor day lifted CIEN, AAOI, GLW).
# Read-through names not on the current lists are dropped automatically; peers that are on the lists are tagged as names.
PEERS = {
    "MRVL": (["Marvell"], ["AVGO", "GLW", "COHR", "CRDO", "ANET", "LYTE"]),
    "LITE": (["Lumentum"], ["MRVL", "GLW", "COHR", "CRDO", "LYTE"]),
    "CIEN": (["Ciena"], ["COHR", "GLW", "MRVL", "CRDO", "ANET", "LYTE"]),
    "CRDO": (["Credo"], ["AVGO", "COHR", "MRVL", "ANET"]),
    "ANET": (["Arista"], ["AVGO", "VRT", "COHR", "MRVL", "CRDO", "CSCO", "HPE", "CLS"]),
    "COHR": (["Coherent Corp", "Coherent's", "Coherent stock", "Coherent shares"], ["LYTE", "GLW", "CRDO", "MRVL", "AVGO"]),
    "JBL": (["Jabil"], ["CLS", "HPE"]),
    "FLEX": (["Flex Ltd"], ["CLS", "HPE"]),
    "ALAB": (["Astera Labs", "Astera"], ["AVGO", "ARM", "MRVL", "CRDO", "NVDA"]),
    "CSCO": (["Cisco"], ["ANET", "HPE", "AVGO"]),
    "FN": (["Fabrinet"], ["COHR", "CRDO", "MRVL", "NVDA", "LYTE"]),
    "AAOI": (["Applied Optoelectronics"], ["COHR", "CRDO", "GLW", "ANET", "LYTE"]),
    "AMD": (["AMD", "Advanced Micro Devices"], ["NVDA", "CRWV", "NBIS", "DOCN", "AVGO", "ARM", "SMCI"]),
    "TSM": (["TSMC", "Taiwan Semiconductor"], ["EWT", "ASX", "NVDA", "AVGO", "AMAT", "LRCX", "KLAC", "TER", "QCOM", "ARM", "MRVL", "INTC"]),
    "AMKR": (["Amkor"], ["ASX", "EWT"]),
    "SMCI": (["Super Micro", "Supermicro"], ["NVDA", "VRT", "CRWV", "NBIS", "HPE", "CLS"]),
    "DELL": (["Dell Technologies", "Dell"], ["SMCI", "HPE", "NVDA", "P", "CLS"]),
    "P": (["Everpure", "Pure Storage"], ["SNDK", "SKHY", "DRAM"]),
    "TER": (["Teradyne"], ["AMAT", "LRCX", "KLAC"]),
    "BE": (["Bloom Energy"], ["VST", "VRT", "VICR"]),
    "IREN": (["IREN Limited", "IREN Ltd", "Iris Energy"], ["CRWV", "NBIS", "NCLD", "DOCN"]),
    "MSTR": (["MicroStrategy", "Strategy Inc", "Saylor"], ["COIN", "HOOD", "CRCL"]),
    "MU": (["Micron"], ["SKHY", "SNDK", "DRAM", "EWY", "P", "LRCX", "TER"]),
    "SAMSUNG": (["Samsung Electronics", "Samsung"], ["EWY", "SKHY", "DRAM", "SNDK"]),
    "STX": (["Seagate"], ["SNDK", "SKHY", "DRAM", "P"]),
    "WDC": (["Western Digital"], ["SNDK", "SKHY", "DRAM", "P"]),
    "NTAP": (["NetApp"], ["P", "SNDK"]),
    "KIOXIA": (["Kioxia"], ["SNDK", "SKHY", "DRAM", "P"]),
    "SNDK": (["SanDisk", "Sandisk"], ["SKHY", "DRAM", "P", "EWY"]),
    "CRWD": (["CrowdStrike"], ["AKAM"]),
    "ZS": (["Zscaler"], ["AKAM"]),
    "PANW": (["Palo Alto Networks"], ["AKAM", "CSCO"]),
    "FTNT": (["Fortinet"], ["AKAM", "CSCO"]),
    "GOOGL": (["Alphabet", "Google TPU"], ["AVGO", "ANET", "CRDO", "APH", "VRT", "CLS"]),
    "NKE": (["Nike"], ["DKS"]),
    "ASO": (["Academy Sports"], ["DKS"]),
}
EVENT_RX = re.compile(r"investor day|analyst day|capital markets day|investor meeting|keynote|\bGTC\b|OCP|developer conference|"
                      r"product (?:event|launch)|unveil|AI day|tech day|(?:AI|tech|OCP|developer|cloud) summit", re.I)
JUNK = re.compile(r"Stock (?:Price|Quote)\b|Advanced Charts|Stock Quote \(|Financials - The Wall Street Journal|Momentum Grade|"
                  r"Price, Quote, News|Price Performance|Quote & News|Stock Price Today|Dividend History|Earnings Date", re.I)
AUTO = re.compile(r"stock (?:under|out)performs .*competitors|stock (?:rises|falls|sinks|climbs|gains|drops) .*(?:Monday|Tuesday|Wednesday|Thursday|Friday)|"
                  r"trading day|outperforms competitors|underperforms competitors", re.I)  # auto-generated price recaps, not news  # quote/chart pages, not news
NOT_PEER = re.compile(r"\b(?:dry|wet) AMD\b|macular", re.I)  # AMD = age-related macular degeneration
# aliases matched case-sensitively, and tickers that are also everyday words (matched by company name only), from each name's profile
STRICT = {"AMD", "CIEN", "CRWD", "COHR", "P", "BE", "TER", "MSTR"} | {t for t in ORDER if META.get(t, {}).get("cs")}
NOBARE = {t for t in ORDER if META.get(t, {}).get("nb")}
WLSET = set(ORDER)
LISTW = {"top5": 3.0, "portfolio": 2.0, "dips": 1.6}
LIST_OF = {}
for _l in CV["lists"]:
    for _t in _l["tickers"]:
        LIST_OF.setdefault(_t, _l["key"])
LW = lambda t: LISTW.get(LIST_OF.get(t), 1.5)
CATS = [  # (category, weight, pattern) — first match wins, checked against the headline
    ("Earnings/Guidance", 3.0, r"earnings|results|revenue|guidance|outlook|forecast|quarter|\bQ[1-4]\b|(?:beats?|miss(?:es|ed)?|tops?|lags?) (?:estimates|expectations|forecasts|views|consensus)|\bEPS\b|profit"),
    ("Deal/Contract", 2.8, r"acqui|merger|takeover|\bdeal\b|contract|agreement|partnership|tie-up|\border|\bstake\b|invest(?:s|ment)\b|buyback|offering|supply|financing|IPO"),
    ("Analyst", 2.5, r"upgrade|downgrade|price target|initiat|overweight|underweight|outperform|underperform|\bbuy rating|top pick|reiterat|\bcuts? to\b|\braises? to\b|best idea"),
    ("Regulatory", 2.5, r"export|\bban\b|probe|antitrust|\bFTC\b|\bDOJ\b|\bSEC\b|tariff|sanction|lawsuit|sued|approv|\bNRC\b|licen[cs]e|\bbill\b|Senate|House|Congress|regulat|MATCH Act|Overwatch"),
    ("Event", 2.2, r"investor day|analyst day|keynote|\bGTC\b|\bCES\b|conference|summit|capital markets day"),
    ("Product", 1.6, r"launch|unveil|roadmap|chip|model|platform|reactor|satellite|server|HBM|GPU|ASIC"),
    ("Insider", 1.4, r"insider|sells? shares|13F|Form 4|stake sale"),
    ("Move", 1.2, r"\b(?:rises|falls|retreats|slumps|jumps|surges|soars|sinks|tumbles|plunges|rallies|climbs|slides|drops|gains|rebounds|slips)\b[^.]{0,20}\d+(?:\.\d+)?%|shares?\b.*(?:jump|surge|soar|rall|climb|gain|rise|fall|drop|slide|sink|plunge|tumble)|stock (?:jump|surge|soar|rall|climb|gain|rise|fall|drop|slide|sink|plunge|tumble)"),
]
CATS = [(c, w, re.compile(p, re.I)) for c, w, p in CATS]
WRAP = re.compile(r"stocks? to watch|stock market today|biggest (?:stock )?movers|movers|live updates|morning bid|what to know|"
                  r"before the bell|after the bell|futures|Dow |S&P 500 (?:rises|falls|gains|closes)|week ahead|markets wrap|stock market news", re.I)
POS = re.compile(r"upgrade|raises?|beats?|record|wins?|won\b|contract|surge|soar|jump|rall|climb|approv|top pick|best idea|"
                 r"strong|outperform|overweight|buy rating|expands?|partnership|deal|agreement|tie-up|bullish|positive", re.I)
NEG = re.compile(r"downgrade|cuts?\b|miss|probe|ban\b|block|falls?|drop|slide|sink|plunge|tumble|delay|slip|lawsuit|sued|"
                 r"warn|weak|underperform|underweight|neutral from|bearish|risk|concern|selloff|sell-off|halt|loss", re.I)
OUTW = {"Reuters": 1.0, "Bloomberg": 1.0, "WSJ": 1.0, "FT": 1.0, "CNBC": 1.0, "Barron's": 1.0, "Nikkei Asia": 1.0,
        "MarketWatch": 0.9, "Seeking Alpha": 0.9}
RULE_MACRO = re.compile(r"\bFed\b|Federal Reserve|FOMC|Powell|Warsh|rate (?:hike|cut)|inflation|\bCPI\b|\bPCE\b|\bPPI\b|payroll|jobs report|"
                        r"\bGDP\b|Treasury yield|10-year|bond yield|tariff|export control|chip (?:export|curb|ban)|semiconductor|AI chip", re.I)


def classify(title):
    for c, w, rx in CATS:
        if rx.search(title):
            return c, w
    return "Other", 1.0


def sentiment(title):
    p, n = len(POS.findall(title)), len(NEG.findall(title))
    return (p > n) - (n > p)


def fetch(url):
    try:
        r = subprocess.run(["curl", "-s", "-L", "-m", "20", "-A", UA, url], capture_output=True, text=True, timeout=40, errors="ignore")
        return r.stdout
    except Exception:
        return ""


def field(block, *names):
    for n in names:
        m = re.search(rf"<{n}(?:\s[^>]*)?>(.*?)</{n}>", block, re.S)
        if m:
            v = m.group(1).strip()
            v = re.sub(r"^<!\[CDATA\[(.*)\]\]>$", r"\1", v, flags=re.S)
            return re.sub(r"<[^>]+>", " ", html.unescape(re.sub(r"<[^>]+>", " ", v))).strip()  # descriptions can be HTML-escaped twice
    return ""


def when(s):
    if not s:
        return None
    try:
        d = parsedate_to_datetime(s)
    except Exception:
        try:
            d = datetime.datetime.fromisoformat(s.replace("Z", "+00:00"))
        except Exception:
            return None
    if d.tzinfo is None:
        d = d.replace(tzinfo=datetime.timezone.utc)
    return d.astimezone(ET)


def parse(text, outlet):
    out = []
    if "<urlset" in text[:500]:  # news sitemap
        for b in re.findall(r"<url>(.*?)</url>", text, re.S):
            out.append({"source": outlet, "title": field(b, "news:title"), "url": field(b, "loc"),
                        "dt": when(field(b, "news:publication_date")), "desc": field(b, "news:keywords")})
        return out
    for b in re.findall(r"<item[\s>].*?</item>", text, re.S):
        src = outlet
        if outlet == "GNEWS":
            m = re.search(r'<source url="https?://(?:www\.)?([^/"]+)[^"]*">([^<]*)</source>', b)
            if not m:
                continue
            dom, name = m.group(1), m.group(2).strip()
            src = next((v for k, v in DOMAINS.items() if dom.endswith(k)), None) or OUTLET_NAMES.get(name.lower())
            if not src:
                continue
        title = field(b, "title")
        if outlet == "GNEWS":
            title = re.sub(r"\s+-\s+[^-]+$", "", title)
        link = field(b, "link") or (re.search(r'rdf:about="([^"]+)"', b) or [None, ""])[1]
        g = re.search(r"seekingalpha\.com/(MarketCurrent|Article):(\d+)", field(b, "guid"))
        if g and "/symbol/" in link:
            link = f"https://seekingalpha.com/{'news' if g.group(1) == 'MarketCurrent' else 'article'}/{g.group(2)}"
        out.append({"source": src, "title": title, "url": link,
                    "dt": when(field(b, "pubDate", "dc:date", "updated")), "desc": re.sub(r"https?://\S+", " ", field(b, "description"))[:400]})
    return out


def match(item, table):
    text = (item["title"] + " " + item["desc"]).replace("Google News", "")  # every news-index item says "Google News"
    hits = []
    for t, names in table.items():
        flags = 0 if t in STRICT else re.I
        if (t not in NOBARE and len(t) > 1 and re.search(rf"(?<![A-Za-z$])\$?{t}(?![A-Za-z])", item["title"])) or any(
                re.search(rf"(?<![A-Za-z]){re.escape(n)}(?![A-Za-z])", text, flags) for n in names):
            hits.append(t)
    return hits


def window_start(now):
    d = now.date()
    prev = d - datetime.timedelta(days=1)
    while prev.weekday() >= 5:
        prev -= datetime.timedelta(days=1)
    return datetime.datetime.combine(prev, datetime.time(16, 0), ET)


def main():
    now = datetime.datetime.now(ET)
    start = window_start(now)
    jobs = list(FEEDS)
    jst = datetime.datetime.now(ZoneInfo("Asia/Tokyo")).date()
    jobs += [("Nikkei Asia", f"https://asia.nikkei.com/news_sitemap.xml?date={(jst - datetime.timedelta(days=k)):%Y%m%d}") for k in (0, 1)]
    peer_only = [p for p in PEERS if p not in WL]
    jobs += [("Seeking Alpha", f"https://seekingalpha.com/api/sa/combined/{t}.xml") for t in [*WL, *(p for p in peer_only if p not in ("KIOXIA", "SAMSUNG"))]]
    sites = " OR ".join(f"site:{d}" for d in DOMAINS)
    CATQ = '(upgrade OR downgrade OR "price target" OR guidance OR contract OR deal OR order OR acquisition OR CEO OR export OR analyst)'
    for t, q in [*QUERY.items(), *((p, " OR ".join(f'"{a}"' for a in PEERS[p][0])) for p in peer_only)]:
        jobs.append(("GNEWS", f"https://news.google.com/rss/search?q={quote(f'({q}) when:1d ({sites})')}&hl=en-US&gl=US&ceid=US:en"))
    # name-first: a catalyst search for every listed name, and a ticker search for every Top 10 name
    for t, q in QUERY.items():
        jobs.append(("GNEWS", f"https://news.google.com/rss/search?q={quote(f'({q}) {CATQ} when:2d ({sites})')}&hl=en-US&gl=US&ceid=US:en"))
        if LIST_OF.get(t) == "top5" and t not in NOBARE and t not in STRICT:
            tq = quote(f'("{t} stock" OR "{t} shares") when:2d ({sites})')
            jobs.append(("GNEWS", f"https://news.google.com/rss/search?q={tq}&hl=en-US&gl=US&ceid=US:en"))
    for q in ("when:1d site:barrons.com", "when:1d site:asia.nikkei.com", "China when:1d site:asia.nikkei.com",
              "chips OR semiconductor when:1d site:asia.nikkei.com"):
        jobs.append(("GNEWS", f"https://news.google.com/rss/search?q={quote(q)}&hl=en-US&gl=US&ceid=US:en"))
    jobs.append(("GNEWS", f"https://news.google.com/rss/search?q={quote('stocks when:1d site:reuters.com')}&hl=en-US&gl=US&ceid=US:en"))
    # company events (investor/analyst days, keynotes, product launches) announced over the past week, so upcoming ones aren't missed
    for q in ('"investor day" OR "analyst day" OR "capital markets day" OR "investor meeting"', 'keynote OR "product launch" OR unveil chip OR AI',
              '"to host" OR "will host" investor OR analyst OR keynote'):
        jobs.append(("GNEWS_EV", f"https://news.google.com/rss/search?q={quote(f'({q}) when:7d ({sites})')}&hl=en-US&gl=US&ceid=US:en"))
    with ThreadPoolExecutor(10) as ex:
        texts = list(ex.map(lambda j: fetch(j[1]), jobs))
    items, seen, feeds_ok = [], set(), {}
    for (outlet, url), text in zip(jobs, texts):
        got = parse(text, "GNEWS" if outlet == "GNEWS_EV" else outlet) if text else []
        feeds_ok[url] = len(got)
        for it in got:
            if not it["title"] or not it["dt"] or it["dt"] > now + datetime.timedelta(minutes=10):
                continue
            it["event"] = bool(EVENT_RX.search(it["title"]))
            if it["dt"] < start and not (outlet == "GNEWS_EV" and it["event"] and it["dt"] > now - datetime.timedelta(days=7)):
                continue
            if JUNK.search(it["title"]):
                continue
            it["title"] = re.sub(r"\s*\((?:NASDAQ|NYSE|[A-Z]+:[A-Z]+|[A-Z]+)(?::[A-Z.]+)?\)\s*$", "", it["title"])
            key = re.sub(r"[^a-z0-9]", "", re.sub(r"^(exclusive|update \d+|breaking)\s*:\s*", "", it["title"].lower()))[:70]
            if key in seen:
                continue
            seen.add(key)
            it["tickers"] = match(it, WL)
            it["peers"] = match(it, {t: v[0] for t, v in PEERS.items()})
            if NOT_PEER.search(it["title"]):
                it["peers"] = [p for p in it["peers"] if p != "AMD"]
            it["rt"] = sorted({w for p in it["peers"] for w in PEERS[p][1] if w in WLSET} - set(it["tickers"]))
            it["peers"] = [p for p in it["peers"] if p not in WL]
            it["macro"] = any(k.lower() in (it["title"] + " " + it["desc"]).lower() for k in MACRO)
            items.append(it)
    # a headline found only through the news index usually also exists in the outlet's own feed under a slightly different
    # title; when it does, keep the outlet's own link and drop the index copy
    toks = lambda t: set(re.findall(r"[a-z0-9]{3,}", t.lower())) - {"the", "and", "for", "with", "stock", "stocks", "says"}
    direct = {}
    for it in items:
        if "news.google." not in it["url"]:
            direct.setdefault(it["source"], []).append((toks(it["title"]), it))
    kept = []
    for it in items:
        if "news.google." in it["url"]:
            tk = toks(it["title"])
            best = max(((len(tk & d) / max(1, len(tk | d)), o) for d, o in direct.get(it["source"], [])), key=lambda x: x[0], default=(0, None))
            if best[0] >= 0.5:
                o = best[1]
                o["tickers"] = sorted(set(o["tickers"]) | set(it["tickers"]))
                o["peers"] = sorted(set(o["peers"]) | set(it["peers"]))
                o["rt"] = sorted(set(o["rt"]) | set(it["rt"]))
                o["macro"] = o["macro"] or it["macro"]
                continue
        kept.append(it)
    items = kept
    for it in items:
        it["cat"], cw = classify(it["title"])
        if AUTO.search(it["title"]):
            it["cat"], cw = "Move", 0.5
        elif WRAP.search(it["title"]):
            cw *= 0.4
        it["sent"] = sentiment(it["title"])
        age = max(0.0, (now - it["dt"]).total_seconds() / 3600)
        fw = max(0.25, 0.5 ** (age / 8)) * OUTW.get(it["source"], 0.8)
        direct = it["tickers"]
        n = max(1, len(direct)) ** 0.5
        it["score"] = {}
        for t in direct:
            spec = 1.0 if t in match({"title": it["title"], "desc": ""}, {t: WL[t]}) else 0.5
            it["score"][t] = round(LW(t) * cw * spec / n * fw, 2)
        for t in it["rt"]:
            it["score"].setdefault(t, round(0.5 * LW(t) * cw / max(1, len(it["rt"])) ** 0.5 * fw, 2))
        it["s"] = round(max(it["score"].values(), default=0.0), 2)
        it["cw"] = cw
        it["rule_macro"] = bool(not direct and not it["peers"] and RULE_MACRO.search(it["title"]))
    # OUR choices, not the market's: keep only items about a listed name or peer, plus up to 30 Rule-3/policy macro items
    macro_keep = sorted([i for i in items if i["rule_macro"]], key=lambda i: i["dt"], reverse=True)[:30]
    mk = {id(i) for i in macro_keep}
    items = [i for i in items if i["tickers"] or i["peers"] or id(i) in mk]
    items.sort(key=lambda i: (-(i["s"]), -i["dt"].timestamp()))
    # LEAD SIGNALS: news vs price move for every listed name
    px = {}
    for pth in (f"{PDB}/prices/latest.json",):
        if os.path.exists(pth):
            d = json.load(open(pth))
            d = d.get("data", d) if isinstance(d.get("data"), dict) else d
            px = {r["ticker"]: r for r in d.get("tickers", [])}
    focus = []
    for rank, t in enumerate(ORDER):
        mine = [i for i in items if i["dt"] >= start and t in i["score"]]
        dirx = [i for i in mine if t in i["tickers"]]
        score = round(sum(i["score"][t] for i in mine), 2)
        mat = round(sum(i["score"][t] for i in dirx if i["cw"] >= 2.5 and t in match({"title": i["title"], "desc": ""}, {t: WL[t]})), 2)
        sent = sum(i["sent"] * i["score"][t] for i in dirx)
        r = px.get(t, {})
        pre = r.get("pre") if isinstance(r.get("pre"), (int, float)) else (r.get("pre") or {}).get("chg") if isinstance(r.get("pre"), dict) else None
        chg = r.get("chg")
        mv = pre if pre is not None and (chg is None or abs(pre) > abs(chg)) else chg
        if not dirx:
            sig = "UNEXPLAINED" if mv is not None and abs(mv) >= 3 else ("QUIET · search required" if LIST_OF.get(t) == "top5" else "QUIET")
        elif mv is not None and ((sent > 0 and mv <= -2) or (sent < 0 and mv >= 2)):
            sig = "DIVERGENCE"
        elif mat >= 2.0 and (mv is None or abs(mv) < 1.5):
            sig = "LEAD"
        elif mv is not None and abs(mv) >= 3 and mat < 2.0 and not any(i["cw"] >= 1.2 for i in dirx):
            sig = "UNEXPLAINED"
        else:
            sig = "PRICED"
        boost = 1.5 if sig in ("LEAD", "DIVERGENCE", "UNEXPLAINED") else 1.0
        m = META.get(t, {})
        focus.append({"ticker": t, "list": LIST_OF.get(t), "order": rank + 1, "priority": round(score * boost + (0.5 if LIST_OF.get(t) == "top5" else 0), 2),
                      "score": score, "material": mat, "signal": sig, "move": mv, "sent": round(sent, 1), "n": len(dirx), "rt_n": len(mine) - len(dirx),
                      "cats": sorted({i["cat"] for i in dirx}), "earn": r.get("earn") or m.get("earn"), "earnLast": r.get("earnLast") or m.get("earnLast"),
                      "top": [{"source": i["source"], "title": i["title"], "url": i["url"], "published": i["dt"].strftime("%b %-d %-I:%M %p ET"),
                               "cat": i["cat"], "sent": i["sent"], "s": i["score"][t], "rt": t not in i["tickers"]} for i in mine[:4]]})
    focus.sort(key=lambda f: (-f["priority"], f["order"]))
    by_outlet, by_ticker = {}, {}
    for it in [i for i in items if i["dt"] >= start]:
        by_outlet[it["source"]] = by_outlet.get(it["source"], 0) + 1
        for t in it["tickers"]:
            by_ticker[t] = by_ticker.get(t, 0) + 1
    fresh = [i for i in items if i["dt"] >= start]
    rel = fresh
    by_peer = {}
    for it in fresh:
        for t in it["peers"]:
            by_peer[t] = by_peer.get(t, 0) + 1
    events = [i for i in items if i["event"] and (i["tickers"] or i["peers"] or i["macro"])][:60]
    out = {"generated": now.strftime("%Y-%m-%d %H:%M ET"), "window_start": start.strftime("%a %b %-d %-I:%M %p ET"),
           "headlines": sum(by_outlet.values()), "relevant": len(rel), "outlets": by_outlet, "tickers": by_ticker, "peers": by_peer,
           "dead_feeds": [u for u, n in feeds_ok.items() if n == 0 and "news.google" not in u and "seekingalpha.com/api" not in u],
           "index_links": sum(1 for i in rel if "news.google." in i["url"]),
           "items": [{"source": i["source"], "title": i["title"], "url": i["url"], "published": i["dt"].strftime("%b %-d %-I:%M %p ET"),
                      "tickers": i["tickers"], "peers": i["peers"], "rt": i["rt"], "event": i["event"], "macro": i["macro"],
                      "cat": i["cat"], "sent": i["sent"], "s": i["s"], "score": i["score"], "desc": i["desc"][:240]} for i in rel],
           "focus": focus, "algo": "focus-v6",
           "events": [{"source": i["source"], "title": i["title"], "url": i["url"], "published": i["dt"].strftime("%b %-d %-I:%M %p ET"),
                       "tickers": i["tickers"], "peers": i["peers"], "rt": i["rt"]} for i in events]}
    json.dump(out, open(sys.argv[1] if len(sys.argv) > 1 else "/tmp/news.json", "w"), indent=1)
    print(f"NEWS {out['generated']} · since {out['window_start']} · {out['headlines']} headlines from {len(by_outlet)} outlets · {out['relevant']} relevant")
    print("FOCUS (all names ranked by priority · signal · move % · score · headlines):")
    for f in focus:
        print(f"  {f['ticker']:5} [{f['list']}] {f['signal']:24} move {f['move'] if f['move'] is not None else 'n/a':>6} · score {f['score']:5} · {f['n']} direct/{f['rt_n']} rt · "
              + (f["top"][0]["source"] + ": " + f["top"][0]["title"][:80] if f["top"] else "-"))
    leads = [f["ticker"] for f in focus if f["signal"] in ("LEAD", "DIVERGENCE", "UNEXPLAINED")]
    print("LEADS TO ADDRESS (each needs an idea card or a 'checked' note):", leads)
    print("LISTS", " | ".join(f"{l['name']}: {', '.join(l['tickers'])}" for l in CV["lists"]))
    print("OUTLETS", json.dumps(dict(sorted(by_outlet.items(), key=lambda x: -x[1]))))
    print("WATCHLIST HITS", json.dumps(dict(sorted(by_ticker.items(), key=lambda x: -x[1]))))
    print("PEER HITS (read-through)", json.dumps(dict(sorted(by_peer.items(), key=lambda x: -x[1]))))
    print("NO NEWS", [t for t in WL if t not in by_ticker])
    print(f"DIRECT LINKS {len(rel) - out['index_links']}/{len(rel)} relevant items (the rest carry a news-index redirect link: never cite those; find the outlet's own URL)")
    print(f"COMPANY EVENTS ({len(out['events'])} headlines on investor/analyst days, keynotes, launches — past 7 days):")
    for e in out["events"][:25]:
        print("  ", e["published"], "|", e["source"], "|", e["title"][:110], "|", ",".join(e["tickers"] + e["peers"]))
    if out["dead_feeds"]:
        print("DEAD FEEDS", out["dead_feeds"])


main()
