import json, os, re, sys, datetime as dt
from xml.sax.saxutils import escape as X

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.ticker import FuncFormatter

from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_RIGHT, TA_CENTER
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle,
                                Image, PageBreak, KeepTogether, NextPageTemplate, KeepInFrame)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "rep"))
import content as C
import targets as TG

P = json.load(open(os.path.join(ROOT, "p2/final/prices/latest.json")))
K = json.load(open(os.path.join(ROOT, "rep/consensus.json")))
H = json.load(open(os.path.join(HERE, "hist.json")))
PX = {t["ticker"]: t for t in P["tickers"]}
MK = {m["key"]: m for m in P["market"]}
# EDIT EACH MONTH: TODAY = the edition date (the Monday after the build Sunday); NEXT_SESSION = first trading day.
TODAY = dt.date(2026, 12, 28)
NEXT_SESSION = dt.date(2026, 12, 28)
LAST = max(dt.date.fromisoformat(r[-1][0]) for r in H.values())  # last official close in pdf/hist.json
LIVE_AT = os.environ.get("LIVE_AT", "")  # intraday build: the last row in hist.json is a live, cross-checked price at this time, not a close
PXLAB = (f"LIVE {LIVE_AT.replace(' PT', '')}" if LIVE_AT else f"CLOSE {LAST:%b} {LAST.day}").upper()
# EDIT EACH MONTH: Rule 3 data days (FOMC, CPI, PCE, PPI, jobs, GDP) and market holidays for the next ~2 months
RULE3_DAYS = {dt.date(2026, 10, 28), dt.date(2026, 10, 29), dt.date(2026, 11, 6), dt.date(2026, 11, 10), dt.date(2026, 11, 13),
              dt.date(2026, 11, 25), dt.date(2026, 12, 4), dt.date(2026, 12, 9), dt.date(2026, 12, 10), dt.date(2026, 12, 15),
              dt.date(2026, 12, 23),
              }
# 2027: the full verified calendar (Fed, BLS, BEA, NYSE) lives in rep/rules2027.json -- FOMC decision, CPI, PPI, jobs and GDP/PCE days
_R27 = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "rep", "rules2027.json")))
RULE3_DAYS |= {dt.date.fromisoformat(x) for x in _R27["rule3"]}
HOLIDAYS = {dt.date(2026, 11, 26), dt.date(2026, 12, 25)} | {dt.date.fromisoformat(x) for x in _R27["holidays"]}
# EDIT EACH MONTH: names that reported after the last close in hist.json: their option prices predate the report
PRE_REPORT = set()
POST_LIVE = {}
NEW_LIVE = ""
ETFS = getattr(C, "ETFS", set())  # option IV taken intraday after a same-day report
CH = os.path.join(HERE, "charts")
os.makedirs(CH, exist_ok=True)

FD = "/usr/share/fonts/truetype/dejavu/"
pdfmetrics.registerFont(TTFont("DV", FD + "DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DVB", FD + "DejaVuSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("DVI", FD + "DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DVBI", FD + "DejaVuSans-Bold.ttf"))
from reportlab.pdfbase.pdfmetrics import registerFontFamily
registerFontFamily("DV", normal="DV", bold="DVB", italic="DVI", boldItalic="DVBI")

INK = colors.HexColor("#1c1d21"); MUT = colors.HexColor("#62656e"); LINE = colors.HexColor("#e1dfd8")
ACC = colors.HexColor("#1f5fbf"); ACCBG = colors.HexColor("#eaf1fc")
UP = colors.HexColor("#13804a"); DN = colors.HexColor("#c2362b")
BAD = colors.HexColor("#b42318"); BADBG = colors.HexColor("#fdecea")
WARN = colors.HexColor("#8a5a00"); WARNBG = colors.HexColor("#fdf4e1")
OK = colors.HexColor("#13804a"); OKBG = colors.HexColor("#e7f5ec")
CHIP = colors.HexColor("#f2f0ea")


def st(name, **kw):
    base = dict(fontName="DV", fontSize=9, leading=12.1, textColor=INK)
    base.update(kw)
    return ParagraphStyle(name, **base)


S_T = st("t", fontName="DVB", fontSize=24, leading=28)
S_H1 = st("h1", fontName="DVB", fontSize=15, leading=19, spaceBefore=4, spaceAfter=6)
S_H2 = st("h2", fontName="DVB", fontSize=11, leading=14, spaceBefore=8, spaceAfter=4)
S_B = st("b")
S_BL = st("bl", fontSize=10.5, leading=14.5)
S_M = st("m", fontSize=8, leading=10.5, textColor=MUT)
S_SM = st("sm", fontSize=8.4, leading=11)
S_LAB = st("lab", fontName="DVB", fontSize=7.4, leading=10, textColor=MUT)
S_TICK = st("tick", fontName="DVB", fontSize=22, leading=26)
S_R = st("r", alignment=TA_RIGHT)
S_C = st("c", alignment=TA_CENTER)


def num(s):
    return None if s in (None, "") else float(s.rstrip("."))


def eps_s(x):
    return f"-${-x:.2f}" if x < 0 else f"${x:.2f}"


def d(s):
    return dt.date.fromisoformat(s) if s else None


def fmt_d(x, dow=True):
    return x.strftime(("%a " if dow else "") + "%b ") + str(x.day)


def pct(x):
    x = round(x, 1) + 0.0
    return "0.0%" if x == 0 else f"{x:+.1f}%"


def pc(x, bold=True, size=None):
    x = round(x, 1)
    c = "#13804a" if x > 0 else "#c2362b" if x < 0 else "#1c1d21"
    f = "DVB" if bold else "DV"
    sz = f' size="{size}"' if size else ""
    return f'<font name="{f}" color="{c}"{sz}>{pct(x)}</font>'


LISTPOS = {}
for key, label, names in C.LISTS:
    for i, t in enumerate(names, 1):
        LISTPOS[t] = (label, i, len(names))

TIME_PT = {"AMC": "after the close (after 1:00 PM PT)", "BMO": "before the open (before 6:30 AM PT)"}
TIME_OVERRIDE = {"SKHY": "evening, by ~5:00 PM PT (Seoul morning)", "CRCL": "before the open", "NVDA": "after the close (1:20 PM PT)"}


def earn_info(t):
    p, k = PX[t], K.get(t, {})
    return dict(nxt=d(p.get("earn")), last=d(p.get("earnLast")),
                when=TIME_OVERRIDE.get(t) or TIME_PT.get(k.get("time") or "", "time not announced"),
                est=k.get("status") == "estimated", eps=num(k.get("eps")), prior=num(k.get("prior")), n=k.get("n"))


def rule_note(t, ei):
    nxt = ei["nxt"]
    if t in ETFS:
        return ("ok", "An ETF has no earnings, so a 7–60 DTE option never runs into a report. Only Rules 2 and 3 (Fridays and data days) apply.")
    if not nxt:
        return ("ok", f"Already reported {fmt_d(ei['last'])}; next date not set yet. A 7–60 DTE option bought now is not expected to run into a report.")
    days = (nxt - TODAY).days
    if days > 60:
        return ("ok", f"Earnings are {days} days out, so any 7–60 DTE option bought now expires before the report.")
    first_ok = NEXT_SESSION + dt.timedelta(days=7)
    if nxt <= first_ok:
        return ("bad", f"Reports {fmt_d(nxt)}, {days} days out. No expiry is both ≥7 DTE and before the report: no new options until it's out (Rules 3 and 4).")
    amc = K.get(t, {}).get("time") == "AMC"
    last_ok = nxt if amc else nxt - dt.timedelta(days=1)
    fris = [first_ok + dt.timedelta(days=i) for i in range((last_ok - first_ok).days + 1)]
    fris = [x for x in fris if x.weekday() == 4]
    if not fris:
        return ("bad", f"Reports {fmt_d(nxt)}, {days} days out. No Friday expiry is both ≥7 DTE and before the report, so a new option would run into earnings (Rules 3 and 4).")
    return ("warn", f"Reports {fmt_d(nxt)}, {days} days out. Friday expiries that are ≥7 DTE and still before the report: {', '.join(fmt_d(x, False) for x in fris)}. Anything later is held into earnings (Rules 3 and 4).")


def first_buy(t, ei):
    """First day a new option is allowed after the report: after-close/unknown-time reports -> next day; then skip
    Fridays (Rule 2), Rule 3 data days and holidays."""
    nd = ei["nxt"]
    if not nd:
        return None
    x = nd if (K.get(t, {}).get("time") == "BMO" and t not in TIME_OVERRIDE) else nd + dt.timedelta(days=1)
    while x.weekday() >= 4 or x in RULE3_DAYS or x in HOLIDAYS:
        x += dt.timedelta(days=1)
    return x


def vlabel(t):
    """IV verdict for every name: the rule-allowed check, or the earnings-adjusted estimate when blocked."""
    v = IVF[t]
    if v["verdict"] != "Blocked":
        return f'<font color="{VCOL[v["verdict"]]}"><b>{v["verdict"]}</b></font>'
    if v.get("ex"):
        return f'<font color="{VCOL[v["ex"]["verdict"]]}"><b>{v["ex"]["verdict"]}</b></font><font size="6.5" color="#62656e"> after earn.</font>'
    return '<font color="#62656e"><b>n/a</b></font>'


# ---------- stats from official daily closes ----------
def stats(t):
    rows = H[t]
    ds = [d(r[0]) for r in rows]; cl = [r[1] for r in rows]
    last = cl[-1]
    base3 = max([i for i, x in enumerate(ds) if x <= LAST - dt.timedelta(days=92)] or [0])  # funds launched < 3 months ago: since launch
    i1m = len(cl) - 22
    p = PX[t]
    return dict(
        dates=ds, close=cl, last=last, day=(last / cl[-2] - 1) * 100, wk=(last / cl[-6] - 1) * 100,
        m1=(last / cl[i1m] - 1) * 100, m1_from=ds[i1m], m3=(last / cl[base3] - 1) * 100, m3_from=ds[base3],
        hi3=max(r[2] for r in rows[base3:]), lo3=min(r[3] for r in rows[base3:]),
        hi1=max(r[2] for r in rows[i1m:]), lo1=min(r[3] for r in rows[i1m:]),
        hi=p["hi"], hiDate=p["hiDate"], offhi=(last / p["hi"] - 1) * 100, base3=base3, i1m=i1m)


ST = {t: stats(t) for t in H}
IVF = json.load(open(os.path.join(ROOT, "iv/final.json")))
PT = json.load(open(os.path.join(ROOT, "rep/consensus_pt.json")))  # analyst consensus (second data feed while Nasdaq is down)
# A consensus feed can lag a stock split; withhold it here when it does (none now)
SPLIT_NOTE = {}  # SNDK: the current consensus feed is split-adjusted; named targets on its page are divided by 8


def pt_named(t, short=False):
    """Named firm targets, the six top firms first and in bold."""
    xs = sorted(TG.T.get(t, []), key=lambda x: (x[0] not in TG.TOP_FIRMS,))
    out = []
    for firm, rating, tgt, when, outlet, url in xs:
        name = f"<b>{X(firm)}</b>" if firm in TG.TOP_FIRMS else X(firm)
        if short:
            out.append(f"{name} {'$%s' % format(tgt, ',') if tgt else X(rating)}")
        else:
            bits = [b for b in (X(rating), f"${tgt:,}" if tgt else "") if b]
            out.append(f'{name} {" ".join(bits)} <font color="#62656e">({X(when)}, <a href="{X(url)}" color="#1f5fbf">{X(outlet)}</a>)</font>')
    return out


def pt_cons(t, last):
    if t == "IBIT":
        return "Not applicable: an ETF that holds bitcoin has no analyst price targets; it moves with the bitcoin price."
    if t in ETFS:
        return "Not applicable: an ETF has no analyst price targets. See its top holdings' pages and targets instead."
    if t in SPLIT_NOTE:
        return SPLIT_NOTE[t]
    c = PT.get(t)
    if not c and t in getattr(C, "NOFEED", ()):
        return "Consensus not pulled yet. Named targets below."
    if not c:
        return "No analyst consensus yet. Named targets below, where reported."
    up = (c["priceTarget"] / last - 1) * 100
    return (f'Consensus <b>${c["priceTarget"]:,.0f}</b> ({pc(up, False)} vs {"price" if LIVE_AT else "close"}) · range ${c["lowPriceTarget"]:,.0f}–${c["highPriceTarget"]:,.0f} · '
            f'{c["buy"]} buy / {c["hold"]} hold / {c["sell"]} sell ({c.get("n") or c["buy"] + c["hold"] + c["sell"]} analysts; single feed)')
VCOL = {"Cheap": "#13804a", "Normal": "#1c1d21", "Expensive": "#b42318", "Blocked": "#62656e", "Error": "#62656e"}


def iv_rows(t, ei):
    v = IVF[t]
    if v["verdict"] == "Blocked":
        txt = f'<font color="#62656e">No new options yet: every 7–60 DTE expiry runs past earnings on {fmt_d(ei["nxt"], False)} (Rule 3).</font>'
        if v.get("ex"):
            x = v["ex"]; fb = first_buy(t, ei)
            txt += (f' <b>After the report:</b> <font color="{VCOL[x["verdict"]]}"><b>{x["verdict"]}</b></font> · IV without the earnings move about {x["iv"]:.0f}% vs {v["hv"]:.0f}% '
                    f'actual 20-day movement (ratio {x["ratio"]:.2f}). <b>First day you can buy: {fmt_d(fb)}.</b>')
    elif v["verdict"] == "Error":
        txt = (f'<font color="#62656e">No option quotes for {t} at the last close. '
               f'Actual 20-day movement is {v["hv"]:.0f}%. IV and earnings date will be filled in on the next refresh.</font>')
    else:
        ed = dt.date.fromisoformat(v["exp"])
        txt = (f'<font color="{VCOL[v["verdict"]]}"><b>{v["verdict"]}</b></font> · IV {v["iv"]:.0f}% vs {v["hv"]:.0f}% actual 20-day movement '
               f'(ratio {v["ratio"]:.2f}) on the {fmt_d(ed, False)} expiry, {v["dte"]} DTE (' + (f'quotes {v["asof"]}, priced off its ${v["S"]:,.2f} stock price; single feed' if v.get("asof") else 'quotes at the Thu Dec 24 close, a holiday-shortened session; single feed') + ').')
        if t in POST_LIVE:
            txt += f' <font color="#8a5a00">IV from {POST_LIVE[t]} (stock near ${v["S"]:,.2f}); recheck live before buying.</font>'
        elif t in PRE_REPORT:
            txt += f' <font color="#8a5a00">These option prices are from before its {fmt_d(ei["last"], False)} after-close report; recheck live before buying.</font>'
        elif v["hv_has_earn"]:
            txt += f' <font color="#8a5a00">Actual movement includes the {fmt_d(ei["last"], False)} earnings move, so "cheap" may be overstated.</font>'
        if v["wide"]:
            txt += ' <font color="#8a5a00">Wide bid/ask ' + ("in the intraday quotes" if LIVE_AT else "at the last close") + '; check live quotes.</font>'
    rows = [("IV CHECK", txt)]
    if v["em"]:
        em = v["em"]
        rows.append(("EARNINGS MOVE PRICED IN", f'<b>±{em["move"]:.1f}%</b> (±${em["straddle"]:,.2f}) by the {fmt_d(dt.date.fromisoformat(em["exp"]), False)} expiry, from the ${em["k"]:,.2f} straddle.'))
    return rows


# ---------- charts ----------
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8.5, "axes.edgecolor": "#c9c6bd",
                     "axes.labelcolor": "#62656e", "xtick.color": "#62656e", "ytick.color": "#62656e"})


def chart(t):
    s, ei = ST[t], earn_info(t)
    ds, cl = s["dates"][s["base3"]:], s["close"][s["base3"]:]
    up = cl[-1] >= cl[0]
    col = "#13804a" if up else "#c2362b"
    fig, ax = plt.subplots(figsize=(7.3, 1.9), dpi=200)
    ax.axvspan(s["dates"][s["i1m"]], ds[-1] + dt.timedelta(days=1), color="#1f5fbf", alpha=0.06, lw=0)
    lo = min(cl); hi = max(cl); pad = (hi - lo) * 0.12 or 1
    ax.fill_between(ds, cl, lo - pad, color=col, alpha=0.08, lw=0)
    ax.plot(ds, cl, color=col, lw=1.6)
    ax.axhline(cl[0], color="#9a9ca3", lw=0.7, ls=(0, (2, 2)))
    ax.text(ds[0], cl[0], f"3 mo ago ${cl[0]:,.2f}", va="bottom", ha="left", fontsize=7, color="#62656e",
            bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.85))
    ih, il = cl.index(hi), cl.index(lo)
    ax.plot([ds[ih]], [hi], "o", ms=3.2, color="#1c1d21")
    ax.annotate(f"High close ${hi:,.2f}", (ds[ih], hi), xytext=(0, 5), textcoords="offset points", ha="center", fontsize=7, color="#1c1d21")
    ax.plot([ds[il]], [lo], "o", ms=3.2, color="#1c1d21")
    ax.annotate(f"Low close ${lo:,.2f}", (ds[il], lo), xytext=(0, -11), textcoords="offset points", ha="center", fontsize=7, color="#1c1d21")
    ax.plot([ds[-1]], [cl[-1]], "o", ms=4.5, color=col)
    ax.annotate(f"${cl[-1]:,.2f}", (ds[-1], cl[-1]), xytext=(6, 0), textcoords="offset points", va="center", fontsize=8.5, fontweight="bold", color=col)
    if ei["last"] and ds[0] <= ei["last"] <= ds[-1]:
        ax.axvline(ei["last"], color="#8a5a00", lw=0.9, ls=(0, (4, 2)))
        ax.text(ei["last"], 1.015, f"Earnings {fmt_d(ei['last'], False)}", transform=ax.get_xaxis_transform(), fontsize=7, color="#8a5a00", ha="center", va="bottom")
    ax.set_ylim(lo - pad * 1.6, hi + pad * 1.7)
    ax.set_xlim(ds[0] - dt.timedelta(days=1), ds[-1] + dt.timedelta(days=7))
    ax.xaxis.set_major_locator(mdates.MonthLocator()); ax.xaxis.set_minor_locator(mdates.WeekdayLocator(byweekday=0))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%b 1"))
    ax.yaxis.tick_right(); ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"${v:,.0f}"))
    ax.grid(axis="y", color="#ebe9e3", lw=0.6); ax.set_axisbelow(True)
    for sp in ("top", "left"):
        ax.spines[sp].set_visible(False)
    fig.tight_layout(pad=0.4)
    f = os.path.join(CH, f"{t}.png"); fig.savefig(f); plt.close(fig)
    return f


def spark(t):
    s = ST[t]
    cl = s["close"][s["base3"]:]
    col = "#13804a" if cl[-1] >= cl[0] else "#c2362b"
    fig, ax = plt.subplots(figsize=(1.25, 0.26), dpi=220)
    ax.plot(range(len(cl)), cl, color=col, lw=1.0)
    ax.axvspan(len(cl) - 22, len(cl) - 1, color="#1f5fbf", alpha=0.08, lw=0)
    ax.plot([len(cl) - 1], [cl[-1]], "o", ms=1.8, color=col)
    ax.axis("off"); fig.subplots_adjust(0, 0, 1, 1)
    f = os.path.join(CH, f"{t}_sp.png"); fig.savefig(f, transparent=True); plt.close(fig)
    return f


# ---------- doc ----------
M1 = ((TODAY + dt.timedelta(days=7)) if TODAY.day >= 28 else TODAY).replace(day=1); M2 = (M1 + dt.timedelta(days=32)).replace(day=1)  # named for the month the edition mainly covers (a Nov 30 edition is "December")
EDITION = f"{M1:%B} {M1.year} edition · {TODAY:%A} {fmt_d(TODAY, False)} · updated Wed Dec 30 with your new lists"
TITLE = f"{M1:%B} Market Analysis"
OUT = os.path.join(HERE, f"{M1:%B}_Market_Analysis_{M1.year}.pdf")
W, Hh = letter
M = 0.55 * inch


def on_page(c, doc):
    c.saveState()
    c.setFont("DV", 7); c.setFillColor(MUT)
    c.drawString(M, 0.38 * inch, f"Muro's Investing Analysis · {TITLE} · {fmt_d(TODAY)}, {TODAY.year} · Decision support, not advice")
    c.drawRightString(W - M, 0.38 * inch, f"Page {doc.page}")
    c.restoreState()


doc = BaseDocTemplate(OUT, pagesize=letter, leftMargin=M, rightMargin=M, topMargin=0.5 * inch, bottomMargin=0.6 * inch,
                      title=TITLE, author="Muro's Investing Analysis",
                      subject="Price targets, 2026 capex, earnings, guidance, catalysts and market events for every stock and ETF on his lists")
FRAME_H = Hh - 1.1 * inch
frame = Frame(M, 0.6 * inch, W - 2 * M, FRAME_H, id="f", leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
doc.addPageTemplates([PageTemplate(id="p", frames=[frame], onPage=on_page)])
CW = W - 2 * M
story = []


def box(flows, bg, pad=8, border=None):
    t = Table([[flows]], colWidths=[CW])
    stl = [("BACKGROUND", (0, 0), (-1, -1), bg), ("LEFTPADDING", (0, 0), (-1, -1), pad), ("RIGHTPADDING", (0, 0), (-1, -1), pad),
           ("TOPPADDING", (0, 0), (-1, -1), pad - 2), ("BOTTOMPADDING", (0, 0), (-1, -1), pad - 1)]
    if border:
        stl.append(("LINEBEFORE", (0, 0), (0, -1), 3, border))
    t.setStyle(TableStyle(stl))
    return t


# EDIT EACH MONTH (editorial: verified facts only)
# Cover / overview
story += [Paragraph("MURO'S INVESTING ANALYSIS · MONTHLY REPORT", S_LAB), Spacer(1, 4),
          Paragraph(X(TITLE), S_T), Spacer(1, 2),
          Paragraph(X(EDITION), st("sub", fontName="DVB", fontSize=15, leading=19, textColor=ACC)), Spacer(1, 6),
          Paragraph(f"All {sum(len(n) for _, _, n in C.LISTS)} names on your lists, in your broker's order (<b>your Dec 30 lists</b>), each with a company summary, Wall Street price targets, 2026 capex, latest results and guidance, catalysts, partnerships, risks and a 3-month chart. <b>Top 10: NVDA, AVGO, BE, SPCX, AMZN, MRVL, HPE, LRCX, SKHY, DRAM</b> (Dec 30: SpaceX up from the Portfolio to #4 and Marvell to #6; Amazon up to #5; Lam, SK hynix and DRAM moved down; Oracle and LYTE moved to the Portfolio). <b>2026 Portfolio (19)</b> now led by Intel, IREN and Applied Materials. <b>15–50% Dip (22)</b> led by Astera Labs (back on your lists) with Baidu new at #19; Booking was not on your Dec 30 lists, so it has no page this edition. <b>New this update:</b> a Top 10 Playbook (levels, triggers and the setup your rules allow for each Top 10 name, from Dec 30 midday prices) and your verified 2027 rule calendar (pages after the game plan). <b>The holiday week:</b> Congress sent the AI-chip export bill to Trump (House 331–0) and chips fell Tuesday (Lam −5.8%, Teradyne −8.4%, LYTE −9.8% as Coherent slid 14%), the day S&amp;P cut Nvidia to AA-; Wednesday brought a hotter November PCE (3.8% vs 3.7%), the US–China truce extension to Jul 10, 2027 and a Dow close above 50,000; Thursday's early close ended higher (S&amp;P 500 7,430.93, +0.71%) after Trump said he won't veto the chip bill (CNBC). For the week the S&amp;P 500 rose about 1.8%, the Nasdaq 1.2% and the Dow 1.9%. <b>This week: Mon Dec 28 to Thu Dec 31 are all clear under your rules</b> (Fed minutes Wed 11:00 AM PT; Fri Jan 1 closed). <b>Your orders:</b> at Thursday's bids your AMZN and BE April calls were worth about $1,260 and $1,400, inside Rule 1's take-profit zone if each cost about $1,000; the Broadcom Jan 15 $360/$380 spread now costs about $1,610 because both strikes are in the money (page 9; the Top 10 Playbook on page 11 has the updated plan). <b>April 2027 calls</b> sized your way (2–5 contracts for $500–$2,000) are on pages 5–7. " + (f"Prices are live trades at {LIVE_AT} (cross-checked on two feeds). " if LIVE_AT else f"Prices are official closes through {LAST:%A} {fmt_d(LAST, False)} (a 1:00 PM ET early close; markets were shut on Christmas Day). Nasdaq's data feed has been down since Dec 17, so prices, consensus, earnings dates and option quotes come from a single second feed and will be re-verified on two feeds when it returns; option quotes from the holiday session are often wide, so recheck live before buying. TSMC's report is confirmed for Thu Jan 14 (company), not Jan 21 as earlier posts said. ") + "SanDisk split 8-for-1 on Nov 20: its history, highs and targets are split-adjusted. All figures are in US dollars (SK hynix and Alibaba at ECB reference rates; ASE at its own NT$31.96 rate). Times are Pacific.", S_BL),
          Spacer(1, 5),
          Paragraph("Price targets: analyst consensus (mean, low–high, buy/hold/sell count) for every name, from a second data feed while Nasdaq's is down, plus named firm targets from your outlets. 2026 capex: spending to date from company SEC filings, with guidance from your outlets where companies give it. Charts show 3 months of daily closes, which shows each stock's trend and how far it has pulled back; the shaded band is the last month. Decision support, not advice. News facts come from CNBC, Bloomberg, Seeking Alpha, Barron's, WSJ, FT, NYTimes, Fox Business, Nikkei Asia, Euronews and Al Jazeera, plus company releases and SEC filings. Consensus EPS and earnings dates come from the same second feed; dates marked \"est.\" are not confirmed by the company.", S_M),
          ]
# EDIT EACH MONTH (editorial: verified facts only)
WEEK = [
    ("Mon Dec 28", "ok", "Clear for trading. Singapore charges Megaspeed (NVDA). First session after Christmas: Thursday's holiday quotes were wide, so price everything live."),
    ("Tue Dec 29", "ok", "Clear for trading. No Rule 3 data."),
    ("Wed Dec 30", "ok", "Clear for trading. FOMC minutes at 11:00 AM PT: not a Rule 3 day, but they can move yields."),
    ("Thu Dec 31", "ok", "Clear for trading: the last session of 2026. Jobless claims 5:30 AM PT. Trump's deadline on the chip bill is about Jan 1 (Al Jazeera)."),
    ("Fri Jan 1", "bad", "New Year's Day: markets closed."),
]
TONE = {"ok": (OK, OKBG), "bad": (BAD, BADBG), "warn": (WARN, WARNBG)}

# Where to buy options: the IV check, at the top of the report
BUYDAYS = [a for a, tone, _ in WEEK if tone == "ok"]
ALLT = [t for _, _, ns in C.LISTS for t in ns]
OPEN_T = [t for t in ALLT if IVF[t]["verdict"] not in ("Blocked", "Error") and rule_note(t, earn_info(t))[0] != "bad"]
SHUT_T = [t for t in ALLT if t not in OPEN_T and IVF[t]["verdict"] != "Error"]
ORDER = {"Cheap": 0, "Normal": 1, "Expensive": 2}
OPEN_T.sort(key=lambda t: (ORDER[IVF[t]["verdict"]], IVF[t]["ratio"]))
bh = [Paragraph(x, S_LAB) for x in ("TICKER", "LIST", "IV", "IV vs ACTUAL MOVE", "EXPIRY CHECKED", "NEXT EARNINGS", "NOTE")]
brows = [bh]
for t in OPEN_T:
    v, ei = IVF[t], earn_info(t)
    lab, pos, _ = LISTPOS[t]
    short = {"Top 10": "Top 10", "2026 Portfolio": "Portfolio"}.get(lab, "Dip")
    note = []
    if t in POST_LIVE:
        note.append(POST_LIVE[t])
    elif t in PRE_REPORT:
        note.append(f"priced before the {fmt_d(ei['last'], False)} report")
    elif v["hv_has_earn"]:
        note.append("incl. last earnings move")
    if v["wide"]:
        note.append("wide bid/ask")
    ne = fmt_d(ei["nxt"]) + (" est." if ei["est"] else "") if ei["nxt"] else "not set"
    brows.append([Paragraph(f'<font name="DVB">{t}</font>', S_SM), Paragraph(f"{short} #{pos}", S_SM),
                  Paragraph(f'<font color="{VCOL[v["verdict"]]}"><b>{v["verdict"]}</b></font>', S_SM),
                  Paragraph(f'{v["iv"]:.0f}% vs {v["hv"]:.0f}% <font color="#62656e">({v["ratio"]:.2f})</font>', S_SM),
                  Paragraph(f'{fmt_d(dt.date.fromisoformat(v["exp"]), False)} · {v["dte"]} DTE', S_SM),
                  Paragraph(ne, S_SM), Paragraph(X("; ".join(note)), st("nt", fontSize=7, leading=8.4, textColor=WARN))])
bt = Table(brows, colWidths=[0.72 * inch, 0.98 * inch, 0.66 * inch, 1.54 * inch, 1.12 * inch, 0.98 * inch, CW - 6.0 * inch], repeatRows=1)
bsty = [("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("TOPPADDING", (0, 0), (-1, -1), 1.8), ("BOTTOMPADDING", (0, 0), (-1, -1), 1.8),
        ("LINEBELOW", (0, 0), (-1, -1), 0.4, LINE)]
for i, t in enumerate(OPEN_T, 1):
    if IVF[t]["verdict"] == "Cheap":
        bsty.append(("BACKGROUND", (0, i), (-1, i), OKBG))
bt.setStyle(TableStyle(bsty))
story += [Spacer(1, 8), Paragraph("Where to buy options: IV check", S_H1),
          box([Paragraph(f'<b>Next buy days: {X(", ".join(BUYDAYS))}.</b> Only names your rules allow are listed, best value first. '
                         '<font color="#13804a"><b>Cheap</b></font> = options cost less than the stock has actually been moving (IV below 20-day movement): the better time to buy. '
                         'Normal = fair. Expensive = wait. The expiry shown is the allowed one nearest 30 days (7–60 DTE and ending before the next report); take profit at +25% to +100% (Rule 1).', S_B)], OKBG, border=OK),
          Spacer(1, 4), bt, Spacer(1, 3),
          Paragraph(("Quotes are delayed option prices taken intraday; " if LIVE_AT else "Quotes are delayed option prices at the Thu Dec 24 close (a 1:00 PM ET early close, so many quotes are wide; single feed: Nasdaq's feed has been down since Dec 17); DTE counts from Mon Dec 28; ") + "recheck live before buying. A cheap reading is not a buy signal on its own.", S_M),
          Spacer(1, 8)]
# the names blocked by earnings: earnings-adjusted IV and the first day each can be bought
SHUT_T.sort(key=lambda t: (first_buy(t, earn_info(t)) or dt.date.max, t))
ah = [Paragraph(x, S_LAB) for x in ("TICKER", "LIST", "REPORTS", "FIRST BUY DAY", "IV AFTER EARNINGS (EST.)", "VERDICT", "EARNINGS MOVE PRICED")]
arows = [ah]
for t in SHUT_T:
    v, ei = IVF[t], earn_info(t); x = v.get("ex")
    lab, pos, _ = LISTPOS[t]
    short = {"Top 10": "Top 10", "2026 Portfolio": "Portfolio"}.get(lab, "Dip")
    mv = f'±{v["em"]["move"]:.1f}% (straddle)' if v.get("em") else (f'±{x["jump"]:.1f}% (1 sd)' if x else "–")
    arows.append([Paragraph(f'<font name="DVB">{t}</font>', S_SM), Paragraph(f"{short} #{pos}", S_SM),
                  Paragraph(fmt_d(ei["nxt"]) + (" est." if ei["est"] else ""), S_SM), Paragraph(f'<b>{fmt_d(first_buy(t, ei))}</b>', S_SM),
                  Paragraph(f'{x["iv"]:.0f}% vs {v["hv"]:.0f}% <font color="#62656e">({x["ratio"]:.2f})</font>' if x else "n/a", S_SM),
                  Paragraph(f'<font color="{VCOL[x["verdict"]]}"><b>{x["verdict"]}</b></font>' if x else "n/a", S_SM), Paragraph(mv, S_SM)])
at = Table(arows, colWidths=[0.72 * inch, 1.02 * inch, 1.0 * inch, 1.05 * inch, 1.45 * inch, 0.72 * inch, CW - 5.96 * inch], repeatRows=1)
asty = [("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("TOPPADDING", (0, 0), (-1, -1), 1.8), ("BOTTOMPADDING", (0, 0), (-1, -1), 1.8),
        ("LINEBELOW", (0, 0), (-1, -1), 0.4, LINE)]
for i, t in enumerate(SHUT_T, 1):
    if (IVF[t].get("ex") or {}).get("verdict") == "Cheap":
        asty.append(("BACKGROUND", (0, i), (-1, i), OKBG))
at.setStyle(TableStyle(asty))
if SHUT_T:
    story += [PageBreak(), Paragraph(f"After earnings: the other {len(SHUT_T)} name" + ("" if len(SHUT_T) == 1 else "s") + (f" ({SHUT_T[0]})" if len(SHUT_T) == 1 else ""), S_H1),
              Paragraph("No new options on these until their report is out (Rules 3 and 4). IV here is estimated without the earnings move, from two expiries after the report, "
                        "so you know where each one stands and the first day you can buy (skipping Fridays and Rule 3 data days). Recheck live after the report: IV usually drops once earnings pass.", S_M),
              Spacer(1, 3), at,
              Spacer(1, 12), Paragraph("The next 5 sessions: when you can trade", S_H1)]
else:
    story += [PageBreak(), Paragraph("No names blocked by earnings", S_H1),
              Paragraph("Every name on your lists has at least one allowed expiry (7–60 DTE, ending before its next report), so nothing is shut out by Rule 3 this week. First reports: Bitmine about Jan 12 (est.), Citigroup and TSMC Jan 14, Bank of America Jan 15: their expiry checked is Jan 8.", S_M),
              Spacer(1, 12), Paragraph("The next 5 sessions: when you can trade", S_H1)]
wt = Table([[Paragraph(f"<b>{a}</b>", S_B), Paragraph(X(b), S_B)] for a, _, b in WEEK], colWidths=[1.05 * inch, CW - 1.05 * inch])
ws = [("VALIGN", (0, 0), (-1, -1), "TOP"), ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
      ("LINEBELOW", (0, 0), (-1, -2), 0.5, colors.white)]
for i, (_, tone, _) in enumerate(WEEK):
    ws += [("BACKGROUND", (0, i), (-1, i), TONE[tone][1]), ("LINEBEFORE", (0, i), (0, i), 3, TONE[tone][0])]
wt.setStyle(TableStyle(ws)); story.append(wt)

# April 2027 calls, sized his way (Nov 24): 2–5 contracts for $500–$2,000 in total, i.e. $100–$1,000 per contract at the ask.
# Data: alt_april.py -> iv/april.jsonl (second-feed option chain at the last close; price = the close used for the screen)
AP = {}
for _ln in open(os.path.join(ROOT, "iv/april.jsonl")):
    try:
        _o = json.loads(_ln); AP[_o["t"]] = _o
    except Exception:
        pass
APEXP = dt.date(2027, 4, 16)
def _ap_key(t):
    o = AP.get(t, {}); pk = o.get("pick") or {}
    return (0 if pk.get("liquid") else 1, {"Cheap": 0, "Normal": 1, "Expensive": 2}.get(o.get("verdict"), 3), pk.get("toBreakeven", 999))
AP_IN = [t for t in ALLT if (AP.get(t) or {}).get("pick")]
AP_OUT = [t for t in ALLT if t not in AP_IN]
AP_IN.sort(key=_ap_key)
S_AP = st("ap", fontSize=7.3, leading=8.9); S_APL = st("apl", fontName="DVB", fontSize=6.5, leading=7.8, textColor=MUT); S_APS = st("aps", fontSize=6.6, leading=8, textColor=MUT)
aph = [Paragraph(x, S_APL) for x in ("TICKER", "PRICE", "APRIL IV vs 60-DAY MOVE", "CALL · DELTA", "EACH", "2–5 CONTRACTS ($500–$2,000)", "BREAKEVEN", "LIQUIDITY", "REPORTS TO APR 16")]
aprows = [aph]
apsty = [("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("LEFTPADDING", (0, 0), (-1, -1), 3), ("RIGHTPADDING", (0, 0), (-1, -1), 3),
         ("TOPPADDING", (0, 0), (-1, -1), 1.3), ("BOTTOMPADDING", (0, 0), (-1, -1), 1.3), ("LINEBELOW", (0, 0), (-1, -1), 0.4, LINE)]
for i, t in enumerate(AP_IN, 1):
    o = AP[t]; pk = o["pick"]; ei = earn_info(t)
    lab, pos, _ = LISTPOS[t]
    short = {"Top 10": "Top 10", "2026 Portfolio": "Portf."}.get(lab, "Dip")
    vd = o.get("verdict", "IV n/a")
    vtxt = (f'<font color="{VCOL.get(vd, "#62656e")}"><b>{vd}</b></font> {o["atmIv"]:.0f}% vs {o["hv60"]:.0f}% <font color="#62656e">({o["ratio60"]:.2f})</font>'
            if o.get("ratio60") else '<font color="#62656e">IV n/a</font>')
    sz = pk.get("sizes") or []
    sztxt = (" · ".join(f"{n} = ${n * pk['cost']:,}" for n in sz)) if sz else '<font color="#b42318">none fits</font>'
    liq = f'OI {pk["oi"]:,} · spread {pk["spread"]:.0f}%' + ("" if pk["liquid"] else ' <font color="#b42318"><b>thin</b></font>')
    if t in ETFS:
        rep_ = '<font color="#13804a">none (ETF)</font>'
    elif ei["nxt"] and ei["nxt"] < APEXP:
        rep_ = f'<font color="#8a5a00">{fmt_d(ei["nxt"], False)}' + (" + 1 more</font>" if (APEXP - ei["nxt"]).days > 80 else "</font>")
    else:
        rep_ = '<font color="#8a5a00">1+ (date not set)</font>'
    aprows.append([Paragraph(f'<font name="DVB">{t}</font><br/><font size="6.4" color="#62656e">{short} #{pos}</font>', S_AP),
                   Paragraph(f'<b>${o["close"]:,.2f}</b>', S_AP), Paragraph(vtxt, S_AP),
                   Paragraph(f'${pk["strike"]:g} <font color="#62656e">({pk["otm"]:+.0f}%)</font> · {pk["delta"]:.2f}' if pk.get("delta") else f'${pk["strike"]:g}', S_AP) if o.get("april", True) else
                   Paragraph(f'${pk["strike"]:g} <font color="#62656e">({pk["otm"]:+.0f}%)</font>' + (f' · {pk["delta"]:.2f}' if pk.get("delta") else "") + f'<br/><font color="#8a5a00">{fmt_d(dt.date.fromisoformat(o["exp"]), False)} exp.</font>', S_AP),
                   Paragraph(f'<b>${pk["cost"]:,}</b>', S_AP), Paragraph(sztxt, S_APS),
                   Paragraph(f'${pk["breakeven"]:,.2f} <font color="#62656e">(+{pk["toBreakeven"]:.0f}%)</font>', S_AP),
                   Paragraph(liq, S_APS), Paragraph(rep_, S_APS)])
    if pk["liquid"] and vd == "Cheap" and pk["toBreakeven"] <= 35 and sz:
        apsty.append(("BACKGROUND", (0, i), (-1, i), OKBG))
apt = Table(aprows, colWidths=[0.62 * inch, 0.6 * inch, 1.12 * inch, 0.92 * inch, 0.58 * inch, 1.08 * inch, 0.92 * inch, 0.86 * inch, CW - 6.7 * inch], repeatRows=1)
apt.setStyle(TableStyle(apsty))
_best = [t for t in AP_IN if AP[t]["pick"]["liquid"] and AP[t].get("verdict") == "Cheap" and AP[t]["pick"]["toBreakeven"] <= 35 and AP[t]["pick"].get("sizes")]
_out = "; ".join(f'{t} (ATM ${AP[t]["atmCost"]:,})' if AP.get(t, {}).get("atmCost") else f"{t} (no chain)" for t in AP_OUT)
_px = "the official close " + fmt_d(LAST, False) if not LIVE_AT else "live " + LIVE_AT
story += [PageBreak(), Paragraph("April 2027 calls: 2–5 contracts for $500 to $2,000", S_H1),
          box([Paragraph(f"<b>Expiry Fri Apr 16, 2027 ({(APEXP - LAST).days} days from the {fmt_d(LAST, False)} close). Your size: 2–5 contracts totaling $500–$2,000, so each contract costs $100–$1,000 at the ask.</b> "
                         "For each name: the call nearest the money in that range, preferring liquid strikes (open interest 100+, bid/ask spread 15% or less); the 2–5 column lists every count that keeps the total inside $500–$2,000. "
                         "PRICE, strikes, costs and IV = the Thu Dec 24 close (a holiday-shortened session with wide quotes; single feed while Nasdaq's is down), so recheck every line live before buying. ALAB and BIDU, added Dec 30, use live Dec 30 quotes and prices. "
                         "<font color=\"#13804a\"><b>Cheap</b></font> = at-the-money April IV below the stock's actual movement over the last 60 trading days. Breakeven = strike + premium at expiry. "
                         "Names with no April expiry use May 21 if listed, otherwise March 19 (marked). Green rows: Cheap, liquid and needing +35% or less. "
                         "<b>Your rules:</b> outside Rule 4 (7–60 DTE) and held through at least one report (Rule 3; ETFs have none): a separate long-dated bucket. Rule 1 still applies: take profit at +25% to +100%; no new trades Fridays (Rule 2).", S_B)], WARNBG, border=WARN),
          Spacer(1, 4), apt, Spacer(1, 3),
          Paragraph(f"Best value now (green): {X(', '.join(_best)) or 'none'}. " + (f"No call in budget: {X(_out)}. " if AP_OUT else "")
                    + f"<b>Your open April 16, 2027 calls:</b> AMZN $330 (the stock needs +{(330 / PX['AMZN']['price'] - 1) * 100:.0f}% to reach the strike) and BE $350 (needs +{(350 / PX['BE']['price'] - 1) * 100:.0f}%). "
                    + "Rows marked thin trade little: you would give up much of the premium to the bid/ask spread. Option quotes are delayed prices at the Thu Dec 24 close (single feed); recheck live before buying (the morning analysis in chat reruns this screen every trading day). Decision support, not advice.", S_M)]

story += [PageBreak(), Paragraph("Market backdrop", S_H1),
          box([Paragraph("<font color=\"#13804a\"><b>What held up.</b></font> Thursday's shortened session closed higher: S&amp;P 500 7,430.93 (+0.71%), Nasdaq 25,187.15 (+0.63%), Dow 50,539.15 (+0.86%) (CNBC), after the Dow closed above 50,000 Wednesday as the US and China extended their trade truce to Jul 10, 2027 (CNBC, Seeking Alpha). Nvidia won back Tuesday's 4.6% drop on a NYTimes report that SpaceX is on track to buy about $250B of its chips in 2027 (CNBC). Amazon held near its high on its first outside AI-shopping deal (CNBC), and SpaceX caught both Starship stages for the first time (CNBC). <font color=\"#b42318\"><b>Headwinds.</b></font> The House passed the chip-export package 331–0 and Trump says he will sign it; it tightens chip-tool sales to China and Beijing promises countermeasures (CNBC, Nikkei Asia). Equipment and optics fell hardest on the week (TER −10.2%, AMAT −9.4%, KLAC −9.3%, LYTE −12.6%). November PCE ran hotter (3.8% vs 3.7% expected, core 3.4%), the 10-year closed Thursday at 5.03%, and markets price about 85% odds of a January hike (CNBC). S&amp;P cut Nvidia to AA- (CNBC). Bitcoin is near $48,400, down about half this year (CNBC).", S_B)], WARNBG),
          Spacer(1, 6)]
spx, comp, y10, y30, btc = MK["SPX"], MK["COMP"], MK["US10Y"], MK["US30Y"], MK["BTC"]
# EDIT EACH MONTH (editorial: verified facts only; the Headwind box above too)
TILES = [("FED FUNDS", "4.00–4.25%", "Hiked Dec 9; about 85% odds of another hike Jan 27 (CNBC)", BAD),
         ("NOV PCE", "3.8% y/y", "Core 3.4%; headline above the 3.7% expected (CNBC)", WARN),
         ("Q3 GDP", "4.3%", "Claims 181K; durable goods −1.6% vs −0.6% expected (CNBC)", WARN),
         ("10-YR YIELD", f"{y10['price']:.2f}%", f"30-yr {y30['price']:.2f}% · Thu Dec 24 close", WARN),
         ("NVIDIA", f"${PX['NVDA']['price']:,.2f}", f"{PX['NVDA']['chg']:+.1f}% " + ("live" if LIVE_AT else "close") + " · chip bill to be signed; Megaspeed charged Mon", INK),
         ("S&P 500", f"{spx['price']:,.0f}", f"{spx['chg']:+.2f}% " + ("live" if LIVE_AT else f"{LAST:%a}") + f" · Nasdaq {comp['chg']:+.2f}%", INK),
         ("BITCOIN", f"${btc['price']:,.0f}", "Thu 1:13 PM PT · down about half this year (CNBC)", INK),
         ("NEXT BIG EVENTS", "Dec 30–Jan 14", "Fed minutes Dec 30 · jobs Jan 8 · CPI Jan 13 · PPI, Citi and TSMC Jan 14", INK)]
cells = [[Paragraph(X(a), S_LAB), Paragraph(f'<font name="DVB" size="14" color="{c.hexval().replace("0x", "#")}">{X(b)}</font>', st("tv", leading=18)), Paragraph(X(s_), S_M)] for a, b, s_, c in TILES]
tw = (CW - 3 * 6) / 4
tt = Table([cells[0:4], cells[4:8]], colWidths=[tw] * 4, rowHeights=None)
tt = Table([[Table([[x] for x in c], colWidths=[tw - 14]) for c in cells[i:i + 4]] for i in (0, 4)], colWidths=[tw + 6] * 4)
tt.setStyle(TableStyle([("BOX", (0, 0), (-1, -1), 0, colors.white), ("INNERGRID", (0, 0), (-1, -1), 4, colors.white),
                        ("BACKGROUND", (0, 0), (-1, -1), CHIP), ("VALIGN", (0, 0), (-1, -1), "TOP"),
                        ("TOPPADDING", (0, 0), (-1, -1), 6), ("BOTTOMPADDING", (0, 0), (-1, -1), 6)]))
for row in tt._cellvalues:
    for inner in row:
        inner.setStyle(TableStyle([("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                                   ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 1)]))
story += [tt, PageBreak()]

# EDIT EACH MONTH (editorial: verified facts only)
# Monday game plan
story += [Paragraph(f"{NEXT_SESSION:%A} {fmt_d(NEXT_SESSION, False)} game plan", S_H1),
          Paragraph("What changed last week, what you can and can't trade, and when the system reports in. Facts from CNBC, Bloomberg, Seeking Alpha, Barron's, MarketWatch and Fox Business, plus company releases; " + ("prices are live (" + LIVE_AT + ")." if LIVE_AT else f"prices are {LAST:%A}'s official closes."), S_M), Spacer(1, 6)]
WKND = [
    ('Rules', '<b>Mon Dec 28 through Thu Dec 31 are all clear</b> (no Rule 3 data; Fed minutes Wed 11:00 AM PT). Fri Jan 1 is closed. Next Rule 3 days: jobs Fri Jan 8 (a Friday anyway), CPI Wed Jan 13 and PPI Thu Jan 14, all 5:30 AM PT; Mon Jan 18 is closed (MLK Day). First reports on your lists: Bitmine about Jan 12 (est.), Citigroup and TSMC Jan 14, Bank of America Jan 15. No name reports within 7 days. Rule 1 every day: up 25–100%? Sell. April calls (pages 5–7) are a separate long-dated bucket.'),
    ('Your lists', '<b>Dec 30, 51 names.</b> Top 10: NVDA, AVGO, BE, SPCX, AMZN, MRVL, HPE, LRCX, SKHY, DRAM. 2026 Portfolio (19): INTC, IREN, AMAT, ARM, LYTE, ORCL, NOW, DOCN, NBIS, VRT, VST, NOK, QCOM, IONQ, SNDK, KLAC, ASX, CRDO, APH. 15–50% Dip (22): ALAB (back), EWT, DDOG, CLS, CIEN, TSM, TER, VICR, HOOD, OKLO, CRWV, XE, SAP, NCLD, BAC, C, COIN, BABA, BIDU (new), GLW, BMNR, MSTR. BKNG is not on your Dec 30 lists.'),
    ('Your orders', "Open: AMZN $330 calls (3) and BE $350 calls (2), both Apr 16, 2027, about $1,000 each. Thursday's close: AMZN $274.21 (needs +20.3% to the strike), BE $212.42 (needs +64.8%). At Thursday's bids the AMZN calls were worth about $1,260 ($4.20 × 300) and the BE calls about $1,400 ($7.00 × 200): +26% and +40% if each cost about $1,000, inside Rule 1's take-profit zone (+25% to +100%). Check your actual fills and the live bids Monday. Planned: Broadcom, your Jan 15 $360/$380 call debit spread (18 DTE Monday; AVGO reports Mar 3). With AVGO at $398.38 it cost about $16.10 ($1,610) at Thursday's midpoints for a $20-wide spread, so the most it can gain is about $390: both strikes are now in the money. Your entry zones ($338–344, then $324–328; setup fails below $316) are 14–18% below the price, so wait for a pullback or reprice live."),
    ('Nvidia', "#1 on your Top 10. Congress sent the chip-export bill to Trump (House 331–0, Dec 21), and S&P cut Nvidia to AA- with a negative outlook on Dec 22 (−4.6%). It won that back Dec 23 (+4.36%) on the NYTimes report of a ~$250B SpaceX order in 2027 (CNBC). Trump says he will sign but keep selling older chips (Euronews); Fox Business notes the Justice Department said it had no evidence Nvidia or Huang committed a crime. Singapore charges Megaspeed Monday; Nvidia is not charged (Bloomberg)."),
    ('Your book', 'The week (Dec 18 to Dec 24 closes): XE +13.0%, MSTR +11.4%, COIN +8.6%, BMNR +8.1%, VST +6.3%, HPE +5.4%, HOOD +4.8%, AMZN +3.7%. Laggards: IONQ −15.5%, LYTE −12.6%, NBIS −10.4%, TER −10.2%, VICR −10.0%, AMAT −9.4%, KLAC −9.3%. Thursday: IREN +8.6%, XE +7.4%, MSTR +7.3%, all with no company news found.'),
    ('Macro', 'Fed funds 4.00–4.25%; markets price about 85% odds of a January hike (CNBC). November PCE 3.8% (core 3.4%), Q3 GDP 4.3%, jobless claims 181K (CNBC). The 10-year closed Thursday at 5.03% and the 30-year at 5.44%. The US–China truce now runs to Jul 10, 2027. Next FOMC Jan 26–27, decision Wed Jan 27 at 11:00 AM PT.'),
]
wk = Table([[Paragraph(f'<font name="DVB">{X(a)}</font>', S_SM), Paragraph(b, S_B)] for a, b in WKND], colWidths=[0.9 * inch, CW - 0.9 * inch])
wk.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LINEBELOW", (0, 0), (-1, -2), 0.4, LINE),
                        ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
                        ("BACKGROUND", (0, 0), (-1, 0), OKBG), ("LINEBEFORE", (0, 0), (0, 0), 3, OK)]))
story += [Paragraph("This week", S_H2), wk, Spacer(1, 8)]

# Tuesday's biggest movers on his lists, from official closes
mv = sorted(((t, ST[t]["day"]) for _, _, ns in C.LISTS for t in ns), key=lambda x: x[1])
dn, up = mv[:5], mv[::-1][:5]
def mvcell(xs):
    return Paragraph(" · ".join(f'<font name="DVB">{t}</font> {pc(v, False)}' for t, v in xs), S_B)
mt = Table([[Paragraph(f"{LAST:%A}'S BIGGEST GAINERS".upper() if up[-1][1] > 0 else (f"HELD UP BEST {LAST:%A} (ONLY {sum(v > 0 for _, v in mv)} ROSE)".upper() if up[0][1] > 0 else f"HELD UP BEST {LAST:%A} (ALL FELL)".upper()), S_LAB), Paragraph(f"{LAST:%A}'S BIGGEST DECLINERS".upper() if dn[0][1] < 0 else f"SMALLEST GAINS {LAST:%A} (ALL ROSE)".upper(), S_LAB)], [mvcell(up), mvcell(dn)]],
           colWidths=[CW / 2] * 2)
mt.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), CHIP), ("VALIGN", (0, 0), (-1, -1), "TOP"),
                        ("LINEAFTER", (0, 0), (0, -1), 4, colors.white), ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 5)]))
story += [mt, Spacer(1, 8)]

# Options status for the next clear days, by rule and IV
ALL = [t for _, _, ns in C.LISTS for t in ns]
blocked, windowed, cheap = [], [], []
for t in ALL:
    tone, _ = rule_note(t, earn_info(t))
    _ei = earn_info(t)
    if _ei["nxt"] and _ei["nxt"] < NEXT_SESSION:
        continue  # reports before the next clear day: buyable again after its report
    if tone == "bad" or IVF[t]["verdict"] == "Blocked":
        blocked.append(t)
    elif tone == "warn":
        windowed.append(t)
    if IVF[t]["verdict"] == "Cheap":
        cheap.append(t)
def tk(xs):
    return ", ".join(xs) if xs else "none"
OPT = [
    ("bad", "No new options right now", f"{len(blocked)} name" + ("" if len(blocked) == 1 else "s") + f": every 7–60 DTE expiry runs into " + ("its" if len(blocked) == 1 else "their") + f" report (Rules 3 and 4): {tk(blocked)}."),
    ("warn", "Open, with an earnings cutoff", f"{tk(windowed)}: expiries must end before each report; each stock page lists the allowed Fridays."),
]
ot = Table([[Paragraph(f"<b>{X(a)}</b>", S_B), Paragraph(X(b), S_B)] for _, a, b in OPT], colWidths=[1.6 * inch, CW - 1.6 * inch])
os_ = [("VALIGN", (0, 0), (-1, -1), "TOP"), ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
       ("LINEBELOW", (0, 0), (-1, -2), 0.5, colors.white)]
for i, (tone, _, _) in enumerate(OPT):
    os_ += [("BACKGROUND", (0, i), (-1, i), TONE[tone][1]), ("LINEBEFORE", (0, i), (0, i), 3, TONE[tone][0])]
ot.setStyle(TableStyle(os_))
story += [Paragraph(f"Your options on {fmt_d(NEXT_SESSION)}", S_H2), Paragraph("Where options look cheap is on page 1.", S_M), Spacer(1, 3), ot, Spacer(1, 8)]

SCHED = [("5:50 AM", "Morning analysis in chat, with a live IV check"),
         ("6:30 AM", "Open; app prices refresh about every 15 min"),
         ("6:32 AM", "Morning briefing in chat and on your phone"),
         ("9:48 AM", "Midday analysis in chat"),
         ("1:00 PM", "Market closes"),
         ("1:50 PM", "After-close analysis with the next day's rule status")]
sc = Table([sum(([Paragraph(f'<font name="DVB">{a}</font>', S_SM), Paragraph(X(b), S_SM)] for a, b in SCHED[i::3]), []) for i in range(3)],
           colWidths=[0.74 * inch, CW / 2 - 0.74 * inch] * 2)
sc.setStyle(TableStyle([("LINEBELOW", (0, 0), (-1, -2), 0.4, LINE), ("TOPPADDING", (0, 0), (-1, -1), 2.5), ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5)]))
story += [KeepTogether([Paragraph("Daily schedule (PT)", S_H2), sc]), PageBreak()]

# TOP 10 PLAYBOOK (rep/playbook_top10.json = app DB playbook/top10) and the verified 2027 rule calendar (rep/rules2027.json)
PB = json.load(open(os.path.join(ROOT, "rep/playbook_top10.json")))
story += [Paragraph("Top 10 Playbook", S_H1),
          Paragraph("Your Dec 30 request: the sharpest possible read on your Top 10. For each name: where it trades against its own levels, what the Street says, the bull and bear case, the dated catalysts, the price that confirms or breaks the setup, and the options your rules allow. "
                    "Levels come from daily closes and lows on a single feed at Wed Dec 30 midday (Nasdaq's feed is still down), so they are newer than the Dec 24 closes on the stock pages. The triggers are judged on closing prices. "
                    "Your scheduled analyses now grade every Top 10 name against this playbook each session and refresh the levels every Monday. Decision support, not advice.", S_M), Spacer(1, 4)]
_pos = PB.get("positions", {})
story.append(box([Paragraph("<b>Your positions.</b> AMZN: " + X(_pos.get("AMZN", "")) + " BE: " + X(_pos.get("BE", "")) + " AVGO plan: " + X(_pos.get("AVGO", "")), S_B)], OKBG, border=OK))
story.append(Spacer(1, 6))
def _ma(v, px):
    return "n/a" if not isinstance(v, (int, float)) else f"${v:,.2f} ({'above' if px > v else 'below'})"
for _t in PB["order"]:
    _n = PB["names"][_t]; _px = _n["px"]
    _rows = [("LEVELS", f"${_px:,.2f} at Dec 30 midday · 20-day {_ma(_n['ma20'], _px)} · 50-day {_ma(_n['ma50'], _px)} · 200-day {_ma(_n['ma200'], _px)}<br/>Support: " + X("; ".join(_n["support"])) + "<br/>Resistance: " + X("; ".join(_n["resist"]))),
             ("STREET", X(_n["street"])), ("BULL", X(_n["thesis"])), ("BEAR", X(_n["bear"])),
             ("CATALYSTS", X(" · ".join(_n["catalysts"]))),
             ("TRIGGERS", "<font color=\"#13804a\"><b>Confirms:</b></font> " + X(_n["confirm"]) + "  <font color=\"#b42318\"><b>Breaks:</b></font> " + X(_n["breaks"])),
             ("YOUR SETUP", X(_n["setup"]))]
    _tb = Table([[Paragraph(a, S_LAB), Paragraph(b, S_SM)] for a, b in _rows], colWidths=[0.95 * inch, CW - 0.95 * inch])
    _tb.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LINEBELOW", (0, 0), (-1, -2), 0.3, LINE),
                             ("TOPPADDING", (0, 0), (-1, -1), 1.6), ("BOTTOMPADDING", (0, 0), (-1, -1), 1.8)]))
    _ed = re.sub(r"(\d{4})-(\d{2})-(\d{2})", lambda m: f"{dt.date(int(m[1]), int(m[2]), int(m[3])):%a %b} {int(m[3])}", _n["earn"])
    story.append(KeepTogether([Paragraph(f"#{_n['rank']} {X(C.S[_t]['name'])} ({_t}) · earnings {X(_ed)}", S_H2), _tb, Spacer(1, 5)]))
R27 = json.load(open(os.path.join(ROOT, "rep/rules2027.json")))
_MO = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
def _days(key, m):
    return ", ".join(str(int(x[8:])) for x in R27[key] if int(x[5:7]) == m) or "–"
_cal = [[Paragraph(h, S_LAB) for h in ("MONTH", "JOBS", "CPI", "PPI", "GDP + PCE", "FOMC", "MARKET CLOSED")]]
_HN = {"2027-01-01": "New Year", "2027-01-18": "MLK", "2027-02-15": "Presidents", "2027-03-26": "Good Fri", "2027-05-31": "Memorial", "2027-06-18": "Juneteenth",
       "2027-07-05": "July 4 obs.", "2027-09-06": "Labor", "2027-11-25": "Thanksgiving", "2027-12-24": "Christmas obs."}
for _m in range(1, 13):
    _hol = ", ".join(f"{int(x[8:])} {_HN[x]}" for x in R27["holidays"] if int(x[5:7]) == _m) or "–"
    _fo = "27 strategy only, no decision" if _m == 10 else _days("fomc", _m)
    _cal.append([Paragraph(f"<b>{_MO[_m - 1]}</b>", S_SM)] + [Paragraph(X(v), S_SM) for v in (_days("jobs", _m), _days("cpi", _m), _days("ppi", _m), _days("gdp_pce", _m), _fo, _hol)])
_ct = Table(_cal, colWidths=[0.7 * inch, 0.7 * inch, 0.7 * inch, 0.7 * inch, 0.85 * inch, 1.2 * inch, CW - 4.85 * inch])
_ct.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LINEBELOW", (0, 0), (-1, -2), 0.3, LINE),
                         ("TOPPADDING", (0, 0), (-1, -1), 2), ("BOTTOMPADDING", (0, 0), (-1, -1), 2)]))
story += [PageBreak(), Paragraph("Your 2027 rule calendar", S_H1),
          Paragraph(f"Every Rule 3 day in 2027: {len(R27['rule3'])} sessions with an FOMC decision, CPI, PPI, jobs report or GDP/PCE release, plus the 10 market holidays. Verified Dec 30 from the Federal Reserve, BLS, BEA and NYSE schedules. "
                    "Data comes out at 5:30 AM PT; FOMC decisions at 11:00 AM PT. In 2027 BEA puts out GDP and PCE on the same day every month. "
                    "Rule 2 adds every Friday, and Rule 3 also blocks any name going into its own earnings.", S_M), Spacer(1, 4), _ct, Spacer(1, 6),
          box([Paragraph("<b>Corrections to earlier editions.</b> January's PCE is Thu Jan 28 (same day as GDP), not Jan 29. February's CPI is Thu Feb 11 and PPI Fri Feb 12, not Feb 10 and 11. February's GDP and PCE are both Thu Feb 25; Fri Feb 26 is not a data day. "
                         "<b>Notes:</b> the Fed moved its December meeting to Nov 16–17, and Oct 26–27 is a strategy-only meeting with no rate decision (treated as a caution day, not Rule 3). "
                         "Fri Nov 26 closes early at 10:00 AM PT. Sat Jan 1, 2028 is not observed, so Fri Dec 31 is a normal session.", S_B)], WARNBG),
          PageBreak()]

# EDIT EACH MONTH (editorial: verified facts only)
THEMES = [
    ('The chip-export bill', "Congress passed the AI Overwatch, Chip Security and MATCH Acts (House 331–0); Trump told NBC he won't veto and will keep selling older chips (CNBC, Euronews). The MATCH Act limits chip-tool sales and servicing to China, where equipment makers get roughly 25–35% of sales (Seeking Alpha); rules are not due until about May 2027. Beijing promises countermeasures, and lawmakers are drafting tougher rules for next year (Seeking Alpha).", 'LRCX, AMAT, KLAC, TER, NVDA, ASX, TSM, EWT, BABA, INTC'),
    ('The Fed and 5% yields', 'November PCE ran hot (3.8%) and the 10-year closed above 5%; markets price about 85% odds of a hike Jan 27 (CNBC). Long-duration, pre-profit names fall hardest when yields jump.', 'All 51; most: XE, OKLO, IONQ, CRWV, NBIS, IREN, NCLD, NOW, DDOG'),
    ("Nvidia: overhang vs demand", "S&P's cut to AA-, federal probes and Monday's Megaspeed charges, against a reported ~$250B SpaceX chip order for 2027 (NYTimes via CNBC). Burry sold Nvidia and bought Broadcom (CNBC).", 'NVDA, AVGO, HPE, SKHY, DRAM, SPCX'),
    ('Optics break down', "Coherent −14% and Lumentum −10% on Dec 22 as Washington moved to stop Chinese firms using US data centers (CNBC, Seeking Alpha); Barron's says China could target Marvell's $115B Lumentum deal.", 'LYTE, CIEN, CRDO, MRVL, GLW, APH, CLS, NOK'),
    ('Memory', "SK Hynix fell after committing $10B to an outside-managed AI fund (Bloomberg), and memory fell with chips on the bill (CNBC).", 'SKHY, DRAM, SNDK'),
    ('Nuclear and AI power', "Amazon, Vistra and X-Energy plan up to 12 Xe-100 reactors (960 MW) at Beaver Valley, Pennsylvania (Seeking Alpha); X-Energy rose 13% on the week, and Barron's calls the deal a lifeline for beaten-down nuclear names. UBS keeps Bloom at Buy, $350 (CNBC).", 'XE, VST, OKLO, BE, AMZN, VRT'),
    ('Neoclouds', "Cantor cut Nebius to Neutral and IREN's target to $24 but named CoreWeave a 2027 top pick; Altimeter's Gerstner bought back into CoreWeave (CNBC). The export bill also limits Chinese remote access to US cloud chips.", 'CRWV, NBIS, IREN, NCLD, DOCN'),
    ('Crypto', "Bitcoin rebounded toward $50K Thursday, then slipped to about $48,400; it is down about half this year (CNBC). Strategy holds 855,000 BTC at an average $75,340, Bitmine reached 5% of all ether (SEC 8-Ks), and KBW cut Coinbase (CNBC).", 'MSTR, BMNR, COIN, HOOD'),
    ('Banks open Q4 earnings', "Citigroup (Jan 14) and Bank of America (Jan 15) report first; Evercore named BofA a top 2027 pick and Oppenheimer upgraded Citi (CNBC). Higher rates help lending margins but raise credit risk.", 'BAC, C, HOOD'),
    ('April 2027 calls: size small', "Sized your way (2–5 contracts, $500–$2,000), the picks are on pages 5–7, priced at Thursday's holiday-shortened close with wide quotes: recheck live. All four sessions this week are clear; these calls ride through January–February earnings.", 'All 50'),
]
story.append(Paragraph("Market themes that can move your stocks", S_H1))
for a, b, c in THEMES:
    story.append(KeepTogether([Paragraph(X(a), S_H2), Paragraph(X(b), S_B), Paragraph("Most exposed: " + X(c), S_M)]))

# Key dates
# EDIT EACH MONTH (editorial: verified facts only)
MACRO = [
    ("2026-12-28", "all day", "Singapore court: Megaspeed charges (Nvidia not charged) → NVDA", "r", ""),
    ("2026-12-30", "11:00 AM", "FOMC minutes (Dec 8–9 meeting)", "m2", ""),
    ("2026-12-31", "5:30 AM", "Weekly jobless claims; last trading day of 2026", "m2", ""),
    ("2027-01-01", "all day", "New Year's Day: markets closed", "m2", ""),
    ("2027-01-01", "TBD", "About the deadline for Trump to sign the AI-chip export bill (Al Jazeera) → NVDA, LRCX, AMAT, KLAC, TER", "r", ""),
    ("2027-01-05", "all week", "CES Las Vegas: Intel and AMD Jan 5, Nvidia from Jan 6 → INTC, NVDA", "r", ""),
    ("2027-01-08", "5:30 AM", "December jobs report", "m", "rule3"),
    ("2027-01-13", "5:30 AM", "December CPI", "m", "rule3"),
    ("2027-01-14", "5:30 AM", "December PPI", "m", "rule3"),
    ("2027-01-18", "all day", "Martin Luther King Jr. Day: markets closed", "m2", ""),
    ("2027-01-27", "11:00 AM", "FOMC decision (Jan 26–27 meeting)", "m", "rule3"),
    ("2027-01-28", "5:30 AM", "Q4 GDP (advance) and December PCE, same release day (BEA)", "m", "rule3"),
    ("2027-02-05", "5:30 AM", "January jobs report", "m", "rule3"),
    ("2027-02-11", "5:30 AM", "January CPI", "m", "rule3"),
    ("2027-02-12", "5:30 AM", "January PPI", "m", "rule3"),
]
rows = [dict(date=d(a), time=b, what=c, kind=k, flag=f, t=None) for a, b, c, k, f in MACRO]
for key, label, names in C.LISTS:
    for t in names:
        ei = earn_info(t)
        if ei["nxt"] and ei["nxt"] <= dt.date(2027, 2, 12):
            short = "~5:00 PM" if t == "SKHY" else {"AMC": "after close", "BMO": "before open"}.get(K.get(t, {}).get("time") or "", "time TBA")
            eps = f" · est. EPS {eps_s(ei['eps'])}" if ei["eps"] is not None else ""
            rows.append(dict(date=ei["nxt"], time=short, what=f"{C.S[t]['name']} earnings{' (est. date)' if ei['est'] else ''}{eps}", kind="e", flag="earn", t=t))
TRANK = {"all day": 0, "all week": 0, "5:30 AM": 1, "before open": 2, "7:00 AM": 3, "10:00 AM": 3.5, "11:00 AM": 4, "after close": 5, "~5:00 PM": 6, "time TBA": 7, "TBD": 7}
rows.sort(key=lambda r: (r["date"], TRANK[r["time"]], {"m": 0, "m2": 1, "e": 2, "r": 3}[r["kind"]]))
story += [PageBreak(), Paragraph("Key dates through Feb 12 (Pacific Time)", S_H1),
          Paragraph('"No new X options" means none that would be held into that report (Rule 3). Your names\' earnings, the Rule 3 data days, and outside reports that move your names. "Before open" = before 6:30 AM PT; "after close" = after 1:00 PM PT.', S_M), Spacer(1, 6)]
data = [[Paragraph("DATE", S_LAB), Paragraph("TIME", S_LAB), Paragraph("EVENT", S_LAB), Paragraph("YOUR RULES", S_LAB)]]
sty = [("VALIGN", (0, 0), (-1, -1), "TOP"), ("TOPPADDING", (0, 0), (-1, -1), 2.2), ("BOTTOMPADDING", (0, 0), (-1, -1), 2.2),
       ("LINEBELOW", (0, 0), (-1, 0), 0.6, LINE)]
last = None
for r in rows:
    i = len(data)
    if r["date"] != last and last is not None:
        sty.append(("LINEABOVE", (0, i), (-1, i), 0.5, LINE))
    dstr = fmt_d(r["date"]) if r["date"] != last else ""
    last = r["date"]
    wt_ = "<b>%s</b>" if r["kind"] == "m" else ("%s" if r["kind"] == "e" else '<font color="#62656e">%s</font>')
    ev = (f'<font name="DVB" color="#1f5fbf">{r["t"]}</font>  ' if r["t"] else "") + wt_ % X(r["what"])
    fl = ""
    if r["flag"] == "rule3":
        fl = '<font color="#b42318"><b>No trades · Rule 3</b></font>'
    elif r["flag"] == "earn":
        fl = f'<font color="#8a5a00">No new {r["t"]} options</font>'
    if r["date"].weekday() == 4:
        fl = (fl + "<br/>" if fl else "") + '<font color="#8a5a00">Friday · Rule 2</font>'
    data.append([Paragraph(f"<b>{dstr}</b>", S_SM), Paragraph(X(r["time"]), st("x", fontSize=8.4, leading=11, textColor=MUT)), Paragraph(ev, S_SM), Paragraph(fl, S_SM)])
ct = Table(data, colWidths=[0.95 * inch, 0.88 * inch, CW - 0.95 * inch - 0.88 * inch - 1.45 * inch, 1.45 * inch], repeatRows=1)
ct.setStyle(TableStyle(sty)); story.append(ct)

# At a glance
story += [PageBreak(), Paragraph(f"All {len(ALL)} at a glance", S_H1),
          Paragraph((f"Prices are live trades at {LIVE_AT} {fmt_d(LAST)}, cross-checked on two feeds; DAY = change from the previous session's official close. " if LIVE_AT else f"Official closes {fmt_d(LAST)}. ") + f"1M = since {fmt_d(ST['AVGO']['m1_from'], False)}; 3M = since {fmt_d(ST['AVGO']['m3_from'], False)}. Sparkline = 3 months, shaded = last month. IV check: see the next page. Red earnings dates are within 21 days.", S_M)]
for key, label, names in C.LISTS:
    data = [[Paragraph(x, S_LAB) for x in ("TICKER", "PRICE" if LIVE_AT else "CLOSE", "DAY", "1M", "3M", "FROM HIGH", "3-MONTH TREND", "IV CHECK", "NEXT EARNINGS")]]
    for t in names:
        s, ei = ST[t], earn_info(t)
        if ei["nxt"]:
            soon = (ei["nxt"] - TODAY).days <= 21
            ne = f'<font color="{"#b42318" if soon else "#1c1d21"}">{"<b>" if soon else ""}{fmt_d(ei["nxt"])}{"</b>" if soon else ""}</font>' + (' <font color="#62656e">est.</font>' if ei["est"] else "")
        else:
            ne = '<font color="#62656e">ETF · no earnings</font>' if t in ETFS else f'<font color="#62656e">Reported {fmt_d(ei["last"], False)}</font>'
        data.append([Paragraph(f'<font name="DVB">{t}</font>', S_SM), Paragraph(f"${s['last']:,.2f}", st("rr", fontSize=8.4, alignment=TA_RIGHT)),
                     Paragraph(pc(s["day"], False), st("rr2", fontSize=8.4, alignment=TA_RIGHT)), Paragraph(pc(s["m1"]), st("rr3", fontSize=8.4, alignment=TA_RIGHT)),
                     Paragraph(pc(s["m3"]), st("rr4", fontSize=8.4, alignment=TA_RIGHT)), Paragraph(pc(s["offhi"], False), st("rr5", fontSize=8.4, alignment=TA_RIGHT)),
                     Image(spark(t), width=1.1 * inch, height=0.23 * inch), Paragraph(vlabel(t), S_SM), Paragraph(ne, S_SM)])
    gt = Table(data, colWidths=[0.68 * inch, 0.76 * inch, 0.62 * inch, 0.66 * inch, 0.74 * inch, 0.78 * inch, 1.14 * inch, 0.78 * inch, CW - 6.16 * inch], repeatRows=1)
    gt.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("TOPPADDING", (0, 0), (-1, -1), 1.6), ("BOTTOMPADDING", (0, 0), (-1, -1), 1.6),
                            ("LINEBELOW", (0, 0), (-1, -1), 0.4, LINE), ("ALIGN", (1, 0), (5, 0), "RIGHT")]))
    story += [KeepTogether([Paragraph(f"{X(label)} <font size='8' color='#62656e'>· {len(names)} names in your order</font>", S_H2), gt])]

# IV check page
# Wall Street price targets summary
# Company summaries: what each company does, all names in one place (also shown at the top of each stock page)
story += [PageBreak(), Paragraph("Company summaries: what each company does", S_H1),
          Paragraph("Every name on your lists in your broker's order, with what the company does and what it specializes in. The same summary opens each stock page.", S_M), Spacer(1, 4)]
S_PF = st("pfs", fontSize=8.2, leading=10.6)
for key, label, names in C.LISTS:
    prow = [[Paragraph(f"<b>{X(label)}</b> · {len(names)} names", S_B), ""]]
    for i, t in enumerate(names, 1):
        prow.append([Paragraph(f'<font name="DVB" color="#1f5fbf">{t}</font><br/><font size="7.4">{X(C.S[t]["name"])}<br/>#{i}</font>', S_SM),
                     Paragraph(X(C.S[t].get("profile") or C.S[t]["what"]), S_PF)])
    ptb = Table(prow, colWidths=[1.15 * inch, CW - 1.15 * inch], repeatRows=1)
    ptb.setStyle(TableStyle([("SPAN", (0, 0), (-1, 0)), ("BACKGROUND", (0, 0), (-1, 0), CHIP), ("VALIGN", (0, 0), (-1, -1), "TOP"),
                             ("LINEBELOW", (0, 1), (-1, -1), 0.4, LINE), ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3)]))
    story += [ptb, Spacer(1, 8)]

story += [PageBreak(), Paragraph("Wall Street price targets", S_H1),
          Paragraph("Consensus = analyst consensus (average, low–high, buy/hold/sell count) from a second data feed while Nasdaq's is down. Named targets are the most recent ones reported by your outlets "
                    "(CNBC, Seeking Alpha; \"via TipRanks\" = headline on CNBC's quote page). <b>Bold</b> = JPMorgan, BofA, Morgan Stanley, Goldman Sachs, Oppenheimer, Mizuho. "
                    "Dates and sources are on each stock page. Many targets were set before October's selloff, so the upside looks large; watch for cuts after earnings.", S_M), Spacer(1, 4)]
S_T7 = st("t7", fontSize=7.4, leading=9.2)
S_T7R = st("t7r", fontSize=7.4, leading=9.2, alignment=TA_RIGHT)
pdata = [[Paragraph(x, S_LAB) for x in ("TICKER", "PRICE" if LIVE_AT else "CLOSE", "AVG", "UPSIDE", "LOW–HIGH", "B/H/S", "NAMED FIRM TARGETS")]]
psty = [("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("TOPPADDING", (0, 0), (-1, -1), 1.3), ("BOTTOMPADDING", (0, 0), (-1, -1), 1.3), ("LINEBELOW", (0, 0), (-1, -1), 0.4, LINE)]
for key, label, names in C.LISTS:
    psty += [("BACKGROUND", (0, len(pdata)), (-1, len(pdata)), CHIP), ("SPAN", (0, len(pdata)), (-1, len(pdata)))]
    pdata.append([Paragraph(f"<b>{X(label)}</b>", S_T7)] + [""] * 6)
    for t in names:
        c, last = PT.get(t), ST[t]["last"]
        pdata.append([Paragraph(f"<b>{t}</b>", S_T7), Paragraph(f"${last:,.2f}", S_T7R),
                      Paragraph(f'${c["priceTarget"]:,.0f}' if c else "–", S_T7R),
                      Paragraph(pc((c["priceTarget"] / last - 1) * 100, False) if c else "–", S_T7R),
                      Paragraph(f'${c["lowPriceTarget"]:,.0f}–${c["highPriceTarget"]:,.0f}' if c else "–", S_T7R),
                      Paragraph(f'{c["buy"]}/{c["hold"]}/{c["sell"]}' if c else "–", S_T7R),
                      Paragraph(" · ".join(pt_named(t, short=True)) or ('<font color="#62656e">ETF: no analyst targets</font>' if t in ETFS else '<font color="#62656e">none reported recently</font>'), S_T7)])
ptab = Table(pdata, colWidths=[0.7 * inch, 0.66 * inch, 0.62 * inch, 0.7 * inch, 0.92 * inch, 0.55 * inch, CW - 4.15 * inch], repeatRows=1)
ptab.setStyle(TableStyle(psty))
story.append(KeepInFrame(CW, FRAME_H - 60, [ptab], mode="shrink"))

IVP_START = PageBreak()
story += [IVP_START, Paragraph("Options IV check: are the options you're allowed to buy cheap?", S_H1),
          Paragraph(f"For each name, I took the expiry your rules allow (7–60 DTE from {fmt_d(NEXT_SESSION)}, ending before the next report) closest to 30 days. Its at-the-money implied volatility (IV) is compared with how much the stock has actually moved over the last 20 trading days (HV).", S_B), Spacer(1, 3),
          Paragraph('<font color="#13804a"><b>Cheap</b></font>: IV below actual movement (ratio under 1.0); the better time to buy. <b>Normal</b>: ratio 1.0–1.5. <font color="#b42318"><b>Expensive</b></font>: ratio 1.5 or more; you pay up and need a bigger move. <b>after earn.</b> = every allowed expiry runs into earnings, so no new options yet (Rule 3); the verdict and IV marked * are estimated without the earnings move, from two expiries after the report (term structure), so you know where each name stands once it has reported.', S_B), Spacer(1, 3),
          Paragraph((f"Source: delayed option quotes taken intraday {LAST:%A} ({LIVE_AT}), priced off the live stock price (mid of bid/ask)" if LIVE_AT else "Source: delayed option quotes at the Thu Dec 24 close (mid of bid/ask; single feed while Nasdaq's has been down since Dec 17)") + f", IV solved with Black-Scholes; HV from official closes. This compares IV with actual movement, not a true IV rank, because I don't have a verified year of IV history. Earnings move = straddle price on the first expiry after the report. Quotes change daily; check live before trading.", S_M), Spacer(1, 8)]
data = [[Paragraph(x, S_LAB) for x in ("TICKER", "IV CHECK", "IV", "HV (20D)", "RATIO", "EXPIRY USED", "EARNINGS MOVE", "NOTE")]]
sty = [("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("TOPPADDING", (0, 0), (-1, -1), 1.1), ("BOTTOMPADDING", (0, 0), (-1, -1), 1.1), ("LINEBELOW", (0, 0), (-1, -1), 0.4, LINE)]
S_T8 = st("t8", fontSize=8, leading=10)
S_T8R = st("t8r", fontSize=8, leading=10, alignment=TA_RIGHT)
for key, label, names in C.LISTS:
    sty += [("BACKGROUND", (0, len(data)), (-1, len(data)), CHIP), ("SPAN", (0, len(data)), (-1, len(data)))]
    data.append([Paragraph(f"<b>{X(label)}</b>", S_T8)] + [""] * 7)
    for t in names:
        v, ei = IVF[t], earn_info(t)
        xv = v.get("ex") if v["verdict"] == "Blocked" else None
        em = f'±{v["em"]["move"]:.1f}% by {fmt_d(dt.date.fromisoformat(v["em"]["exp"]), False)}' if v["em"] else (f'±{xv["jump"]:.1f}% on report day (est.)' if xv else '<font color="#62656e">Report too far out</font>' if ei["nxt"] else '<font color="#62656e">' + ("ETF · no earnings" if t in ETFS else "Already reported") + '</font>')
        notes = []
        if v["verdict"] == "Blocked":
            notes.append(f'After earnings {fmt_d(ei["nxt"], False)} (est.); buy from {fmt_d(first_buy(t, ei), False)}')
        if t in POST_LIVE:
            notes.append("Live Nov 6 quotes (new name)" if POST_LIVE[t] == NEW_LIVE else "Live Nov 4 quotes, post-report")
        if v["hv_has_earn"]:
            notes.append("HV has earnings move")
        if v["wide"]:
            notes.append("Wide quotes")
        data.append([Paragraph(f"<b>{t}</b>", S_T8), Paragraph(vlabel(t), S_T8),
                     Paragraph(f'{v["iv"]:.0f}%' if v["iv"] else (f'{xv["iv"]:.0f}%*' if xv else "–"), S_T8R), Paragraph(f'{v["hv"]:.0f}%', S_T8R),
                     Paragraph(f'{v["ratio"]:.2f}' if v["ratio"] else (f'{xv["ratio"]:.2f}*' if xv else "–"), S_T8R),
                     Paragraph(f'{fmt_d(dt.date.fromisoformat(v["exp"]), False)} ({v["dte"]}d)' if v["exp"] else "–", S_T8),
                     Paragraph(em, S_T8), Paragraph("; ".join(notes), st("t8m", fontSize=7.4, leading=9.5, textColor=WARN))])
it = Table(data, colWidths=[0.72 * inch, 0.75 * inch, 0.52 * inch, 0.65 * inch, 0.55 * inch, 0.95 * inch, 1.45 * inch, CW - 5.59 * inch], repeatRows=1)
it.setStyle(TableStyle(sty))
ivp = story.index(IVP_START)
story[ivp + 1:] = [KeepInFrame(CW, FRAME_H - 2, story[ivp + 1:] + [it], mode="shrink")]

# Stock pages
for key, label, names in C.LISTS:
    for t in names:
        s, ei, info = ST[t], earn_info(t), C.S[t]
        lab, pos, tot = LISTPOS[t]
        tone, rn = rule_note(t, ei)
        f = [PageBreak()]
        head = Table([[Paragraph(f'{t} <font name="DV" size="14">{X(info["name"])}</font>', S_TICK),
                       Paragraph(f'<font color="#62656e">{X(lab)} · #{pos} of {tot}</font>', st("hr", alignment=TA_RIGHT, fontSize=9))]],
                     colWidths=[CW * 0.68, CW * 0.32])
        head.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "BOTTOM"), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                                  ("LINEBELOW", (0, 0), (-1, -1), 1.2, INK), ("BOTTOMPADDING", (0, 0), (-1, -1), 5)]))
        f += [head, Spacer(1, 4), box([Paragraph('<font color="#1f5fbf"><b>WHAT IT DOES</b></font>  ' + X(info.get("profile") or info["what"]), st("pf", fontSize=8.8, leading=11.6))], ACCBG, pad=6), Spacer(1, 6)]
        hi_d = s["hiDate"].replace(", 2026", "").replace(", 2025", " 2025")
        vals = [(PXLAB, f'<font name="DVB" size="13">${s["last"]:,.2f}</font>'),
                ("DAY", pc(s["day"], size=12)), ("1 WEEK", pc(s["wk"], size=12)),
                ("1 MONTH", pc(s["m1"], size=12)), ("3 MONTHS", pc(s["m3"], size=12)),
                (f"FROM HIGH (${s['hi']:,.2f}, {hi_d})", pc(s["offhi"], size=12))]
        sw = [1.15, 0.92, 0.88, 0.92, 0.95]
        sw = [x * inch for x in sw] + [CW - sum(sw) * inch]
        stt = Table([[Paragraph(a, S_LAB) for a, _ in vals], [Paragraph(b, st("v", leading=16)) for _, b in vals]], colWidths=sw)
        stt.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), CHIP), ("LEFTPADDING", (0, 0), (-1, -1), 7), ("TOPPADDING", (0, 0), (-1, 0), 5),
                                 ("BOTTOMPADDING", (0, -1), (-1, -1), 5), ("TOPPADDING", (0, 1), (-1, 1), 0), ("LINEAFTER", (0, 0), (-2, -1), 0.6, colors.white)]))
        f += [stt, Spacer(1, 4), Image(chart(t), width=CW, height=CW * 1.9 / 7.3),
              Paragraph(f"3 months of daily closes ({fmt_d(s['m3_from'], False)} to {fmt_d(LAST, False)}{', last point live at ' + LIVE_AT if LIVE_AT else ''}); shaded = last month. Intraday ranges: 1 month ${s['lo1']:,.2f}–${s['hi1']:,.2f}; 3 months ${s['lo3']:,.2f}–${s['hi3']:,.2f}.", S_M),
              Spacer(1, 6)]
        if ei["nxt"]:
            days = (ei["nxt"] - TODAY).days
            red = days <= 21
            e1 = f'<font color="{"#b42318" if red else "#1c1d21"}"><b>{fmt_d(ei["nxt"])}</b></font>{" (est.)" if ei["est"] else ""} · {X(ei["when"])} · in {days} days'
        else:
            e1 = "<b>None</b> · an ETF does not report earnings" if t in ETFS else f"<b>Not set</b> · last reported {fmt_d(ei['last'])}"
        er = [[Paragraph("NEXT EARNINGS", S_LAB), Paragraph(e1, S_B)]]
        if ei["eps"] is not None:
            e2 = f"<b>{eps_s(ei['eps'])}</b>" + (f" vs {eps_s(ei['prior'])} a year ago" if ei["prior"] is not None else "") + (f" · {ei['n']} analyst{'s' if ei['n'] != '1' else ''}" if ei["n"] else "")
            er.append([Paragraph("CONSENSUS EPS", S_LAB), Paragraph(e2, S_B)])
        fg, bg = TONE[tone]
        er.append([Paragraph("OPTIONS WINDOW", S_LAB), Paragraph(f'<font color="{fg.hexval().replace("0x", "#")}">{X(rn)}</font>', S_B)])
        wi = len(er) - 1
        er += [[Paragraph(a, S_LAB), Paragraph(b, S_B)] for a, b in iv_rows(t, ei)]
        et = Table(er, colWidths=[1.25 * inch, CW - 1.25 * inch])
        et.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), ACCBG), ("BACKGROUND", (0, wi), (-1, wi), bg), ("VALIGN", (0, 0), (-1, -1), "TOP"),
                                ("TOPPADDING", (0, 0), (-1, -1), 3.5), ("BOTTOMPADDING", (0, 0), (-1, -1), 3.5), ("LEFTPADDING", (0, 0), (-1, -1), 7),
                                ("LINEBEFORE", (0, 0), (0, -1), 3, ACC)]))
        f += [et, Spacer(1, 6)]

        def bl(xs):
            return "<br/>".join("•  " + X(x) for x in xs)
        sec = [("LATEST RESULTS", X(info["results"])), ("GUIDANCE", X(info["guide"])), ("2026 CAPEX", X(info["capex"])),
               ("CURRENT PARTNERSHIPS", bl(info["partners"])), ("CATALYSTS", bl(info["catalysts"])),
               ("MARKET EVENTS", X(info["macro"])), ("RISKS", X(info["risks"])),
               ("WALL STREET TARGETS", pt_cons(t, s["last"]) + ("<br/>" + " · ".join(pt_named(t)) if TG.T.get(t) else "" if t in ETFS else "<br/><font color=\"#62656e\">No named firm target reported recently in your outlets.</font>"))]
        dt_ = Table([[Paragraph(a, S_LAB), Paragraph(b, S_B)] for a, b in sec], colWidths=[1.35 * inch, CW - 1.35 * inch])
        dt_.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LINEABOVE", (0, 1), (-1, -1), 0.5, LINE), ("LEFTPADDING", (0, 0), (-1, -1), 0),
                                 ("TOPPADDING", (0, 0), (-1, -1), 3.2), ("BOTTOMPADDING", (0, 0), (-1, -1), 3.2)]))
        src = " · ".join(f'<a href="{X(u)}" color="#1f5fbf">{X(l)}</a>' for l, u in info["src"])
        f += [dt_, Spacer(1, 5), Paragraph("<b>SOURCES</b>  " + src, st("src", fontSize=7.4, leading=10, textColor=MUT))]
        # one page per stock, always: shrink the page slightly if the content runs long
        story += [f[0], KeepInFrame(CW, FRAME_H - 2, f[1:], mode="shrink")]

doc.build(story)
print("wrote", OUT)
