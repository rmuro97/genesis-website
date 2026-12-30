# Per-stock research content for the report, in Ricky's list order.
# Every fact comes from the notes gathered Oct 25–30, 2026 (his outlets: CNBC, Bloomberg, Seeking Alpha, plus company SEC filings where coverage cited them).
SA = "https://seekingalpha.com/news/"
LISTS = [
 ("top5", "Top 10", ["AMZN", "NVDA", "SPCX", "SKHY", "ASX", "LYTE", "HPE", "DRAM", "EWY", "INTC"]),
 ("portfolio", "2026 Portfolio", ["EWT", "NBIS", "BE", "VRT", "APH", "CSCO", "ARM", "AMAT", "ANET", "LRCX", "AVGO", "MRVL", "KLAC", "CRDO", "SNDK", "TER", "COHR"]),
 ("dips", "15–50% Dip", ["DKS", "DOCN", "ORCL", "VICR", "NCLD", "CRWV", "VST", "QCOM", "HOOD", "SMCI", "NOW", "DDOG", "P", "IONQ", "CBRS", "GLW", "AKAM", "IREN", "BABA", "COIN", "MSTR", "CRCL"]),
]

S = {}

S["AVGO"] = dict(
 name="Broadcom", what="Custom AI chips (ASICs) for Google, OpenAI and Anthropic, plus AI networking and VMware software.",
 results="Fiscal Q3 (reported Sep 2): revenue $29.6B, up 86%; adjusted EPS $3.32 vs $3.24 expected; AI chip revenue $16.7B, up 221%.",
 guide="Fiscal Q4 revenue $34.8B (+93%), slightly under the $35.03B consensus; AI chip revenue $21.7B. Fiscal 2026 AI revenue raised to $58B (from $56B). Outlines $115B of AI chip revenue in fiscal 2027 and $230B in 2028.",
 capex="Its own capex is small. Its growth depends on customers' AI budgets, and it is now helping fund one: talks on a $50B+ financing deal for OpenAI's custom chips.",
 partners=["OpenAI and Anthropic custom chips (concentration flagged by analysts)", "Google TPU designs", "NTT DOCOMO 10-year VMware cloud deal (Oct 20)"],
 catalysts=["Earnings Thu Dec 10", "Hyperscaler capex held or trimmed (Amazon $220B, Alphabet $195–205B, Microsoft $170B), but Alphabet's and Amazon's cash burn sparked an AI-spending selloff Oct 29–30", "Progress on the OpenAI financing deal", "Nvidia earnings Nov 17 and GTC DC (Nov 30–Dec 3)"],
 macro="CEO Hock Tan says capital, not demand, is now the biggest limit on AI. Higher rates and AI-credit stress hit names tied to OpenAI and Anthropic financing. It names wafers, substrates, HBM memory and power as supply bottlenecks.",
 risks="Customer concentration in OpenAI and Anthropic; off-balance-sheet financing exposure; Q4 guide only in line.",
 src=[("CNBC · Broadcom Q3 report", "https://www.cnbc.com/2026/09/02/broadcom-avgo-q3-earnings-report-2026.html"), ("Seeking Alpha · $58B FY26 AI, $115B/$230B outlook", SA+"4639799"), ("Seeking Alpha · $50B+ OpenAI chip financing talks", SA+"4651203"), ("Seeking Alpha · CEO: capital is the biggest constraint", SA+"4652302"), ("Seeking Alpha · NTT DOCOMO VMware deal", SA+"4654578")])

S["AMZN"] = dict(
 name="Amazon", what="AWS cloud (the profit engine), e-commerce, ads; Anthropic's main cloud partner.",
 results="Q3 (Oct 29): sales $201.9B, up 12%, just under the $202.3B consensus; EPS $1.89 vs $1.96 expected. Record 13.9% operating margin ($28.1B). AWS revenue $46.0B, up 39% (faster than Q2's 37%); AWS operating income $17.8B, up 55%.",
 guide="2026 capex held at about $220B. Jassy says AWS can grow above 40% in both 2027 and 2028. Morgan Stanley's Nowak called it mostly an expectations miss (CNBC).",
 capex="Q3 capex $77.3B vs $58.7B expected (FactSet) and $35.1B a year ago; trailing 12-month free cash flow −$42.4B. That cash burn drove the selloff and the AI-spending worries.",
 partners=["Anthropic (AWS)", "3M expanded data-center products relationship (Oct 19)"],
 catalysts=["Reported Oct 29; next report late January (date not set)", "Analysts say buy the dip after the miss (CNBC, Oct 30)", "AWS re:Invent Nov 30–Dec 4", "Holiday season"],
 macro="The week's AI-spending scare: Alphabet's record one-day drop and Amazon's cash burn pushed investors toward companies that show returns on AI spending. Its capex is revenue for NVDA, AVGO, MRVL, CRDO, VRT and the optics names.",
 risks="Capex outrunning cash flow; retail growth only 12%; AI agents shopping on rival platforms.",
 src=[("CNBC · Q3: negative FCF of $42.4B, capex held", "https://www.cnbc.com/2026/10/29/amazon-amzn-q3-earnings-report-2026.html"), ("CNBC · AWS up 39%", "https://www.cnbc.com/2026/10/29/aws-q3-earnings-report-2026.html"), ("Seeking Alpha · slides on sales and capex guide", SA+"4660612"), ("CNBC · analysts say buy the dip", "https://www.cnbc.com/2026/10/30/amazon-earnings-analysts-stock.html")])

S["BE"] = dict(
 name="Bloom Energy", what="Solid-oxide fuel cells for on-site power at AI data centers.",
 results="Q3 (Oct 22): revenue $1.24B, $170M above estimates; non-GAAP EPS $0.94, $0.27 above. Stock still fell 11% on cash outflows and expansion costs.",
 guide="2026 revenue $4.4–4.6B; non-GAAP EPS outlook raised to $3.10–3.40.",
 capex="Factory capacity expansion (announced Sep 29). Spending on that expansion is why cash flow disappointed in Q3.",
 partners=["Oracle data-center power (a reported force-majeure notice on one Oracle site hit the stock Sep 24)", "Joined the S&P 500 in September"],
 catalysts=["The next earnings date isn't set (it just reported)", "New hyperscaler power contracts", "Trump's call (Oct 21) for data centers to supply their own electricity: a tailwind for on-site power"],
 macro="AI-power demand, utility grid limits and natural-gas prices (fuel). Rate-sensitive: the Fed held Oct 28 but December hike odds are ~83% (CNBC).",
 risks="Cash burn during expansion; execution on Oracle projects; valuation (the stock is 44% off its high after the report).",
 src=[("Seeking Alpha · 2026 guide $4.4–4.6B, EPS raised", SA+"4656392"), ("Seeking Alpha · slides on cash outflows", SA+"4656548"), ("Seeking Alpha · Oracle force-majeure report", SA+"4646631"), ("Seeking Alpha · joins S&P 500", SA+"4640512")])

S["CRDO"] = dict(
 name="Credo Technology", what="Active electrical cables, SerDes chips and optical DSPs that connect AI servers and switches.",
 results="Fiscal Q1 FY27 (Sep 1): revenue $479.0M, up 115%, above its own $465–475M guide; non-GAAP net income $236.3M. Shares fell on margin pressure.",
 guide="Fiscal Q2 revenue $525–535M, gross margin 67–69%. Targets more than $600M of optical revenue in fiscal 2027 and about 80%+ growth for the year.",
 capex="Light (it's a fabless chip company). Its demand follows hyperscaler AI-cluster builds.",
 partners=["Hyperscaler customers; the largest is 33% of revenue", "Moving from copper into optical connectivity"],
 catalysts=["Earnings Mon Dec 7 (estimated)", "Peer reads: Fabrinet Nov 2, Arista and Astera Labs Nov 3, Lumentum Nov 5, Marvell Dec 1", "Seeking Alpha upgrade 'The Reset Is Done' (Oct 23)"],
 macro="Trades with the optics/connectivity group and hyperscaler capex headlines. Tariffs and supply limits in optics were flagged by management.",
 risks="Customer concentration; gross-margin pressure; high volatility (fell 9.5% on Friday Oct 23; 51% off its high).",
 src=[("Seeking Alpha · Q2 guide, $600M+ optical target", SA+"4639254"), ("Seeking Alpha · shares fall on margin pressure", SA+"4639142"), ("Seeking Alpha · 80%+ FY27 growth signal", SA+"4599516")])

S["SPCX"] = dict(
 name="SpaceX", what="Starlink, launch, and a fast-growing AI business ('Super Intelligence', formerly xAI).",
 results="Q3 (Oct 20): revenue about $14.6B, up 161% vs $12.7B expected; operating income $2.8B; net income $4.4B. Super Intelligence revenue $7.56B (9x a year ago).",
 guide="Q1 2027 revenue $33–37B vs $22.2B consensus (LSEG).",
 capex="Q3 capex $19.6B, more than its revenue. It fell 9% on Oct 22 on capex worries. A ~$40B debt sale is nearing completion at higher borrowing costs.",
 partners=["AI partner network incl. Nvidia, Databricks, Bain (Oct 22)", "Proposed Tesla merger (needs Musk's approval; aimed to close before the end of Trump's term, per Bloomberg)", "Plans for 80K cell sites for a wireless network (report, Oct 23)"],
 catalysts=["The next earnings date isn't set (it just reported)", "Tesla merger terms", "Debt-sale pricing", "Starlink–Ukraine dispute headlines", "Phillip double upgrade, $250 target (Oct 23)"],
 macro="Rates and credit spreads (heavy borrowing); AI-capex sentiment; politics (Pentagon/Ukraine, White House).",
 risks="Capex burn; merger governance; key-person risk (Musk).",
 src=[("CNBC · Q3 beat, analysts", "https://www.cnbc.com/2026/10/21/spacex-stock-q3-earnings-analysts.html"), ("Seeking Alpha · falls 9% on capex", SA+"4656304"), ("Seeking Alpha · $40B debt sale", SA+"4656340"), ("Seeking Alpha · AI partner network", SA+"4655984"), ("Seeking Alpha · Tesla merger needs Musk approval", SA+"4656357"), ("Seeking Alpha · 80K cell sites", SA+"4656417")])

S["CIEN"] = dict(
 name="Ciena", what="Optical networking systems connecting AI data centers and telecom networks.",
 results="Fiscal Q3 (Sep 3): revenue $1.67B, $30M above estimates; non-GAAP EPS $2.11, $0.38 above. Raised full-year guidance; stock fell 10% that day on rotation.",
 guide="At least 30% revenue growth in fiscal 2027, a $10B+ backlog, 25–27% operating margin. Investor day (Sep 16): 30% revenue CAGR target through 2029.",
 capex="Its demand follows hyperscaler network spending; it also launched a $200M venture fund.",
 partners=["Hyperscaler and telecom customers"],
 catalysts=["Earnings Thu Dec 10", "Peer reads: Fabrinet Nov 2, Arista Nov 3, Lumentum Nov 5, Marvell Dec 1", "Optical-group momentum: Lumentum says AI parts are sold out into 2029"],
 macro="AI capex headlines move the optics group as a block (it rose 13.8% on Marvell's Oct 6 investor day).",
 risks="Already priced like a compounder (analysts); profit-taking swings of ±10%.",
 src=[("Seeking Alpha · ≥30% FY27 growth, $10B+ backlog", SA+"4640053"), ("Seeking Alpha · 30% CAGR through 2029", SA+"4643478")])

S["MRVL"] = dict(
 name="Marvell", what="Custom AI silicon and data-center connectivity (electro-optics, DSPs).",
 results="Its last quarterly report was in August. On Oct 6 investor day it raised targets instead (below).",
 guide="Fiscal 2028 revenue target raised to about $20B (from about $18B); fiscal 2031 target $70–90B. Expects custom chips to accelerate from the second half of fiscal 2027.",
 capex="Fabless. Its demand follows hyperscaler custom-chip programs.",
 partners=["Open Compute data-center security group with Microsoft and Oracle (Oct 13)", "Google TPU supply chain (TPU v9 slightly delayed, per GF)"],
 catalysts=["Bloomberg (Oct 28): in advanced talks to buy Lumentum in an all-stock deal (Lumentum ~$83–85B), possibly announced as soon as this week. MRVL fell 11%+ on the report", "Earnings Tue Dec 1 (estimated)", "AWS re:Invent Nov 30 (custom chips)"],
 macro="AI-capex sentiment; reads through to the whole optics group (AAOI, GLW, CIEN, COHR, CRDO, NOK). Lumentum says optical parts are sold out into early 2029.",
 risks="Dilution and integration risk from a Lumentum deal; program timing (TPU delays).",
 src=[("Bloomberg · nears deal for Lumentum", "https://www.bloomberg.com/news/articles/2026-10-28/marvell-is-said-to-near-deal-for-lumentum-in-ai-related-megadeal"), ("Seeking Alpha · jumps on raised guidance at investor day", SA+"4650555"), ("Seeking Alpha · investor day $20B outlook", "https://seekingalpha.com/article/4952697"), ("Seeking Alpha · OCP security group", SA+"4652456")])

S["SKHY"] = dict(
 name="SK hynix", what="Memory chips: HBM for AI accelerators, DRAM and NAND (Solidigm).",
 results="Q3 (Oct 28 Seoul, Tue evening US): record revenue ₩104.6T (+328% y/y, the first quarter above ₩100T); operating profit ₩83.3T (+632%, 80% margin), above the ~₩77T consensus; net profit ₩39.8T. Shares rose ~11% in Seoul and 13%+ in New York on Wed Oct 28 (CNBC), then gave back gains in Friday's chip selloff.",
 guide="No formal guidance. HBM4 shipments began in earnest in Q3 and should pass HBM3E in shipments and revenue in Q4. Long-term deals with 14 customers cover over half of 2027–28 capacity; it sees demand above supply through 2030.",
 capex="M15X ramps to full capacity by year-end; investment rises 'significantly' next year as Yongin phase 1 starts full operation.",
 partners=["~₩100T of 2026 shareholder returns: ₩30T+ dividends, ₩60T+ buybacks", "Q3 dividend ₩20,000/share (half special, from Kioxia gains) + ₩20T buyback", "DRAM supply talks with Alibaba and Tencent (report, Oct 27)", "Solidigm: $45B U.S. plant talks (report)"],
 catalysts=["Reported Oct 27 (US time); next date not set", "Nvidia AI Day Seoul Nov 9–10; Nvidia earnings Nov 17", "Your planned Mon Nov 2 entry with AVGO"],
 macro="Memory pricing, Korean won and the Kospi; China capacity (CXMT) and US approvals for its China fabs.",
 risks="Memory-cycle fears; net profit fell 58% q/q on non-operating losses; 27% off its high.",
 src=[("SK hynix newsroom · Q3 results", "https://news.skhynix.com/en/q3-2026-business-results/"), ("Seeking Alpha · shares jump on profit beat, payout plan", SA+"4658610"), ("Seeking Alpha · Q3 headline numbers", SA+"4658571"), ("CNBC · shares jump 11% on record profit", "https://www.cnbc.com/2026/10/28/sk-hynix-third-quarter-profit.html")])

S["AMAT"] = dict(
 name="Applied Materials", what="The largest chip-equipment maker (deposition, etch, inspection).",
 results="Fiscal Q3 (Aug 13): record revenue $9.12B and record non-GAAP EPS $3.50; raised its Q4 outlook.",
 guide="CEO raised his 2026 chip-systems expectations and sees another strong growth year in 2027. Q4 consensus EPS $4.06 (Nasdaq). China sales are limited by US export rules.",
 capex="Its own investments: a $5B EPIC R&D center (Oct 12) and $5B in India over a decade. Its demand follows foundry and memory capex.",
 partners=["Deeper Intel collaboration (Oct 6)", "KIOXIA next-gen memory (Sep 29)", "Singapore ties with KLA and GlobalFoundries"],
 catalysts=["Earnings Thu Nov 12 after the close", "KLA beat and guided $4.5–4.9B (Oct 28); Intel guided below estimates (Oct 29)", "Lam's cautious Dec-quarter guide (Oct 21) is the overhang"],
 macro="Export controls and China; memory and foundry capex; Barron's says the group's trouble 'could be just getting started'.",
 risks="China revenue decline; supply-chain limits like those Lam flagged; 48% off its high.",
 src=[("Seeking Alpha · Q3 call transcript", "https://seekingalpha.com/article/4936471"), ("Seeking Alpha · $5B EPIC center", SA+"4652276"), ("Seeking Alpha · Intel collaboration", SA+"4650539"), ("Seeking Alpha · KIOXIA partnership", SA+"4648222")])

S["VRT"] = dict(
 name="Vertiv", what="Data-center power and liquid cooling.",
 results="Q3 (Oct 28): sales $4.31B, up 61%; adjusted EPS $2.21, up 78% ($0.39 above estimates); adjusted operating margin 25.2%; organic orders up more than 100%. Stock jumped 16% to $242.94 that day (Seeking Alpha).",
 guide="2026 raised to $14.65B sales and $7.15 adjusted EPS (from ~$14B / $6.70). Q4 sales ~$4.41B at the midpoint, 50% organic growth; signals above-market growth into 2027.",
 capex="Buying capacity through acquisitions: UtilityInnovation Group ($1.45B + earnouts) and King Environmental Services (liquid cooling). Last backlog figure found: $15.0B (Q4 2025).",
 partners=["Hyperscaler and colocation customers"],
 catalysts=["Reported Oct 28; next report February (date not set)", "Hyperscaler capex held: Amazon $220B, Alphabet $195–205B; Microsoft trimmed to $170B on chip delays", "Nvidia earnings Nov 17"],
 macro="AI-infrastructure trade; rising Treasury yields have hit this group before (Aug 18, Oct 15).",
 risks="Valuation; backlog conversion; hyperscaler spending discipline after the week's AI-spending scare.",
 src=[("Seeking Alpha · surges 16% on Q3, outlook raise", SA+"4659639"), ("Seeking Alpha · $14.65B / $7.15 2026 outlook", SA+"4659493"), ("CNBC · CEO on 17% drop", "https://www.cnbc.com/2026/07/29/vertiv-ceo-addresses-stock-plunge-disappointing-quarter.html"), ("Seeking Alpha · raised 2026 outlook", SA+"4621076"), ("Seeking Alpha · UtilityInnovation deal", SA+"4639364"), ("Seeking Alpha · King Environmental deal", SA+"4646516")])

S["COHR"] = dict(
 name="Coherent", what="Optical transceivers, lasers and materials for AI data centers.",
 results="Fiscal Q4 (Aug 12): revenue $2.05B (top of guidance); non-GAAP EPS $1.74 (above guidance); data-center and communications revenue for the year up 40% to $5.28B.",
 guide="Press reports point to quarterly revenue above $3B by the end of fiscal 2027; supply is ramping faster than expected. Q1 consensus EPS $1.78.",
 capex="Expanding production capacity (transceivers, 300mm silicon carbide).",
 partners=["PhotonLink integrated-optics platform for AI data centers (Sep 21)", "AI hyperscaler customers"],
 catalysts=["Earnings Wed Nov 4 after the close", "Lumentum Nov 5; Fabrinet Nov 2", "Optical shortage: Lumentum says AI parts are sold out into early 2029 (Oct 9)"],
 macro="Optics trades as a group on AI-capex news; it fell 12.5% on Oct 22 with Lumentum.",
 risks="Price swings; 51% off its high.",
 src=[("Seeking Alpha · Q4 revenue +34%", SA+"4631806"), ("Seeking Alpha · supply ramp, targets raised", SA+"4632305"), ("Seeking Alpha · Lumentum: sold out to 2029", SA+"4651678"), ("Seeking Alpha · PhotonLink", SA+"4645180")])

S["HOOD"] = dict(
 name="Robinhood", what="Retail brokerage: stocks, options, crypto, prediction markets.",
 results="Q3 (Oct 27): revenue $1.42B, $10M below estimates; non-GAAP EPS $0.60, $0.04 below, hit by venture-fund-related losses. The stock dipped after hours.",
 guide="2026 adjusted operating expenses $2.675–2.75B. Plans 24/7 stock trading later this year.",
 capex="Light. Bought its first $25M of bitcoin for its balance sheet (Oct 7).",
 partners=["Ripple infrastructure: stablecoins, institutional markets, treasury (Oct 27)", "Crypto.com and Susquehanna (prediction markets)", "Cboe KPI options approved by the SEC (Oct 14)", "Dubai expansion (Oct 23)"],
 catalysts=["Reported Oct 27; next date not set", "Circle reports Nov 4; Binance hack (Oct 29) hit crypto names", "24/7 equity trading launch"],
 macro="Bitcoin and trading volumes; rate path (interest income); crypto legislation (the Clarity Act stalled in the Senate).",
 risks="Earnings miss and higher spending; crypto weakness; regulatory pushback on tokenized stocks.",
 src=[("Seeking Alpha · Q3 miss", SA+"4658351"), ("Seeking Alpha · VC losses hit EPS", SA+"4658309"), ("Seeking Alpha · OpEx guide, 24/7 trading", SA+"4658555"), ("Seeking Alpha · Ripple deal", SA+"4657939")])

S["ARM"] = dict(
 name="Arm Holdings", what="Licenses chip designs (CPU IP) and is building its own data-center CPU.",
 results="Fiscal Q1 FY27 (late Jul): revenue about $1.29B, up 22%, above its $1.26B guide; EPS $0.45, $0.05 above. Data-center royalties more than doubled (analyst read).",
 guide="Q2 consensus EPS $0.22 (Nasdaq). An analyst read of management's long-term target: $25B revenue and $9+ EPS by 2031.",
 capex="Light (IP licensing).",
 partners=["Every major hyperscaler is ramping Arm server chips", "IBM dual-architecture mainframe", "Early talks on a possible Eliyan takeover (report)"],
 catalysts=["Earnings Wed Nov 4 after the close", "Apple Nov 2, AMD Nov 3", "Fallout from the Qualcomm lawsuit (jury found Arm breached the license agreement, Oct 13)"],
 macro="Semiconductor sentiment; AI-trade swings (it fell 9% and rose 17% within September).",
 risks="Legal loss to Qualcomm; investor pushback on the CEO's pay package; 52% off its high.",
 src=[("Seeking Alpha · Q1 FY27 presentation", "https://seekingalpha.com/article/4928459"), ("Seeking Alpha · Qualcomm–Arm verdict", SA+"4652607")])

S["GLW"] = dict(
 name="Corning", what="Optical fiber and cable for AI data centers, plus glass and solar materials.",
 results="Q3 (Oct 27): core sales $5.08B (+19%), $50M above estimates; core EPS $0.91, $0.03 above. Optical Communications $2.38B (+44%); Solar +37%, ramping slower than planned. The stock still closed −1.1%.",
 guide="Q4 core sales $5.2–5.3B and core EPS $0.96–1.00 (about +36%), above estimates. The 'Springboard' run rate has passed $20B; targets $30B by 2028 and $40B by 2030.",
 capex="Raised money through a $2B equity distribution agreement (stock fell 14%, Sep 14) to fund growth.",
 partners=["Verizon multi-billion fiber deal (Sep 8)", "AT&T multi-year fiber deal (Sep 29)", "Lumentum + Qualcomm AI optical tech (Sep 21)", "Meta fiber deal (Jan)"],
 catalysts=["Reported Oct 27; next date not set", "Hyperscaler capex held: Amazon $220B, Alphabet $195–205B; Microsoft $170B", "Apple earnings Nov 2"],
 macro="AI optics demand; telecom fiber builds; solar trade policy (polysilicon tariffs).",
 risks="Share dilution from the equity program; slower solar ramp; 51% off its high.",
 src=[("Seeking Alpha · Q3 beat", SA+"4657766"), ("Seeking Alpha · Q4 guide, Springboard past $20B", SA+"4658093"), ("Corning 8-K · Q3 release", "https://www.sec.gov/Archives/edgar/data/0000024741/000002474126000273/glw-20261027xex99xq32026.htm"), ("Seeking Alpha · AT&T deal", SA+"4648005")])

S["INTC"] = dict(
 name="Intel", what="CPUs (PC and data center) and a contract foundry (18A / 14A).",
 results="Q3 (Oct 29): revenue $16.51B, up 21%, in line with $16.50B expected; adjusted EPS $0.52 vs $0.40. Data-center and AI segment had its fastest growth in 15 years. The stock fell 28.6% Friday, its worst day since 1974 (CNBC).",
 guide="Q4 revenue $15–16B and adjusted EPS $0.25, below estimates. CFO Zinsner: 'We see the PC slowdown continuing at least through the first half of next year' (memory costs). 18A ramp continues; 14A customer decisions expected into 1H 2027.",
 capex="Arizona fab tools being installed (Wedbush says this supports revenue growth).",
 partners=["Applied Materials collaboration", "Musk's Terafab project", "Agentic AI is lifting CPU demand (Mizuho)"],
 catalysts=["Reported Oct 29; next report late January", "News of foundry customer wins", "Analyst target changes after the guide miss"],
 macro="Memory shortage limits PC builds; the US government's stake lost ~$12B in value Friday (CNBC).",
 risks="PC slowdown into 1H 2027; foundry customer timing; 55% off its high after Friday.",
 src=[("CNBC · plunges on PC-slowdown guide", "https://www.cnbc.com/2026/10/29/intel-intc-q3-earnings-report-2026-.html"), ("Seeking Alpha · Q3 results, guide miss", SA+"4660336"), ("CNBC · Q2 report", "https://www.cnbc.com/2026/07/23/intel-intc-earnings-report-q2-2026.html"), ("Seeking Alpha · Wedbush on Arizona fab", SA+"4656527"), ("Seeking Alpha · JPM upgrade", SA+"4654160")])

S["KLAC"] = dict(
 name="KLA", what="Chip process control and inspection equipment.",
 results="September quarter (Oct 28): revenue $4.14B, above the $4.0B guide midpoint ($98M above estimates); non-GAAP EPS $1.22, $0.04 above estimates (Seeking Alpha).",
 guide="December quarter revenue $4.5–4.9B and EPS $1.33–1.55 (Seeking Alpha). Raised its 2026 wafer-equipment view to the mid-$150B range and sees 2027 above $200B.",
 capex="Its demand follows foundry, memory and advanced-packaging spending. Margin pressure from memory prices, tariffs and supply lead times.",
 partners=["Singapore semiconductor ties with Applied Materials and GlobalFoundries"],
 catalysts=["Reported Oct 28; next report late January", "Applied Materials Nov 12 (group read-through)", "2027 WFE above $200B is the bull case"],
 macro="Export controls; China; wafer-equipment cycle; Friday's chip selloff.",
 risks="Chip-equipment selloffs when AI spending is questioned; 48% off its high.",
 src=[("Seeking Alpha · pops on Q1 results, guidance", SA+"4659498"), ("Seeking Alpha · what Wall Street's saying", SA+"4660227"), ("Seeking Alpha · ~$4B Sept-qtr, WFE low-$150B", SA+"4619965"), ("Seeking Alpha · falls 10%", SA+"4656277")])

S["NVDA"] = dict(
 name="Nvidia", what="AI accelerators (Blackwell, Vera Rubin), networking, software.",
 results="Fiscal Q2 FY27 (Aug 26): revenue $96.22B vs ~$92B expected; adjusted EPS $2.22; data center about $89B, up 117%; gross margin ~75%.",
 guide="Fiscal 2028 revenue growth about 70% (vs ~44–45% expected). Gross margin expected to bottom around 71–72% in fiscal Q4 because of memory costs. China data-center sales are excluded from the outlook. A secondary source puts fiscal Q3 at about $108B.",
 capex="Investing in partners: a ~$10B European push and backing German AI startups. TD Cowen says it may be backstopping Oracle data centers.",
 partners=["GTC Berlin deals: Amkor ($1.3B), Dell AI Factory, CrowdStrike, E.ON nuclear-site study", "~$35B of orders for a new export-compliant GPU from Chinese tech giants (report, Oct 20)", "Samsung using TSMC tech for its next memory chips"],
 catalysts=["Earnings Tue Nov 17 after the close (confirmed by Nvidia)", "Hyperscaler capex held (Amazon $220B, Alphabet $195–205B, Microsoft $170B on chip-supply delays)", "Nvidia AI Day Seoul Nov 9–10; GTC DC Nov 30–Dec 3 (Huang keynote Dec 1)"],
 macro="Huang says scarce capital is holding back the neoclouds (CoreWeave and Nebius are customers). China export policy; memory costs.",
 risks="Seaport repeated its Sell rating on mounting competition; customers' financing.",
 src=[("CNBC · Q2 FY27 takeaways", "https://www.cnbc.com/2026/08/26/nvidia-nvda-earnings-report-q2-2027-live-updates.html"), ("Seeking Alpha · $35B China orders (report)", SA+"4654626"), ("Seeking Alpha · Oracle backstop (TD Cowen)", SA+"4654748"), ("Seeking Alpha · Berlin deals", SA+"4655130"), ("Seeking Alpha · Huang on neocloud capital", SA+"4655787")])

S["QCOM"] = dict(
 name="Qualcomm", what="Smartphone chips and licensing, expanding into autos, IoT and data-center AI.",
 results="Fiscal Q3 (Jul 29): revenue $9.9B (down 4%); non-GAAP EPS $2.21. Handsets down 20% (management called this the bottom); autos up 61%; IoT up 9%.",
 guide="Fiscal Q4 revenue $9.7–10.5B and EPS $2.05–2.25, below the $10.02B / $2.36 consensus because of the memory supply crunch. Chip price increases from Sep 1. Expects non-handset revenue above 60% in fiscal 2027.",
 capex="Light. Data-center custom silicon ships to a major hyperscaler starting in December.",
 partners=["Apple patent license renewed (Sep 24)", "Huawei patent license (Oct 5)", "Won its lawsuit against Arm (Oct 13)", "Buying PickNik (robotics)", "Lumentum + Corning AI optics"],
 catalysts=["Earnings Wed Nov 4 after the close", "Apple Nov 2", "Possible November layoffs (report)", "Ambarella takeover interest (report)"],
 macro="The memory shortage hits phone builds; smartphone demand; China.",
 risks="Handset weakness; data-center ramp timing. Q4 consensus EPS $1.46 (Nasdaq).",
 src=[("CNBC · Q3 report", "https://www.cnbc.com/2026/07/29/qualcomm-qcom-earnings-report-q3-2026-.html"), ("Seeking Alpha · handset bottom", "https://seekingalpha.com/news/4620785"), ("Seeking Alpha · Huawei license", SA+"4650073"), ("Seeking Alpha · layoffs report", SA+"4654534")])

S["IONQ"] = dict(
 name="IonQ", what="Trapped-ion quantum computers; now owns the SkyWater foundry.",
 results="Q2 (Aug 5): record revenue $80.1M (secondary source).",
 guide="2026 revenue raised to $280–290M (standalone, before SkyWater).",
 capex="Funded by equity: seeking about $2B in net proceeds from a stock and warrant offering (Oct 14).",
 partners=["Acquired SkyWater (~$1.8B, closed Jul 31)", "DARPA picked IBM and IonQ for the next phase of fault-tolerant quantum work (Oct 8)", "Nvidia (error-correction milestone, Sep 23)", "Buying Elisity (cybersecurity) for $1.3B in stock (Oct 12; the stock fell)", "SDT (South Korea), FIU Superion system"],
 catalysts=["Earnings Wed Nov 4 (estimated)", "Quantum-sector headlines", "Integration of SkyWater and Elisity"],
 macro="High-beta and rate-sensitive; risk appetite for speculative tech.",
 risks="Dilution from offerings and stock deals; losses (consensus EPS −$0.79); 57% off its high.",
 src=[("Seeking Alpha · $280–290M 2026 outlook", SA+"4627131"), ("Seeking Alpha · DARPA selection", SA+"4651377"), ("Seeking Alpha · Elisity deal", SA+"4652040"), ("Seeking Alpha · ~$2B offering", SA+"4652885")])

S["CBRS"] = dict(
 name="Cerebras", what="Wafer-scale AI chips and an inference cloud.",
 results="Q2 (Aug 12): GAAP revenue ~$180M (vs $194M expected); 'core' revenue $210M; net loss $450.5M. Stock fell 14% despite raising guidance.",
 guide="Q3 core revenue $214–216M; 2026 core revenue $880–890M (raised from $855–865M); plans to more than triple revenue in 2027. Order backlog (RPO) $25.4B.",
 capex="600 MW of data-center capacity under contract; Compute Nordic 165 MW site in Finland.",
 partners=["OpenAI: 750 MW of inference capacity through 2028, an option for 1.25 GW more, deal worth over $10B; Altman calls it a 'close partner'", "Compute Nordic, Callosum"],
 catalysts=["Earnings Thu Nov 12 (estimated)", "New OpenAI capacity tranches", "Nvidia Nov 17"],
 macro="AI-inference demand; OpenAI's funding health.",
 risks="Heavy reliance on OpenAI; losses; 64% off its high.",
 src=[("CNBC · Q2 report", "https://www.cnbc.com/2026/08/12/cerebras-cbrs-q2-earnings-report-2026.html"), ("Seeking Alpha · $880–890M core outlook", SA+"4632042"), ("Seeking Alpha · Altman 'close partner'", SA+"4650091")])

S["CRWV"] = dict(
 name="CoreWeave", what="AI 'neocloud' renting Nvidia GPU capacity.",
 results="Q2 (Aug 11): revenue $2.58B, up 112%; adjusted loss $1.03 per share (vs −$1.20 expected). Backlog $104B (about $129B including $25B signed early in Q3); 1.5 GW active power.",
 guide="Q3 revenue $3.4–3.6B; 2026 revenue $12.4–13.2B; adjusted operating income $960M–1.15B; more than 1.85 GW active by year-end. Q3 consensus EPS −$1.45.",
 capex="2026 capex $35–39B (raised from $31–35B). Debt about $35.6B; Q2 net interest $640M.",
 partners=["Anthropic and Meta contracts", "Nvidia (supplier)", "New robotics/EV workloads and a zero-trust AI framework (Oct 21)"],
 catalysts=["⚠ Earnings Tue Nov 10 after the close (confirmed)", "Financing news: credit spreads hit a record Oct 15", "Analyst split: Goldman upgrade and UBS Buy vs Bernstein 'not bottom yet'"],
 macro="The center of the AI-credit stress. Gartner predicts 80% of neoclouds will be gone by 2030; short sellers have $6B in paper profits. Rates and credit spreads drive it.",
 risks="Debt load and refinancing; customer concentration; new 52-week low on Oct 22 (61% off its high).",
 src=[("CNBC · Q2 report", "https://www.cnbc.com/2026/08/11/coreweave-crwv-q2-earnings-report-2026.html"), ("Seeking Alpha · Gartner neocloud warning", SA+"4653029"), ("Seeking Alpha · new 52-week low", SA+"4656253"), ("Seeking Alpha · Piper: financing fears overblown", SA+"4655159"), ("Seeking Alpha · shorts' $6B profits", SA+"4656446")])

S["VICR"] = dict(
 name="Vicor", what="Power modules that feed AI processors (Vertical Power Delivery), plus royalties from licensing that technology.",
 results="Q3 (Oct 20): revenue $197.1M (+78.5% y/y); gross margin 68.3%; net income $63.3M; EPS $1.33 ($0.04 below estimates).",
 guide="Q4: product revenue up about 10% and at least $43M of royalties. 2026 revenue above $600M; long-term target $2.5B at a 70% gross margin.",
 capex="Fab-2 equipment deployment targeted for Q2 2027.",
 partners=["New licensing agreement (it raised its Q3 outlook on the royalties, Sep 21–30)", "Royalties about 34% of revenue (analyst)"],
 catalysts=["The next earnings date isn't set (it just reported)", "New license signings", "ITC litigation outcomes"],
 macro="AI-power trade; small-cap volatility.",
 risks="Timing of license deals; litigation; 54% off its high.",
 src=[("Seeking Alpha · Q4 outlook, Fab-2", SA+"4654741"), ("Seeking Alpha · revenue surges, EPS miss", "https://seekingalpha.com/news/4654595")])

S["LRCX"] = dict(
 name="Lam Research", what="Etch and deposition equipment, heavily tied to memory capex.",
 results="September quarter (Oct 21): revenue $8.22B, $80M above; non-GAAP EPS $2.20, $0.02 above; record margins (operating margin above 40%).",
 guide="December-quarter guide trimmed on supply-chain issues; China revenue falling. Sees 2027 wafer-equipment spending above $200B; Aether revenue target raised to $2.5B by 2030. Stock fell 12% on Oct 22.",
 capex="$3B R&D lab network over 5 years; dividend raised 26.9%.",
 partners=["Memory makers (SK hynix, Samsung, Micron) are its key customers"],
 catalysts=["The next earnings date isn't set (late January)", "SK hynix record Q3 and plans to raise investment significantly in 2027; KLA sees 2027 WFE above $200B"],
 macro="Export controls / China; memory capex; Barron's sees more downside for the group.",
 risks="China decline; supply constraints; 47% off its high.",
 src=[("Seeking Alpha · retreats 12% on cautious guide", SA+"4656207"), ("Seeking Alpha · >$200B 2027 WFE", SA+"4655710")])

S["TER"] = dict(
 name="Teradyne", what="Chip test equipment (AI accelerators, HBM/memory, networking) plus robotics.",
 results="Q3 (Oct 27): revenue $1.306B (+70% y/y), $40M above estimates; non-GAAP EPS $2.29, $0.23 above. Semiconductor Test $1.072B, Product Test $138M, Robotics $96M.",
 guide="Q4 revenue $1.25–1.35B; non-GAAP EPS $1.95–2.25 (GAAP $1.88–2.18). CEO: demand 'extended across the AI value chain, from memory and hard disk drive test to high-speed interconnect and robotics.'",
 capex="Its demand follows AI-chip and HBM test needs.",
 partners=["FormFactor collaboration (Oct 12)", "HBM/memory test demand (SK hynix record quarter the same night)"],
 catalysts=["Reported Oct 27; next date not set", "KLA beat (Oct 28); Applied Materials Nov 12 (equipment read)", "Nvidia earnings Nov 17"],
 macro="Chip-equipment sentiment; memory test demand.",
 risks="Q4 guide midpoint roughly flat with Q3; revenue swings from concentrated AI orders; 33% off its high.",
 src=[("Seeking Alpha · Q3 beat", SA+"4658431"), ("Teradyne · Q3 release", "https://investors.teradyne.com/news-events/press-releases/detail/455/teradyne-reports-third-quarter-2026-results"), ("Seeking Alpha · FormFactor collaboration", SA+"4652273")])

S["NBIS"] = dict(
 name="Nebius", what="AI neocloud (GPU cloud), CoreWeave's closest peer.",
 results="Q2 (Aug 12): revenue $582.3M (+454%); AI cloud $574.9M (+514%); annual run-rate $3.0B at end of June. Shares rose 28–34%.",
 guide="Reaffirmed 2026 revenue of $3.0–3.4B and annual run-rate (ARR) guidance of $7–9B; capacity target raised to 5 GW. Q3 consensus EPS −$0.43.",
 capex="2026 capex $20–25B; customer prepayments cover 50–70% of project capex. New $3.5B Citi financing facility (Oct 22).",
 partners=["Meta: $12B over 5 years on Vera Rubin from early 2027, plus up to $15B more", "Microsoft (capacity tranches delivered)", ">$40B of additional contracted revenue", "Bought Inferize (inference)"],
 catalysts=["Earnings Tue Nov 10 (estimated)", "CoreWeave Nov 10", "Live spot GPU pricing launched (Oct 21)"],
 macro="Neocloud credit sentiment (Gartner, short sellers); rates.",
 risks="Funding gap and reliance on outside capital; it fell 12% on Oct 16.",
 src=[("Seeking Alpha · surges after Q2", SA+"4631437"), ("Seeking Alpha · $3.5B Citi facility", SA+"4655808"), ("Seeking Alpha · Gartner ratings", SA+"4653414")])

S["VST"] = dict(
 name="Vistra", what="Power producer (nuclear and gas) selling power to data centers.",
 results="Q2 (Aug 7): reaffirmed its 2026 adjusted EBITDA target of $6.8–7.6B; committed up to $1B to the Helix partnership.",
 guide="2026 adjusted EBITDA $6.8–7.6B. Q3 consensus EPS $2.87.",
 capex="DOE confirmed a loan of up to $4.2B to raise nuclear output (Oct 5); $1.5B of junior subordinated notes (Sep).",
 partners=["AWS: 20-year deal for 1,200 MW from the Comanche Peak nuclear plant (deliveries from Q4 2027)", "Meta: 20-year deals for 2,609 MW from its PJM nuclear plants", "New Era Energy: 207 MW gas deal, 20 years"],
 catalysts=["Earnings Fri Nov 6 before the open", "Microsoft/Alphabet/Amazon power demand comments", "FERC rejected most of PJM's data-center curtailment plan (Oct 12)"],
 macro="Power prices, gas prices, grid rules for data centers; rate-sensitive (pays a dividend).",
 risks="Regulatory changes on data-center grid access.",
 src=[("Seeking Alpha · 2026 EBITDA target", "https://seekingalpha.com/news/4517590"), ("Seeking Alpha · $4.2B DOE loan", SA+"4650394"), ("Seeking Alpha · FERC/PJM", SA+"4652290")])

S["ORCL"] = dict(
 name="Oracle", what="Oracle Cloud Infrastructure (AI data centers for OpenAI and others) plus database software.",
 results="Fiscal Q1 FY27 (Sep 10): revenue $19.35B (vs $19.14B); cloud infrastructure $7.4B (+121%); contract backlog (RPO) $664B (+$209B), more than $30B of new AI contracts.",
 guide="Fiscal 2027 revenue of at least $90B and $8.10 adjusted EPS. Q2 consensus EPS $1.57.",
 capex="Q1 capex $28.5B (vs $8.5B a year ago); free cash flow −$5.4B. The CFO put fiscal 2027 net capex at about $70B, excluding $20–25B of customer prepayments.",
 partners=["OpenAI (BofA: more than half of the backlog)", "Nvidia may be backstopping its data centers (TD Cowen)", "AstraZeneca AI collaboration", "OCP security group with Marvell and Microsoft", "$1B partner-ecosystem commitment (Oct 23)", "Bloom Energy on-site power"],
 catalysts=["Earnings Wed Dec 9", "OpenAI funding news"],
 macro="Center of the AI-credit stress: Oracle and CoreWeave credit spreads hit records Oct 15. Rates; power availability (it uses trucked natural gas to keep sites on track).",
 risks="OpenAI concentration; negative free cash flow; 56% off its high.",
 src=[("CNBC · Q1 FY27", "https://www.cnbc.com/2026/09/10/oracle-orcl-q1-earnings-report-2027.html"), ("Seeking Alpha · record CDS spreads", SA+"4653250"), ("Seeking Alpha · $1B partner commitment", SA+"4656530"), ("Seeking Alpha · Nvidia backstop", SA+"4654748")])

S["AKAM"] = dict(
 name="Akamai", what="CDN/edge network, cloud security, and a fast-growing cloud-computing business.",
 results="Q2 (Aug 6): revenue $1.1B, $10M above; non-GAAP EPS $1.59, $0.01 above.",
 guide="Expects low-teens revenue growth in 2027, backed by $2.8B of cloud-infrastructure commitments. 2026 guide reaffirmed after the Anthropic deal. Q3 consensus EPS $0.92.",
 capex="Analysts estimate about $5.5B of capex to serve the Anthropic contract; the financial impact starts in 2027.",
 partners=["Anthropic: $11.6B over 7 years for CPU cloud capacity, up to $9B more; Anthropic got warrants for ~2% of shares now, up to ~5% (Sep 24)", "Lenovo and Jabil deals (Sep 25)"],
 catalysts=["Earnings Thu Nov 5 after the close", "Cloudflare and Fastly reports Nov 4–5", "Raymond James upgrade (Oct 20)"],
 macro="Cyber incidents; AI inference demand; rates (capex funding).",
 risks="Execution and capex on the Anthropic build; dilution from the warrants.",
 src=[("Bloomberg · $12B Anthropic deal", "https://www.bloomberg.com/news/articles/2026-09-24/anthropic-strikes-12-billion-deal-with-akamai-for-ai-computing"), ("CNBC · Wall Street on the deal", "https://www.cnbc.com/2026/09/25/shares-of-akamai-surge-after-deal-with-anthropic-what-wall-street-is-saying.html"), ("Seeking Alpha · 2027 low-teens growth", SA+"4628707"), ("Seeking Alpha · Raymond James upgrade", SA+"4654566")])

S["DOCN"] = dict(
 name="DigitalOcean", what="Developer and small-business cloud, adding AI inference.",
 results="Q2 (Aug 4): revenue $281M (+29%); contract backlog (RPO) $894M (12x); AI customer annual revenue $234M (+212%), 85% from inference and core cloud.",
 guide="2026 revenue growth about 30.5%, exiting Q4 at 35%+. Q3 consensus EPS $0.11.",
 capex="Committed data-center capacity about 155 MW (+20 MW coming late 2027/early 2028); $725M equipment-finance facility (Sep 10).",
 partners=["GPU and inference customers"],
 catalysts=["Earnings Tue Nov 3 before the open (election day)", "CoreWeave Nov 10 and Nebius Nov 10"],
 macro="Neocloud sentiment (Gartner); rates.",
 risks="Capital needs; competition; 49% off its high.",
 src=[("Seeking Alpha · 30.5% 2026 growth", SA+"4624898"), ("Seeking Alpha · $725M facility", SA+"4641854")])

S["BAC"] = dict(
 name="Bank of America", what="Large US bank; profits move with interest rates and the yield curve.",
 results="Q3 (Oct 14): net interest income $16.6B (+7.9%, a beat); EPS $0.91 ($1.08 excluding a fine) vs $1.10 expected; revenue $30.12B (miss); fixed-income trading down 17%; $1.2B Treasury anti-money-laundering fine. Shares fell 8%.",
 guide="Expects 2027 net interest income up 8% or more. 2026 NII guide was +5–7% (given in January).",
 capex="Not a driver.",
 partners=["$0.32 dividend declared (Oct 21)"],
 catalysts=["The next earnings date isn't set (mid-January)", "FOMC Oct 28: a hike would help NII", "Bank capital rules"],
 macro="Yields and curve shape; credit quality (September card delinquencies contained); regulation (OCC 'debanking' finding).",
 risks="Regulatory and compliance costs; trading weakness.",
 src=[("CNBC · Q3 report", "https://www.cnbc.com/2026/10/14/bank-of-america-bac-q3-2026-earnings.html"), ("Seeking Alpha · 2027 NII +8%", SA+"4653213"), ("Seeking Alpha · $1.2B fine", SA+"4652672")])

S["COIN"] = dict(
 name="Coinbase", what="Crypto exchange, custody and stablecoin (USDC) partner.",
 results="Q3 (Oct 29): revenue $1.20B vs $1.233B expected (LSEG); adjusted net income $719M, up 66%, on the crypto recovery and expense discipline (CNBC).",
 guide="No formal revenue guide in the coverage found. Friday: Binance's record $6.3B hack (Oct 29) pushed bitcoin under $77K; Binance paused withdrawals and says it will cover losses (Bloomberg).",
 capex="Light.",
 partners=["Citi institutional stablecoin payments (Sep 28)", "CFTC approval for derivatives clearing (Sep 29)", "Samsung Wallet USDC custody (Oct 8)", "Marqeta stablecoin cards (Oct 16)", "Open USD with Visa/Mastercard/Stripe"],
 catalysts=["Reported Oct 29; next report February", "Fallout from the Binance hack (customers moving to US exchanges vs. a broad crypto scare)", "Clarity Act stalled in the Senate"],
 macro="Bitcoin price (about $77K Friday), crypto trading volumes, rates (USDC interest income).",
 risks="Revenue miss; crypto-security scare after Binance; 60% off its high.",
 src=[("CNBC · Q3 report", "https://www.cnbc.com/2026/10/29/coinbase-coin-earnings-q3-2026-.html"), ("Bloomberg · Binance $6.3B hack", "https://www.bloomberg.com/news/articles/2026-10-29/binance-founder-says-possible-hack-of-exchange-bitcoin-falls"), ("CNBC · Q2 report", "https://www.cnbc.com/2026/07/30/coinbase-coin-earnings-q2-2026.html"), ("Bloomberg · revenue falls third straight quarter", "https://www.bloomberg.com/news/articles/2026-07-30/coinbase-posts-loss-as-revenue-drops-for-third-straight-quarter"), ("Seeking Alpha · Citi partnership", SA+"4647563"), ("Seeking Alpha · CFTC clearing", SA+"4648080")])

S["CRCL"] = dict(
 name="Circle", what="Issuer of the USDC stablecoin; earns interest on reserves.",
 results="Q2 (Aug 5): EPS beat but revenue missed; USDC in circulation $73.3B (Jun 30); about 95% of revenue is reserve interest; reserve yield fell to 3.5%.",
 guide="2026 'other revenue' raised to $310–330M (about $180M is a one-time gain from the Arc token presale). Q3 consensus EPS $0.40.",
 capex="Acquisitions instead: Tazapay ($400M in stock).",
 partners=["Arc blockchain launched with Wall Street firms (Sep 16)", "Binance USDC promotion (Binance bought $100M of shares)", "Volante (banks)", "OKX investment", "Expansion into 40 markets"],
 catalysts=["⚠ Earnings Wed Nov 4 before the open", "Froze $800M of USDC tied to the Binance hack (CNBC)", "Fed stablecoin reserve rules"],
 macro="Interest rates (a Fed hike raises reserve income); crypto activity; stablecoin legislation.",
 risks="Falling rates; slowing USDC growth (one analysis says share is down); the CFO is leaving.",
 src=[("Seeking Alpha · Q2 beat on EPS", SA+"4625754"), ("Seeking Alpha · other-revenue guide", SA+"4626342"), ("Bloomberg · revenue misses", "https://www.bloomberg.com/news/articles/2026-08-05/circle-revenue-misses-estimates-as-crypto-markets-mired-in-rout"), ("CNBC · Binance hack: what we know", "https://www.cnbc.com/2026/10/30/billions-in-crypto-frozen-in-binance-hack-heres-what-happens-next-.html")])

S["RDDT"] = dict(
 name="Reddit", what="Social platform; ads plus AI data licensing (Google, OpenAI).",
 results="Q2 (Jul 30): revenue $805M, $74M above; EPS $1.25, $0.29 above; daily users 130.3M (+18%); data licensing ('other') $43M (+24%). Stock fell 11% on choppy Google search traffic.",
 guide="Q3 revenue $860–870M (vs $828M expected); adjusted EBITDA $385–395M. Q3 consensus EPS $1.30.",
 capex="Rising AI investment pressures cash flow (analysts).",
 partners=["Google and OpenAI data-licensing deals", "Joined the S&P 500 (Aug 14)"],
 catalysts=["⚠ Q3 earnings Thu Oct 29 after the close", "User-growth data (Piper says August accelerated)", "Alphabet Oct 28 (search traffic)"],
 macro="Ad market; Google search changes; EU rules for kids under 13.",
 risks="Reliance on Google for traffic; 44% off its high.",
 src=[("CNBC · Q2 report", "https://www.cnbc.com/2026/07/30/reddit-rddt-q2-2026-earnings-report.html"), ("Seeking Alpha · S&P 500 entry", SA+"4633045"), ("Seeking Alpha · August users accelerate", SA+"4641739")])

S["AAOI"] = dict(
 name="Applied Optoelectronics", what="800G and 1.6T optical transceivers for hyperscalers, built in Texas and Taiwan.",
 results="Q2 (Aug 6): revenue $191.9M (+86%); non-GAAP EPS $0.06; 800G volume more than doubled from Q1.",
 guide="Q3 revenue $255–290M. Demand expected to exceed capacity through mid-2027. Q3 consensus EPS $0.08.",
 capex="Capacity near 200K units/month, targeting about 650K 800G/1.6T units/month by year-end; expanding in the US and Taiwan; $600M at-the-market equity program (Aug 21).",
 partners=["Major hyperscaler orders: $53M (March), $71M (April); more than $324M across Mar–Apr (analyst tally)"],
 catalysts=["Earnings Thu Nov 5 after the close", "Lumentum Nov 5; Fabrinet Nov 2; 1.6T qualification timing"],
 macro="Optical shortage; AI capex; it moves with LITE and COHR.",
 risks="Share dilution; 1.6T timing could slip into 2027; 70% off its high.",
 src=[("Seeking Alpha · Q3 guide $255–290M", SA+"4628697"), ("Seeking Alpha · $53M hyperscaler order", SA+"4567596"), ("Seeking Alpha · optics sold out to 2029", SA+"4651678")])

S["IREN"] = dict(
 name="IREN", what="Former bitcoin miner turned AI cloud and data-center operator.",
 results="Its last quarterly report was in August (not reviewed in detail here).",
 guide="Targeted $3.4B of AI cloud ARR by end-2026 (set Nov 2025; we didn't find a newer figure).",
 capex="About $5.8B of GPU capex for the Microsoft contract; a $2.4B equipment financing led by Blue Owl (Aug 28); a 300 MW Spain data center coming online in 2028.",
 partners=["Microsoft: ~$9.7B over 5 years for GB300 GPU cloud (20% prepaid)", "Anthropic multiyear deal (reported by The Information, Oct 12; terms not disclosed)", "Nvidia cloud partner (Australia)"],
 catalysts=["Earnings Thu Nov 5 (estimated)", "Confirmation of Anthropic terms", "CoreWeave Nov 10 and Nebius Nov 10"],
 macro="Neocloud credit stress; bitcoin; one of the most-shorted stocks.",
 risks="Financing and execution; short-squeeze volatility; 67% off its high.",
 src=[("Seeking Alpha · Anthropic deal report", SA+"4653959"), ("Seeking Alpha · Spain data center", SA+"4655182"), ("Bloomberg · Microsoft $9.7B deal (2025)", "https://www.bloomberg.com/news/articles/2025-11-03/microsoft-signs-9-7-billion-ai-cloud-deal-with-australia-s-iren")])

S["BABA"] = dict(
 name="Alibaba", what="Chinese e-commerce plus Alibaba Cloud and Qwen AI models.",
 results="June quarter (Aug 20): revenue ¥268.95B (+9%); net income down 75%; cloud ¥48.4B (+45%); AI product revenue grew by triple digits for the 12th straight quarter.",
 guide="Will spend beyond its 3-year ¥380B AI plan. Consensus EPS $1.31 for the next report.",
 capex="Quarterly capex ¥67.7B (+75%). Target of 20 GW of data centers; new sites in Europe and the Middle East.",
 partners=["V900 AI chip and Qwen models (Sep 22)", "Possible approval to buy Nvidia RTX Pro 5500 chips", "Himax chip for its $450 AI glasses"],
 catalysts=["Earnings Tue Nov 24 (estimated)", "China e-commerce quality rules (stock fell Oct 22)", "US–China chip policy"],
 macro="China policy and stimulus; US export controls; Hong Kong market sentiment.",
 risks="Profit squeeze from AI spending; regulation.",
 src=[("CNBC · June-quarter results", "https://www.cnbc.com/2026/08/20/alibaba-cloud-revenue.html"), ("Seeking Alpha · V900 chip, 20 GW", SA+"4645223"), ("Seeking Alpha · quality-standards selloff", SA+"4655687")])

S["AEHR"] = dict(
 name="Aehr Test Systems", what="Wafer-level test and burn-in systems (FOX, Sonoma) for AI processors, silicon carbide and silicon photonics.",
 results="Fiscal Q4 2026 (Jul 14; quarter ended May 29): revenue $18.8M (vs $14.1M); GAAP EPS $0.04; record bookings $60.7M; effective backlog $100.6M. Fiscal 2026 revenue $50.0M.",
 guide="Fiscal 2027 revenue $130–150M (about 160–200% growth); non-GAAP net income 18–22% of revenue. Q1 consensus EPS $0.05 (Nasdaq).",
 capex="Light (an equipment maker; capacity follows orders).",
 partners=["Lead hyperscaler: follow-on Sonoma production orders for its next-gen AI processor (Oct; about $6M per Seeking Alpha)", "A top-tier AI processor supplier moving toward pilot production (Jul)", "Silicon-carbide WaferPak orders, incl. a major automaker", "Oppenheimer starts at Outperform (Sep 10); Jefferies at Buy (Aug)"],
 catalysts=["⚠ Fiscal Q1 results Mon Nov 2 after the close", "New AI-processor customer wins", "Nvidia earnings Nov 17"],
 macro="AI-accelerator build-outs; silicon-carbide demand from EVs; small-cap volatility.",
 risks="Lumpy orders from a few customers; valuation; 56% off its high even after +13% on Oct 27.",
 src=[("Aehr · fiscal Q4 results", "https://www.aehr.com/2026/07/aehr-test-systems-reports-fiscal-2026-fourth-quarter-and-full-year-financial-results-with-record-quarterly-bookings-and-100-million-effective-backlog/"), ("Seeking Alpha · $6M follow-on AI orders", SA+"4650915"), ("Seeking Alpha · Oppenheimer Outperform", SA+"4641618"), ("Seeking Alpha · Jefferies starts bullish", SA+"4633322"), ("Aehr · Nov 2 results date", "https://www.aehr.com/2026/10/aehr-test-systems-to-announce-first-quarter-fiscal-2027-financial-results-on-november-2-2026/")])

S["NOK"] = dict(
 name="Nokia", what="Network equipment: optical and IP networking for AI data centers (Infinera, bought 2025), mobile networks and patent licensing.",
 results="Q3 (Oct 22): net sales €5.15B (+9% at constant currency), €90M above estimates; comparable EPS €0.09, €0.03 above; comparable operating margin 11.7% (+220 bp). IP Networks +43%, Optical +18%; AI & cloud sales +123%, orders €1.5B.",
 guide="Full-year 2026 outlook unchanged. Expects combined Optical and IP Networks to grow 25–30% in 2027. Infinera integration finishes by end-2026, a year early, with €200M of net synergies.",
 capex="Investing in optical and IP for hyperscalers; restructuring and integration costs cut the reported operating margin to 3.8%.",
 partners=["Google's €13B Finland investment (optical and IP)", "T-Mobile + Nvidia: first AI-RAN call on a live network", "L&T Technology Services 5-year R&D deal (Oct 26)", "BofA upgraded to Buy (Apr)"],
 catalysts=["Reported Oct 22; next date not set", "Marvell–Lumentum deal talks (Bloomberg, Oct 28)", "Optical peers: Coherent Nov 4, Ciena Dec 10"],
 macro="AI data-center networking spend; telecom operator budgets; euro/dollar (it reports in euros).",
 risks="Free-cash-flow worries after Q3; slow mobile networks; 47% off its high.",
 src=[("Nokia · Q3 interim report", "https://www.nokia.com/system/files/2026-10/nokia_results_2026_q3.pdf"), ("Seeking Alpha · Q3 beat", SA+"4655689"), ("Seeking Alpha · 25–30% Optical/IP growth in 2027", SA+"4656040"), ("Seeking Alpha · L&T R&D deal", SA+"4657018"), ("Seeking Alpha · BofA upgrade", "https://seekingalpha.com/news/4574458")])

S["GOOGL"] = dict(
 name="Alphabet", what="Google Search and YouTube ads, Google Cloud (incl. its own TPU AI chips), Gemini AI models, Waymo.",
 results="Q3 (Oct 28): revenue $127.6B, up 25%; Google Cloud $30.7B, up 103% (GCP plus TPU system sales); Search $63.35B, up 12% but below the $64.96B estimate; EPS $2.12 vs $2.94 expected, hit by an $8.66B loss on equity holdings. First top- and bottom-line miss in nearly four years (CNBC).",
 guide="2026 capex held at $195–205B. Free cash flow about −$9B in the quarter, roughly three times the expected deficit (Fox Business).",
 capex="One of the four biggest AI spenders; its TPU program also buys from Broadcom (custom chips) and the optics chain.",
 partners=["TPU systems now sold to outside customers (a meaningful part of Cloud growth)", "Broadcom: TPU design partner", "Anthropic and other AI labs on Google Cloud"],
 catalysts=["Reported Oct 28; next report early February", "Worst day on record Oct 29 (−12.6%, ~$500B) on a search miss as ChatGPT, Claude and its own AI Mode take share (CNBC, Bloomberg)", "CNBC Investing Club cut its target to $350 from $400 (Oct 29)", "Nvidia earnings Nov 17 (AI read)"],
 macro="AI-spending scrutiny: investors now punish cash burn; antitrust remedies; ad market.",
 risks="AI eroding search revenue; negative free cash flow; capex discipline questions.",
 src=[("Alphabet · Q3 2026 results (SEC)", "https://www.sec.gov/Archives/edgar/data/0001652044/000165204426000080/googexhibit991q32026.htm"), ("CNBC · Q3 earnings", "https://www.cnbc.com/2026/10/28/alphabet-googl-earnings-q3-2026.html"), ("CNBC · worst day ever, −$500B", "https://www.cnbc.com/2026/10/29/alphabet-google-microsoft-msft-shares-today-earnings.html"), ("Fox Business · $500B wipeout on AI spending fears", "https://www.foxbusiness.com/markets/google-parent-alphabet-suffers-nearly-500b-wall-street-wipeout-amid-ai-spending-fears")])

S["HPE"] = dict(
 name="Hewlett Packard Enterprise", what="AI and enterprise servers, networking (Juniper, bought 2025; Aruba) and hybrid cloud.",
 results="Fiscal Q3 (Sep 2; quarter ended Jul 31): record revenue $12.2B, up 34% (Juniper drove networking; Cloud & AI up on higher prices); non-GAAP EPS $1.02 vs $0.82 expected (Nasdaq).",
 guide="Raised: fiscal 2026 (Oct year-end) revenue growth 34–37%; about 15% growth at the midpoint for fiscal 2027, above estimates (Bloomberg). Plans to return at least 75% of Q4 free cash flow to shareholders.",
 capex="Builds AI racks to order; component costs (memory) are the margin swing factor.",
 partners=["Vultr: $1.2B AMD Helios AI rack order (Seeking Alpha)", "Nvidia and AMD AI systems", "Juniper networking synergies"],
 catalysts=["Fiscal Q4 earnings est. Wed Dec 3 (Nasdaq estimate)", "Super Micro and Dell results (AI-server read-through)", "Nvidia earnings Nov 17"],
 macro="Hyperscaler, neocloud and sovereign AI spending; memory and component prices; enterprise IT budgets.",
 risks="Juniper integration; rising component costs squeezing margins; a slowdown in AI-infrastructure orders.",
 src=[("Bloomberg · raises outlook on AI servers, networking", "https://www.bloomberg.com/news/articles/2026-09-02/hpe-lifts-sales-forecast-on-ai-demand-for-servers-networking"), ("HPE · fiscal Q3 results (SEC)", "https://www.sec.gov/Archives/edgar/data/0001645590/000164559026000078/ex-991x922026x8k.htm"), ("Seeking Alpha · rises 12% on AI infrastructure", SA+"4642222"), ("Seeking Alpha · 52-week high, Vultr order", SA+"4649989")])

S["FTNT"] = dict(
 name="Fortinet", what="Network security: FortiGate firewalls, secure networking/SASE and security operations.",
 results="Q3 (Oct 28): revenue $2.08B, up 20%; non-GAAP EPS $0.91 vs $0.86 expected; billings up 29% (product revenue up 37%). Gross margin 79.6% vs 80.1% expected on longer lead times and higher component costs.",
 guide="2026 billings raised again to $9.568–9.718B (from $9.35–9.55B). Stock still fell ~21–25% Oct 29 on the margin miss (CNBC, Seeking Alpha).",
 capex="Owns much of its real estate and builds its own ASICs; component (memory) costs are the margin swing.",
 partners=["Firewall refresh cycle", "SASE and AI-driven security operations"],
 catalysts=["Reported Oct 28; next report early February", "Analyst cuts Oct 29: RBC $165 (from $205), TD Cowen $190 (from $225), Deutsche $130, Scotiabank $140 (CNBC via TipRanks)", "Cyber incidents (e.g. the Binance hack) keep security spending in focus"],
 macro="Enterprise IT budgets; memory and component costs; software-sector selloff on AI-disruption fears.",
 risks="Gross-margin pressure; firewall refresh fading; valuation reset after the drop.",
 src=[("Seeking Alpha · falls despite strong Q3, higher guide", SA+"4659184"), ("Seeking Alpha · 2026 billings $9.568–9.718B", SA+"4659806"), ("Seeking Alpha · Q3 call transcript", "https://seekingalpha.com/article/4958933"), ("CNBC · biggest movers Oct 29", "https://www.cnbc.com/2026/10/29/stocks-making-the-biggest-moves-midday-adt-googl-cat-lly-cmg.html")])

S["NOW"] = dict(
 name="ServiceNow", what="Enterprise workflow software (IT, HR, customer service) and AI agents on its Now platform.",
 results="Q3 (Oct 28): revenue $4.11B (in line); subscription revenue $3.99B, up 21%; adjusted EPS $1.00 vs $1.02 expected; current RPO $13.65B, up 20.5%. Net new AI contract value up 65%.",
 guide="2026 subscription revenue raised to $15.78–15.79B; year-end AI contract-value target raised $200M to $1.7B. But cRPO and subscription growth guidance looked weaker; shares fell 27% Oct 29, a record drop, on fears AI disrupts traditional software (CNBC).",
 capex="Software; light capex.",
 partners=["Nvidia and hyperscaler AI partnerships", "AI agents (Now Assist) upsell"],
 catalysts=["Reported Oct 28; next report late January", "Analysts blame timing and accounting for the weak cRPO guide (Seeking Alpha)", "Salesforce and Workday results (software read)"],
 macro="Software multiples under pressure from AI-disruption fears; enterprise IT budgets; rates.",
 risks="AI agents cannibalizing seat-based software; growth slowing; sentiment on software.",
 src=[("CNBC · Q3 earnings, record drop", "https://www.cnbc.com/2026/10/29/servicenow-now-earnings-q3-2026.html"), ("Seeking Alpha · crashes on weak forecast", SA+"4660127"), ("ServiceNow · Q3 results (SEC)", "https://www.sec.gov/Archives/edgar/data/0001373715/000137371526000092/erq3fy26.htm")])


# ===================== NOVEMBER 4, 2026 UPDATE =====================
# New names (ANET, WDC, CSCO, ALAB), a refreshed LRCX, a 2026 capex line for every name
# (company SEC filings for spending to date; outlet figures for guidance), and Nov 2–4 news.
CN_ = "https://www.cnbc.com/"
SEC_ = "https://www.sec.gov/Archives/edgar/data/"

S["ANET"] = dict(
 name="Arista Networks", what="High-speed Ethernet switches and software for AI clusters and cloud data centers (Microsoft and Meta are its largest customers).",
 results="Q3 (Nov 3, after the close): revenue about $3.66B, up 58.5% and above its $3.3B guide; adjusted EPS $1.20 vs $1.08 expected (Seeking Alpha).",
 guide="Q4 revenue $3.9–4.0B vs $3.60B expected; EPS $1.26–1.30 vs $1.15 (LSEG via CNBC). Initial fiscal 2027 outlook about $18.5B (38–40% growth) with a $7B AI-networking target. Shares rose about 12% after hours.",
 capex="2026: $84.2M spent in the first half vs $52.4M a year ago (SEC 10-Q). That's light because it outsources manufacturing; its demand follows cloud-titan capex.",
 partners=["Microsoft and Meta (largest customers)", "AI back-end and front-end networks for hyperscalers and neoclouds", "AMD Helios and Nvidia-based AI racks"],
 catalysts=["Reported Nov 3; next report mid-February", "Post-earnings price-target changes (prior: Citi $248, Evercore $250, JPMorgan $250)", "Cisco Nov 11 and Nvidia Nov 17 (AI-networking read)"],
 macro="Its customers' AI capex (Microsoft $170B, Amazon $220B, Alphabet $195–205B) is its revenue. The Nov 3 Democratic sweep raised worries about data-center restrictions (the incoming Texas governor pledged a moratorium).",
 risks="Customer concentration; supply costs (memory, optics); valuation after a 12% pop. Before the report it was about 22% off its high.",
 src=[("CNBC · after-hours movers: ANET +12% on guide", CN_ + "2026/11/03/stocks-making-the-biggest-moves-after-hours-anet-amd-smci-swks.html"), ("Seeking Alpha · Q3 results", SA + "4664027"), ("Seeking Alpha · FY27 outlook, AI target", SA + "4664443"), ("Seeking Alpha · 2026 outlook raised", SA + "4551641")])

S["WDC"] = dict(
 name="Western Digital", what="Hard-disk drives for cloud data centers (the flash business was spun off as Sandisk). AI data needs mass storage.",
 results="Fiscal Q1 FY27 (Oct 22): revenue $4.38B, up 55%; non-GAAP gross margin 58.1%; non-GAAP EPS $4.64 vs $4.10 expected (Seeking Alpha).",
 guide="Fiscal Q2 revenue $5.1B ±$100M at a 60–61% gross margin. 44TB HAMR drives in the first half of 2027; dividend raised 17% to $0.175.",
 capex="Fiscal 2027 (July year-start): $227M in Q1 vs $73M a year ago; fiscal 2026 total $418M (SEC 10-Q). The step-up funds the HAMR ramp.",
 partners=["Hyperscale cloud customers (most of revenue)", "HAMR technology roadmap"],
 catalysts=["Reported Oct 22; next report late January", "Seagate and Sandisk reads; Nvidia Nov 17", "Price-target cuts: Wells Fargo $450 from $730 (Oct 16)"],
 macro="Cloud storage pricing, DRAM/NAND input costs, AI capex sentiment.",
 risks="Industry capacity additions and pricing; input costs; 53.5% off its high, so the stock is volatile.",
 src=[("Seeking Alpha · FQ1 results", SA + "4656388"), ("Seeking Alpha · guide, HAMR timing", SA + "4655457"), ("Seeking Alpha · dividend raise", SA + "4627115")])

S["CSCO"] = dict(
 name="Cisco Systems", what="Networking (switches, routers, Silicon One AI chips), security (Splunk) and collaboration.",
 results="Fiscal Q4 (Aug 12): revenue $17.3B, up 18%; fiscal 2026 revenue $63.3B, up 12%. About $4B of AI-infrastructure revenue from hyperscalers in fiscal 2026, plus more than $1B of AI orders from neocloud, sovereign and enterprise customers. RPO $46.7B, up 7%.",
 guide="Fiscal 2027 revenue growth of about 15% guided (CNBC); Piper Sandler called the guide conservative. Shares fell 8.4% after the August report.",
 capex="Fiscal 2026 (to Jul 25): $1.41B vs $905M a year earlier (SEC 10-K). Product gross margin fell 0.5 point on memory costs.",
 partners=["Hyperscalers (AI networking)", "Neocloud and sovereign AI builds", "Nvidia Spectrum-X partnership"],
 catalysts=["⚠ Earnings Wed Nov 11 after the close: no new options into the report", "Arista's beat (Nov 3) raises the bar for AI networking", "Morgan Stanley target $135 (Aug)"],
 macro="Enterprise IT budgets, memory costs and AI networking share vs Arista and Nvidia.",
 risks="Slower growth expected after fiscal 2027; memory-driven margin pressure; 21% off its high.",
 src=[("CNBC · shares slide despite beat (Aug 13)", CN_ + "2026/08/13/cisco-shares-slide-9percent-despite-earnings-beat-and-strong-guidance.html"), ("Seeking Alpha · Q4 and analyst reactions", SA + "4632225"), ("Seeking Alpha · FY26 AI orders", SA + "4550809")])

S["ALAB"] = dict(
 name="Astera Labs", what="Connectivity chips for AI racks: PCIe/CXL retimers (Aries), Scorpio fabric switches, Leo memory controllers, Taurus cables.",
 results="Q3 (Nov 3): record revenue $584.9M, up 154% and 49% sequentially; non-GAAP gross margin 72.4%; non-GAAP EPS $1.32. Scorpio fabric switches became its largest product family (company release).",
 guide="Q4 revenue $730–750M; non-GAAP EPS $1.62–1.66 vs $1.43 consensus (Seeking Alpha); gross margin about 72%. Aries 7 sampling in Q4. Shares erased losses and rose slightly after hours.",
 capex="2026: $73.4M in the first 9 months vs $18.9M a year ago (Q3 release). It's fabless, so capex stays light.",
 partners=["Hyperscaler custom-accelerator and GPU platforms (Nvidia, AMD and others)", "Orion rack-scale reference design (customers choose GPU/CPU)"],
 catalysts=["Reported Nov 3; next report early February", "Post-earnings price-target changes", "Nvidia Nov 17; AWS re:Invent Nov 30"],
 macro="AI-rack build pace and hyperscaler capex; trades with the AI-connectivity group (CRDO, MRVL, ANET).",
 risks="Customer concentration; a high valuation (about 35x 2026 sales per Seeking Alpha); 52% off its high, so it swings hard. Jefferies cut its target to $350 from $450.",
 src=[("Astera Labs · Q3 2026 results (SEC)", SEC_ + "0001736297/000173629726000044/q326exhibit991.htm"), ("Seeking Alpha · Q3 and guide top estimates", SA + "4663598"), ("Seeking Alpha · Q2 results", SA + "4625643")])

S["LRCX"] = dict(
 name="Lam Research", what="Etch and deposition equipment, heavily tied to memory (HBM, NAND) and advanced-logic capex.",
 results="Fiscal Q1 FY27 (Oct 21): revenue $8.22B, up 54%; non-GAAP EPS $2.20, $0.02 above; operating margin above 40%.",
 guide="December quarter $8.60B ±$0.4B, gross margin 52.5%, EPS $2.33 ±$0.15. That was below Morgan Stanley's >$9B hope, on supply constraints and a lower China share, and the stock fell 12% on Oct 22. Sees 2027 wafer-equipment spending above $200B.",
 capex="Fiscal 2027 (July year-start): $257.7M in Q1 vs $185.1M a year ago; fiscal 2026 total $966.4M (SEC 10-Q). Plus a $3B R&D lab network over 5 years.",
 partners=["Memory makers (SK hynix, Samsung, Micron) are its key customers", "TSMC and Intel (advanced logic and packaging)"],
 catalysts=["Reported Oct 21; next report late January", "Applied Materials Nov 12 (group read)", "SK hynix plans to raise investment significantly in 2027; KLA sees 2027 WFE above $200B", "Deutsche Bank Buy, $375 target (Oct 19)"],
 macro="Export controls and China; memory capex; the Nov 4 Asia chip-equipment selloff (Tokyo Electron −7%, Disco −10%) after the US midterms.",
 risks="China decline; supply constraints; 47% off its high.",
 src=[("Seeking Alpha · retreats 12% on cautious guide", SA + "4656207"), ("Seeking Alpha · Dec-quarter guide", SA + "4650254"), ("Seeking Alpha · Deutsche expects strong results", SA + "4654214"), ("CNBC · Nov 4 futures, Asia chip selloff", CN_ + "2026/11/03/stock-market-today-live-updates.html")])

# ---- 2026 capex for every name (spending to date from SEC filings; guidance from outlets) ----
CAPEX26 = {
 "SKHY": "2026: guided to the high-40 trillion won range, raised in July (CNBC; Bloomberg: at least ₩45T, about $31B). Q3 capex about $9.3B, up 265% (Seeking Alpha). ₩54T committed to two new fabs, Yongin Y2 and Cheongju M17 (Aug 7). M15X is at full capacity by year-end, and investment rises 'significantly' in 2027.",
 "AMZN": "2026: about $220B guided (held Oct 29). It spent $175.7B Jan–Sep vs $92.3B a year ago (SEC 10-Q); Q3 alone was $77.3B vs $58.7B expected. 2025 total: $131.8B. Trailing free cash flow of −$42.4B drove the selloff.",
 "AVGO": "Fiscal 2026 (Nov year-end): $1.01B in the first 9 months vs $386M; fiscal 2025 total $623M (SEC). That's small for its size. The real exposure is customers' AI budgets and the $50B+ OpenAI chip-financing talks.",
 "SPCX": "2026: $48.1B in the first 9 months vs $13.9B a year ago (SEC); Q3 alone $19.6B, more than its revenue. Funded by a ~$40B debt sale. KeyBanc (Nov 2) says heavy Starbase spending delays cash returns.",
 "INTC": "2026: $10.2B through Sep 26 vs $11.2B a year ago; 2025 total $14.65B (SEC). Spending is held below last year while Arizona fab tools are installed.",
 "HPE": "Fiscal 2026 (Oct year-end): $1.90B through Jul 31 vs $1.65B; fiscal 2025 total $2.29B (SEC). It builds AI racks to order; memory costs are the margin swing.",
 "TER": "2026: $241.8M in the first 9 months vs $161.1M, already above 2025's full-year $224M (SEC). The money adds capacity for AI-chip and HBM test.",
 "AMAT": "Fiscal 2026 (Oct year-end): $1.99B through Jul 26 vs $1.48B; fiscal 2025 total $2.26B (SEC). Plus a $5B EPIC R&D center and $5B for India. Customers' spending: KLA sees calendar-2026 WFE in the mid-$150B range and 2027 above $200B.",
 "CIEN": "Fiscal 2026 (Oct year-end): $194.9M through Aug 1 vs $95.4M, already above fiscal 2025's $140.8M (SEC). It also launched a $200M venture fund.",
 "MRVL": "Fiscal 2027 (Jan year-end): $282.4M in the first half vs $166.3M; fiscal 2026 total $354.1M (SEC). That's light because it's fabless. The big capital move is the $115B all-stock Lumentum deal (Nov 2).",
 "COHR": "Fiscal 2026 (to Jun 30): $1.10B vs $440.8M a year earlier, 2.5x (SEC). It's expanding transceiver and 300mm silicon-carbide capacity.",
 "CRDO": "Fiscal 2027 (May year-start): $7.3M in Q1 vs $2.8M; fiscal 2026 total $57.3M (SEC). Light because it's fabless; its demand follows hyperscaler AI-cluster builds.",
 "QCOM": "Fiscal 2026 (Sep year-end): $1.58B through Jun 28 vs $785M; fiscal 2025 total $1.19B (SEC). Spending doubled as it builds data-center silicon.",
 "VICR": "2026: $39.7M in the first 9 months vs $14.8M, nearly double 2025's $20.3M (SEC). Fab-2 equipment deployment targeted for Q2 2027.",
 "ARM": "Fiscal 2027 (Apr year-start): $197M in Q1 vs $154M; fiscal 2026 total $545M (SEC). Rising as it moves into its own chips.",
 "NVDA": "Fiscal 2027 (Jan year-end): $4.43B in the first half vs $3.12B; fiscal 2026 total $6.04B (SEC). It's putting larger sums into partners: a ~$10B European push and German AI startups. TD Cowen says it may be backstopping Oracle data centers.",
 "VRT": "2026: $425M in the first 9 months vs $126.7M, nearly double 2025's $220M (SEC). It's also buying capacity: UtilityInnovation Group ($1.45B + earnouts) and King Environmental (liquid cooling).",
 "HOOD": "2026: $32M (equipment and capitalized software) in the first 9 months vs $28M (SEC). That's light. It bought its first $25M of bitcoin for the balance sheet (Oct 7).",
 "IONQ": "2026: $18.6M in the first half vs $3.5M, already above 2025's $16.4M (SEC). Funded by equity: about $2B net from a stock and warrant offering (Oct 14).",
 "KLAC": "Fiscal 2027 (July year-start): $194.8M in Q1 vs $95.9M; fiscal 2026 total $375.9M (SEC). Customers' spending: it sees calendar-2026 WFE in the mid-$150B range and 2027 above $200B.",
 "ORCL": "Fiscal 2027 (June year-start): $28.5B in Q1 vs $8.5B; fiscal 2026 total $55.7B (SEC). The CFO puts fiscal 2027 net capex at about $70B. Funding: a $20B stock-and-bond raise (Nov 2; the $10B stock sale priced at $116).",
 "GLW": "2026: $1.30B in the first 9 months vs $850M, already above 2025's $1.28B (SEC), adding optical-fiber capacity for AI. It also has a $2B equity distribution agreement (Sep 14).",
 "NBIS": "2026: $20–25B guided; customer prepayments cover 50–70% of project capex. New $3.5B Citi financing facility (Oct 22).",
 "BE": "2026: $231.3M in the first 9 months vs $33.8M, 4x 2025's $56.8M (SEC), for the factory expansion (Sep 29). That spending is why Q3 cash flow disappointed.",
 "DOCN": "2026: $105.1M in the first 9 months vs $102.9M; 2025 total $129.1M (SEC). About 155 MW of committed data-center capacity; $725M equipment-finance facility (Sep 10).",
 "AKAM": "2026: $246.6M in the first half vs $263.3M; 2025 total $507.8M (SEC). Analysts estimate about $5.5B of capex to serve the Anthropic contract, starting in 2027.",
 "FTNT": "2026: $212.8M in the first 9 months vs $322M a year ago, down about a third (SEC). It's a light-capex software and appliance model.",
 "NOW": "2026: $346M in the first 9 months vs $630M, down 45%; 2025 total $868M (SEC). Light; it's software.",
 "CRWV": "2026: $35–39B guided (raised from $31–35B); $14.1B spent in the first half vs $3.9B (SEC). Debt about $35.6B; Q2 net interest $640M.",
 "VST": "2026: $1.57B in the first half vs $1.46B; 2025 total $2.75B (SEC). The DOE confirmed a loan of up to $4.2B to raise nuclear output (Oct 5).",
 "COIN": "No separate capex line. 'Other investing' (incl. software and equipment) was $85.0M in the first 9 months vs $86.3M, and it bought $217.9M of crypto for investment (SEC 10-Q). It cut its 2026 expense guidance after a May restructuring.",
 "CRCL": "2026: $35.8M (capitalized software) in the first half vs $24.9M; 2025 total $56.2M (SEC). Light. It's spending on acquisitions instead: Tazapay ($400M in stock).",
 "BABA": "Latest quarter's capex was ¥67.7B, up 75%. It targets 20 GW of data centers, with new sites in Europe and the Middle East. As a foreign filer it has no quarterly 10-Q figure.",
 "CBRS": "2026: $548.9M in the first half vs $185.1M, 3x (SEC), building OpenAI capacity. 600 MW of data-center capacity under contract; Compute Nordic 165 MW site in Finland.",
}
for _t, _c in CAPEX26.items():
    S[_t]["capex"] = _c

# ---- Nov 2–4 news ----
S["MRVL"]["catalysts"] = ["Nov 2: agreed to buy Lumentum in an all-stock deal ($115B enterprise value, 4.5 MRVL shares per LITE share; MRVL holders keep ~67%). MRVL fell 13% that day. Expected to close in the first half of 2028", "BofA downgraded to Neutral and cut its target to $225 from $400 (Nov 3), citing the share overhang and a long China review", "Earnings Tue Dec 1 (estimated)"]
S["MRVL"]["risks"] = "About 50% share dilution and limited EPS accretion (BofA); a long regulatory review including China; deal-arbitrage pressure on the stock."
S["MRVL"]["src"] = S["MRVL"]["src"] + [("CNBC · Marvell to buy Lumentum for $115B", CN_ + "2026/11/02/marvell-to-buy-lumentum-in-115-billion-deal-in-ai-data-center-bet-.html"), ("CNBC · BofA downgrade", CN_ + "2026/11/03/acquisition-marvell-lumentum-acquisition-bofa-downgrade.html")]
S["ORCL"]["catalysts"] = ["Nov 2: filed a $20B raise ($10B stock, $10B notes) and fell 8.8%. The stock sale priced at $116 (an 11.2% discount); shares rebounded 5.9% Nov 3", "Stephens upgraded to Overweight (Nov 2): investor day resolved key questions", "Earnings Wed Dec 9"]
S["ORCL"]["src"] = S["ORCL"]["src"] + [("CNBC · files to sell $20B in stock, bonds", CN_ + "2026/11/02/oracle-files-to-sell-20-billion-in-new-stock-bonds-to-finance-ai-buildout.html"), ("Seeking Alpha · prices $20B offering at $116", SA + "4663122")]
S["COIN"]["catalysts"] = ["Morgan Stanley downgraded to Underweight and cut its target to $120 from $258 (Nov 2) on weak October trading. Q4 transaction revenue is tracking about 11% below consensus", "Rebounded 8% Nov 3 after a 15% three-day slide", "Next report February"]
S["COIN"]["src"] = S["COIN"]["src"] + [("CNBC · Morgan Stanley downgrade", CN_ + "2026/11/02/coinbase-stock-morgan-stanley-downgrade.html")]
S["BE"]["catalysts"] = ["Barclays upgraded to Overweight (Nov 3), citing faster demand, capacity and deposits; target $289 (from $319). The stock rose 9% that day", "Midterms: the Democratic sweep could slow data-center permits (Texas), but on-site power is the workaround", "New hyperscaler power contracts"]
S["BE"]["src"] = S["BE"]["src"] + [("CNBC · midday movers Nov 3 (Barclays upgrade)", CN_ + "2026/11/03/stocks-making-the-biggest-moves-midday-aapl-pltr-nvda-coin-be.html")]
S["DOCN"]["results"] = "Q3 (Nov 3): revenue $321M, up 40%; a record $160M of incremental ARR; AI-customer ARR up 288% to $376M; customers spending $100K+ are 41% of revenue (company release)."
S["DOCN"]["guide"] = "Raised its Q4 exit growth rate to 44–45% and expects 2027 revenue growth of 60% or more. The stock rose 0.8% on the day."
S["DOCN"]["catalysts"] = ["Reported Nov 3; next report February", "CoreWeave Nov 10 and Nebius Nov 12 (neocloud read)", "AI-capacity additions (155 MW committed)"]
S["DOCN"]["src"] = [("DigitalOcean · Q3 2026 results (SEC)", SEC_ + "0001582961/000162828026069125/a2026-q3dopressrelease.htm"), ("Seeking Alpha · Q3 call transcript", "https://seekingalpha.com/article/4961526-digitalocean-holdings-inc-docn-q3-2026-earnings-call-transcript")] + S["DOCN"]["src"]
S["NVDA"]["catalysts"] = ["⚠ Earnings Tue Nov 17 after the close: no new options into the report", "Melius kept Buy but cut its target to $315 from $420 (Nov 2); Bernstein reiterated Outperform (Nov 3)", "AMD beat Nov 3 (EPS $2.09 vs $1.95); Super Micro guided FY27 sales of $72–82B vs $69.2B", "Nvidia AI Day Seoul Nov 9–10; GTC DC Nov 30–Dec 3"]
S["SPCX"]["catalysts"] = ["Fell 5–6% overnight Nov 3–4 on the midterm results; Tesla −4%", "Morgan Stanley reiterated Overweight (EchoStar tie-up thesis, Nov 3); KeyBanc Sector Weight on Starbase capex (Nov 2)", "Tesla merger terms; debt-sale pricing"]
S["SKHY"]["catalysts"] = ["Fell 5.1% in Seoul Nov 4 as Asian chip stocks sold off after the US midterms (Nikkei −4.5%)", "Nvidia AI Day Seoul Nov 9–10; Nvidia earnings Nov 17", "Reported Oct 27 (record ₩83.3T operating profit); next date not set"]
S["CRWV"]["catalysts"] = ["⚠ Earnings Tue Nov 10 after the close: no new options into the report", "Down about 41% in a month; short interest above 21% of float (CNBC, Nov 3)", "Midterms: data-center restriction fears (Texas holds ~27% of US data-center GW, per Wells Fargo)"]
S["NBIS"]["catalysts"] = ["⚠ Earnings Thu Nov 12 before the open (Nasdaq): no new options into the report", "CoreWeave Nov 10", "Rose 7% Nov 3 as AI names rebounded"]
S["CBRS"]["catalysts"] = ["⚠ Earnings Thu Nov 12 after the close (Nasdaq)", "New OpenAI capacity tranches", "Nvidia Nov 17"]
S["IONQ"]["catalysts"] = ["⚠ Earnings Thu Nov 5 after the close (Nasdaq)", "Quantum-sector headlines", "Integration of SkyWater and Elisity"]
for _t in ("VST", "VRT", "BE", "CRWV", "NBIS", "IREN"):
    if _t in S and "Midterm" not in S[_t]["macro"]:
        S[_t]["macro"] = S[_t]["macro"] + " Midterms (Nov 3): Democrats are projected to win both chambers, and Texas's governor-elect pledged a data-center moratorium. Traders bet that slows the buildout."


# ===================== NOV 4 (2): DATADOG ADDED + COMPANY PROFILES =====================
S["DDOG"] = dict(
 name="Datadog", what="Cloud observability and security software: monitoring, logs, application performance and LLM observability.",
 results="Q3 (Nov 4, before the open): revenue $1.20B, up 35%; non-GAAP EPS $0.81; non-GAAP operating margin 28%; free cash flow $251M; about 4,860 customers with $100K+ ARR, up 20% (company release). Beat on both revenue and EPS (CNBC).",
 guide="Q4 revenue $1.19–1.20B vs a $1.20B consensus (CNBC), roughly flat with Q3; non-GAAP EPS $0.69–0.71. Full-year 2026 revenue $4.515–4.525B. Shares sank 17% on the soft outlook after running 62% higher this year (CNBC); −14.8% at 11:32 AM PT Nov 4 (Nasdaq).",
 capex="2026: $122.0M in the first 9 months ($32.1M of equipment + $89.9M of capitalized software) vs $99.4M a year ago (Q3 release). Light, because it runs on the public clouds rather than its own data centers.",
 partners=["AWS, Microsoft Azure and Google Cloud (it runs on them and sells through their marketplaces)", "AI-native customers (its fastest-growing usage group)", "Scout 1.0, its first specialized AI model, now powers Bits Investigation (Q3)"],
 catalysts=["Reported Nov 4 (before the open); next report mid-February", "Post-earnings price-target changes (before the report: Bernstein $350, BofA $335, Benchmark $330)", "Cloud-growth reads: AWS grew 39% in Q3; Snowflake and MongoDB report in coming weeks"],
 macro="Software sentiment (AI-disruption fears hit ServiceNow and Fortinet in late October), cloud-consumption trends and rates. Midterm data-center worries matter less here than for hardware names.",
 risks="Usage-based revenue slows quickly when customers optimize cloud spend; reliance on fast-growing AI-native customers; valuation after a 62% run this year.",
 src=[("Datadog · Q3 2026 results (SEC)", SEC_ + "0001561550/000162828026069792/ex-991x20260930x8k.htm"), ("CNBC · premarket movers Nov 4 (DDOG −17%)", CN_ + "2026/11/04/stocks-making-the-biggest-moves-premarket-djt-tsla-crwv-nvo.html"), ("Seeking Alpha · shares fall after in-line Q4 outlook", SA + "4664674"), ("Seeking Alpha · Bernstein upgrade to Outperform", SA + "4654186")])

# What each company does and what it specializes in (shown at the top of every stock page)
PROFILE = {
 "SKHY": "South Korean memory chipmaker (Icheon; founded 1983 as Hyundai Electronics) and one of the world's two largest DRAM makers. It leads in high-bandwidth memory (HBM), the stacked DRAM that sits next to Nvidia's AI GPUs, and also makes NAND flash and enterprise SSDs (through Solidigm).",
 "AMZN": "Seattle-based e-commerce and cloud giant. Amazon Web Services (AWS) is the world's largest cloud provider and earns most of Amazon's operating profit; the company also runs the largest US online store, a fast-growing ads business and Prime. It designs its own AI chips (Trainium, Inferentia) and is Anthropic's main cloud partner.",
 "AVGO": "Broadcom (Palo Alto) designs semiconductors and infrastructure software. Its growth engine is custom AI accelerators (XPUs/ASICs) built with hyperscalers such as Google, plus the Tomahawk and Jericho Ethernet switch chips that network AI clusters; it also sells broadband, wireless and storage chips and VMware cloud software.",
 "SPCX": "SpaceX (Starbase, Texas) is the world's dominant rocket launcher (Falcon 9, Starship) and runs Starlink, the largest satellite-internet network, including direct-to-cell service. It also has a fast-growing AI business ('Super Intelligence', formerly xAI) that builds large AI data centers.",
 "INTC": "Intel (Santa Clara) designs and manufactures x86 processors for PCs (Core) and servers (Xeon), and is building Intel Foundry to make chips for outside customers on its 18A/14A processes in Arizona and Ohio. It also owns stakes in Mobileye and Altera; the US government became a major shareholder in 2025.",
 "ANET": "Arista Networks (Santa Clara) sells high-speed Ethernet switches and its EOS network software to cloud titans and enterprises. It specializes in the data-center networks that connect AI GPU clusters, with Microsoft and Meta as its largest customers, and also sells campus switching, Wi-Fi and network observability.",
 "WDC": "Western Digital (San Jose) makes high-capacity hard-disk drives, mostly for cloud data centers, after spinning off its flash business as Sandisk in 2025. It specializes in nearline drives (30TB+, with HAMR and ePMR recording) that store the data AI models train on and generate; hyperscalers buy most of its output.",
 "HPE": "Hewlett Packard Enterprise (Houston) sells servers (including Nvidia- and AMD-based AI systems and Cray supercomputers), storage and networking, greatly expanded by its 2025 purchase of Juniper Networks, plus the GreenLake hybrid-cloud platform. It specializes in AI infrastructure for enterprises, governments and neoclouds.",
 "TER": "Teradyne (North Reading, Massachusetts) makes automated test equipment that checks chips before they ship, including AI accelerators, HBM memory and networking chips, plus electronics system test. It also owns Universal Robots and MiR (collaborative and mobile robots).",
 "AMAT": "Applied Materials (Santa Clara) is the world's largest chip-equipment maker by revenue. It supplies deposition, etch, ion-implant, inspection and advanced-packaging tools to foundries (TSMC, Samsung, Intel) and memory makers, plus a large service business for installed tools.",
 "LRCX": "Lam Research (Fremont) makes wafer-fabrication equipment, specializing in etch and deposition: the steps that carve and layer the 3D structures in NAND, DRAM/HBM and leading-edge logic chips. Memory makers are its largest customers, and services and spares are a big recurring business.",
 "CIEN": "Ciena (Hanover, Maryland) is a leading maker of optical networking systems and coherent optics (its WaveLogic modems) that move data over fiber between data centers, across cities and under oceans. Customers are telecom carriers, cable operators and, increasingly, cloud providers linking AI data centers.",
 "MRVL": "Marvell Technology (Santa Clara-based, fabless) designs data-infrastructure chips: custom AI accelerators for hyperscalers such as Amazon and Microsoft, electro-optical DSPs and interconnect chips that link AI servers, and switching, storage and automotive Ethernet chips. On Nov 2 it agreed to buy Lumentum (lasers and optics) for ~$115B in stock.",
 "COHR": "Coherent Corp. (Saxonburg, Pennsylvania; formerly II-VI) makes optical transceivers, lasers and engineered materials. It specializes in the 800G and 1.6T datacom transceivers that connect AI clusters, plus industrial lasers and silicon-carbide substrates for power chips.",
 "CRDO": "Credo Technology (San Jose, fabless) specializes in high-speed connectivity for AI data centers: active electrical cables (AECs) that link servers and switches, SerDes chiplets and IP, and optical DSPs. A few hyperscalers make up most of its revenue.",
 "QCOM": "Qualcomm (San Diego) designs Snapdragon processors and modems for smartphones and licenses its wireless patents (QTL). It is diversifying into PCs, automotive chips, IoT and data-center AI processors, and supplies Starlink Mobile base-station hardware to SpaceX.",
 "VICR": "Vicor (Andover, Massachusetts) designs and builds modular power components: high-density converters and power-delivery modules that feed hundreds of amps to AI processors at the board level. It also licenses its power patents; a few large AI and computing customers drive its revenue.",
 "ARM": "Arm Holdings (Cambridge, UK; majority-owned by SoftBank) designs CPU architectures and licenses them to chipmakers, earning royalties on nearly every smartphone and a growing share of data-center and PC chips (Nvidia Grace, AWS Graviton, Google Axion). It has started making its own chips.",
 "NVDA": "Nvidia (Santa Clara, fabless) is the dominant supplier of AI accelerators: data-center GPUs (Blackwell, Rubin), the CUDA software platform, and NVLink, InfiniBand and Spectrum-X networking sold as full rack-scale systems. Data center is the vast majority of revenue; gaming, visualization and automotive are smaller.",
 "CSCO": "Cisco Systems (San Jose) is the largest networking-equipment maker: routers, switches (including its Silicon One chips for AI data centers), Wi-Fi, plus a large security and observability software business (Splunk, bought 2024). Customers span enterprises, telecoms, governments and hyperscalers.",
 "ALAB": "Astera Labs (San Jose, fabless; IPO 2024) makes the connectivity chips inside AI racks: Aries PCIe/CXL retimers, Scorpio fabric switches, Leo memory controllers and Taurus smart cables that move data between GPUs, CPUs and memory. Hyperscalers and AI-platform builders are its customers.",
 "DDOG": "Datadog (New York) sells cloud-based observability and security software that monitors infrastructure, applications, logs and user experience, plus LLM/AI observability. Pricing is usage-based, so revenue tracks cloud consumption on AWS, Azure and Google Cloud; AI-native companies are its fastest-growing customers.",
 "VRT": "Vertiv (Westerville, Ohio) makes the power and cooling equipment inside data centers: UPS and power distribution, thermal management and liquid cooling for high-density AI racks, plus services. Hyperscalers, colocation providers and Nvidia rack designs drive its demand.",
 "HOOD": "Robinhood Markets (Menlo Park) runs a commission-free app for trading stocks, options and crypto, plus Gold subscriptions, retirement accounts, banking, prediction markets and an international crypto business (Bitstamp). Revenue tracks trading activity and interest on customer cash.",
 "IONQ": "IonQ (College Park, Maryland) builds trapped-ion quantum computers and sells access through the major clouds and as on-site systems. It has been buying companies to expand into quantum networking, sensing and secure communications.",
 "KLAC": "KLA Corp. (Milpitas) dominates process control: inspection and metrology tools that find defects and measure chips during manufacturing. Its tools are essential at leading-edge logic, memory and advanced packaging, so it gains as chips get more complex.",
 "ORCL": "Oracle (Austin) sells databases, enterprise applications (Fusion ERP, NetSuite, health records) and, increasingly, Oracle Cloud Infrastructure, which builds huge AI data centers for customers such as OpenAI. That buildout is funded with heavy debt and new stock.",
 "GLW": "Corning (Corning, New York) makes specialty glass and ceramics: optical fiber and connectivity for data centers and telecom, display glass, Gorilla Glass for phones, automotive emissions products and life-science labware. AI data-center fiber is its fastest-growing business.",
 "NBIS": "Nebius Group (Amsterdam; built from Yandex's former international assets) is an AI 'neocloud' that rents Nvidia GPU capacity and AI software to developers and large customers such as Microsoft and Meta. It also holds stakes in Avride (autonomous driving) and other tech businesses.",
 "BE": "Bloom Energy (San Jose) makes solid-oxide fuel cells that generate electricity on site from natural gas or hydrogen. Its fastest-growing market is power for AI data centers that can't wait for grid connections; Oracle and utilities such as AEP are customers.",
 "DOCN": "DigitalOcean (New York) runs a simple cloud platform for developers, startups and small businesses (virtual servers, storage, databases and managed Kubernetes) and is adding GPU capacity and AI-inference services.",
 "AKAM": "Akamai Technologies (Cambridge, Massachusetts) runs one of the world's largest content-delivery networks and sells cloud security (web-app firewall, DDoS protection, zero-trust access) and a growing distributed cloud-computing and AI-inference platform.",
 "FTNT": "Fortinet (Sunnyvale) is a leading network-security company: FortiGate firewalls built on its own security chips, secure networking (SD-WAN, SASE) and security-operations software, sold to enterprises, carriers and governments.",
 "NOW": "ServiceNow (Santa Clara) sells the Now Platform, cloud software that automates IT, HR, customer-service and other enterprise workflows. It is pushing AI agents and its Now Assist products across large enterprises and governments.",
 "CRWV": "CoreWeave (Livingston, New Jersey) is the largest AI 'neocloud', renting Nvidia GPU clusters to AI labs and hyperscalers such as Microsoft, OpenAI and Meta. It builds data centers with heavy debt financing, so its stock trades closely with its credit.",
 "VST": "Vistra (Irving, Texas) is one of the largest US power producers, with nuclear (including Comanche Peak), natural-gas and coal plants and a large retail-electricity business. It is signing long-term power deals with data centers.",
 "COIN": "Coinbase is the largest US crypto exchange: retail and institutional trading, custody (for most US bitcoin ETFs), USDC stablecoin revenue shared with Circle, staking, its Base blockchain, derivatives and prediction markets.",
 "CRCL": "Circle Internet Group (New York; IPO 2025) issues USDC, the second-largest dollar stablecoin, and earns most of its revenue from interest on USDC reserves, so falling rates hurt it. It also runs payment and cross-border settlement networks.",
 "BABA": "Alibaba Group (Hangzhou) runs China's largest e-commerce platforms (Taobao, Tmall), Alibaba Cloud (China's largest cloud provider), the Qwen AI models, international commerce (AliExpress, Lazada) and logistics (Cainiao).",
 "CBRS": "Cerebras Systems (Sunnyvale) builds wafer-scale AI processors (the WSE-3, a single chip the size of a silicon wafer) and sells AI computing both as systems and as a cloud inference service; OpenAI is a major customer.",
}
for _t, _p in PROFILE.items():
    S[_t]["profile"] = _p

# ---------------- NOV 6 UPDATE: new list order from his broker (45 names); APH, CRWD, LYTE, DRAM, NCLD added ----------------
LISTS = LISTS  # Nov 16 lists are set at the top of the file
ETFS = {"LYTE", "DRAM", "NCLD"}  # IBIT removed from the lists Nov 20
RH_ = "https://www.roundhillinvestments.com/etf/"

S["APH"] = dict(
 name="Amphenol", what="Connectors, cable assemblies, antennas and sensors; its IT datacom unit makes the high-speed interconnect inside AI servers and racks.",
 results="Q3 (Oct 28): record sales $10.2B, up 65% (37% organic); orders $12.2B, book-to-bill 1.19; adjusted EPS $0.80, up 74%; adjusted operating margin 29.7%; free cash flow $1.6B. Sales and EPS both beat the top of its own guidance, led by 'exceptional' IT datacom growth (company release). Revenue beat consensus by about $727M (Seeking Alpha).",
 guide="Q4 sales $10.3–10.5B (about +60%), adjusted EPS $0.81–0.83. Full-year 2026 sales $36.9–37.1B (about +60%), adjusted EPS $2.82–2.84; CommScope's acquired business adds about $5.1B of 2026 sales. Excludes three pending deals (company release). Guidance topped consensus (Seeking Alpha).",
 capex="2026: $1,104.3M in the first 9 months vs $742.9M a year ago (Q3 10-Q cash-flow statement), up about 49% as it adds capacity for AI datacom demand.",
 partners=["AI datacom: high-speed copper and fiber interconnect for AI servers and racks (its fastest-growing market)", "Acquisitions: closed Empire Electronics (Sept); signed AdvancedPCB, Dexgreen and Humanetics Sensors (~$1.6B combined with Empire)", "CommScope connectivity business (acquired; ~$5.1B of 2026 sales)"],
 catalysts=["Reported Oct 28; next report late January (date not set)", "Dividend up 20% to $0.15 (paid Jan 13) and a new $4B buyback from Jan 1, 2027", "Price targets raised after Q3: JPMorgan $115, UBS $111 (Oct 29)", "AI rack build-outs and hyperscaler capex updates read straight through"],
 macro="Trades with AI data-center spending and hyperscaler capex; the Nov 5 chip rout on midterm data-center fears hit the AI-hardware group. Also exposed to autos, defense and industrial cycles.",
 risks="A pause in AI rack orders after record bookings; integration of several acquisitions; premium valuation after a long run.",
 src=[("Amphenol · Q3 2026 results (SEC)", SEC_ + "820313/000110465926119421/aph-ex99d1.htm"), ("Amphenol · Q3 2026 10-Q (SEC)", SEC_ + "820313/000110465926120646/aph-20260930x10q.htm"),
      ("Seeking Alpha · Amphenol jumps on Q3 revenue surge; guidance tops consensus", SA + "4658881-amphenol-jumps-on-q3-revenue-surge-guidance-tops-consensus"),
      ("Seeking Alpha · BNP Paribas ups target after management meeting", SA + "4645447-bnp-paribas-ups-estimates-price-target-on-amphenol-after-management-meeting")])

S["CRWD"] = dict(
 name="CrowdStrike", what="Cloud-native cybersecurity: the Falcon platform for endpoint, cloud, identity, SIEM and AI security.",
 results="Q2 FY27 (Aug 26, quarter to Jul 31): revenue $1.47B, up 26%; ARR $5.84B, up 25%, with record net new ARR of $333M (up 51%); non-GAAP EPS $0.31; record Q2 free cash flow $377M; cash $5.01B. Falcon Flex ARR passed $2.29B, up 101% (company release).",
 guide="Q3 FY27 (to Oct 31): revenue $1.523–1.529B, non-GAAP EPS $0.31. Full FY27 (to Jan 31, 2027): revenue $5.99–6.01B, ending ARR $6.60–6.61B, non-GAAP EPS $1.25–1.26; net new ARR growth outlook raised to 34% at the midpoint (company release).",
 capex="FY2027 (Feb–Jul 2026, first half): $222.0M of property and equipment plus $49.1M of capitalized software, vs $116.2M and $34.7M a year ago (Q2 10-Q cash-flow statement). Mostly data-center capacity for its cloud platform.",
 partners=["Nvidia: real-time AI security agents for data centers and cloud (deepened in 2026, per CNBC)", "AWS: AI, cloud and Next-Gen SIEM work; Project QuiltWorks coalition", "Cerebras collaboration (also on your list); Schwarz Digits partnership in Europe and the XM Cyber technology purchase"],
 catalysts=["Next earnings Tue Dec 1 after the close (est.)", "Deutsche Bank upgraded to Buy, target $300 from $240 (Nov 2); Truist Buy $300 (Sept 1)", "AI-agent security demand; Falcon Flex adoption"],
 macro="Software and cybersecurity sentiment (AI-disruption fears hit software in late October), plus breach headlines that lift security demand. Less tied to data-center capex than the hardware names.",
 risks="Valuation after a 114% run this year (CNBC, Nov 2); GAAP profit still near breakeven; competition from Palo Alto, Microsoft and Zscaler.",
 src=[("CrowdStrike · Q2 FY27 results (SEC)", SEC_ + "1535527/000153552726000029/crwd-20260826xex991.htm"), ("CrowdStrike · Q2 FY27 10-Q (SEC)", SEC_ + "1535527/000153552726000031/crwd-20260731.htm"),
      ("CNBC · Deutsche Bank upgrade, Nov 2", CN_ + "2026/11/02/this-stock-is-a-double-in-2026-and-still-has-room-to-run-deutsche-bank-says.html"),
      ("Seeking Alpha · Truist on the 'Mythos moment'", SA + "4638911-crowdstrikes-mythos-moment-drives-platform-wide-adoption-truist")])

_ETF_RES = "An ETF: no earnings, guidance or analyst targets. Judge it by its holdings' news, its price trend and its options (it has listed options)."
S["LYTE"] = dict(
 name="Roundhill Photonics & Optics ETF", what="Actively managed ETF holding a concentrated basket of global photonics and optics makers.",
 results=_ETF_RES + " Launched Aug 6, 2026; expense ratio 0.65% (Roundhill). Down sharply from its Aug 17 high with the optics selloff.",
 guide="Not applicable (ETF). The driver is the optics group's guidance: Lumentum, Coherent and Ciena reports, plus Marvell's pending purchase of Lumentum.",
 capex="Not applicable (ETF has no capex). Its holdings ride AI data-center optics spending; see the COHR page for its 2026 capex.",
 partners=["Top holdings (Roundhill): Lumentum, Eoptolink, Zhongji Innolight, Coherent, Ciena", "Overlaps your COHR and, through Lumentum, MRVL"],
 catalysts=["Holdings' earnings: Lumentum and AAOI reported Nov 5; Coherent Nov 4", "Marvell–Lumentum deal news", "Hyperscaler capex and 800G/1.6T optics orders"],
 macro="AI networking spend, China supplier exposure (Eoptolink and Innolight are Chinese), and rates; it fell hard in the Nov 5 chip rout.",
 risks="Concentrated, actively managed and young (launched Aug 2026); China-listed holdings add tariff and export-control risk; wide option spreads.",
 src=[("Roundhill · LYTE fund page (holdings, launch, fee)", RH_ + "lyte/")])
S["DRAM"] = dict(
 name="Roundhill Memory ETF", what="Actively managed ETF holding a basket of global memory-chip makers (DRAM, HBM, NAND, storage).",
 results=_ETF_RES + " Launched Apr 2, 2026 (described by Roundhill as the first memory stock ETF); expense ratio 0.65%.",
 guide="Not applicable (ETF). The driver is memory pricing and its holdings' outlooks: SK hynix (record Q3), Micron and Samsung.",
 capex="Not applicable (ETF has no capex). Memory makers' capex drives LRCX, AMAT and TER; see SKHY's page for its 2026 capex.",
 partners=["Top holdings (Roundhill): Micron, Samsung, SK hynix, CXMT, Seagate", "Overlaps your SKHY and, through storage, WDC"],
 catalysts=["Memory price moves and HBM supply news", "Micron's next report (mid-December)", "Kospi and Korean export data"],
 macro="Memory is the tightest part of the AI supply chain; Qualcomm blamed a memory shortage for its Nov 4 guide. Moves with the Kospi and the chip index.",
 risks="Memory is the most cyclical corner of chips; a price rollover or capex cuts would hit it hard; foreign listings (Korea, China) add currency and policy risk.",
 src=[("Roundhill · DRAM fund page (holdings, launch, fee)", RH_ + "dram/")])
S["NCLD"] = dict(
 name="Roundhill Neocloud ETF", what="Actively managed ETF holding AI 'neocloud' companies that build and rent out GPU data centers.",
 results=_ETF_RES + " Launched Aug 6, 2026; expense ratio 0.65% (Roundhill). Down sharply since launch with the neocloud selloff.",
 guide="Not applicable (ETF). The driver is its holdings' guidance and financing: CoreWeave (reports Nov 10), Nebius and IREN.",
 capex="Not applicable (ETF has no capex). Its holdings are among the heaviest capex spenders; see CRWV and NBIS pages for their 2026 capex.",
 partners=["Top holdings (Roundhill): Nebius, CoreWeave, IREN, Hut 8, Galaxy", "Overlaps your NBIS and CRWV"],
 catalysts=["CoreWeave earnings Nov 10; Nebius Nov 12", "Neocloud financing deals and GPU-rental contracts", "Microsoft souring on neoclouds (Bloomberg, Nov 5) is the current headwind"],
 macro="Trades on credit and AI-capex sentiment: bond yields, financing spreads and hyperscaler contracts. Hit hardest in the post-midterm data-center selloff.",
 risks="Very volatile, concentrated holdings with heavy debt; young fund (Aug 2026); wide option spreads.",
 src=[("Roundhill · NCLD fund page (holdings, launch, fee)", RH_ + "ncld/")])

for _t, _p in {
 "APH": "Amphenol (Wallingford, Connecticut) is one of the world's largest makers of electrical and fiber-optic connectors, cable assemblies, antennas and sensors. Its IT datacom business, which supplies the high-speed copper and fiber interconnect inside AI servers and racks, is its fastest-growing market; it also serves autos, defense, aerospace, industrial and mobile devices, and has grown through a steady stream of acquisitions.",
 "CRWD": "CrowdStrike (Austin) sells cloud-delivered cybersecurity on its Falcon platform: endpoint protection, cloud and identity security, next-gen SIEM, threat intelligence and managed detection. It specializes in AI-driven threat detection and now in securing AI agents; customers buy modules through Falcon Flex subscriptions.",
 "LYTE": "Roundhill Photonics & Optics ETF: an actively managed fund (launched Aug 2026) holding a concentrated basket of global companies that make lasers, optical transceivers and other light-based components for AI data centers. Top holdings include Lumentum, Eoptolink, Zhongji Innolight, Coherent and Ciena.",
 "DRAM": "Roundhill Memory ETF: an actively managed fund (launched April 2026) holding a targeted basket of global memory-chip makers. Top holdings include Micron, Samsung, SK hynix, CXMT and Seagate, so it tracks DRAM, HBM and storage pricing.",
 "NCLD": "Roundhill Neocloud ETF: an actively managed fund (launched Aug 2026) holding AI 'neocloud' companies that build GPU data centers and rent the capacity on multi-year contracts. Top holdings include Nebius, CoreWeave, IREN, Hut 8 and Galaxy.",
}.items():
    S[_t]["profile"] = _p

# ---------------- NOV 12 UPDATE: lists reordered from his broker (46 names); Zscaler (ZS) added; Nov 4–11 reports and news ----------------
S["ZS"] = dict(
 name="Zscaler", what="Cloud security: the Zero Trust Exchange, a SASE platform that secures users, apps, data and AI traffic.",
 results="Fiscal Q4 FY26 (Sep 3, quarter to Jul 31): revenue $898.2M, up 25%; ARR $3.77B, up 25% (20% without the Red Canary acquisition), with $246M of net new ARR; non-GAAP EPS $1.19 vs $0.89 a year ago; GAAP net loss $3.4M. Fiscal 2026 revenue $3.35B (+25%) and free cash flow $779M, a 23% margin (company release).",
 guide="Q1 FY27 (to Oct 31): revenue $935–939M (about +19%), non-GAAP EPS $1.15–1.16. Full FY27: revenue $3.908–3.938B and ARR $4.396–4.426B (both about +17%), non-GAAP EPS $4.86–4.90, free-cash-flow margin 23–23.5% (company release). That slowdown from 25% is what sank the stock in May.",
 capex="Fiscal 2026 (Aug 2025–Jul 2026): $277.3M of property and equipment plus $73.2M of capitalized software, vs $164.3M and $81.5M a year earlier (SEC 8-K cash-flow statement). The CFO said capex stays elevated in fiscal 2027 as it adds data-center capacity, with memory costs higher.",
 partners=["Red Canary (managed detection and response) acquired in fiscal 2026, adding $141M of ARR", "Product focus: Zero Trust SASE, agentic security operations, data security and security for AI; Z-Flex buying program", "Competes with Palo Alto, Fortinet, Cloudflare and CrowdStrike"],
 catalysts=["Earnings Wed Dec 2 after the close (Nasdaq, est.); no new options held into it", "Read-through from CrowdStrike (Dec 1) and Palo Alto results", "Recovery from the May 27 crash: the stock fell 31%, its worst day ever, on the 'prudent' FY27 guide and a sales-leadership shakeup (CNBC)"],
 macro="Software and cybersecurity sentiment: AI-disruption fears hit software in late October, and high-multiple software fell with the Nov 10 yield spike. Breach headlines lift security demand.",
 risks="Growth slowing to about 17%; sales-leadership turnover; SASE competition (the reason Morgan Stanley cut it to Equal-weight); still loss-making on a GAAP basis.",
 src=[("Zscaler · Q4 and fiscal 2026 results (SEC)", SEC_ + "1713683/000171368326000156/zs-07312026_991.htm"),
      ("CNBC · Zscaler tanks 31% on 'prudent' guidance (May 27)", CN_ + "2026/05/27/zscaler-zs-earnings-q3-2026.html"),
      ("Seeking Alpha · analysts lower targets after the plunge", SA + "4597354-zscaler-collapses-over-outlook-analysts-lower-targets-but-remain-upbeat-on-strong-nrr"),
      ("Seeking Alpha · KeyBanc raises target to $210", SA + "4635864-zscaler-in-focus-as-keybanc-ups-price-target")])
S["ZS"]["profile"] = "Zscaler (San Jose) runs one of the largest cloud security platforms, the Zero Trust Exchange: instead of firewalls and VPNs, company traffic is routed through its global cloud, which checks every user, device and app connection. It sells secure web and private-app access (SASE), data protection, and, since buying Red Canary, managed threat detection; it is adding security for AI apps and agents."

S["COHR"].update(
 results="Fiscal Q1 FY27 (Nov 4): revenue $2.37B, up about 50% on AI data-center optics demand; non-GAAP EPS $2.09, above its $1.85–2.05 guide; non-GAAP gross margin 40.6%. It fell 5.9% on report day in the post-election chip selloff, then jumped 16.7% Nov 9 and 9.3% Nov 11.",
 guide="Fiscal Q2 revenue $2.55–2.75B. Expects fiscal 2027 pro forma revenue growth above 60%, its first $3B quarter by the end of fiscal 2027 and a first $4B quarter in fiscal 2028.",
 catalysts=["Reported Nov 4; next report early February (date not set)", "Cisco reports Thu Nov 12 after the close (networking/optics read)", "Lumentum +15% and AAOI +19% on Nov 11 after CoreWeave's beat", "Nvidia Nov 17"],
 src=[("Seeking Alpha · Q1 revenue surges 50%", SA + "4665073-coherents-q1-revenue-surges-50-as-it-takes-advantage-of-optical-connectivity-in-data-centers"),
      ("Barron's · Coherent climbs back from AI doom and gloom", "https://www.barrons.com/articles/coherent-earnings-stock-price-352c4976"),
      ("CNBC · biggest movers Nov 9: Coherent", CN_ + "2026/11/09/stock-market-movers-live-updates.html"),
      ("Seeking Alpha · Lumentum rises 15% (Nov 11)", SA + "4670858-lumentum-rises-15-percent-amid-broad-technology-rally")])
S["ARM"].update(
 results="Fiscal Q2 FY27 (Nov 4): revenue $1.44B, up 27%, $60M above estimates; EPS $0.52, $0.04 above; guidance in line (WSJ, Seeking Alpha). It fell 11.9% Nov 5 with Qualcomm in the post-election chip rout, then rebounded 12% on Nov 11.",
 guide="Next-quarter guidance was in line with estimates. CEO Rene Haas called the election-driven AI selloff 'very, very short term thinking' (CNBC, Nov 6).",
 catalysts=["Reported Nov 4; next report early February", "Moved to your 15–50% Dip list Nov 12", "Qualcomm litigation fallout; Nvidia Nov 17 and AWS re:Invent Nov 30 (data-center CPUs)"],
 src=[("WSJ · Arm sales climb 27% on AI demand", "https://www.wsj.com/business/earnings/arm-holdings-sales-climb-27-on-ai-demand-206782b6"),
      ("Seeking Alpha · Arm slips even as Q2 tops estimates", SA + "4664949"),
      ("CNBC · OpenAI, Arm, Qualcomm executives on the selloff", CN_ + "2026/11/06/tech-executives-ai-data-center-selloff-midterms.html")])
S["QCOM"].update(
 results="Fiscal Q4 (Nov 4): revenue $10.32B and non-GAAP EPS $2.17, both above estimates. Handset chips fell 26% to $5.14B (a miss); autos rose 89% to $1.99B; data center about $650M. It fell 9.6% Nov 5 on the outlook (CNBC).",
 guide="Fiscal Q1 revenue $10.4–11.2B and non-GAAP EPS $2.15–2.35 (midpoint below the ~$2.32 expected). CEO Amon says a memory shortage, not demand, is limiting phones. Targets $5B of data-center revenue in fiscal 2027.",
 catalysts=["Reported Nov 4; next report early February", "SpaceX Starlink Mobile base-station deal (Nov 4), with deployments from 2027", "Alphabet disclosed a new $548M Qualcomm stake (Nov 9)"],
 src=[("CNBC · Qualcomm drops on weak forecast as memory shortage hits phones", CN_ + "2026/11/04/qualcomm-qcom-earnings-report-q4-2026.html"),
      ("Seeking Alpha · $5B FY27 data-center target", SA + "4666012-qualcomm-targets-5b-fiscal-2027-data-center-revenue-as-it-expects-starlink-mobile-deployments"),
      ("CNBC · Qualcomm slides 9%, leads chip selloff", CN_ + "2026/11/05/qualcomm-earnings-chip-stocks-election.html"),
      ("Seeking Alpha · Alphabet's $548M Qualcomm stake", SA + "4668792-alphabet-maintains-massive-spacex-bet-initiates-548m-qualcomm-stake")])
S["CRCL"].update(
 results="Q3 (Nov 4, before the open): GAAP EPS $0.84, $0.45 above estimates; revenue $865M, $76M above (Seeking Alpha). Most revenue is interest on USDC reserves.",
 catalysts=["Reported Nov 4; next report February", "Goldman, Citi, Santander and Deutsche Bank committed ~$270M to a rival bank stablecoin venture (Bloomberg, Nov 10)", "Rates: the hot October CPI raised Fed-hike bets, which helps reserve income"],
 src=[("Seeking Alpha · Q3 beats on EPS and revenue", SA + "4664575"),
      ("Bloomberg · banks back $270M stablecoin venture", "https://www.bloomberg.com/news/articles/2026-11-10/goldman-citi-among-banks-in-270-million-stablecoin-backing")])
S["AKAM"].update(
 results="Q3 (Nov 5): revenue $1.12B, up 6%; non-GAAP EPS $1.77 vs $1.67 expected; security revenue up 9% to $622M; cloud infrastructure services up 34% to $109M. It has signed over $14B of multiyear cloud-infrastructure commitments in 2026, including an $11.6B Anthropic contract that ramps from Q4 (company release).",
 guide="Q4 revenue $1.145–1.17B, light because of about $30M of data-center delays (Seeking Alpha). Sees 2027 revenue growth accelerating to 17–22% (FX-adjusted) and 2028 revenue above $7B. Buybacks paused to fund GPU capacity.",
 catalysts=["Reported Nov 5; next report February", "Priced a $2.2B convertible note offering (Nov 10) to refinance debt and fund cloud build-out", "Evercore downgraded it on financing concerns (Nov 11)", "Anthropic IPO (pricing Nov 18) spotlights its biggest customer"],
 src=[("Akamai · Q3 2026 results", "https://www.morningstar.com/news/globe-newswire/9871603/akamai-reports-third-quarter-2026-financial-results"),
      ("Seeking Alpha · jumps as cloud outlook shows momentum", SA + "4668291-akamai-jumps-as-cis-outlook-shows-momentum"),
      ("Seeking Alpha · prices $2.2B convertible", SA + "4669696-akamai-prices-22b-convertible-note-offering"),
      ("Seeking Alpha · Evercore downgrade", SA + "4670615-akamai-downgraded-at-evercore-on-financing-concerns")])
S["IONQ"].update(
 results="Q3 (Nov 5): record revenue $173.8M, up 336%, vs about $141M expected; GAAP net income $564M from a non-cash warrant gain; adjusted EBITDA loss $133.6M; backlog (RPO) $1.2B. The stock rose 23% on Nov 6 (company release, Seeking Alpha).",
 guide="2026 revenue raised to $505–515M from $450–460M. Pro forma cash and investments about $3.7B after a $2.0B October share sale.",
 catalysts=["Reported Nov 5; next report late February", "Analysts bullish on the raised outlook (Seeking Alpha, Nov 6)", "Quantum-sector headlines; SkyWater foundry integration"],
 src=[("IonQ · record Q3, FY26 guide raised to $505–515M", "https://investors.ionq.com/news/news-details/2026/IonQ-Announces-Record-3Q26-Revenues-and-Raises-FY2026-Guidance-to-505---515-Million-as-Backlog-Grows-to-1-2-Billion/"),
      ("Bloomberg · IonQ sees revenue quadrupling", "https://www.bloomberg.com/news/articles/2026-11-05/ionq-sees-revenue-quadrupling-on-quantum-computing-demand"),
      ("Seeking Alpha · analysts bullish on outlook lift", SA + "4668342-ionq-wall-street-analysts-bullish-on-revenue-outlook-lift")])
S["VST"].update(
 results="Q3 (Nov 6): record ongoing adjusted EBITDA of $2.38B, up more than 50% (company release). The stock rose 10.5% that day after falling 13.9% Nov 4 on a KeyBanc downgrade and Texas policy worries.",
 guide="2026 adjusted EBITDA narrowed to $7.1–7.5B (midpoint raised). First 2027 guide: $7.7–8.5B, after closing the Cogentrix purchase and signing a Meta power deal at its Perry plant (Seeking Alpha).",
 catalysts=["Reported Nov 6; next report late February", "Texas data-center policy after the midterms (the governor-elect pledged a moratorium)", "More data-center power contracts (Meta at Perry)"],
 src=[("Vistra · Q3 2026 results (SEC)", SEC_ + "1692819/000169281926000023/vistra-20260930xearningsre.htm"),
      ("Seeking Alpha · 2027 EBITDA $7.7–8.5B, Meta Perry PPA", SA + "4668452-vistra-outlines-2027-adjusted-ebitda-of-7_7b-8_5b-following-cogentrix-close-and-meta-perry"),
      ("Seeking Alpha · KeyBanc downgrade on Texas policy", SA + "4665122-vistra-downgraded-at-keybanc-as-texas-policy-questions-swirl-after-midterm-election")])
S["CRWV"].update(
 results="Q3 (Nov 10): revenue $3.66B, up 168%, vs $3.55B expected; backlog $132.5B, up from $104B (CNBC). The stock jumped 24.7% Nov 11, its best day since April 2025, after losing about half its value in a month.",
 guide="2026 revenue raised to $13.0–13.3B; adjusted operating income $1.275–1.375B vs $1.07B expected; 2026 capex $37–39B. Funding through ~$9B of customer prepayments and chip-backed debt: no new parent-level unsecured bonds through 2027 (CNBC).",
 catalysts=["Reported Nov 10; next report February", "CEO Intrator cancelled his planned share-sale program (CNBC, Nov 11); Goldman reiterated Buy", "Nebius reports Thu Nov 12 before the open; Nvidia Nov 17", "Its bonds yielded over 16% before the report (CNBC, Nov 6): credit is still the swing factor"],
 src=[("CNBC · CoreWeave beats and lifts guidance", CN_ + "2026/11/10/coreweave-crwv-q3-earnings-report-2026.html"),
      ("CNBC · soars 24% for best day since April 2025", CN_ + "2026/11/11/coreweave-crwv-outlook-earnings-ai.html"),
      ("CNBC · CEO cancels share-sale program", CN_ + "2026/11/11/coreweave-ceo-election-data-center-buildout.html"),
      ("CNBC · bond yield tops 16%", CN_ + "2026/11/06/coreweave-bond-yield-tops-16percent-as-ai-credit-stress-rises.html")])
S["CSCO"]["catalysts"] = ["⚠ Earnings Thu Nov 12 after the close (call 1:30 PM PT): no new options into the report. Consensus EPS $1.33 on $18.13B revenue (Seeking Alpha)", "Morgan Stanley downgraded it ahead of the report (Nov 5)", "Rose about 5% Nov 9 as a Dow leader; reads through to ANET, CIEN, COHR, CRDO, MRVL, GLW, ALAB"]
S["CSCO"]["src"] = S["CSCO"]["src"][:2] + [("Seeking Alpha · Cisco Q1 earnings on deck", SA + "4670775-cisco-q1-earnings-on-deck-what-to-expect"),
                                           ("Seeking Alpha · Morgan Stanley downgrade", SA + "4666618-cisco-downgraded-at-morgan-stanley-ahead-of-earnings")]
S["NVDA"]["catalysts"] = ["⚠ Earnings Tue Nov 17 after the close: no new options into the report", "Nov 9: the board opened a probe into CEO Jensen Huang's relationship with an alleged Chinese spy (Wachtell leads it; Wedbush's Ives expects 4–6 weeks). The stock fell 4.3% Nov 9 and 5.5% Nov 10, about $470B of value (CNBC)", "Baird cut it to Neutral ($200 target, from $500); Morgan Stanley dropped it as a top pick; Citi cut to $285 and Wells Fargo to $300 (both still Buy); Congress plans to subpoena Huang (Bloomberg, Nov 11)", "Moved up to your Top 5 Nov 12"]
S["NVDA"]["src"] = S["NVDA"]["src"][:2] + [("CNBC · board probes Huang; stock falls", CN_ + "2026/11/09/nvidia-jensen-huang-chinese-spy-investigation.html"),
                                           ("CNBC · Baird downgrades on CEO worries", CN_ + "2026/11/11/nvidia-baird-downgrade-ceo-ai-capex.html"),
                                           ("Bloomberg · Congress set to subpoena Huang", "https://www.bloomberg.com/news/articles/2026-11-11/congress-set-to-subpoena-nvidia-s-jensen-huang-republican-says")]
S["AVGO"]["catalysts"] = ["Earnings Wed Dec 9 after the close (company)", "Rotation from Nvidia into custom chips: AVGO rose 8.8% Nov 9 during the Huang probe (MarketWatch)", "JPMorgan: Google's latest TPUs show Broadcom remains central (Nov 10)", "Progress on the OpenAI chip-financing deal; AWS re:Invent Nov 30"]
S["AVGO"]["src"] = S["AVGO"]["src"][:3] + [("Seeking Alpha · Broadcom climbs 9% in chip rebound", SA + "4669286-broadcom-climbs-9-percent-amid-ai-and-chip-stock-rebound"),
                                           ("Seeking Alpha · JPM: Broadcom remains central to Google TPUs", SA + "4670003-googles-latest-tpus-show-broadcom-remains-central-jpm")]
S["SKHY"]["catalysts"] = ["Reported Oct 27 (US time); next date not set", "Memory squeeze: SKHY rose 9.7% Nov 11 with Micron (+13%) and SanDisk (+16%) after CoreWeave's beat (Seeking Alpha)", "BofA says the memory supercycle runs through 2028 (Nov 10); Nvidia earnings Nov 17"]
S["SKHY"]["src"] = S["SKHY"]["src"][:3] + [("Seeking Alpha · memory stocks jump on CoreWeave results", SA + "4670524-memory-stocks-jump-as-coreweave-results-lift-ai-sentiment"),
                                           ("Bloomberg · Korean chipmakers roar back (Nov 10)", "https://www.bloomberg.com/news/articles/2026-11-10/south-korean-stocks-jump-as-chipmakers-roar-back-on-dip-buying")]
S["AMZN"]["catalysts"] = ["Reported Oct 29; next report late January (date not set)", "Anthropic IPO: range $70–78, pricing Nov 18 and trading Nov 19, valuing it at up to ~$1.4T; Amazon is one of its biggest holders (CNBC, NYT)", "JPMorgan added it to its AI focus list, expecting AWS growth of 40%+ in 2027 and 2028 (CNBC, Nov 9)", "AWS re:Invent Nov 30–Dec 4"]
S["AMZN"]["src"] = S["AMZN"]["src"][:3] + [("CNBC · Anthropic sets IPO range of $70–78", CN_ + "2026/11/10/anthropic-sets-price-range-of-70-to-78-in-upcoming-ipo.html"),
                                           ("NYTimes · Amazon and Google will see big paydays from Anthropic IPO", "https://www.nytimes.com/2026/11/10/technology/anthropic-ipo-google-amazon.html")]
S["SPCX"]["catalysts"] = ["Starship Flight 15 targeted Fri Nov 13, trying to recover both booster and ship (Seeking Alpha)", "Plans a $24B data center and gas plant in Texas (Bloomberg, Nov 9); Starbase city vote Dec 9", "Musk: US government is under 10% of revenue (Bloomberg, Nov 6); Deutsche Bank and Morgan Stanley reiterated Buy/Overweight", "Democratic Congress to scrutinize SpaceX and Golden Dome (Bloomberg)"]
S["SPCX"]["src"] = S["SPCX"]["src"][:3] + [("Bloomberg · SpaceX plans $24B Texas data center", "https://www.bloomberg.com/news/articles/2026-11-09/spacex-plans-24-billion-data-center-and-gas-plant-in-texas"),
                                           ("Seeking Alpha · Starship double recovery attempt", SA + "4669730-spacex-targets-historic-double-rocket-recovery-in-starship-launch-friday")]
S["INTC"]["catalysts"] = ["Reported Oct 29; next report late January", "Moved from your Top 5 to the 15–50% Dip list Nov 12", "Rose 7.5% Nov 11 with the chip rebound; TSMC told Nikkei it sees 'insatiable' chip demand"]
S["BE"]["catalysts"] = ["Rose 13% Nov 11 as CoreWeave's outlook calmed data-center fears (MarketWatch)", "Barclays upgraded to Overweight (Nov 3), target $289", "Moved up to your 2026 Portfolio Nov 12", "Texas data-center policy after the midterms; on-site power is the workaround"]
S["BE"]["src"] = S["BE"]["src"][:3] + [("MarketWatch · Bloom rallies as data-center jitters subside", "https://www.marketwatch.com/story/bloom-energys-stock-is-soaring-as-data-center-jitters-subside-5fda5689")]
S["GLW"]["catalysts"] = ["Jefferies started coverage at Buy with a $134 target, citing its shift to AI optical infrastructure (Seeking Alpha, Nov 11)", "Optics peers rallied Nov 11 (Lumentum +15%, AAOI +19%)", "Cisco Nov 12 and Nvidia Nov 17 reads"] + S["GLW"]["catalysts"][1:2]
S["GLW"]["src"] = S["GLW"]["src"][:3] + [("Seeking Alpha · Jefferies starts at Buy", SA + "4670820-corning-in-focus-as-jefferies-starts-with-buy-rating")]
S["TER"]["catalysts"] = ["Jefferies sees a $2B Nvidia test opportunity (Barron's, Nov 11); the stock rose 8.3%", "Applied Materials reports Thu Nov 12 after the close (equipment read)", "Nvidia Nov 17"]
S["TER"]["src"] = S["TER"]["src"][:3] + [("Barron's · Jefferies sees $2B Nvidia opportunity", "https://www.barrons.com/articles/teradyne-stock-nvidia-ai-jefferies-50418278")]
S["ORCL"]["catalysts"] = ["Earnings Wed Dec 9 (Nasdaq)", "Bernstein: two key investor concerns will soon subside; 'a go-to AI play' (MarketWatch, Nov 11); the stock rose 8.8%", "Follow-through on the $20B stock-and-bond raise (Nov 2)"]
S["ORCL"]["src"] = S["ORCL"]["src"][:3] + [("MarketWatch · Oracle is 'totally misunderstood'", "https://www.marketwatch.com/story/oracles-stock-is-totally-misunderstood-and-should-be-a-go-to-ai-play-says-this-analyst-2a87e80d")]
S["COIN"]["catalysts"] = ["Received final approval for a national trust-bank charter (Bloomberg, Nov 9–10)", "Morgan Stanley (Underweight) says the earnings recovery is less certain (Bloomberg, Nov 6)", "Bitcoin near $74K; crypto legislation (Clarity Act)"]
S["COIN"]["src"] = S["COIN"]["src"][:3] + [("Bloomberg · Coinbase gets final trust-bank charter approval", "https://www.bloomberg.com/news/articles/2026-11-09/coinbase-gets-final-regulatory-stamp-for-trust-bank-charter")]
S["BABA"]["catalysts"] = ["⚠ Earnings Thu Nov 19: no new options into the report", "Plans a Hong Kong listing of its T-Head AI-chip unit, a Nvidia rival (CNBC, Nov 11)"] + S["BABA"]["catalysts"][1:2]
S["BABA"]["src"] = S["BABA"]["src"][:3] + [("CNBC · Alibaba plans T-Head listing", CN_ + "2026/11/11/alibaba-pr.html")]
S["NBIS"]["catalysts"] = ["⚠ Earnings Thu Nov 12 before the open (call 5:00 AM PT): no new options into the report", "Rose 15.4% Nov 11 on CoreWeave's beat-and-raise, its closest peer", "Nvidia Nov 17"]
S["CBRS"]["catalysts"] = ["⚠ Earnings Thu Nov 12 after the close (call 2:00 PM PT): no new options into the report", "New OpenAI capacity tranches", "Nvidia Nov 17; AI-compute read from CoreWeave's Nov 10 beat"]
S["AMAT"]["catalysts"] = ["⚠ Earnings Thu Nov 12 after the close (call 1:30 PM PT): consensus EPS $4.06 on $10.3B revenue (Seeking Alpha)", "Rose 6.1% Nov 11 with the chip rebound", "Lam's cautious Dec-quarter guide (Oct 21) is the overhang"]

# ---------------- NOV 16 UPDATE: lists reordered from his broker (49 names); Dell (DELL), Strategy (MSTR), iShares Bitcoin Trust (IBIT) added; Nov 12–16 news ----------------
BRN_ = "https://www.barrons.com/articles/"
BB_ = "https://www.bloomberg.com/news/articles/"
S["DELL"] = dict(
 name="Dell Technologies", what="AI servers (built on Nvidia GPUs), storage and networking for data centers, plus PCs.",
 results="Fiscal Q2 FY27 (Sep 1, quarter to Jul 31): revenue $47.0B, up 58%; Infrastructure (ISG) $31.8B, up 89%; PCs (CSG) $15.0B, up 20%. Record AI-server orders of $60.9B, record AI-server revenue of $16.4B (up 100%) and a record $95B AI backlog. Non-GAAP EPS $7.04, up 203%; a record $4.3B returned to shareholders (company release).",
 guide="Fiscal Q3 (to Oct 31): revenue about $49.0B (+81%), non-GAAP EPS $6.50. Full FY27 raised to revenue of $192B (from $167B; +69%), AI-server revenue $74B (from $60B; +200%) and non-GAAP EPS $25.50 (from $17.90). Consensus before the raise was $172.7B and $18.92 (CNBC).",
 capex="Fiscal 2027 (Feb–Jul 2026, first half): $2.20B of capital expenditures and capitalized software vs $1.24B a year ago, about +77% (Q2 FY27 SEC 8-K cash-flow statement); Q2 alone $1.24B vs $675M.",
 partners=["Nvidia: Dell's AI Factory servers are built on Nvidia GPUs; its largest AI-server buyers are neoclouds (CoreWeave-type), sovereigns and enterprises (BofA)", "Peers in AI servers: Super Micro and HPE (also on your list); Citi sees Dell and HPE among beneficiaries of a hardware refresh (Seeking Alpha, Nov 16)", "Storage, PCs and financing (Dell Financial Services) round out the portfolio"],
 catalysts=["⚠ Earnings Tue Nov 24 (Nasdaq date): no new options held into the report", "Nvidia reports Nov 17: the biggest read-through for its AI-server backlog", "Fell about 10% intraday Nov 13 in the AI-hardware selloff and more than 5% premarket Nov 16 (CNBC); the DOJ probe touching Super Micro products (Nov 12) hangs over AI-server makers", "Quarterly dividend $0.63"],
 macro="Moves with AI data-center spending and Nvidia; memory-chip costs pressure server and PC margins. PCs tie it to consumer and corporate refresh cycles.",
 risks="AI-server margins are thin and memory costs are rising; backlog timing depends on customers' data-center readiness and power; the stock tripled this year before falling about 45% from its Sep 17 high.",
 src=[("Dell · Q2 FY27 results (SEC)", "https://www.sec.gov/Archives/edgar/data/0001571996/000157199626000039/exhibit991earnings8kq2fy27.htm"),
      ("CNBC · Dell has more than tripled; BofA and Citi raise targets to $600 (Sep 2)", CN_ + "2026/09/02/dell-has-more-than-tripled-in-2026-two-analysts-say-it-has-more-room-to-run.html"),
      ("Seeking Alpha · Citi: Dell, HPE may benefit from hardware refresh", SA + "4672944-dell-hpe-may-be-among-beneficiaries-of-hardware-spending-refresh-citi"),
      ("CNBC · biggest movers Nov 13 (Dell down ~10% intraday)", CN_ + "2026/11/13/stocks-moving-the-most-today-live-updates.html")])
S["DELL"]["profile"] = "Dell Technologies (Round Rock, Texas) sells servers, storage and networking to businesses and data centers, plus PCs and laptops. Its fastest-growing business is 'AI Factory' servers built around Nvidia GPUs, sold to neoclouds, sovereign AI projects and large enterprises; it backs them with its own financing arm and global supply chain."

S["MSTR"] = dict(
 name="Strategy", what="Bitcoin treasury company (formerly MicroStrategy): it holds bitcoin as its main asset, funded by stock and preferred-stock sales, plus a small analytics-software business.",
 results="Q3 (Oct 29): net income to common holders $19.12B, diluted EPS $44.75, on a $20.91B fair-value gain on its bitcoin; software revenue $125.4M, down 3%. Year to date it still has a $1.86B digital-asset loss, and its BTC Yield is −3.7% (company release). Bloomberg: back to profit for the first time in four quarters.",
 guide="No earnings guidance (results swing with the bitcoin price). Saylor: 'We're at the beginning of the next bitcoin bull market.' It moved its STRC preferred to daily dividends from Nov 1 (STRF, STRK and STRD from Jan 1).",
 capex="2026: negligible property spending (net property and equipment $27.2M at Sep 30). Its real 'capex' is bitcoin: about $14.3B bought this year to Oct 25 (company release). Week to Nov 15: bought 485 BTC for $33.4M ($68,887 each) and spent $228M buying back STRC preferred, funded by $244.7M of MSTR stock sales (SEC 8-K, Nov 16).",
 partners=["Holds 850,849 bitcoin at an average cost of $75,452 (about $64.2B) as of Nov 15 (SEC 8-K): above bitcoin's price (about $60.3K Nov 24, before the open), so the stake is under water", "Funding stack: MSTR at-the-market stock sales ($18.1B capacity left) and four preferred lines (STRC, STRF, STRK, STRD); USD reserve $4.75B covers preferred dividends and interest", "Trades with bitcoin, Coinbase and IBIT (also on your list)"],
 catalysts=["Reported Oct 29; next report early February (date not set)", "Bitcoin fell to about $62,000 late Sat Nov 14, its lowest since August, and is on a sixth straight weekly drop (CNBC, Nov 16); Barron's: bitcoin's slide is dragging Strategy and Coinbase down", "Weekly Monday 8-K filings show its buying and stock sales; a Dec 9 Fed hike is priced"],
 macro="A leveraged bitcoin bet: it moves with bitcoin, rates, the dollar and risk appetite. Rising yields and a strong dollar (highest since April 2025) are headwinds; crypto regulation (the Clarity Act) is a swing factor.",
 risks="If the stock trades near or below the value of its bitcoin (mNAV), selling shares to buy bitcoin stops working; preferred dividends and debt need cash; bitcoin below its $75,452 average cost; heavy dilution.",
 src=[("Strategy · Q3 2026 results (SEC)", "https://www.sec.gov/Archives/edgar/data/0001050446/000105044626000047/mstr-20261029x8kxex9912.htm"),
      ("Strategy · bitcoin holdings update, Nov 16 (SEC 8-K)", "https://www.sec.gov/Archives/edgar/data/0001050446/000119312526462151/mstr-20261116.htm"),
      ("Bloomberg · Strategy returns to profit on $21B bitcoin gain", BB_ + "2026-10-05/strategy-returns-to-profitability-on-21-billion-unrealized-gain"),
      ("Barron's · bitcoin tumbles, bringing Coinbase and Strategy down", BRN_ + "bitcoin-prices-strategy-coinbase-f7d3191e")])
S["MSTR"]["profile"] = "Strategy Inc. (Tysons Corner, Virginia), formerly MicroStrategy, is the largest corporate holder of bitcoin. It raises money by selling common and preferred stock and debt and uses it to buy bitcoin, so the stock trades as a leveraged bitcoin proxy; Executive Chairman Michael Saylor leads the strategy. It still runs its original business-analytics software unit."

S["IBIT"] = dict(
 name="iShares Bitcoin Trust ETF", what="BlackRock's spot bitcoin ETF: it holds bitcoin and tracks its price (benchmark: CME CF Bitcoin Reference Rate).",
 results="An ETF: no earnings, guidance or analyst targets. Judge it by bitcoin's price, ETF flows and its options (it has listed options). Fund inception Jan 2024; sponsor fee 0.25%; net assets $54.1B and NAV $39.01 on Nov 13, down 21.25% this year (iShares).",
 guide="Not applicable (ETF). The driver is bitcoin: it fell to about $62,000 late Sat Nov 14, its lowest since August and below its 200-day average near $73,000; Nansen's Nicolai Sondergaard sees $60,000–62,000 as the next test and a close above $73,000 as the first sign the selling is over (CNBC, Nov 16).",
 capex="Not applicable (ETF has no capex). It simply holds bitcoin.",
 partners=["Sponsor: BlackRock (iShares); the largest US spot bitcoin ETF", "Overlaps your MSTR, COIN, HOOD and CRCL, which all trade with bitcoin"],
 catalysts=["US spot bitcoin ETFs saw $1.28B of outflows Nov 2–6, $1.21B of it from IBIT (Seeking Alpha weekly flows)", "Liquidations: about $700M Thursday and $629M Friday of long positions (CoinGlass via CNBC)", "Dec 9 Fed decision (a hike is priced), the dollar, and the Anthropic IPO pulling speculative money (CNBC)"],
 macro="Bitcoin trades as a risk asset: hurt by rising yields, a strong dollar and the AI/tech selloff; Bloomberg tied the Nov 5 drop below $76,000 to the Nasdaq rout and ETF outflows.",
 risks="Bitcoin can fall 50%+ in a downturn; crypto-specific shocks (the $6.3B Binance hack); options are relatively cheap per contract but bitcoin gaps on weekends while the ETF is closed.",
 src=[("iShares · IBIT fund page (inception, fee, assets)", "https://www.ishares.com/us/products/333011/ishares-bitcoin-trust-etf"),
      ("CNBC · bitcoin slides to $62,000 after liquidation cascade (Nov 16)", CN_ + "2026/11/16/bitcoin-slides-to-62000-following-liquidation-cascade-then-rebounds-slightly.html"),
      ("Bloomberg · bitcoin falls below $76,000 with Nasdaq rout and ETF outflows", BB_ + "2026-11-05/bitcoin-sinks-to-seven-week-low-as-risk-off-mood-deepens"),
      ("Seeking Alpha · weekly ETF flows (IBIT −$1.21B)", SA + "4670262-weekly-etfs-seven-of-11-sectors-record-outflows-technology-sector-leads-inflows")])
S["IBIT"]["profile"] = "iShares Bitcoin Trust ETF: BlackRock's spot bitcoin fund (launched January 2024, 0.25% fee), the largest US bitcoin ETF. It owns bitcoin directly, so it rises and falls with the bitcoin price; it has no earnings, and it trades only during US market hours while bitcoin trades around the clock."

# Nov 12–16 reports and news for names already on the lists
S["NVDA"]["catalysts"] = ["⚠ Earnings Tue Nov 17 after the close (1:20 PM PT; LSEG consensus about $109.1B revenue, $2.47 EPS, via CNBC): no new options into the report",
                          "Jensen Huang resigned as CEO and from the board Nov 12 after reports of affairs, including one with Megaspeed's Alice Huang, whom US officials suspect of spying for China. CFO Colette Kress is interim CEO and Harvey Jones is chair. The stock fell as much as 14% that day and closed −4.3% (CNBC)",
                          "Down 12.75% on the week, a sixth straight weekly drop, and below a $4T value. HSBC cut to Hold ($170 from $365); Bernstein cut its target to $200 from $400; UBS to $240 from $300 (still Buy, sees a $3–4B revenue beat). FT: the board approached Arm's Rene Haas; Bessent wants an outside CEO",
                          "Moved down to your 2026 Portfolio (#3) Nov 17"]
S["NVDA"]["src"] = S["NVDA"]["src"][:2] + [("CNBC · stock closes down 4% after Huang resigns", CN_ + "2026/11/12/nvidia-nvda-jensen-huang-second-affair.html"),
                                           ("CNBC · HSBC downgrades, says stock struggles until a new CEO", CN_ + "2026/11/13/hsbc-downgrades-nvidia-says-stock-to-struggle-until-new-ceo-named.html"),
                                           ("CNBC · stock falls as investors price in the fallout (Nov 16)", CN_ + "2026/11/16/nvidia-stock-price-jensen-huang.html")]
S["AMAT"].update(
 results="Fiscal Q4 (Nov 12): revenue $10.4B, up 53% and $100M above estimates; non-GAAP EPS $4.16 vs $4.05 expected (Seeking Alpha). Fiscal Q3 (Aug 13) was a record $9.12B.",
 guide="Fiscal Q1 revenue about $11.1B. Sees 2027 wafer-fab equipment (WFE) demand up more than 30% (Seeking Alpha). China sales are limited by US export rules.",
 catalysts=["Reported Nov 12; next report mid-February (date not set)", "Moved up to your Top 5 (#4) Nov 16", "Fell 2.7% Nov 13 to $370.50 in the Nvidia fallout despite the beat; LRCX, KLAC and TER fell 3–5% with it", "Nvidia Nov 17; Korea chip rout Nov 16 (Kospi −3.6%) hits memory-capex names"],
 src=[("Seeking Alpha · Q4 revenue +53%, strong Q1 guide", SA + "4671780"),
      ("Seeking Alpha · expects $11.1B Q1, WFE up 30%+ in 2027", SA + "4672010-applied-materials-expects-11_1b-q1-revenue-as-it-forecasts-wfe-demand-up-more-than-30-percent")] + S["AMAT"]["src"][:2])
S["CSCO"].update(
 results="Fiscal Q1 FY27 (Nov 12): adjusted EPS $1.40 vs $1.33 expected; revenue $18.5B, up 24%, vs $18.1B (CNBC).",
 guide="Q2 revenue $18.0–18.2B and EPS $1.34–1.36 vs $17.88B and $1.23 expected; fiscal 2027 EPS $5.47–5.53 vs $5.10. It now sees $9B of hyperscaler AI-infrastructure revenue this fiscal year, more than double fiscal 2026 (CNBC, Bloomberg).",
 catalysts=["Reported Nov 12; next report mid-February", "Fell 6.2% Nov 13 to $95.64 despite the beat-and-raise: analysts flagged hyperscaler AI orders and margins", "Reads through to ANET, COHR, CRDO, MRVL, GLW, LYTE; Nvidia Nov 17"],
 src=[("CNBC · Cisco beats, says AI infrastructure revenue will double", CN_ + "2026/11/12/cisco-csco-q1-2027-earnings.html"),
      ("Bloomberg · Cisco raises sales guidance on AI momentum", BB_ + "2026-11-12/cisco-raises-sales-guidance-in-sign-of-ai-fueled-momentum")] + S["CSCO"]["src"][:2])
S["CBRS"].update(
 results="Q3 (Nov 12): core revenue $230.9M vs $214.7M expected, up 70%; adjusted EPS $0.12 vs a $0.14 loss expected (CNBC).",
 guide="Q4 revenue $310–330M vs $271M expected; core gross margin 47–49%; revenue to triple in 2027. New Microsoft deal (revenue from Q1 2027) on top of Amazon and Oracle (CNBC).",
 catalysts=["Reported Nov 12; next report February", "Jumped 11.2% Nov 13 to $108.72, still about 65% below its May high; a challenger as Nvidia stumbles", "Nvidia Nov 17; SC26 supercomputing conference this week"],
 src=[("CNBC · Cerebras beats, announces Microsoft deal", CN_ + "2026/11/12/cerebras-systems-cbrs-q3-earnings-report-2026.html")] + S["CBRS"]["src"][:2])
S["NBIS"].update(
 results="Q3 (Nov 12): revenue $980.8M, above estimates (CNBC). Q2 was $582.3M.",
 guide="2026 revenue now at the low end of $3.0–3.4B; 2026 capex raised to $27B and 2027 capex $40–45B vs $28.8B expected (CNBC).",
 catalysts=["Reported Nov 12; next report February", "Fell 16.8% Nov 12 and 9.9% Nov 13; Barron's: neoclouds lost their backer in Huang (Nvidia has about $36B of cloud agreements with them)", "Moved up to your 2026 Portfolio Nov 16", "Nvidia Nov 17"],
 src=[("CNBC · Nebius falls 16% on capex, weak outlook", CN_ + "2026/11/12/nebius-q3-earnings-report-2026.html"),
      ("Barron's · CoreWeave and Nebius lost a friend in Huang", BRN_ + "coreweave-nebius-nvidia-huang-neocloud-stocks-9f8d90e7")] + S["NBIS"]["src"][:1])
S["AVGO"]["catalysts"] = ["Earnings Wed Dec 9 after the close (company)", "Rose 5.5% Nov 12 as money left Nvidia for custom chips (Bloomberg), then fell 4.8% Nov 13 when Rothschild & Co. cut it to Neutral ($398.47), citing reliance on OpenAI and Anthropic",
                          "One of seven strategic buyers in Anthropic's $26B placement at the IPO price ($70–78; trading expected Thu Nov 19) (CNBC)", "Moved to #3 in your Top 5 Nov 16; Nvidia Nov 17"]
S["AVGO"]["src"] = S["AVGO"]["src"][:3] + [("Bloomberg · AMD, Broadcom poised to gain from Nvidia scandal", BB_ + "2026-11-12/nvidia-turmoil-lifts-amd-broadcom-on-bets-for-business-gains"),
                                           ("CNBC · Nvidia turmoil reshuffles the AI trade", CN_ + "2026/11/13/nvidia-ceo-exit-amd-broadcom-and-ai-trade-fallout-.html")]
S["SPCX"]["catalysts"] = ["Starship caught its upper stage from orbit for the first time (Sat Nov 14; the booster diverted to splashdown); Citi raised its target to $280 from $240 (CNBC, Nov 16)",
                          "Plans more than $74B of AI computing campuses in Arizona and Texas (Bloomberg, Nov 12); CLSA target $300", "Tesla merger talks reportedly progressing, a deal possible as soon as December (Bloomberg)", "Moved to your 2026 Portfolio (#2) Nov 16"]
S["SPCX"]["src"] = S["SPCX"]["src"][:3] + [("Bloomberg · SpaceX plans $74B computing centers", BB_ + "2026-11-12/spacex-plans-74-billion-data-center-projects-in-arizona-texas"),
                                           ("CNBC · Monday's biggest analyst calls (Citi on SpaceX)", CN_ + "2026/11/16/big-monday-wall-street-calls-like-nvidia-spacex.html")]
S["AMZN"]["catalysts"] = ["Reported Oct 29; next report late January (date not set)", "Blackstone's data-center trust is buying 75% of two AWS data-center ventures for about $5B (WSJ, Nov 16): cash back after the $77.3B capex quarter",
                          "Anthropic IPO prices Nov 18 and trades Nov 19 ($70–78); Amazon is one of its biggest holders", "Moved back up to #1 in your Top 5 Nov 17; AWS re:Invent Nov 30–Dec 4"]
S["AMZN"]["src"] = S["AMZN"]["src"][:3] + [("WSJ · Blackstone trust to buy Amazon data-center portfolio for $5B", "https://www.wsj.com/business/deals/blackstone-digital-infrastructure-trust-to-acquire-data-center-portfolio-from-amazon-for-5-billion-87e53519"),
                                           ("CNBC · Anthropic sets IPO range of $70–78", S["AMZN"]["src"][3][1])]
S["CRWV"]["catalysts"] = ["Reported Nov 10; next report February", "Gave back 6.9% Nov 12 and 6.1% Nov 13 after Nebius's capex jump and Huang's exit (Barron's: neoclouds lost their Nvidia backer)",
                          "Seeking at least $4B of high-grade loans to cut funding costs (Seeking Alpha); Goldman trimmed its target to $101 from $106, still Buy (CNBC, Nov 16)", "Nvidia Nov 17"]
S["CRWV"]["src"] = S["CRWV"]["src"][:2] + [("Seeking Alpha · seeks at least $4B high-grade loan", SA + "4671100-coreweave-seeks-at-least-4b-in-high-grade-loan-financing---report"),
                                           ("Barron's · CoreWeave and Nebius lost a friend in Huang", BRN_ + "coreweave-nebius-nvidia-huang-neocloud-stocks-9f8d90e7")]
S["SKHY"]["catalysts"] = ["Reported Oct 27 (US time); next date not set", "Fell 3.2% Nov 12 and 4.3% Nov 13 as the Nvidia shakeup hit memory; SK hynix fell 5.6% in Seoul Nov 16 as the Kospi dropped 3.6% (CNBC)",
                          "Sen. Cotton urged Commerce to blacklist China's CXMT, the No. 4 DRAM maker pushing into HBM (CNBC, Nov 12): protective for SK hynix", "Moved to #2 in your Top 5 Nov 16; Nvidia Nov 17"]
S["SKHY"]["src"] = S["SKHY"]["src"][:3] + [("CNBC · Cotton: ban Chinese memory maker CXMT", CN_ + "2026/11/12/lutnick-cxmt-china-cotton.html"),
                                           ("CNBC · stock futures slide as Nvidia leads AI lower (Nov 16)", CN_ + "2026/11/15/stock-market-today-live-updates.html")]
S["BE"]["catalysts"] = ["In your Top 5 (#5 since Nov 17)", "Rose 13% Nov 11 as CoreWeave's outlook calmed data-center fears (MarketWatch)", "Barclays upgraded to Overweight (Nov 3), target $289", "Texas data-center policy after the midterms; on-site power is the workaround"]
S["COIN"]["catalysts"] = ["Bitcoin fell below $70K Nov 13 and to about $62K late Sat Nov 14, its lowest since August (Barron's, CNBC)", "Received final approval for a national trust-bank charter (Bloomberg, Nov 9–10)", "Morgan Stanley (Underweight) says the earnings recovery is less certain (Bloomberg, Nov 6)"]
S["COIN"]["src"] = S["COIN"]["src"][:3] + [("Barron's · bitcoin tumbles, bringing Coinbase and Strategy down", BRN_ + "bitcoin-prices-strategy-coinbase-f7d3191e")]
S["INTC"]["catalysts"] = ["Reported Oct 29; next report late January", "CEO Lip-Bu Tan bought $9.7M of stock after the record drop (Barron's); investors sued over the 29% plunge (WSJ, Nov 16)", "Moved to your 15–50% Dip list Nov 12"]
S["INTC"]["src"] = S["INTC"]["src"][:3] + [("Barron's · CEO Lip-Bu Tan buys $9.7M in stock", BRN_ + "intel-stock-insider-ceo-buy-1e10df5f"),
                                           ("WSJ · Intel sued by investors after 29% plunge", "https://www.wsj.com/tech/intel-sued-by-investors-after-29-stock-plunge-c6591bbf")]
S["ARM"]["catalysts"] = S["ARM"]["catalysts"][:1] + ["FT: Nvidia's board approached Arm CEO Rene Haas after Huang resigned; Nvidia called the speculation 'premature'. ARM fell 4.6% Nov 13", "Qualcomm litigation fallout; Nvidia Nov 17 and AWS re:Invent Nov 30 (data-center CPUs)"]

# All money in US dollars (Ricky, Nov 16). Converted with ECB reference rates: reported quarters at that quarter's average
# (Q3 2026: ₩1,418.75/$; Q2 2026: ¥6.8018/$), plans and targets at the Nov 16 rate (₩1,334.87/$, ¥6.6665/$). Local figures in brackets.
FX_NOTE = "Converted to US dollars with ECB reference rates: reported quarters at that quarter's average rate, plans at the Nov 16 rate (₩1,334.87 and ¥6.67 per dollar)."
S["SKHY"]["results"] = "Q3 (Oct 28 Seoul, Tue evening US): record revenue about $73.7B (₩104.6T; +328% y/y, the first quarter above ₩100T); operating profit about $58.7B (₩83.3T; +632%, 80% margin), above the ~$54.3B (₩77T) consensus; net profit about $28.1B (₩39.8T). At the Q3 average of ₩1,419 per dollar. Shares rose ~11% in Seoul and 13%+ in New York on Wed Oct 28 (CNBC)."
S["SKHY"]["capex"] = "2026: guided to about $35–37B (the high-₩40-trillion range, raised in July; CNBC, Bloomberg). Q3 capex about $9.3B, up 265% (Seeking Alpha). About $40.5B (₩54T) committed to two new fabs, Yongin Y2 and Cheongju M17 (Aug 7). M15X is at full capacity by year-end, and investment rises 'significantly' in 2027. Won plans converted at ₩1,335 per dollar (Nov 16)."
S["SKHY"]["partners"] = ["About $75B (₩100T) of 2026 shareholder returns: $22.5B+ (₩30T+) dividends and $45B+ (₩60T+) buybacks", "Q3 dividend about $15.00 per share (₩20,000; half special, from Kioxia gains) plus a $15.0B (₩20T) buyback", "DRAM supply talks with Alibaba and Tencent (report, Oct 27)", "Solidigm: $45B U.S. plant talks (report)"]
S["BABA"]["results"] = "June quarter (Aug 20): revenue about $39.5B (¥268.95B; +9%); net income down 75%; cloud about $7.1B (¥48.4B; +45%); AI product revenue grew by triple digits for the 12th straight quarter. At the Q2 average of ¥6.80 per dollar."
S["BABA"]["guide"] = "Will spend beyond its 3-year AI plan of about $57B (¥380B, at ¥6.67 per dollar). Next report Thu Nov 19, before the open."
S["BABA"]["capex"] = "Latest quarter's capex was about $10.0B (¥67.7B), up 75%. It targets 20 GW of data centers, with new sites in Europe and the Middle East. As a foreign filer it has no quarterly 10-Q figure."

S["HPE"]["catalysts"] = ["⚠ Fiscal Q4 earnings Mon Nov 23 (Nasdaq date): no new options held into the report", "Dell reports Nov 24; Barron's: the Dell and HPE selloff may be overdone; Citi sees both benefiting from a hardware refresh (Seeking Alpha)", "Nvidia earnings Nov 17"]


# ---------------- NOV 17: lists reordered again (50 names); IREN added back to the 15–50% Dip ----------------
S["IREN"] = dict(
 name="IREN", what="AI cloud and data-center operator (Nasdaq: IREN) that grew out of bitcoin mining; Microsoft is its anchor AI-cloud customer.",
 results="Fiscal Q1 (quarter to Sep 30, reported Nov 5): revenue $228M, up 66% from the prior quarter, above the $221M LSEG consensus (CNBC). AI Cloud $200M ($135M services, $65M lease); bitcoin mining $28M. Net loss $263M; adjusted EBITDA $66M (SEC 8-K). EPS −$0.62 vs −$0.49 expected (Nasdaq).",
 guide="Its >$4B annualized AI-cloud revenue target is fully contracted and funded, but now due about Jan 31, 2027 (possibly February) after Microsoft asked for a 200 MW network reconfiguration (CNBC). Contracted backlog $20.3B, up 22%, about two-thirds investment-grade.",
 capex="Quarter: $2.13B of property and equipment plus $2.69B of computer hardware. About $15B of fiscal-2027 capex remains: $9B already covered and $6B being raised. Cash $3.52B (unrestricted); debt $10.2B (SEC 8-K).",
 partners=["Microsoft: Horizon 1 in service, with Nvidia 'Exemplar' status", "Contracts with Microsoft, Nvidia and 13 other customers; expanded deal with a 'leading frontier AI lab'"],
 catalysts=["Added back to your 15–50% Dip list Nov 17 (it was removed Nov 4)", "Fell 17% on results day (Nov 5) after the delay; $14.64 at the Nov 23 close, down from about $41 in early October (Nasdaq closes)",
            "Next report: no date set (last reported Nov 5)", "Neocloud read-through: CoreWeave and Nebius financing; Nvidia earnings Nov 17 after the close", "Bitcoin: still mines it, so crypto swings move the stock"],
 macro="Trades with CoreWeave and Nebius on AI-cloud financing and GPU demand, and with bitcoin. Rising yields and neocloud credit stress hit it hardest.",
 risks="Heavy capex and $10.2B of debt; the >$4B target already slipped once; wide losses; high volatility.",
 src=[("SEC 8-K · IREN Q1 FY27 results", "https://www.sec.gov/Archives/edgar/data/0001878848/000187884826000065/irenreportsq1-fy27result.htm"),
      ("CNBC · IREN Q1 results, ARR target delayed", "https://www.cnbc.com/2026/11/05/iren-earnings-report-q1-2027-.html"),
      ("Bloomberg · IREN's AI cloud sales soar though loss is wider", "https://www.bloomberg.com/news/articles/2026-11-05/iren-s-ai-cloud-sales-soar-though-loss-is-wider-than-expected")])
S["IREN"]["profile"] = "IREN Limited (Sydney-founded, Nasdaq-listed) builds and runs large data centers powered by renewable energy in Texas and Canada, and rents Nvidia GPU capacity to AI customers on multi-year contracts; Microsoft is its biggest customer. It began as a bitcoin miner (formerly Iris Energy) and still mines bitcoin, but AI cloud is now most of its revenue."


# ---------------- NOV 20: lists reordered (52 names). Added GOOGL, BAC, WMT, C, TGT (2026 Portfolio) and SNDK, STZ (15–50% Dip);
# KLAC up to the Portfolio; VICR and QCOM down to the Dip; WDC, CIEN, CRWD, ZS and IBIT removed ----------------
SEC_WMT = "https://www.sec.gov/Archives/edgar/data/0000104169/000010416926000168/earningsreleasefy27q3.htm"
SEC_TGT = "https://www.sec.gov/Archives/edgar/data/27419/000002741926000051/a2026q3ex-99.htm"
SEC_SNDK = "https://www.sec.gov/Archives/edgar/data/0002023554/000162828026068243/sndkq1-27ex991xpressrelease.htm"
SEC_STZ = "https://www.sec.gov/Archives/edgar/data/16918/000001691826000039/stzex991_83120268kearnings.htm"
SEC_BAC = "https://www.sec.gov/Archives/edgar/data/70858/000007085826000481/bac09302026ex991.htm"
SEC_C10Q = "https://www.sec.gov/Archives/edgar/data/0000831001/000083100126000056/c-20260930.htm"

S["GOOGL"].update(
 results="Q3 (Oct 28): revenue $127.6B, up 25%; Google Cloud $30.7B, up 103% (GCP plus TPU system sales); Search $63.35B, up 12% but below the $64.96B estimate; EPS $2.12 vs $2.94 expected, hit by an $8.66B loss on equity holdings (CNBC). Fell 12.6% Oct 29, its worst day on record.",
 guide="2026 capex held at $195–205B. Next report early February (date not set). Trades at about 15x 2026 earnings vs 20–30x over five years (CNBC).",
 partners=["Broadcom designs its TPUs; Ming-Chi Kuo says Google will cut 2027 Broadcom TPU 8i shipments by ~1M units (~20%) in favor of MediaTek-designed TPU 8t (Seeking Alpha, Nov 20; unconfirmed)", "TPU systems sold to outside customers through partners (CNBC, Oct 28)", "Anthropic and other AI labs on Google Cloud; Google is a strategic buyer in Anthropic's IPO"],
 catalysts=["Added to your 2026 Portfolio Nov 20", "Overtook Nvidia in market value for the first time in over 2 years (MarketWatch, Nov 20): GOOGL held near flat while the AI-hardware group fell 7–15%", "YouTube is finalizing a ~$3B settlement with school districts over social-media addiction claims (Bloomberg, Nov 20)", "Raised $4.19B in a Canadian bond sale (Reuters, Nov 20): it now funds AI capex with debt", "Nvidia GTC DC and AWS re:Invent from Nov 30; next report early February"],
 macro="AI-spending scrutiny (investors punish cash burn); antitrust remedies; the ad market; rates (it now borrows to fund capex).",
 risks="AI eroding search revenue; negative free cash flow; legal settlements; capex discipline questions.",
 src=[("CNBC · Q3 earnings", "https://www.cnbc.com/2026/10/28/alphabet-googl-earnings-q3-2026.html"),
      ("MarketWatch · Alphabet overtakes Nvidia in market value", "https://www.marketwatch.com/story/alphabet-just-overtook-nvidia-in-market-value-for-the-first-time-in-over-2-years-23e296ee"),
      ("Seeking Alpha · Kuo: Google shifts 2027 TPU orders to MediaTek", "https://seekingalpha.com/news/4675203-google-shifts-2027-ai-chip-orders-from-broadcom-to-mediatek-ming-chi-kuo-says"),
      ("Bloomberg · YouTube schools settlement", "https://www.bloomberg.com/news/articles/2026-11-20/youtube-finalizing-multibillion-dollar-schools-settlement-over-addiction-claims")])
S["GOOGL"]["capex"] = "2026: $131.95B in the first 9 months vs $63.60B a year ago (SEC 10-Q), toward the $195–205B full-year guide (held Oct 28). 2025 total: $91.45B (SEC 10-K). Free cash flow about −$9B in Q3 (Fox Business)."
S["GOOGL"]["profile"] = "Alphabet (Mountain View) owns Google: Search and YouTube advertising, Google Cloud, the Gemini AI models, Android and Chrome, and Waymo self-driving. It designs its own TPU AI chips (with Broadcom, and increasingly MediaTek), which it uses in-house and now sells to outside customers through Google Cloud."

S["BAC"] = dict(
 name="Bank of America", what="One of the largest US banks: consumer banking (#1 in US consumer deposits), Merrill wealth management, commercial lending and global markets.",
 results="Q3 (Oct 14): net income $6.9B, EPS $0.91, including a $1.2B ($0.17 a share) regulatory settlement charge; adjusted net income $8.1B, EPS $1.08. Revenue $30.0B, up 3%; net interest income $16.4B, up 8% ($16.6B FTE); loans $1.25T. Investment banking and trading revenue fell; equities trading rose 11% (SEC 8-K).",
 guide="Expects 2027 net interest income up 8% or more (Seeking Alpha). Next report about Jan 13 (Nasdaq estimate).",
 capex="Not a driver for a bank: it doesn't break out capex in its cash-flow statement; spending goes to technology and branches.",
 partners=["$0.32 quarterly dividend", "Berkshire Hathaway, long its largest shareholder, files its Q3 stock moves (Barron's, Nov 20)"],
 catalysts=["Added to your 2026 Portfolio Nov 20", "Dec 9 FOMC: a hike lifts net interest income but raises hard-landing and credit risks; its own strategist warns of a 'doom loop' if markets underprice a hard landing (MarketWatch, Nov 20)", "Q3 GDP and PCE Wed Nov 25 (Rule 3)", "Bank capital rules; next report about Jan 13 (est.)"],
 macro="Rates and the yield curve drive net interest income; credit quality; regulation.",
 risks="Credit losses if the economy slows; compliance costs (the $1.2B settlement); trading weakness.",
 src=[("SEC 8-K · Q3 2026 results", SEC_BAC), ("CNBC · Q3 report", "https://www.cnbc.com/2026/10/14/bank-of-america-bac-q3-2026-earnings.html"),
      ("Seeking Alpha · 2027 NII +8%", SA + "4653213"),
      ("MarketWatch · BofA strategist warns of a doom loop", "https://www.marketwatch.com/")])
S["BAC"]["src"] = S["BAC"]["src"][:3]
S["BAC"]["profile"] = "Bank of America (Charlotte) is the second-largest US bank by assets. It runs the country's largest consumer-deposit franchise, Merrill and the Private Bank in wealth management, and commercial and investment banking with global trading. Its profits move with interest rates (net interest income), loan growth and credit quality."

S["WMT"] = dict(
 name="Walmart", what="The largest US retailer: Walmart U.S. stores and e-commerce, Sam's Club, Walmart International (incl. Flipkart), plus advertising and memberships.",
 results="Q3 FY27 (quarter to Oct 31, reported Nov 19): revenue $188.8B, up 5.2% (net sales +5.1%); Walmart U.S. comparable sales +2.9% excluding fuel; global e-commerce +17%; operating income +16.0% (adjusted +5.5% in constant currency); GAAP EPS $0.62, adjusted $0.65. Narrow beat; the stock dipped (SEC 8-K, CNBC).",
 guide="Raised FY27 (to Jan 2027): net sales growth 4.9–5.2% (from 4.0–5.0%), adjusted operating income growth 8.0–8.6%, adjusted EPS $2.84–2.89 (from $2.80–2.87). Flipkart's Big Billion Days sale moved into Q4 (SEC 8-K). CNBC called the EPS raise tepid.",
 capex="",
 partners=["Store-fulfilled pickup and delivery drive e-commerce (WSJ: digital, not stores, now drives growth)", "Advertising (Walmart Connect) and Walmart+ memberships: membership income +20%", "Flipkart (India)"],
 catalysts=["Added to your 2026 Portfolio Nov 20", "Black Friday Nov 27 and holiday sales; it gains share as wealthier shoppers trade down (Bloomberg)", "Tariffs and consumer spending; Q3 GDP and PCE Nov 25", "Next report about mid-February (not set)"],
 macro="A defensive name: consumer spending, grocery inflation, tariffs; it held up (+2.9% Friday) while tech sold off.",
 risks="Premium valuation near its high (about 4% below); tariffs on imported goods; margin pressure from price cuts.",
 src=[("SEC 8-K · Q3 FY27 results", SEC_WMT), ("CNBC · Q3 earnings", "https://www.cnbc.com/2026/11/19/walmart-wmt-q3-2026-earnings.html"),
      ("Bloomberg · raises outlook as wealthier shoppers hunt for deals", "https://www.bloomberg.com/news/articles/2026-11-19/walmart-raises-outlook-as-higher-income-shoppers-hunt-for-deals"),
      ("Seeking Alpha · Stifel expects new highs", SA + "4673767-stifel-expects-walmart-to-rally-to-new-highs")])
S["WMT"]["capex"] = "Fiscal 2027 (Jan year-end): $22.62B in the first 9 months vs $18.63B, up $4.0B (SEC 8-K), guided at about 4.0% of net sales (unchanged); FY26 total $26.64B (SEC 10-K). Free cash flow $6.8B year to date, down $2.0B on the higher capex."
S["WMT"]["profile"] = "Walmart (Bentonville, Arkansas) is the world's largest retailer by revenue, with about 4,600 US stores, Sam's Club warehouse clubs and international businesses including India's Flipkart. Groceries are its biggest category; its fastest growth now comes from e-commerce, store-fulfilled delivery, advertising and Walmart+ memberships."

S["C"] = dict(
 name="Citigroup", what="Global bank: treasury and trade services, markets, investment banking, wealth and US cards, in a multiyear restructuring under CEO Jane Fraser.",
 results="Q3 (Oct 13): net income $5.2B, EPS $2.85 vs $2.66 expected; revenue $23.8B, up 8% (estimate $23.72B), its best third quarter in a decade; net interest income +14%; RoTCE 11.5%; loans $820B, up 12% (SEC 10-Q, CNBC).",
 guide="Expects 2026 RoTCE above 11% with an efficiency ratio below 60% (Seeking Alpha). Next report about Jan 13 (Nasdaq estimate).",
 capex="",
 partners=["Picked with JPMorgan to run PayPo's IPO (Bloomberg, Nov 20)", "Institutional stablecoin payments with Coinbase (Sep)"],
 catalysts=["Added to your 2026 Portfolio Nov 20", "Undercounted $35B of risk-weighted assets at its UK unit after trade errors (WSJ, Reuters via Seeking Alpha, Nov 20): a capital/controls headline", "Dec 9 FOMC; Q3 GDP and PCE Nov 25 (Rule 3)", "Next report about Jan 13 (est.)"],
 macro="Rates, global markets activity and capital rules; restructuring progress and regulators' consent orders.",
 risks="Control and risk-management lapses (the $35B UK error); credit losses; execution of the restructuring.",
 src=[("SEC 10-Q · Q3 2026", SEC_C10Q), ("CNBC · bank earnings Oct 13", "https://www.cnbc.com/2026/10/13/bank-earnings-live-updates.html"),
      ("Seeking Alpha · 2026 RoTCE >11% target", SA + "4652685-citi-expects-2026-rotce-above-11-percent-with-efficiency-ratio-below-60-percent"),
      ("WSJ · Citi undercounted $35B at UK subsidiary", "https://www.wsj.com/")])
S["C"]["src"] = S["C"]["src"][:3]
S["C"]["capex"] = "2026: $4.47B in the first 9 months on premises, equipment and capitalized software vs $4.89B a year ago (SEC 10-Q); 2025 total $6.52B (SEC 10-K). Spending is mostly technology for the transformation program."
S["C"]["profile"] = "Citigroup (New York) is the most global of the big US banks. Its core is Services (treasury, trade and securities services for multinationals), plus Markets, investment Banking, Wealth and US Personal Banking (cards). It is midway through a restructuring that sold or is exiting most overseas consumer units, including Mexico's Banamex."

S["TGT"] = dict(
 name="Target", what="US discount retailer: about 2,000 stores plus digital, selling general merchandise, food, beauty and owned brands.",
 results="Q3 (quarter to Nov 1, reported Nov 18): net sales $27.1B, up 7.1%; comparable sales +5.6% on traffic +5.0% (stores +4.6%, digital +9.8%); EPS $2.65 vs $1.78 adjusted a year ago, including $0.50 of tariff refunds; operating income $1.7B incl. a $301M refund benefit. Revenue beat ($27.07B vs $26.56B, LSEG). Best sales growth in about five years; stock +7% that day (SEC 8-K, CNBC).",
 guide="Raised 2026: net sales growth about 6% (+1 point); EPS $10.65–11.40 (from $9.90–10.90), which includes about $2.14 of tariff refunds; operating margin about 6.2%. November sales are in line with guidance (SEC 8-K).",
 capex="",
 partners=["Price cuts on about 2,000 more items in Q3 (CNBC)", "Roundel ads, Target Circle 360 membership and Target+ marketplace: non-merchandise sales +19.3%"],
 catalysts=["Added to your 2026 Portfolio Nov 20", "Black Friday Nov 27 and the holiday season", "Tariff refunds: guidance excludes any further refunds", "Hedgeye named it a short in October (Seeking Alpha); next report about early March"],
 macro="Discretionary consumer spending, tariffs and margins; a defensive-leaning name in this selloff.",
 risks="EPS lift partly one-time (tariff refunds); price cuts squeeze margins; competition from Walmart and Amazon.",
 src=[("SEC 8-K · Q3 2026 results", SEC_TGT), ("CNBC · best sales growth in five years", "https://www.cnbc.com/2026/11/18/target-tgt-q3-2026-earnings.html"),
      ("Fox Business · price cuts drive strongest growth", "https://www.foxbusiness.com/retail/target-price-cuts-help-retailer-post-strongest-sales-growth-years-heading-holidays"),
      ("Barron's · what Target and Walmart say about consumers", "https://www.barrons.com/articles/target-walmart-earnings-stocks-retail-consumer-7068e928")])
S["TGT"]["capex"] = "2026: about $3.8B through Oct ($2.40B in the first half, SEC 10-Q, plus $1.4B in Q3 per the release); 2025 total $3.73B (SEC 10-K). Plans $5–6B of capex in 2027 for new and remodeled stores (SEC 8-K)."
S["TGT"]["profile"] = "Target (Minneapolis) runs about 2,000 US discount stores and a large digital business, with most online orders filled from stores. It is known for owned brands, home, apparel, beauty and toys, and is growing advertising (Roundel), the Target Circle 360 membership and a third-party marketplace."

S["SNDK"] = dict(
 name="SanDisk", what="NAND flash memory and SSDs for data centers, PCs and phones; spun off from Western Digital in 2025. Split 8-for-1 on Nov 20, 2026.",
 results="Fiscal Q1 2027 (quarter to Oct 2, reported Oct 29): revenue $11.03B, up 23% from the prior quarter (vs $2.31B a year ago); gross margin 85.1% (non-GAAP); data center $4.80B, up 61% q/q; edge $5.83B; consumer $0.40B; net income $8.1B. Non-GAAP EPS $49.51 pre-split (about $6.19 after the 8-for-1 split) (SEC 8-K). Beat its own $10.3–10.8B guide, but shares fell 13% (Seeking Alpha).",
 guide="Fiscal Q2: revenue $12.2–12.6B, gross margin 84.5–85.5%, non-GAAP EPS $55–57 pre-split (about $6.88–7.13 after the split) (SEC 8-K). Buyback authorization expanded to $15.5B (Seeking Alpha).",
 capex="",
 partners=["Flash Ventures: its joint-venture fabs with Kioxia in Japan", "Long-term supply agreements with data-center customers (Bernstein's thesis)"],
 catalysts=["Added to the top of your 15–50% Dip Nov 20, the day its 8-for-1 split took effect: the price fell from ~$755 to ~$80 on the split, not a crash (Barron's)", "Fell ~16% Nov 20 with memory (Micron ~−12%, WDC >−12%) (Seeking Alpha)", "Micron says 2027–28 memory supply will be even tighter than 2026 (Nov 18)", "Next report about late January (not set)"],
 macro="NAND and enterprise-SSD prices, AI data-center demand, Micron/Samsung/SK hynix/Kioxia supply; the AI-capex trade.",
 risks="Memory cycles turn fast: an 85% gross margin is a peak-cycle number; a 2027 NAND glut is the bear case (Seeking Alpha); very high volatility.",
 src=[("SEC 8-K · fiscal Q1 2027 results and split", SEC_SNDK), ("Barron's · it looked like it fell 87%: the split", "https://www.barrons.com/articles/sandisk-stock-shares-fall-memory-8c01863d"),
      ("Seeking Alpha · slides 14% with memory", "https://seekingalpha.com/news/4675224-sandisk-slides-14-percent-amid-broad-memory-sector-weakness"),
      ("CNBC · Bernstein's $3,000 (pre-split) target", "https://www.cnbc.com/2026/06/30/this-stock-has-seen-8x-growth-in-2026-bernstein-sees-more-gains-ahead.html")])
S["SNDK"]["capex"] = "Fiscal 2027 (Jun year-end): $54M in Q1 vs $50M a year ago (SEC 10-Q); fiscal 2026 total $177M (SEC 10-K). Very light: its fabs sit in the Flash Ventures joint venture with Kioxia ($148M of Flash Ventures activity in Q1)."
S["SNDK"]["profile"] = "SanDisk (Milpitas) makes NAND flash memory and the SSDs, cards and drives built on it, after splitting from Western Digital in February 2025. Its chips come from the Flash Ventures fabs it runs with Kioxia in Japan; data-center SSDs for AI are now its fastest-growing business."

S["STZ"] = dict(
 name="Constellation Brands", what="US importer and marketer of Mexican beers (Modelo, Corona, Pacifico) plus wine and spirits.",
 results="Fiscal Q2 2027 (quarter to Aug 31, reported Oct 6): beer net sales $2.47B, up 5% on shipments +5.5%, but depletions −0.6% (Modelo Especial declined); beer operating margin 39.0%, down 160 bp; wine and spirits net sales +17%. Comparable EPS $3.74 on $2.63B revenue, a beat (SEC 8-K, CNBC).",
 guide="Fiscal 2027 (Feb year-end): comparable EPS $11.20–11.90 (reported $11.85–12.55), organic net sales −1% to +1%, beer operating margin 37–38%, free cash flow $1.6–1.7B. Midpoint below estimates (Seeking Alpha). Next report about Jan 6 (Nasdaq estimate).",
 capex="",
 partners=["Bought ready-to-drink brand SpikedAde (Seeking Alpha)", "$1.03 quarterly dividend"],
 catalysts=["Added to your 15–50% Dip Nov 20 (near its high: about 14% below it)", "CNBC Investing Club started a position Nov 9 ($165 target) to diversify beyond AI", "Beer depletions (September improved per management); next report about Jan 6 (est.)"],
 macro="Hispanic-consumer spending, tariffs on Mexican imports and aluminum, fuel costs.",
 risks="Soft beer demand (depletions falling), tariff costs, weak wine.",
 src=[("SEC 8-K · fiscal Q2 2027 results", SEC_STZ), ("CNBC · beat, but beer demand slows", "https://www.cnbc.com/2026/10/07/constellation-brands-earnings-beer-demand.html"),
      ("Seeking Alpha · FY27 outlook, SpikedAde", SA + "4650732-constellation-brands-misses-fy27-outlook-acquires-ready-to-drink-spikedade"),
      ("CNBC · Investing Club starts a position", "https://www.cnbc.com/investingclub/2026/11/09/were-starting-a-position-to-diversify-beyond-the-volatile-ai-trade.html")])
S["STZ"]["capex"] = "Fiscal 2027 (Feb year-end): $354M in the first half vs $410M a year ago (SEC 10-Q), toward about $800M guided for the year (SEC 8-K); fiscal 2026 total $875M (SEC 10-K). Spending is mostly Mexican brewery capacity."
S["STZ"]["profile"] = "Constellation Brands (Victor, New York) holds the exclusive US rights to Grupo Modelo's Mexican beers (Modelo Especial, Corona, Pacifico), which it brews in its own breweries in Mexico and which make up most of its profit. It also owns wine and spirits brands."


# ---------------- NOV 23: Top 5 is now AMZN, AVGO, SKHY, AMAT, NVDA; BE leads the 2026 Portfolio; Dip unchanged ----------------
S["NVDA"]["catalysts"] = ["Board reinstated Jensen Huang as CEO Mon Nov 23; the stock rose as much as 35%, its biggest intraday jump since 2000, adding over $1T in value (Bloomberg, CNBC)",
                          "Moved up to your Top 5 Nov 23", "Reported FQ3 Nov 17: revenue $115.84B vs $109.1B expected; Q4 guide $130B (CNBC)",
                          "California AG subpoena and a WSJ-reported SEC probe remain open", "GTC DC from Nov 30; next report late February (date not set)"]
S["NVDA"]["results"] = "Fiscal Q3 FY27 (reported Tue Nov 17): revenue $115.84B vs $109.1B expected; adjusted EPS $2.68 vs $2.48 (CNBC). The stock faded to a 52-week low by Wednesday as interim CEO Colette Kress stressed 'discipline' on financing neoclouds (CNBC, Barron's)."
S["NVDA"]["guide"] = "Q4 revenue guide $130B vs $125.1B expected, assuming no China data-center revenue (CNBC)."
S["NVDA"]["src"] = [("CNBC · Nvidia skyrockets 33% on Huang's return as CEO", "https://www.cnbc.com/2026/11/23/nvidia-jensen-huang-ceo.html"),
                    ("Bloomberg · AI stocks take off after Nvidia reinstates Huang", "https://www.bloomberg.com/news/articles/2026-11-23/ai-linked-stocks-take-off-after-nvidia-reinstates-jensen-huang")] + S["NVDA"]["src"][:2]
S["BE"]["catalysts"] = ["Moved from your Top 5 to lead the 2026 Portfolio Nov 23"] + S["BE"]["catalysts"][:3]


# ---------------- NOV 24: the Top 5 became a Top 10 (AMZN, SPCX, NVDA, LYTE, DRAM, HPE, NBIS, INTC, SKHY, BE) after Huang's reinstatement;
# 2026 Portfolio 16 names (EWY new); 15–50% Dip 23 names (DKS, EWT, ASX, SMCI, P new). Removed: GOOGL, BAC, WMT, C, TGT, DELL, ALAB, FTNT, STZ. 49 names.
ETFS = ETFS | {"EWY", "EWT"}
ISH_ = "https://www.ishares.com/us/products/"
SEC_SMCI = "https://www.sec.gov/Archives/edgar/data/0001375365/000137536526000025/smcifirstquarterfy2027busi.htm"
SEC_DKS = "https://www.sec.gov/Archives/edgar/data/0001089063/000108906326000033/dks-2026801xex991earningsr.htm"
SEC_ASX = "https://www.sec.gov/Archives/edgar/data/1122411/000095010326016324/dp255760_6k.htm"
SEC_ASXP = "https://www.sec.gov/Archives/edgar/data/0001122411/000095010326016323/dp255782_6k.htm"
EP_ = "https://s21.q4cdn.com/687136699/files/content_files/Everpure-Q3FY27-Earnings-Press-Release.pdf"

S["EWY"] = dict(
 name="iShares MSCI South Korea ETF", what="Index ETF of 75 large South Korean stocks; about 43% sits in the two memory makers Samsung Electronics and SK hynix.",
 results=_ETF_RES + " Net assets $19.5B (Nov 23); expense ratio 0.59%; launched May 2000 (iShares). Up 10.1% Mon Nov 23 with the AI snapback, about 38% below its June high.",
 guide="Not applicable (ETF). The drivers are Samsung's and SK hynix's memory pricing and HBM outlooks, Korean exports and the won.",
 capex="Not applicable (ETF has no capex). Its two biggest holdings are the memory capex story: see the SKHY page for SK hynix's 2026 capex; Samsung is the largest holding.",
 partners=["Top holdings (iShares, Nov 20): Samsung Electronics 22.04%, SK hynix 20.86%, SK Square 2.69%, KB Financial 2.52%, Samsung Electro-Mechanics 2.03%", "Sectors: information technology 47.6%, industrials 18.0%, financials 13.4%", "Overlaps your SKHY and DRAM; both Samsung and SK hynix supply HBM to Nvidia"],
 catalysts=["Added to the top of your 2026 Portfolio Nov 24", "Nvidia's Huang reinstatement (Nov 23) lifted Korean memory names; SK hynix ADRs closed +20.0%", "Korean monthly export data (early December) and Micron's next report (date not set) for memory pricing"],
 macro="Memory and AI-chip demand, the Kospi, the won against the dollar (a weaker won cuts the ETF's dollar value) and US tariff or export-control headlines.",
 risks="Concentrated: two memory makers are ~43% of the fund, so a memory-cycle turn hits it hard; currency risk on the won; Korean politics and North Korea headlines.",
 src=[("iShares · EWY fund page and holdings", ISH_ + "239681/ishares-msci-south-korea-capped-etf"), ("Bloomberg · AI stocks take off after Nvidia reinstates Huang", BB_ + "2026-11-23/ai-linked-stocks-take-off-after-nvidia-reinstates-jensen-huang")])
S["EWY"]["profile"] = "The iShares MSCI South Korea ETF (BlackRock, launched 2000) holds about 75 large South Korean companies. It is dominated by memory chips — Samsung Electronics and SK hynix together are about 43% — with Korean banks, carmakers, batteries and biotech making up most of the rest. Its price in dollars also moves with the won."

S["EWT"] = dict(
 name="iShares MSCI Taiwan ETF", what="Index ETF of 76 Taiwanese stocks, led by TSMC (about a quarter of the fund) and the AI-hardware supply chain.",
 results=_ETF_RES + " Net assets $8.4B (Nov 23); expense ratio 0.59%; tracks the MSCI Taiwan 25/50 Index; launched June 2000 (iShares). Up 18.0% Mon Nov 23, about 25% below its October high.",
 guide="Not applicable (ETF). The driver is TSMC's guidance (next report mid-January) and the AI-server supply chain (Hon Hai, Delta, ASE, Asia Vital).",
 capex="Not applicable (ETF has no capex). TSMC, its largest holding, sets the pace of Taiwan's chip spending; see ASX for ASE's 2026 capex.",
 partners=["Top holdings (iShares, Nov 20): TSMC 24.19%, MediaTek 6.70%, Hon Hai 3.69%, ASE Technology 2.64%, Delta Electronics 2.55%", "Sectors: information technology 69.9%, financials 17.7%, materials 4.3%", "Overlaps your ASX; TSMC builds Nvidia's GPUs and Hon Hai assembles its AI servers"],
 catalysts=["Added to your 15–50% Dip Nov 24", "TSMC's November sales (about Dec 10) and Taiwan export orders", "Nvidia and AI-server demand after Huang's reinstatement"],
 macro="AI-chip demand, the Taiwan dollar, US–China relations, export controls and cross-strait tension.",
 risks="Concentrated in TSMC; geopolitical risk around Taiwan; currency moves; it fell 10.9% in the Nov 20 rout before Monday's 18% rebound.",
 src=[("iShares · EWT fund page and holdings", ISH_ + "239686/ishares-msci-taiwan-etf"), ("Bloomberg · AI stocks take off after Nvidia reinstates Huang", BB_ + "2026-11-23/ai-linked-stocks-take-off-after-nvidia-reinstates-jensen-huang")])
S["EWT"]["profile"] = "The iShares MSCI Taiwan ETF (BlackRock, launched 2000) holds about 76 large Taiwanese companies. About a quarter is TSMC, the world's leading contract chipmaker, and most of the rest is the AI-hardware supply chain — MediaTek, Hon Hai (Foxconn), ASE, Delta Electronics — plus Taiwan's big financial groups."

S["DKS"] = dict(
 name="Dick's Sporting Goods", what="Largest US sporting-goods retailer; bought Foot Locker in Sep 2025, now about 3,100 stores.",
 results="Q2 fiscal 2026 (quarter to Aug 1, reported Aug 25): net sales $5.59B, up 53% with Foot Locker ($3.85B DICK'S, $1.74B Foot Locker); DICK'S comps +4.9%, Foot Locker proforma comps −3.6%; non-GAAP EPS $3.53 vs $4.38 a year ago; gross margin 34.8% vs 37.1% (SEC 8-K). Missed estimates and fell the most on record (CNBC).",
 guide="Full fiscal 2026 (to Jan 2027), cut Aug 25: net sales $21.9–22.2B; non-GAAP EPS $11.00–12.00; DICK'S comps +2.5% to +4.0%; Foot Locker comps −2% to 0% with a $40–80M operating loss (SEC 8-K, Seeking Alpha). Q3 results come before the open Tue Nov 24 (company).",
 capex="Fiscal 2026 (Feb 2026–Jan 2027): $743M gross in the first half vs $526M a year ago (SEC 10-Q); guided about $1.6B gross / $1.4B net for the year ($1.2B DICK'S, $0.4B Foot Locker) (SEC 8-K). Mostly new House of Sport stores and Foot Locker remodels.",
 partners=["Foot Locker: closing unproductive stores (67 so far; up to $750M of charges planned)", "Nike and other athletic brands: its key suppliers", "$1.25 quarterly dividend"],
 catalysts=["⚠️ Reports Q3 TODAY, Tue Nov 24, before the open (call 5:00 AM PT)", "Added to your 15–50% Dip Nov 24, about 44% below its June high", "Holiday spending and Foot Locker turnaround progress"],
 macro="US consumer spending, the athletic footwear cycle (Nike), promotions, and tariffs on imported apparel and shoes.",
 risks="Foot Locker losses and store closures; a promotional holiday season; another guidance cut in the Q3 report.",
 src=[("SEC 8-K · Q2 fiscal 2026 results", SEC_DKS), ("CNBC · Dick's Q2 2026 earnings", "https://www.cnbc.com/2026/08/25/dicks-sporting-goods-dks-earnings-q2-2026.html"),
      ("CNBC · worst day ever; Cramer's take", "https://www.cnbc.com/2026/08/25/dicks-sporting-goods-worst-day-ever-jim-cramer-advice.html"),
      ("Seeking Alpha · $11–12 EPS and Foot Locker loss outlook", SA + "4636775-dicks-outlines-11-12-fy2026-eps-amid-promotional-pressure-and-a-40m-80m-foot-locker-operating")])
S["DKS"]["profile"] = "Dick's Sporting Goods (Pittsburgh) is the largest US sporting-goods retailer, with DICK'S stores, the large-format House of Sport, Golf Galaxy and a big online business. In September 2025 it bought Foot Locker, the global sneaker chain, which it is restructuring by closing weak stores."

S["ASX"] = dict(
 name="ASE Technology", what="World's largest outsourced chip packaging and testing company (Taiwan); ramping AI advanced packaging and testing.",
 results="Q3 2026 (reported Oct 29): revenue NT$244.2B (about US$7.64B), up 45% y/y and 28% q/q; gross margin 22.1%, operating margin 13.6%; net income NT$27.0B (about US$845M); diluted EPS US$0.365 per ADS. Packaging and testing (ATM) revenue NT$151.5B, up 51%, with a 30.6% gross margin (SEC 6-K). US$ at the company's NT$31.96 rate.",
 guide="Q4 2026: revenue +6% to +8% q/q, gross margin 23–24%, operating margin 14.5–15.5%; ATM revenue +11–13% (SEC 6-K). Lifted its 2026 leading-edge advanced packaging (LEAP) revenue target to over US$4B and expects LEAP to roughly double in 2027 (Seeking Alpha).",
 capex="2026: equipment capex US$2.10B in Q3 ($991M packaging, $1,067M testing) after US$2.7B of machinery plus US$1.4B of buildings and facilities in the first half (company 6-Ks); the full-year plan was lifted to US$11.5B, 60% for LEAP, with more in 2027 (Seeking Alpha).",
 partners=["AI advanced packaging (CoWoS-type and its FoCoS) alongside TSMC for AI accelerators", "Testing for AI GPUs and ASICs", "SPIL and USI (electronics manufacturing) subsidiaries"],
 catalysts=["Added to your 15–50% Dip Nov 24", "Up 21.4% Mon Nov 23 with the AI rebound after falling 13.8% Fri Nov 20", "Monthly sales (about Dec 10); TSMC and Nvidia demand; next report late January (not set)"],
 macro="AI-chip demand, TSMC's capacity, the Taiwan dollar, export controls and cross-strait risk.",
 risks="Heavy capex and negative free cash flow funded partly by debt (Seeking Alpha); a slowdown in AI orders; Taiwan geopolitical risk.",
 src=[("SEC 6-K · Q3 2026 results", SEC_ASX), ("SEC 6-K · Q3 2026 presentation and Q4 outlook", SEC_ASXP),
      ("Seeking Alpha · Q4 outlook; 2026 LEAP target over $4B", SA + "4660020-ase-technology-expects-q4-revenue-growth-of-6-percent-to-8-percent-qoq-as-it-lifts-2026-leap")])
S["ASX"]["profile"] = "ASE Technology Holding (Kaohsiung, Taiwan; NYSE ADRs) is the world's largest outsourced semiconductor assembly and test (OSAT) company, packaging and testing chips for Nvidia's suppliers, Apple, Qualcomm and others. Its growth engine is leading-edge advanced packaging for AI accelerators; it also builds electronics modules through USI."

S["SMCI"] = dict(
 name="Super Micro Computer", what="Builds AI servers and full liquid-cooled racks on Nvidia (and AMD) GPUs; sells 'DCBBS' data-center building blocks.",
 results="Fiscal Q1 2027 (quarter to Sep 30, reported Nov 3): net sales $19.9B vs $5.0B a year ago and $11.1B in Q4; gross margin 12.7%; GAAP EPS $1.75, non-GAAP $1.81; operating cash flow −$434M; cash $6.9B vs $8.6B of bank debt and convertibles (company release). The stock rose 7% (Seeking Alpha).",
 guide="Fiscal Q2 (to Dec 31): net sales $19.5–21.5B, non-GAAP EPS $1.66–1.90. Fiscal 2027 (to Jun 2027): net sales $72–82B, raised from $65–72B (company release).",
 capex="Fiscal 2027 (Jul–Jun): $41.6M of property and equipment in Q1 vs $32.3M a year ago (company cash-flow statement); $47M including investments. Light: it spends on working capital (inventory) rather than plants.",
 partners=["Nvidia: Blackwell and next-gen GPU servers and racks", "AMD Instinct GPU servers", "Neoclouds and sovereign AI build-outs"],
 catalysts=["Added to your 15–50% Dip Nov 24 (about 51% below its June high)", "Up 13.3% Mon Nov 23 with Nvidia's Huang rally", "Next report early February (not set)"],
 macro="AI data-center spending, Nvidia's product cycle, financing for neoclouds, and server price competition (Dell, HPE).",
 risks="Thin 12–13% margins; cash burn and $8.6B of debt; past accounting and compliance issues; customer concentration.",
 src=[("Supermicro · fiscal Q1 2027 results (release)", "https://www.supermicro.com/en/pressreleases/supermicro-announces-first-quarter-fiscal-year-2027-financial-results"),
      ("SEC 8-K · Oct 20 preliminary Q1 update", SEC_SMCI), ("Seeking Alpha · climbs after Q1 results and outlook", SA + "4664035-supermicro-climbs-after-q1-results-and-outlook-show-successful-ai-strategy")])
S["SMCI"]["profile"] = "Super Micro Computer (San Jose) designs and builds servers, storage and complete liquid-cooled AI racks, mostly around Nvidia GPUs, and sells them to neoclouds, hyperscalers and enterprises. Its edge is speed to market and rack-scale 'building block' designs; its weakness is thin margins and heavy working-capital needs."

S["P"] = dict(
 name="Everpure", what="All-flash enterprise storage and data management (formerly Pure Storage; ticker P since April 2026).",
 results="Fiscal Q3 2027 (quarter to Nov 1, reported Nov 18): revenue $1.46B, up 51%; product revenue $948M, up 77%; subscription ARR $2.2B, up 20%; RPO $4.2B, up 44%; non-GAAP gross margin 69.2%, operating margin 23.6%; non-GAAP EPS $0.86 vs $0.58; free cash flow $265M (company release). Beat the top of its guidance.",
 guide="Q4: revenue $1.50–1.52B (+42–43%), non-GAAP operating income $350–360M. Fiscal 2027 raised to revenue $5.20–5.21B (+42%) and operating income $1.08–1.09B, the third raise this year (company release).",
 capex="Fiscal 2027 (Feb–Oct 2026): $347.6M of property and equipment in the first three quarters vs $197.8M a year ago, including $177.9M in Q3 (company cash-flow statement).",
 partners=["Hyperscalers: design wins with two top-five hyperscalers for its DirectFlash technology", "AI storage: FlashBlade//EXA led MLPerf Storage v3.0 checkpointing results", "Joined the S&P 500 in September"],
 catalysts=["Added to your 15–50% Dip Nov 24 (about 36% below its October high)", "UBS tech conference Dec 1; Wells Fargo Dec 8; Barclays Dec 10 (company)", "Next report late February (not set)"],
 macro="Enterprise IT and AI storage spending, NAND flash prices (a cost for it), and hyperscaler capex.",
 risks="Rising NAND costs squeeze margins; hyperscaler deals are lumpy; stock fell after the report despite the beat.",
 src=[("Everpure · Q3 FY27 results (release)", EP_), ("Seeking Alpha · jumps as Wedbush praises earnings", SA + "4674663-everpure-jumps-as-wedbush-praises-strong-earnings-earnings"),
      ("CNBC · biggest movers Nov 18", "https://www.cnbc.com/2026/11/18/stocks-moving-the-most-today-live-updates.html")])
S["P"]["profile"] = "Everpure (Santa Clara; renamed from Pure Storage in March 2026, ticker P since April) sells all-flash storage arrays and software (FlashArray, FlashBlade, Portworx) to enterprises, mostly on subscription (Evergreen). It is now winning hyperscaler data centers with its DirectFlash technology and pitching itself as an AI data platform."

# NVDA / BE descriptions for the new Top 10
S["NVDA"]["catalysts"] = ["Board reinstated Jensen Huang as CEO Mon Nov 23: up as much as 35% intraday, its biggest intraday jump since 2000 (Bloomberg, CNBC); closed +31.5%",
                          "#3 of your new Top 10 Nov 24; you rebuilt the lists around its close ecosystem (memory, optics, servers, Korea/Taiwan)",
                          "Reported FQ3 Nov 17: revenue $115.84B vs $109.1B expected; Q4 guide $130B (CNBC)",
                          "GTC DC from Nov 30; next report late February (date not set)"]
S["BE"]["catalysts"] = ["#10 of your Top 10 Nov 24"] + S["BE"]["catalysts"][1:4]

# Nov 23 session facts (Monday close scan; his outlets)
S["NVDA"]["catalysts"] = ["Board reinstated Jensen Huang as CEO Mon Nov 23 after input from senior US government levels; closed +31.5% at $165.05, the biggest one-day market-value gain ever, about $1T (Seeking Alpha)",
                          "Upgrades Nov 23: Melius Buy $220, Bernstein Outperform $200 (CNBC), StoneX Buy $270, Oppenheimer Outperform",
                          "Still open: House interview Dec 1 and public Senate Banking testimony Dec 3 (Bloomberg); US to blacklist Megaspeed (NYTimes); SEC probe",
                          "#3 of your new Top 10 Nov 24; GTC DC from Nov 30; next report late February (not set)"]
S["NVDA"]["src"] = [("Seeking Alpha · Nvidia surges 30%+, adds $1T as Huang returns", SA + "4675565-nvidia-reinstates-jensen-huang-as-ceo"),
                    ("CNBC · analysts upgrade after Huang's reinstatement", "https://www.cnbc.com/2026/11/23/nvidia-has-reinstated-ceo-jensen-huang-analysts-upgraded-the-stock.html"),
                    ("Bloomberg · Huang to testify publicly before senators", "https://www.bloomberg.com/news/articles/2026-11-23/jensen-huang-will-testify-publicly-before-us-senators-next-week")] + S["NVDA"]["src"][2:4]
S["HPE"]["catalysts"] = ["Reported FQ4 after the close Mon Nov 23: EPS $1.43 (beat by $0.14), revenue $14.55B; FQ1 guide revenue $14.0–14.6B and EPS $1.30–1.40 vs consensus $12.8B / $1.08 (Bloomberg)", "Fell 2.7% after hours after a 17.4% gain Monday", "#6 of your new Top 10 Nov 24; Dell reports Tue Nov 24 after the close (read-through)"]
S["HPE"]["src"] = [("Bloomberg · HPE forecast falls short of most optimistic estimates", "https://www.bloomberg.com/news/articles/2026-11-23/hpe-gives-forecast-that-falls-short-of-most-optimistic-estimates")] + S["HPE"]["src"][:3]
S["SKHY"]["catalysts"] = ["Closed +20.0% Mon Nov 23: The Information reported SoftBank's Masayoshi Son explored financing a ~$1T buyout; SoftBank says it is no longer under consideration (Seeking Alpha)", "#9 of your new Top 10 Nov 24"] + S["SKHY"]["catalysts"][1:3]
S["SKHY"]["src"] = [("Seeking Alpha · SoftBank explored $1T SK hynix buyout", SA + "4675637-softbanks-masayoshi-explored-1t-buyout-of-sk-hynix---the-information")] + S["SKHY"]["src"][:3]
S["AMZN"]["catalysts"] = ["Agreed Nov 23 to buy Decart's chip-optimization software and hire its founders; Bloomberg reports $7.5B (CNBC, Bloomberg)", "#1 of your new Top 10 Nov 24"] + S["AMZN"]["catalysts"][:2]
S["AMZN"]["src"] = [("CNBC · Amazon to acquire Decart's chip software", "https://www.cnbc.com/2026/11/23/amazon-decarts-ai-acquisition.html")] + S["AMZN"]["src"][:3]
S["SPCX"]["catalysts"] = ["Jefferies initiated at Buy with a $210 target Nov 23 (CNBC)", "#2 of your new Top 10 Nov 24"] + S["SPCX"]["catalysts"][:2]
S["SPCX"]["src"] = [("CNBC · Jefferies: SpaceX can rally 60%+", "https://www.cnbc.com/2026/11/23/spacex-jefferies-buy-price-target.html")] + S["SPCX"]["src"][:3]
S["ARM"]["catalysts"] = ["CEO Rene Haas extended his contract through 2033 after being approached about the Nvidia CEO job (Bloomberg, Nov 23); closed +16.1%", "Moved up to the 2026 Portfolio (#5) Nov 24"] + S["ARM"]["catalysts"][:2]
S["ARM"]["src"] = [("Bloomberg · Arm CEO extends contract through 2033", "https://www.bloomberg.com/news/articles/2026-11-23/arm-ceo-extends-contract-through-2033-after-nvidia-approach")] + S["ARM"]["src"][:3]
S["INTC"]["catalysts"] = ["Goldman: hedge funds are buying Intel (Seeking Alpha, Nov 23); closed +16.3%", "Moved up to #8 of your new Top 10 Nov 24"] + S["INTC"]["catalysts"][:2]
S["INTC"]["src"] = [("Seeking Alpha · Intel, Meta among AI stocks hedge funds are buying", SA + "4675807-intel-meta-among-ai-stocks-hedge-funds-are-buying-goldman")] + S["INTC"]["src"][:3]

# Nov 24 list positions: replace stale list-move notes with where each name sits now
_POS = {"NBIS": "Moved up to #7 of your new Top 10 Nov 24", "AMAT": "Moved from the Top 5 to the 2026 Portfolio (#6) Nov 24",
        "AVGO": "Moved from the Top 5 to the 2026 Portfolio (#9) Nov 24", "LYTE": "Moved up to #4 of your new Top 10 Nov 24",
        "DRAM": "Moved up to #5 of your new Top 10 Nov 24",
        "VRT": "Moved up to the 2026 Portfolio (#2) Nov 24", "SNDK": "Moved up to the 2026 Portfolio (#13) Nov 24"}
_STALE = ("Top 5", "Moved up to your 2026 Portfolio", "Added to the top of your 15–50% Dip", "Moved to #", "Moved up to your Top")
for _t, _note in _POS.items():
    _c = [x for x in S[_t]["catalysts"] if not any(k in x for k in _STALE)]
    _keep = [x for x in S[_t]["catalysts"] if "split took effect" in x]  # SanDisk's split explanation stays, without the old list note
    _keep = ["Its 8-for-1 split took effect Nov 20: the price fell from ~$755 to ~$80 on the split, not a crash (Barron's)"] if _keep else []
    S[_t]["catalysts"] = [_note] + _keep + _c
S["BE"]["catalysts"] = [x for x in S["BE"]["catalysts"] if "Top 5" not in x]


# ---------------- NOV 24 FINAL LISTS (his "final decision"): one list-position note per name, computed against his Nov 23 lists ----------------
import re as _re
_NOV23 = {"Top 5": "AMZN AVGO SKHY AMAT NVDA".split(),
          "2026 Portfolio": "BE LRCX TER CSCO MRVL SPCX GOOGL KLAC COHR ANET HPE NBIS CRDO APH LYTE DRAM NCLD BAC WMT C TGT".split(),
          "15–50% Dip": "SNDK ARM VRT DELL VICR VST ORCL INTC QCOM HOOD NOW DDOG ALAB IONQ CRWV CBRS GLW FTNT DOCN AKAM COIN MSTR CRCL IREN BABA STZ".split()}
_OLDLIST = {t: lab for lab, ns in _NOV23.items() for t in ns}
_LISTNOTE = _re.compile(r"your (?:new )?Top 10|of your Top 10|Top 10 Nov 24|your Top 5|the Top 5|Top 5 \(|2026 Portfolio(?: \(#\d+\))? Nov 2\d|15–50% Dip(?: list)? Nov 2\d|Added to (?:the top of )?your|Added back to your|^Moved (?:up|down|from|to)|^#\d+ of your")
for _key, _lab, _names in LISTS:
    for _i, _t in enumerate(_names, 1):
        _c = [x for x in S[_t].get("catalysts", []) if not _LISTNOTE.search(x)]
        _old = _OLDLIST.get(_t)
        _here = f"your {_lab} (#{_i} of {len(_names)})"
        if _old is None:
            _note = f"New on your lists Nov 24: {_here}"
        elif _old == _lab:
            _note = None
        elif _old == "Top 5" and _lab == "Top 10":
            _note = f"#{_i} of your Top 10 (your Top 5 became a Top 10 Nov 24)"
        else:
            _note = f"Moved from the {_old} to {_here} in your final Nov 24 lists"
        S[_t]["catalysts"] = ([_note] if _note else []) + _c


# ---------------- DECEMBER EDITION (built Sun Nov 29 on Friday Nov 27's official closes; news from the week's scans, his outlets) ----------------
def _news(t, items, srcs=()):
    """Put this week's dated catalysts first (keeping the list-position note at the very top) and add their sources."""
    cats = S[t].get("catalysts", [])
    head = [c for c in cats if c.startswith(("New on your lists", "Moved from the", "#")) and "Nov 24" in c]
    rest = [c for c in cats if c not in head]
    S[t]["catalysts"] = head + list(items) + rest[: max(0, 4 - len(items))]
    if srcs:
        S[t]["src"] = list(srcs) + [s for s in S[t].get("src", []) if s not in srcs][: max(0, 4 - len(srcs))]

BB = "https://www.bloomberg.com/news/articles/"
_news("AMZN", ["Black Friday: Thanksgiving online spending $7.1B, +10.4% y/y, above Adobe's forecast (CNBC); AMZN +4.0% Nov 27, leading the Dow (MarketWatch)",
               "Agreed Nov 23 to buy Decart's chip-optimization tech for about $7.5B (Bloomberg); Amazon Autos launches in the UK in early 2027 (WSJ)",
               "Cyber Monday Nov 30 and AWS re:Invent (Nov 30–Dec 4); workers planned strikes Black Friday and Cyber Monday (CNBC)"],
      [("MarketWatch · Amazon leads the Dow's rally", "https://www.marketwatch.com/data-news/amazon-com-inc-caterpillar-share-gains-lead-dow-s-538-point-rally-36dfd9c0-91bd8b12ea19")])
_news("NVDA", ["S&P put Nvidia's AA rating on CreditWatch Negative over governance and key-person risk (Seeking Alpha, Nov 25)",
               "Halted AI-server shipments to Malaysia, Singapore, Thailand and Indonesia under a new US license rule (FT, The National); a GB300 Blackwell rack turned up at a Shanghai site tied to Alice Huang (Bloomberg, Nov 27)",
               "Huang: closed-door House interview Tue Dec 1; public Senate Banking testimony Thu Dec 3, the GTC Washington day (Bloomberg, CNBC)"],
      [("Bloomberg · Blackwell tech at China site tied to Alice Huang", BB + "2026-11-27/nvidia-blackwell-chips-turn-up-at-china-site-tied-to-alice-huang"),
       ("Seeking Alpha · S&P CreditWatch Negative", SA + "4676682-nvidias-aa-credit-rating-placed-on-credit-watch-negative-by-sp-global")])
_news("SPCX", ["FCC authorized up to 1 million 'Starmind' orbital data-center satellites, the first such approval (Bloomberg, Nov 25); Barron's: impossible for rivals to copy",
               "+4.8% Nov 27 after Musk pledged an annual SpaceX share donation to US children (CNBC); Bloomberg says Anterix 900 MHz spectrum could be next",
               "Next report Jan 19 (Nasdaq)"],
      [("Bloomberg · SpaceX wins approval to launch space data centers", BB + "2026-11-25/spacex-receives-government-approval-to-launch-space-data-centers")])
_news("SKHY", ["Raised and accelerated share buybacks after the skid; ADR +7.5% Nov 27 (Seeking Alpha)",
               "Fell 11% in Seoul Nov 25 as the Huang boost faded (Bloomberg); Huawei teased a next-gen HBM rival and Nvidia is testing Kioxia memory racks (Bloomberg, Nikkei Asia)"],
      [("Seeking Alpha · SK hynix increases buybacks", SA + "4677052-sk-hynix-increases-buybacks-following-recent-share-skid-report")])
_news("ASX", ["Seeking Alpha upgrade: 'Back In The Buy Zone' (Nov 27); +6.3% that day as China's chip index posted a record gain (CNBC)",
               "Trump leads the TSMC Arizona groundbreaking Fri Dec 4 (Bloomberg); chips exempt from the proposed Section 301 tariffs (Barron's)"],
      [("Seeking Alpha · ASE back in the buy zone", "https://seekingalpha.com/article/4972451-ase-technology-back-in-buy-zone")])
_news("LYTE", ["+14.6% Nov 27 as optics led the AI rebound: Coherent +14%, Astera +9% (Seeking Alpha, CNBC)",
               "Wedbush: Applied Optoelectronics' hyperscaler deals show strong optical demand (Seeking Alpha, Nov 25); Marvell (Lumentum's buyer) reports Dec 1"],
      [("Seeking Alpha · AAOI hyperscaler deals show strong demand: Wedbush", SA + "4676535-applied-optoelectronics-deals-with-hyperscalers-indicative-of-strong-demand-wedbush")])
_news("HPE", ["Read-through from Dell (Nov 24): revenue +103% to $54.94B, record $132B AI backlog, FY guidance raised again (Bloomberg); HP Inc. beat (MarketWatch)",
               "Piper Sandler cut its target to $54 from $70 after the margin warning (Seeking Alpha); Nvidia's Southeast Asia shipment pause names server OEMs (Seeking Alpha)"],
      [("Bloomberg · Dell raises annual sales forecast again", BB + "2026-11-24/dell-ups-annual-sales-forecast-again-on-rising-ai-server-demand")])
_news("DRAM", ["+7.9% Nov 27 with SanDisk +16% and SK hynix +7.5%, despite GF Securities cutting its 2027 DRAM price forecast (Seeking Alpha)",
               "Barron's: memory 'will bear the brunt' of the AI pain (Nov 25); Nvidia testing Kioxia racks as an alternative to Korean memory (Nikkei Asia)"],
      [("Barron's · memory plays bear the brunt", "https://www.barrons.com/articles/micron-stock-memory-ai-pain-2d9a14da")])
_news("EWY", ["Bank of Korea hiked 25 bp to 3.25% but raised growth forecasts to 3.9%/4.1% for 2026/27 (CNBC, Nov 26); Kospi +4.3% Nov 27 (CNBC)",
               "Korea is on the USTR's proposed 15% Section 301 list (Seeking Alpha); Korea's November export data Dec 1"],
      [("CNBC · BoK hikes, raises growth forecast", "https://www.cnbc.com/2026/11/26/bok-rate-decision-korea-gdp-inflation.html")])
_news("INTC", ["+5.4% Nov 27 with the chip rebound; Goldman: hedge funds are buying Intel (Seeking Alpha)", "First external 18A foundry customer signed Nov 18 remains the thesis"])
_news("EWT", ["USTR proposed 15% tariffs on Taiwan (chips exempt per Barron's); Taiex fell as much as 8.6% Nov 25 (Bloomberg) before China's record chip rally Nov 27 (CNBC)",
               "TSMC Arizona groundbreaking with Trump Fri Dec 4 (Bloomberg)"],
      [("Bloomberg · Trump to lead TSMC Arizona groundbreaking", BB + "2026-11-25/trump-to-lead-tsmc-groundbreaking-in-arizona-after-nvidia-gambit")])
_news("NBIS", ["Fell with neocloud credit worries Nov 24–25 (CoreWeave CDS at records, Seeking Alpha); +5.3% Nov 27", "Chip sellers told neoclouds they won't supply Nvidia GPUs if capacity is loaned to Chinese firms (CNBC, Seeking Alpha)"])
_news("BE", ["Two Seeking Alpha downgrades Nov 25 ('Life After The AI Bust', project delays); +6.6% Nov 27 with the rebound",
              "Barron's (Nov 23): power is where the AI rally 'looks real'"],
      [("Seeking Alpha · Bloom: Life After The AI Bust", "https://seekingalpha.com/article/4971753-bloom-energy-stock-life-after-the-ai-bust-rating-downgrade")])
_news("VRT", ["Texas resumed data-center permitting (FT, Nov 26); AI-power names swung with the AI trade all week", "Dell's record AI backlog supports data-center build-outs (Bloomberg)"])
_news("APH", ["+2.8% Nov 27; Dell's record $132B AI backlog is a read-through for rack interconnect (Bloomberg)"])
_news("CSCO", ["Cisco and OpenAI launched 'Shirudo' to protect running Linux systems during patching (WSJ, Nov 23); +3.0% Nov 27"])
_news("ARM", ["CEO Rene Haas extended through 2033 and becomes SoftBank vice chairman Dec 1 (CNBC, Bloomberg); +6.2% Nov 27"])
_news("AMAT", ["The US is pushing tighter ASML China curbs and the Netherlands will fight them (Bloomberg, Nov 26): export-control overhang for toolmakers", "+3.5% Nov 27 with chips"])
_news("ANET", ["+6.6% Nov 27 with networking/optics; Marvell and Credo report Dec 1 (read-through)"])
_news("LRCX", ["Fell 5.7% Nov 25 on AI-capex fears (Seeking Alpha); a Seeking Alpha writer upgraded it to Buy ('price has caught down the story')", "Proposed US curbs on ASML China sales are an overhang for equipment (Bloomberg)"])
_news("AVGO", ["Kuo report: Google trimming 2027 TPU orders and shifting some to MediaTek; fell 12% Nov 20 (Seeking Alpha); +3.8% Nov 27", "Reports Wed Dec 9 after the close, the FOMC day"])
_news("MRVL", ["⚠️ Reports Tue Dec 1 after the close: the Lumentum deal and custom-silicon pipeline are the focus (Seeking Alpha preview)",
               "Susquehanna cut its target to $225 from $300 but kept Positive (Seeking Alpha, Nov 23); +7.3% Nov 27"],
      [("Seeking Alpha · Marvell's most important call (preview)", "https://seekingalpha.com/article/4972309-marvells-most-important-earnings-call-has-nothing-to-do-with-earnings")])
_news("KLAC", ["Held up best of the equipment group Nov 25 (+0.4%) and rose 5.0% Nov 27; ASML export-curb debate is the overhang (Bloomberg)"])
_news("CRDO", ["⚠️ Reports Tue Dec 1 after the close; ran up 8.2% Nov 27 with Astera Labs +9% (Seeking Alpha)", "Recovered from −10% intraday Nov 25 to close green (Seeking Alpha)"])
_news("SNDK", ["S&P 500's top stock Nov 27, +16% (Barron's); Seeking Alpha upgraded to Hold ('sell call played out')", "A Seeking Alpha analyst downgraded it Nov 25 on a NAND-cycle-peak view; GF Securities cut its 2027 DRAM price forecast"],
      [("Barron's · Sandisk led Friday's gains", "https://www.barrons.com/articles/u-s-indexes-moved-upward-friday-sandisk-led-increases-bd5a0755")])
_news("TER", ["+5.1% Nov 27 with chip test and equipment; Advantest fell 12.9% in Tokyo Nov 25 on AI-capex fears (CNBC)"])
_news("COHR", ["+14.1% Nov 27 as optics led the AI rebound (CNBC); Lumentum rose more than 8% pre-market", "Marvell (Lumentum's buyer) and Credo report Dec 1"])
_news("DKS", ["Q3 (Nov 24): adjusted EPS $1.94 vs $1.40 expected, revenue $5.13B, comps +1.8%; FY adjusted EPS guide raised to $11.45–12.30 on a Foot Locker turnaround (WSJ, Barron's)",
              "Rose 14.8% on the report and kept climbing into Black Friday; Thanksgiving online spending +10.4% (CNBC)"],
      [("Bloomberg · Dick's surges after Foot Locker rebound", BB + "2026-11-24/dick-s-surges-after-foot-locker-unit-shows-signs-of-turnaround"),
       ("WSJ · Dick's raises profit outlook", "https://www.wsj.com/business/retail/dicks-sporting-goods-raises-profit-outlook-on-core-business-strength-067edf91")])
S["DKS"]["results"] = "Q3 fiscal 2026 (quarter to Oct 31, reported Nov 24): adjusted EPS $1.94 vs $1.40 expected; revenue $5.13B, beating by about $50M; comparable sales +1.8%, about double estimates, with the Foot Locker business improving (WSJ, Barron's). Declared a $1.25 quarterly dividend (Bloomberg). Prior quarter: Q2 non-GAAP EPS $3.53 (SEC 8-K)."
S["DKS"]["guide"] = "Raised full-year fiscal 2026 adjusted EPS guidance to $11.45–12.30 (from $11.00–12.00) on core-business strength and a Foot Locker turnaround (WSJ). Next report about early March (not set)."
_news("DOCN", ["Fell with neocloud credit worries Nov 24–25 (Bloomberg, Seeking Alpha); +2.5% Nov 27"])
_news("ORCL", ["Oracle's CDS hit records and its bonds yield about 9% on data-center debt worries (Seeking Alpha, Barron's)", "Reiterated its OpenAI build is fully funded (Seeking Alpha, Nov 23); reports Mon Dec 14 (Nasdaq)"],
      [("Barron's · Oracle bonds yield 9%", "https://www.barrons.com/articles/oracle-bonds-yield-stock-ai-data-center-496f7d6b")])
_news("VICR", ["Swung with AI-power names: +13.6% Nov 23, −11.6% Nov 24, +4.6% Nov 27"])
_news("NCLD", ["CoreWeave's banks are selling a $4.5B Meta-backed loan at about 7–7.5% vs about 18% on its 2031 bonds (Bloomberg, Seeking Alpha)", "Neocloud credit stress: CoreWeave CDS at records (Seeking Alpha)"])
_news("CRWV", ["Banks to sell a $4.5B Meta-tied loan (Bloomberg, Nov 25); CDS at a record ~1,314 bp (Seeking Alpha)", "Chip sellers won't supply Nvidia GPUs to neoclouds lending capacity to Chinese firms (CNBC, Seeking Alpha)"],
      [("Bloomberg · CoreWeave's banks to sell $4.5B Meta-tied loan", BB + "2026-11-25/coreweave-s-banks-to-sell-4-5-billion-meta-tied-loan-next-week")])
_news("VST", ["Texas resumed data-center permitting before Democrats take over (FT, Nov 26)", "Held up better than AI names in the Nov 24–25 selloff (−2.5%, +0.5%)"])
_news("QCOM", ["+6.3% Nov 27 as China's chip index posted a record gain (CNBC); rose 2.2% in the Nov 25 selloff"])
_news("HOOD", ["Crypto and retail swung with bitcoin, which tested $58K Nov 25 before recovering to about $59.8K (Seeking Alpha, Bloomberg)"])
_news("SMCI", ["Named (with Dell) as telling Southeast Asian customers Nvidia won't authorize their orders (The National, FT)", "Dell's record $132B AI backlog confirms AI-server demand (Bloomberg); WSJ on an Nvidia executive's link to a former Super Micro executive"])
_news("NOW", ["Workday fell 7% on a free-cash-flow miss Nov 25 (CNBC); Salesforce and Snowflake report Dec 2 (read-through)"])
_news("DDOG", ["Workday's miss weighed on software Nov 25 (CNBC); Snowflake reports Dec 2 (read-through)"])
_news("P", ["Swung with memory and storage: −8.7% Nov 24, +7.2% Nov 27 (Seeking Alpha); Nvidia testing Kioxia storage racks (Nikkei Asia)", "UBS tech conference Dec 1 (company)"])
_news("IONQ", ["+5.1% Nov 25 and +6.1% Nov 27, outperforming in the rebound"])
_news("CBRS", ["Swung with AI chips: −9.9% Nov 24, +5.1% Nov 27; Anthropic fell back below its $83 IPO price (CNBC)"])
_news("GLW", ["Fell as much as 5% Nov 25 with optics (CNBC), then +4.8% Nov 27; Wedbush sees strong optical demand (Seeking Alpha)"])
_news("AKAM", ["CrowdStrike's $44B all-stock Zscaler deal re-rated security names (WSJ, Seeking Alpha); Zscaler reports Dec 2"])
_news("IREN", ["Neocloud credit stress and bitcoin ETF outflows near $5B in November (Bloomberg); +5.9% Nov 27"])
_news("BABA", ["US blacklisted an Alibaba unit in the Megaspeed crackdown (Bloomberg); lenders halted China data-center loans after chip curbs (Bloomberg)",
               "Beijing pledged market support; China's chip index posted a record gain and BABA +4.0% Nov 27 (CNBC)"],
      [("Bloomberg · US blacklists Alibaba-owned company", BB + "2026-11-24/us-blacklists-alibaba-owned-company-in-setback-to-ai-ambitions")])
_news("COIN", ["Wedbush initiated fintech coverage; COIN +3.2% Nov 27 (CNBC)", "Bitcoin ETFs headed for their worst month, outflows near $5B (Bloomberg)"])
_news("MSTR", ["Enterprise value fell below its bitcoin holdings (Bloomberg, Nov 23); bought 457 BTC and expanded buyback capacity to $4B (Seeking Alpha)"])
_news("CRCL", ["Moved with bitcoin and crypto sentiment; bitcoin ETFs on track for their worst month (Bloomberg)"])


# ---------------- DEC 1 UPDATE (rebuilt Mon Nov 30 evening on Monday's official closes; news from the Nov 30 scans, his outlets) ----------------
_news("AMZN", ["Nov 30: AWS added AI word-processor and spreadsheet apps to its Quick suite to take on Microsoft and Google (MarketWatch, CNBC); Bloomberg says Amazon is building a business selling its Trainium AI chips to outside customers, against Nvidia",
               "Adobe: record $13.1B Black Friday online spend, +11% y/y; Cyber Monday forecast above $15B (CNBC); AMZN +1.8% to $258.74, 8.9% off its high",
               "AWS re:Invent through Dec 4: CEO Matt Garman's keynote Tue Dec 1, 8:30 AM PT"],
      [("Bloomberg · Amazon's AI chip ambitions vs Nvidia", "https://www.bloomberg.com/news/features/2026-11-29/amazon-s-ai-chip-ambitions-set-it-on-a-course-to-compete-with-nvidia"),
       ("MarketWatch · Amazon unveils AI-native productivity tools", "https://www.marketwatch.com/story/amazon-unveils-new-ai-native-productivity-tools-for-work-64956a17")])
_news("NVDA", ["Nov 30: named a chief compliance officer and made its chip-tracking software mandatory for non-US neoclouds (NYTimes, FT); Reuters flagged governance concerns because the new compliance chief reports to Huang",
               "After the bell Nov 30, WSJ reported Nvidia told partners to pause shipments to Southeast Asia (NVDA −0.6% after hours); the US issued a business advisory on China risk (Bloomberg)",
               "Morgan Stanley swapped its top chip pick from Nvidia to Broadcom (MarketWatch); Huang: GTC Washington keynote Tue Dec 1 (11:00 AM PT) and closed-door House interview; Senate Banking hearing requested Thu Dec 3"],
      [("Bloomberg · US business advisory on China", BB + "2026-11-30/us-warns-on-rising-china-risks-as-new-rules-target-supply-c")])
_news("SPCX", ["WSJ (Nov 29): SpaceX and Tesla are closing in on an all-stock merger (about $3T combined), possibly by year-end or early 2027; prediction-market odds of a deal before Jan 1 rose to 55% (Seeking Alpha); Jefferies reiterated Buy (CNBC)",
               "Nov 30: SpaceX was cut from the Golden Dome space missile-defense interceptor contest (Bloomberg); a report says it will use Bloom fuel cells at a large Texas data center (Seeking Alpha)",
               "Next report Jan 19 (Nasdaq)"],
      [("Bloomberg · SpaceX cut from Golden Dome contest", BB + "2026-11-30/spacex-other-firms-cut-from-golden-dome-space-missile-defen"),
       ("MarketWatch · A SpaceX–Tesla merger and Musk's control", "https://www.marketwatch.com/story/a-spacex-tesla-merger-would-finally-give-musk-the-control-he-seeks-596cffa6")])
_news("SKHY", ["Nov 30: +8.8% in Seoul after doubling its daily buyback orders to 700,000 shares and as Korea called in pledged capital for its market-stabilization fund, which may double (Bloomberg, WSJ); ADR +6.7% to $127.46",
               "Micron +6% in New York (CNBC); risk: Barron's flags a Chinese rival coming for the US memory market"],
      [("Bloomberg · Korean stocks climb as rescue fund to expand", BB + "2026-11-30/south-korean-stocks-climb-on-potential-doubling-of-rescue-f")])
_news("ASX", ["Nov 30: +6.2% with no company news as TSMC rose 5.05% in Taipei (CNBC); Nvidia substrate supplier Ibiden is committing $12.5B to AI-chip substrate capacity (Nikkei Asia)",
               "Risk: the US warned of a 'significant deterioration' in China's investment climate (Bloomberg)"])
_news("LYTE", ["Nov 30: +6.8% with the optics group (Coherent +8.4%); the test is Tue Dec 1 after the close: Marvell (buyer of top holding Lumentum) and Credo report (Seeking Alpha)",
               "MarketWatch frames copper vs optics as a multibillion-dollar battleground where Marvell and Credo made different bets"])
_news("HPE", ["Nov 30: +4.4%; Barron's says its server refresh is lifting the stock as AI worries move to the back burner",
               "HPE Discover Barcelona Dec 2–3; watch item: WSJ's report of an Nvidia shipment pause to Southeast Asia"],
      [("Barron's · HPE's server refresh gives its stock a boost", "https://www.barrons.com/articles/hewlett-packard-enterprise-server-refresh-stock-ai-7b617f7f")])
_news("DRAM", ["Nov 30: +8.9%, the best day on your Top 10: SK hynix +8.8% and Samsung +5% in Seoul, Micron about +6% (CNBC, WSJ); CNBC 'Final Trades' pick",
               "Still 49% below its high; Barron's flags a new rival for the US memory market, and Morgan Stanley favors compute over memory"])
_news("EWY", ["Nov 30: Kospi +6.21% to 5,221 as Seoul called in pledged capital to its 10.76T-won ($8B) stabilization fund, which may double (WSJ, Bloomberg); EWY +6.5% to $144.75",
               "Bloomberg's caution: the Kospi's 116% run turned into a bust with few parallels (Nov 29); Korea's November exports Dec 1"],
      [("WSJ · Korean stocks surge after capital call", "https://www.wsj.com/finance/stocks/south-korea-initiates-multibillion-dollar-capital-call-to-stabilize-markets-afda5f4b")])
_news("INTC", ["Nov 30: +3.1% with the chip rally but lagging the AI names; no company news from your outlets; still 58% below its high"])
_news("EWT", ["Nov 30: +4.9% as TSMC rose 5.05% in Taipei (CNBC); risk: the US business advisory on China (Bloomberg)"])
_news("NBIS", ["Nov 30: +6.6% with the neoclouds after CoreWeave's $4.3B Meta-tied loan (Bloomberg); Barron's: neoclouds still have debt hurdles to clear; a Seeking Alpha author downgraded it"],
      [("Barron's · CoreWeave and Nebius jump; hurdles remain", "https://www.barrons.com/articles/coreweave-stock-nebius-neoclouds-debt-nasdaq100-54c71818")])
_news("BE", ["Nov 30: +18.0% to $192.42, leading the market's gains (Barron's), after a four-week 18% slide; UBS reiterated Buy and sees it more than doubling (MarketWatch, Seeking Alpha)",
             "After the bell: a report says SpaceX will use Bloom fuel cells at a large Texas data center (Seeking Alpha)"],
      [("MarketWatch · Bloom could more than double: analyst", "https://www.marketwatch.com/story/bloom-energys-stock-could-more-than-double-from-here-this-analyst-says-ee638"),
       ("Seeking Alpha · Bloom spikes late on SpaceX report", SA + "4677522-bloom-energy-spikes-late-as-spacex-said-to-use-companys-systems-at-large")])
_news("AVGO", ["Nov 30: Morgan Stanley named Broadcom its top semiconductor pick in place of Nvidia, calling it defensive at under 12x FY28 earnings (MarketWatch, Barron's); Bernstein's Rasgon also called it attractive (CNBC); +3.8%",
               "Reports Wed Dec 9 after the close, the FOMC day"],
      [("MarketWatch · Morgan Stanley's new top chip pick", "https://www.marketwatch.com/story/this-chip-stock-is-morgan-stanleys-new-top-pick-after-nvidia-got-the-boot-05")])
_news("MRVL", ["Reports Tue Dec 1 after the close (call 1:30 PM PT): consensus about $1.10 EPS on $3.15B, the first report since the Lumentum deal (Seeking Alpha); +3.1% Nov 30 into the print"],
      [("Seeking Alpha · Marvell Q3 preview", SA + "4677475-marvell-q3-preview-what-to-expect")])
_news("CRDO", ["Reports Tue Dec 1 after the close (call 2:00 PM PT): Seeking Alpha's preview cites strong estimates but valuation concerns; +4.2% Nov 30 into the print"],
      [("Seeking Alpha · Credo Q2 preview", SA + "4677423-credo-technology-q2-2027-earnings-preview")])
_news("SNDK", ["Nov 30: +5.2%; among Barron's AI winners on ChatGPT's birthday; a Seeking Alpha author upgraded it, calling the 50% drop disconnected from fundamentals; NetApp reports Tue after the close"])
_news("COHR", ["Nov 30: +8.4% leading optics into Tuesday's Marvell and Credo reports (WSJ, Seeking Alpha)"])
_news("CRWV", ["Nov 30: +8.6% as Morgan Stanley and MUFG began syndicating a six-year $4.3B loan backed by GPUs under its Meta contract, expected investment-grade and far cheaper than its bonds (Bloomberg, Seeking Alpha)",
               "CFO at the UBS conference Tue Dec 1, 8:35 AM PT; Barron's: neoclouds still have hurdles"],
      [("Bloomberg · CoreWeave's Meta-tied loan revives high-grade goals", BB + "2026-11-30/coreweave-kicks-off-sale-of-4-3-billion-chip-loan-tied-to-m")])
_news("DKS", ["Nov 30: −8.4% to $150.55 in a post-Black Friday brick-and-mortar selloff on weaker foot traffic for athletic brands (Bloomberg, CNBC); no company news"])
_news("QCOM", ["Nov 30: −4.8% to $170.73; no story from your outlets explains the drop, so verify before acting"])
_news("VICR", ["Nov 30: +5.5%, then about +10% after hours; no outlet story found, so verify before acting"])
_news("HOOD", ["Nov 30: WSJ reports Robinhood plans to launch weekend trading in stocks and ETFs in January; NYSE and Nasdaq move to 23-hour trading Dec 6 (CNBC)"],
      [("WSJ · Robinhood plans weekend trading", "https://www.wsj.com/finance/stocks/robinhood-plans-january-launch-of-weekend-trading-in-stocks-and-etfs-87b58e")])
_news("COIN", ["Nov 30: Jefferies upgraded it to Buy with a $151 target on its 'everything exchange' push (Seeking Alpha, CNBC), but it fell 2.9% as bitcoin hit a new 2026 low (MarketWatch)"],
      [("Seeking Alpha · Jefferies upgrades Coinbase", SA + "4677276-coinbase-upgraded-to-buy-at-jefferies-as-it-shifts-to-an-everything-exch")])
_news("IREN", ["Nov 30: +9.4% with the neoclouds on CoreWeave's loan (Bloomberg); a Seeking Alpha author upgraded it"])
_news("P", ["Nov 30: +4.6% with the memory rally; read-through: NetApp reports Tue after the close and Wedbush expects another beat and raise (Seeking Alpha)"])
_news("AKAM", ["Nov 30: +3.8% as cybersecurity rallied (Palo Alto +11%, CrowdStrike +8%); CrowdStrike reports Tue, Zscaler Wed after the close (Seeking Alpha)"])
_news("NOW", ["Nov 30: −2.3%; Salesforce and Snowflake report Wed Dec 2 after the close (read-through); WSJ interviewed CEO McDermott on AI productivity"])


# ---------------- DEC 2 LISTS (his words: "I took out companies that I missed the run and their contracts are too expensive now,
# that way I can focus on companies that have room for growth"). 41 names. Added CLS; removed BE, TER, COHR, ANET, SMCI, P, IREN, MSTR, EWY. ----------------
SEC_CLS = "https://www.sec.gov/Archives/edgar/data/1030894/000103089426000049/cls-20260930prcondensedfs.htm"
S["CLS"] = dict(
 name="Celestica", what="Builds AI data-center hardware for the largest cloud companies: networking switches it designs itself and AI compute racks.",
 results="Q3 2026 (reported Oct 26): revenue $5.83B, up 83% y/y, above its $5.25–5.55B guidance; Connectivity & Cloud Solutions (CCS) $4.87B, +102%, including Hardware Platform Solutions of about $2.3B, +70%; Advanced Technology Solutions (ATS) $0.96B, +23%; record adjusted operating margin 8.5%; GAAP EPS $3.26, adjusted EPS $3.30 vs $2.88–3.08 guided (SEC 8-K).",
 guide="Q4 2026: revenue $6.275–6.575B, adjusted EPS $3.37–3.57. Full-year 2026 raised to $21.0B revenue (+69%) and $11.55 adjusted EPS; free cash flow cut to $460M from $600M on working capital for 2027 growth. First 2027 outlook: revenue $40.0B (+90%), adjusted operating margin 9.0%, adjusted EPS $21.50 (SEC 8-K).",
 capex="2026: $767M of property, plant and equipment Jan–Sep vs $107M a year earlier ($274M in Q3), per its cash-flow statement (SEC 8-K). 2027 plan: $1.5–2.0B. It completed a $3.45B share offering in 2026, partly to fund capex (SEC 8-K).",
 partners=["Hyperscale cloud customers for AI networking switches and compute/storage racks", "Hardware Platform Solutions: its own-design switches and platforms", "ATS segment: aerospace and defense, industrial, health tech and capital equipment"],
 catalysts=["Fell 12% to a new 52-week low of $172.56 on Nov 25, an 18% five-session slide (Seeking Alpha); closed Dec 2 at $229.88, 51% below its $472.40 high (Jun 2)",
            "Q3 beat and raise (Oct 26): first 2027 outlook of $40.0B revenue and $21.50 adjusted EPS (SEC 8-K)",
            "Bernstein cut its target to $340 from $495 (Nov 9, CNBC via TipRanks); completed a $3.45B share offering (SEC 8-K)",
            "Next report: Q4 in late January (date not set); reads through from Arista, Broadcom, Dell and hyperscaler capex"],
 macro="Hyperscaler AI capex, networking upgrade cycles (Broadcom, Arista), tariffs on Mexico/Asia manufacturing and the Canadian dollar.",
 risks="Free cash flow under pressure as working capital builds (2026 outlook cut to $460M), customer concentration, dilution from the $3.45B offering, and any slowdown in hyperscaler spending (Seeking Alpha).",
 src=[("SEC 8-K · Q3 2026 results, Q4 guidance and 2027 outlook", SEC_CLS),
      ("Seeking Alpha · Celestica falls 12% to new 52-week low", SA + "4676598-celestica-falls-12-to-new-52-week-low")])
S["CLS"]["profile"] = "Celestica (Toronto; NYSE and TSX: CLS) builds data-center infrastructure for the largest cloud companies through its Connectivity & Cloud Solutions segment: networking switches it designs itself (Hardware Platform Solutions) plus AI compute and storage systems built to customer designs. Its smaller Advanced Technology Solutions segment serves aerospace and defense, industrial, health tech and capital-equipment makers."

_NOV24 = {lab: list(ns) for _, lab, ns in LISTS}
LISTS = [
 ("top5", "Top 10", ["AMZN", "HPE", "SKHY", "LYTE", "SPCX", "NVDA", "AVGO", "LRCX", "DRAM", "MRVL"]),
 ("portfolio", "2026 Portfolio", ["AMAT", "VICR", "CRDO", "SNDK", "CSCO", "INTC", "ARM", "ASX", "NBIS", "VRT", "KLAC", "APH", "EWT"]),
 ("dips", "15–50% Dip", ["CLS", "VST", "HOOD", "DOCN", "NOW", "DDOG", "QCOM", "CBRS", "NCLD", "ORCL", "GLW", "IONQ", "CRWV", "AKAM", "BABA", "COIN", "CRCL", "DKS"]),
]
ETFS = (ETFS | {"EWT"}) - {"EWY"}
_OLD24 = {t: lab for lab, ns in _NOV24.items() for t in ns}
_LISTNOTE2 = _re.compile(r"Nov 24|your (?:new )?Top 10|your Top 5|^New on your lists|^Moved (?:up|down|from|to)|^#\d+ of your")
for _key, _lab, _names in LISTS:
    for _i, _t in enumerate(_names, 1):
        _c = [x for x in S[_t].get("catalysts", []) if not _LISTNOTE2.search(x)]
        _old = _OLD24.get(_t)
        _here = f"your {_lab} (#{_i} of {len(_names)})"
        if _old is None:
            _note = f"New on your lists Dec 2: {_here}"
        elif _old != _lab:
            _note = f"Moved from the {_old} to {_here} Dec 2"
        else:
            _note = None
        S[_t]["catalysts"] = ([_note] if _note else []) + _c[:4]


# ---------------- DEC 3 EDITION NEWS (Dec 1–2, from the day's scans; his outlets) ----------------
def _news2(t, items, srcs=()):
    cats = S[t].get("catalysts", [])
    head = [c for c in cats if c.startswith(("New on your lists", "Moved from the"))]
    rest = [c for c in cats if c not in head]
    S[t]["catalysts"] = head + list(items) + rest[: max(0, 4 - len(items))]
    if srcs:
        S[t]["src"] = list(srcs) + [s for s in S[t].get("src", []) if s not in srcs][: max(0, 4 - len(srcs))]

_news2("AMZN", ["Dec 1–2: priced $13B of 0.75% convertible notes due 2030, converting at about $341 (Seeking Alpha); at re:Invent AWS launched its Ergo model and a Trainium3SR inference chip (Bloomberg) and put Anthropic's Claude agents in Bedrock (Seeking Alpha)"])
_news2("HPE", ["HPE Discover Barcelona (Dec 2–3): expanded its rack-scale AI collaboration with AMD (Seeking Alpha) and launched agentic-AI tools with Nvidia (company release)"])
_news2("SKHY", ["Micron's CEO told UBS (Dec 1) the memory shortage lasts through 2028 (WSJ); Korea's exports passed $1 trillion for the first time on chip demand (FT); SanDisk's CEO played down falling NAND spot prices Dec 2 (Seeking Alpha)"])
_news2("LYTE", ["Marvell and Credo reported Dec 1: both beat, both fell after hours; Marvell recovered to close +0.2% Dec 2 while optics names slipped (Bloomberg, Barron's)"])
_news2("SPCX", ["Nvidia's Vera Rubin space computer launches with SpaceX next year (CNBC); SpaceX filed for about 4.3 GW of Bloom fuel cells for a $24B Starbase compute site (Bloomberg); Mizuho reiterated Outperform (CNBC); it lost a Golden Dome interceptor contract (Bloomberg)"])
_news2("NVDA", ["CFO Kress at UBS (Dec 1): growth plans 'completely still intact', 75% growth next fiscal year (Fox Business)",
                "Lawmakers say Huang admitted under oath that some chips were diverted to China; the DOJ sent subpoenas but says Nvidia isn't a target (Bloomberg, CNBC); −3.0% Dec 2; public Senate Banking hearing Thu Dec 3"])
_news2("AVGO", ["Mizuho kept Outperform but cut its target to $475 from $530 (CNBC); Barron's: its Dec 9 report matters more with Nvidia in Washington's crosshairs"])
_news2("LRCX", ["−3.7% Dec 2 as chip equipment sold off after the Dutch prime minister called proposed US curbs on ASML's China sales 'extremely unwise' (Bloomberg)"])
_news2("DRAM", ["Micron sees the memory shortage lasting through 2028 (WSJ), but DRAM fell 2.1% Dec 2 as SanDisk addressed falling NAND prices; 48% below its high"])
_news2("MRVL", ["Reported Dec 1: adj. EPS $1.11 vs $1.09, revenue $3.16B; Q4 guide about $3.9B vs $3.75B consensus; FY2028 revenue above $22B; Lumentum close now targeted by end-2027 (Seeking Alpha)",
                "Opened −6.7% Dec 2 but closed +0.2%; Morgan Stanley raised its target to $210"])
_news2("AMAT", ["CEO Dickerson told UBS he sees no change in top customers' behavior (Seeking Alpha); −4.2% Dec 2 in the equipment selloff over US curbs on ASML (Bloomberg)"])
_news2("VICR", ["Dec 1: licensed its Vertical Power Delivery patents to a major hyperscaler from Jan 1, 2027 (Seeking Alpha); Barron's says it puts AI-chip rivals on the defensive"])
_news2("CRDO", ["Reported Dec 1: revenue $540.2M (+101.5%), EPS $1.36 vs $1.28; Q3 guide $645–655M; shares fell on a gross margin dipping to about 66% and customer concentration (Seeking Alpha); −3.4% Dec 2"])
_news2("SNDK", ["CEO told UBS (Dec 2) not to focus on falling NAND spot prices; −4.1% (Seeking Alpha)"])
_news2("INTC", ["−3.3% Dec 2 on a report of a delay at Musk's Terafab chip plant (Barron's); Tesla reportedly discussed having Intel make some AI chips (Seeking Alpha)"])
_news2("ASX", ["−3.9% Dec 2 with Taiwan and chip equipment; Reuters (via Seeking Alpha): Tencent, Alibaba and ByteDance are shifting 2027 Nvidia budgets to domestic chips"])
_news2("KLAC", ["−3.7% Dec 2 in the chip-equipment selloff over proposed US curbs on ASML (Bloomberg)"])
_news2("NBIS", ["+8.7% Dec 1 after Nvidia's CFO said she sees no AI-spending peak (Barron's)"])
_news2("VST", ["Dec 2: Vistra, Diamondback and Helix formed a joint venture for a $2.3B West Texas AI data-center campus with a 15-year power contract (Bloomberg, Seeking Alpha)"])
_news2("HOOD", ["Weekend trading in stocks and ETFs from January (WSJ); Webull is following (Barron's)"])
_news2("NOW", ["Salesforce's Q4 guidance fell short Dec 2 and NOW fell 2.8% after hours (Seeking Alpha); JPMorgan sees it benefiting from its AWS AI-agent partnership (Seeking Alpha)"])
_news2("DDOG", ["Snowflake's blowout forecast Dec 2 (MarketWatch) sent DDOG up 2.3% after hours; MongoDB fell despite beating (Seeking Alpha)"])
_news2("CBRS", ["Dec 1: Nvidia partnership (Nvidia handles prompt processing, Cerebras token generation) sent it up 17.3% (MarketWatch); +4.7% Dec 2 as Wedbush saw a bigger opportunity (Seeking Alpha)"])
_news2("CRWV", ["Orders for its $4.3B loan topped $8B, so it sped up the sale (Bloomberg); +6.4% Dec 1 and +2.1% Dec 2"])
_news2("NCLD", ["Hut 8's 18-year $7.2B AI lease (CNBC) and CoreWeave's oversubscribed loan lifted the neocloud basket Dec 1–2"])
_news2("COIN", ["Bitcoin back near $59–60K after its worst month in four years (Bloomberg)"])
# Dec 1 reports replace the pre-report results/guidance and the "reports Dec 1" previews
for _t in ("MRVL", "CRDO"):
    S[_t]["catalysts"] = [c for c in S[_t]["catalysts"] if "Reports Tue Dec 1" not in c]
S["MRVL"]["results"] = "Fiscal Q3 2027 (reported Dec 1): revenue $3.16B, in line; adjusted EPS $1.11 vs $1.09 expected; data-center revenue up about 75% y/y (Seeking Alpha, Bloomberg)."
S["MRVL"]["guide"] = "Fiscal Q4: revenue about $3.9B ±5% and adjusted EPS about $1.47, vs $3.75B and $1.37 expected. Fiscal 2028 revenue above $22B (raised from about $20B); targets closing the Lumentum deal by end of calendar 2027 (Seeking Alpha). Bloomberg: the forecast fell short of the highest estimates."
S["CRDO"]["results"] = "Fiscal Q2 FY27 (reported Dec 1): revenue $540.2M, up 101.5% y/y, above estimates by $8.25M; non-GAAP EPS $1.36 vs $1.28 expected (Seeking Alpha)."
S["CRDO"]["guide"] = "Fiscal Q3 revenue $645–655M, with more than 85% growth for fiscal 2027; gross margin dips to about 66% as its ZF Optics business ramps; analysts flagged customer concentration (Seeking Alpha)."


# ---------------- DEC 4 LISTS (same 41 names, reordered): NBIS and INTC up to the Top 10; AVGO and LRCX back to the Portfolio; ORCL leads the Dip ----------------
_DEC2 = {lab: list(ns) for _, lab, ns in LISTS}
LISTS = [
 ("top5", "Top 10", ["AMZN", "HPE", "NVDA", "SPCX", "SKHY", "DRAM", "LYTE", "NBIS", "MRVL", "INTC"]),
 ("portfolio", "2026 Portfolio", ["AVGO", "AMAT", "LRCX", "ASX", "KLAC", "ARM", "CRDO", "VICR", "VRT", "APH", "EWT", "CSCO", "SNDK"]),
 ("dips", "15–50% Dip", ["ORCL", "CLS", "VST", "HOOD", "NOW", "DOCN", "DDOG", "QCOM", "CBRS", "NCLD", "GLW", "IONQ", "CRWV", "AKAM", "BABA", "COIN", "CRCL", "DKS"]),
]
_OLD2 = {t: lab for lab, ns in _DEC2.items() for t in ns}
for _key, _lab, _names in LISTS:
    for _i, _t in enumerate(_names, 1):
        _cats = S[_t].get("catalysts", [])
        if _OLD2.get(_t) != _lab:
            _c = [x for x in _cats if not x.startswith(("Moved from the", "New on your lists"))]
            S[_t]["catalysts"] = [f"Moved from the {_OLD2[_t]} to your {_lab} (#{_i} of {len(_names)}) Dec 4"] + _c[:4]
        else:  # same list: refresh the position number in an existing Dec 2 note
            S[_t]["catalysts"] = [_re.sub(r"\(#\d+ of \d+\) Dec 2$", f"(#{_i} of {len(_names)}) Dec 2", x) if x.startswith(("Moved from the", "New on your lists")) else x for x in _cats]
            S[_t]["catalysts"] = [_re.sub(r"your 15–50% Dip \(#\d+ of 18\)", f"your 15–50% Dip (#{_i} of 18)", x) for x in S[_t]["catalysts"]]


# ---------------- DEC 4 EDITION NEWS (Dec 3–4, from the day's scans; his outlets). Dec 4 moves are intraday (midday) ----------------
def _news3(t, items, srcs=()):
    cats = S[t].get("catalysts", [])
    head = [c for c in cats if c.startswith(("New on your lists", "Moved from the"))]
    rest = [c for c in cats if c not in head]
    S[t]["catalysts"] = head + list(items) + rest[: max(0, 4 - len(items))]
    if srcs:
        S[t]["src"] = list(srcs) + [s for s in S[t].get("src", []) if s not in srcs][: max(0, 4 - len(srcs))]

_news3("AMZN", ["Dec 3: bought 120 more New Glenn launches from Blue Origin, from 2029, to put up 5,000+ next-gen Leo satellites (Bloomberg, CNBC); co-signed Big Tech's statement backing fast post-quantum encryption upgrades"])
_news3("HPE", ["+4.1% Dec 3 as HPE Discover wrapped and money rotated into AI hardware (WSJ); held up better than Dell (−7%) in the Dec 4 selloff, closing −3.7% (Seeking Alpha)"])
_news3("NVDA", ["Dec 3 Senate Banking hearing: Huang apologized for an affair and acknowledged chip smuggling; senators floated subpoenas for the board; Lutnick testifies Dec 17 (Bloomberg)",
                "Dec 4: closed −7.8% after Semafor reported its 10-Q will be delayed (no reason given) and the WSJ said OpenAI ended November about 20% below its revenue target (Bloomberg); Trump said he saw 'nothing criminal'"])
_news3("SPCX", ["Tesla and SpaceX committees aim to announce a merger by Christmas; the exchange ratio is the key (CNBC); Bernstein reiterated Outperform with a $268 target on orbital data centers (CNBC, Dec 4)",
                "Barron's: hit by OpenAI's sales slowdown Dec 4"])
_news3("SKHY", ["+6.9% Dec 3 after Goldman upgraded Micron to Buy, seeing tight DRAM supply into 2027 (Barron's, CNBC)",
                "Dec 4: its US unit Solidigm dropped a ~$45B New York NAND plant, citing a slowing NAND market and stalled US equipment licenses (Reuters via CNBC)"])
_news3("DRAM", ["Goldman's Micron upgrade lifted it 6.2% Dec 3; Dec 4 Kioxia filed for a US listing with a ¥2.2T buyback, adding a US-listed memory rival (Barron's, Bloomberg)"])
_news3("LYTE", ["STMicroelectronics agreed to buy silicon-photonics specialist PICadvanced (WSJ); Dec 4 its holdings fell hard: Coherent −11%, Lumentum −8%, Fabrinet −10% (Seeking Alpha)"])
_news3("NBIS", ["+12.3% Dec 3, about +23% in five days (Seeking Alpha); Dec 4 closed −11.5% after the WSJ's OpenAI revenue report hit the neoclouds (CNBC)"])
_news3("MRVL", ["+4.9% Dec 3 on post-report upgrades (Seeking Alpha); Dec 4 closed −5.9% with chips on the OpenAI report"])
_news3("INTC", ["Dec 3: CFO Zinsner said some foundry customers are considering investing in Intel (Seeking Alpha); closed −7.2% Dec 4 with chips; TSMC raised its US investment pledge to $365B (Bloomberg)"])
_news3("AVGO", ["Barron's called it 'Nvidia without the drama' (Dec 3); Dec 4 closed −7.8% because OpenAI is a custom-chip customer; reports Wed Dec 9 after the close"])
_news3("AMAT", ["+3.9% Dec 3 as money rotated from Nvidia into equipment (WSJ); −6.5% Dec 4"])
_news3("LRCX", ["+5.9% Dec 3 on the rotation into equipment (WSJ); −6.9% Dec 4; Solidigm's dropped NY NAND plant trims future NAND equipment orders (CNBC)"])
_news3("KLAC", ["+5.0% Dec 3 with equipment (WSJ); −5.6% Dec 4"])
_news3("ARM", ["Closed −10.2% Dec 4, among the hardest-hit chip names; parent SoftBank fell 7% in Asia on its OpenAI exposure (CNBC, Seeking Alpha)"])
_news3("CRDO", ["Closed −10.0% Dec 4 in the sector selloff; a Seeking Alpha author called it overdone"])
_news3("VICR", ["Closed −10.3% Dec 4, profit-taking after a five-day rally on its hyperscaler patent license (Seeking Alpha)"])
_news3("CSCO", ["+7.5% Dec 3 in the cybersecurity rally after the NSA/CISA warning that AI threatens encryption (Barron's, Seeking Alpha); +0.4% Dec 4, one of only three of your names to rise"])
_news3("SNDK", ["+12.3% Dec 3 on Goldman's memory call; Dec 4 its NAND partner Kioxia filed for a US listing (Barron's), yet SNDK closed +1.3%, one of three gainers on your lists"])
_news3("VRT", ["Dec 4: Samsung bid about $15B for data-center cooling maker Modexus (Bloomberg), a read-through on what cooling assets are worth; VRT still closed −6.8% with AI hardware"])
_news3("DKS", ["Dec 4: Moody's downgraded Nike, its biggest brand partner (Seeking Alpha); DKS closed −3.6%"])
_news3("EWT", ["Foreign ownership of TSMC fell to about 68%, the lowest since 2005, and its ADR premium shrank (Bloomberg, Dec 4)"])
_news3("ORCL", ["Dec 4: closed −9.4% at $97.52, below $100 for the first time since May 2023, with credit-default swaps at a record, on its OpenAI exposure (CNBC, Barron's); reports Dec 14"])
_news3("CLS", ["Closed −10.9% Dec 4 with AI hardware (Dell −7%); no company news; its $40B 2027 outlook is unchanged (Seeking Alpha)"])
_news3("CRWV", ["Dec 3: cut pricing on its $4.3B loan as orders topped $10B (Bloomberg); Dec 4 closed −12.2% as the neocloud most exposed to OpenAI (Barron's)"])
_news3("CBRS", ["Closed −17.7% Dec 4, the worst on your lists: as an OpenAI inference partner it is directly exposed to the WSJ's revenue report (Seeking Alpha)"])
_news3("NCLD", ["Closed −11.0% Dec 4 as the OpenAI report hit neocloud holdings (CNBC)"])
_news3("IONQ", ["+20.3% Dec 3 after the NSA warned AI advances threaten encryption (Barron's); gave back −10.5% Dec 4 with the selloff"])
_news3("AKAM", ["+6.8% Dec 3 and +7.3% Dec 4 (the best on your lists) on the encryption warning; Barron's: 'Encryption Panic Made It a Buy'"])
_news3("COIN", ["Bitcoin hit a two-year low near $50K on fears that AI and quantum advances threaten crypto encryption (FT, WSJ); −9.9% Dec 3"])
_news3("CRCL", ["−9.5% Dec 3 as the encryption warning hit digital-asset infrastructure (FT)"])
_news3("HOOD", ["−2.9% Dec 3 and −5.7% Dec 4 with crypto (WSJ)"])
_news3("NOW", ["Salesforce's Q4 guidance fell short (Seeking Alpha); NOW −2.6% Dec 3"])
_news3("DDOG", ["Snowflake raised its product-revenue outlook (Bloomberg, CNBC); DDOG +1.4% Dec 3"])


# ---------------- DEC 8 LISTS (44 names): Top 10 reordered; Portfolio 15 (BE back, leads it; IONQ up from the Dip); Dip 19 (MOD new, leads it; IREN back) ----------------
_DEC4L = {lab: list(ns) for _, lab, ns in LISTS}
LISTS = [
 ("top5", "Top 10", ["AMZN", "HPE", "DRAM", "LYTE", "SKHY", "SPCX", "NBIS", "MRVL", "NVDA", "INTC"]),
 ("portfolio", "2026 Portfolio", ["BE", "LRCX", "AVGO", "AMAT", "CRDO", "ARM", "ASX", "KLAC", "VICR", "VRT", "APH", "EWT", "IONQ", "SNDK", "CSCO"]),
 ("dips", "15–50% Dip", ["MOD", "ORCL", "CLS", "CBRS", "AKAM", "NOW", "HOOD", "DOCN", "DDOG", "QCOM", "IREN", "NCLD", "VST", "GLW", "CRWV", "COIN", "CRCL", "BABA", "DKS"]),
]
_OLD4 = {t: (lab, i) for lab, ns in _DEC4L.items() for i, t in enumerate(ns, 1)}
for _key, _lab, _names in LISTS:
    for _i, _t in enumerate(_names, 1):
        if _t not in S:
            continue  # new names get their entry below
        _cats = [x for x in S[_t].get("catalysts", []) if not x.startswith(("Moved within", "In your Top 5"))]
        if _t not in _OLD4:
            _cats = [x for x in _cats if not x.startswith(("Moved from the", "New on your lists"))]
            _cats = [f"Back on your lists Dec 8: {_lab} #{_i} of {len(_names)} (you had removed it Dec 2)"] + _cats[:4]
        elif _OLD4[_t][0] != _lab:
            _cats = [x for x in _cats if not x.startswith(("Moved from the", "New on your lists"))]
            _cats = [f"Moved from the {_OLD4[_t][0]} to your {_lab} (#{_i} of {len(_names)}) Dec 8"] + _cats[:4]
        elif _OLD4[_t][1] != _i:
            _cats = [f"Moved within your {_lab} to #{_i} of {len(_names)} (from #{_OLD4[_t][1]}) Dec 8"] + _cats[:4]
        S[_t]["catalysts"] = _cats

# ---------------- DEC 8: MOD (Modexus Solutions) new; BE and IREN back with fresh news ----------------
SEC_MOD = "https://www.sec.gov/Archives/edgar/data/67347/000110465926122032/mod-ex99d1.htm"
S["MOD"] = dict(
 name="Modexus Solutions", what="Thermal management: cooling systems for AI data centers plus commercial HVAC and refrigeration (formerly Modine).",
 results="Fiscal Q2 2027 (quarter to Sep 30, reported Nov 3): net sales $994.4M, +35% y/y; Data Centers $439.7M, +95% on hyperscale demand in North America, with record orders and backlog; Commercial HVAC $285.5M, +23%; gross margin 20.7% (−160 bp on material, component and tariff costs); adjusted EBITDA $136.2M, +31%; GAAP EPS $0.56 (incl. $29.5M spin-off tax), adjusted EPS $1.35, +27% (SEC 8-K).",
 guide="Fiscal 2027 (to March 2027), continuing business after the Oct 1 spin-off of Performance Technologies to Gentherm: net sales $3.1–3.2B (+50–55%), adjusted EBITDA $470–500M (+50%+); longer-term targets were set out at its Nov 18 investor day (SEC 8-K).",
 capex="Fiscal 2027: $88.5M of property, plant and equipment in the six months to Sep 30 vs $59.4M a year earlier, to add Data Centers capacity; free cash flow was −$145.6M and net debt rose to $573.7M (SEC 8-K). $500M buyback authorized Nov 18 (SEC 8-K).",
 partners=["Hyperscale data-center customers in North America (Data Centers segment)", "Gentherm: took over Performance Technologies and the Modine brand Oct 1; Modexus licenses the brand back for its HVAC businesses (SEC 8-K)", "Long-term supply agreements with strategic component suppliers (SEC 8-K)"],
 catalysts=["New on your lists Dec 8: leads your 15–50% Dip (#1 of 19)",
            "Dec 4: Bloomberg reported Samsung is nearing a ~$15B cash deal (including debt) to buy it, possibly announced as soon as this week; not confirmed by either company. The stock jumped about 53% (Bloomberg, Seeking Alpha)",
            "Bloomberg (Dec 7): Samsung's 'pricey' bid shows a heated race for AI cooling; Barron's called it worrying for the AI trade",
            "Activist Jana pushed for a sale; $500M buyback announced Nov 18 (Seeking Alpha, SEC 8-K)",
            "Next report: fiscal Q3 in early February (date not set)"],
 macro="Hyperscaler data-center buildouts and liquid-cooling adoption, tariffs on metals and components, commercial construction cycles and US interest rates.",
 risks="Deal risk cuts both ways: an announced cash deal would pin the stock near the offer price (calls above it lose value), while collapsed talks would likely erase much of the 53% jump. Margins are under pressure from material and tariff costs; free cash flow is negative while it builds capacity (SEC 8-K). Prices before the Oct 1 spin-off (including the June high) include the vehicle business it no longer owns, so the from-high figure overstates the dip.",
 src=[("SEC 8-K · fiscal Q2 2027 results and outlook (Nov 3)", SEC_MOD),
      ("Bloomberg · Samsung nears $15 billion acquisition of Modexus", "https://www.bloomberg.com/news/articles/2026-12-04/samsung-is-said-to-near-15-billion-deal-for-modexus-solutions"),
      ("Seeking Alpha · Modexus jumps on report Samsung near $15B takeover", SA + "4679723-modexus-jumps-on-report-samsung-near-15b-takeover"),
      ("Seeking Alpha · activist Jana pushes for sale; $500M buyback", SA + "4674324-modexus-solutions-gains-as-activist-jana-pushes-for-sale-500m-share-repurchase-announced")])
S["MOD"]["profile"] = "Modexus Solutions (Racine, Wisconsin; NYSE: MOD), until October known as Modine, is a 110-year-old thermal-management company. Its fastest-growing business makes cooling systems for AI and cloud data centers, mostly for hyperscalers in North America; its Commercial HVAC segment makes coils, heating, ventilation and refrigeration products. It spun off its vehicle-cooling business to Gentherm on Oct 1, 2026."
_news3("BE", ["Dec 7: fell about 9–10% after a 32% five-day rally, profit-taking as AI-power names slid and JPMorgan downgraded GE Vernova (Seeking Alpha, CNBC); down again Dec 8",
              "Early December: rallied more than 60% on a Bloomberg report of a potential SpaceX power project (CNBC, Dec 3)"],
       [("Seeking Alpha · Bloom Energy retreats 9% as five-day rally cools", SA + "4679990-bloom-energy-retreats-9-percent-as-five-day-rally-cools")])
_news3("IREN", ["Dec 7: Bloomberg Intelligence cut its 2027–30 neocloud capex outlook about 40% and named IREN with CoreWeave, Nebius and Nscale (Bloomberg); Dec 4 it closed −11.2% on the OpenAI revenue report (CNBC)",
                "Said about $4B of annualized revenue is being delayed at a customer's request (CNBC, November)"])
for _t in ("BE", "IREN"):
    _c = S[_t]["catalysts"]
    _h = [x for x in _c if x.startswith("Back on your lists")]
    S[_t]["catalysts"] = _h + [x for x in _c if x not in _h][:4]

# ---------------- DEC 9 EDITION NEWS (Dec 7–8, from the day's scans; his outlets) ----------------
_news3("MOD", ["Dec 8: +8.2% to $204.57; Seeking Alpha estimates the reported Samsung deal at $265–275 a share, unsigned, with $142–148 downside if talks collapse"])
_news3("AMZN", ["Dec 8: Stifel started it at Buy with a $325 target and a top pick, seeing AWS growth accelerate to 42% in 2027 (CNBC); TD Cowen raised its target to $360 Dec 7 (CNBC); +1.6% Dec 8"])
_news3("HPE", ["Dec 8: +7.3% with Super Micro, which said it 'has never been a target' of the DOJ chip-smuggling probe (CNBC); no HPE news"])
_news3("NVDA", ["Dec 7: −5.7% after confirming material weaknesses in its controls; UBS cut its target to $170 (MarketWatch, CNBC). Dec 8: the DOJ charged a Chinese executive with helping Megaspeed divert Nvidia chips to China; none of the accused work for Nvidia (WSJ). 10-Q due Dec 9"])
_news3("SPCX", ["Dec 7: Tesla merger talks ended over valuation (WSJ, Bloomberg). Dec 8: +5.4% on lockup-expiry day (~797.6M shares); Wolfe reiterated Outperform (CNBC)"])
_news3("SKHY", ["Dec 7: −5.8% after Bernstein cut Micron to Market Perform on a memory price peak in 6–12 months (CNBC); Dec 8 +2.5% as Micron's bigger buybacks near (MarketWatch)"])
_news3("DRAM", ["Dec 7: −6.3% on Bernstein's Micron downgrade (CNBC); Micron's stepped-up buybacks start Dec 9 and it reports Dec 17 (Barron's)"])
_news3("SNDK", ["Dec 7: −11.4%, the S&P 500's worst, on Bernstein's memory call (Barron's)"])
_news3("NBIS", ["Dec 7: −7.8% after Bloomberg Intelligence cut its neocloud capex outlook ~40% (Bloomberg); Dec 8: Cloudflare partnership on AI security and traffic (Seeking Alpha)"])
_news3("CRWV", ["Dec 7: Jane Street put another $3B in at $60 a share, funding its backlog through 2027, but it also filed a shelf (Bloomberg, WSJ)"])
_news3("ORCL", ["Citi cut its target to $270 from $330 but expects stable results and reaffirmed guidance (Seeking Alpha); reports Mon Dec 14 after the close"])
_news3("DDOG", ["Dec 8: +8.2% with the software rebound (Seeking Alpha); presents at Barclays Dec 9, Adobe reports that night"])
_news3("CSCO", ["Dec 8: +5.8%, leading the Dow in the cybersecurity rally (MarketWatch)"])
_news3("AKAM", ["Dec 8: +6.0% as cybersecurity rallied (Okta +10%, CrowdStrike +6%; CNBC, Seeking Alpha)"])
_news3("CRDO", ["Dec 8: −4.4%, extending its post-report slide on customer-concentration worries (Seeking Alpha)"])
_news3("ARM", ["Dec 8: Synopsys rose 8%+ after hours on a strong guide, a chip-design demand signal (CNBC)"])
_news3("VRT", ["Dec 7: −8.8% as AI power sold off after JPMorgan cut GE Vernova on peaking power orders (CNBC); +2.3% Dec 8"])
_news3("DKS", ["Dec 8: Lululemon fell about 7% after hours on its Q4 outlook (CNBC); Academy Sports raised its outlook (MarketWatch)"])
for _t in ("MOD", "BE", "IREN"):
    _c = S[_t]["catalysts"]
    _h = [x for x in _c if x.startswith(("Back on your lists", "New on your lists"))]
    S[_t]["catalysts"] = _h + [x for x in _c if x not in _h][:4]
for _key, _lab, _names in LISTS:
    for _t in _names:
        _c = S[_t].get("catalysts", [])
        _h = [x for x in _c if x.startswith(("Moved within", "Back on your lists", "New on your lists", "Moved from the"))]
        _h = sorted(_h, key=lambda x: 0 if "Dec 8" in x else 1)
        S[_t]["catalysts"] = _h + [x for x in _c if x not in _h][: max(1, 5 - len(_h))]

# ---------------- DEC 10 LISTS (45 names): AVGO up to the Top 10 (#2); Portfolio 16 (DOCN up, TER back, INTC down); Dip 19 (ALAB new #1, SNDK down, MOD out) ----------------
_DEC8L = {lab: list(ns) for _, lab, ns in LISTS}
LISTS = [
 ("top5", "Top 10", ["AMZN", "AVGO", "HPE", "DRAM", "LYTE", "SKHY", "NBIS", "SPCX", "NVDA", "MRVL"]),
 ("portfolio", "2026 Portfolio", ["BE", "DOCN", "TER", "CRDO", "ASX", "LRCX", "AMAT", "ARM", "VRT", "KLAC", "IONQ", "INTC", "VICR", "APH", "EWT", "CSCO"]),
 ("dips", "15–50% Dip", ["ALAB", "DDOG", "NOW", "SNDK", "CBRS", "CLS", "ORCL", "AKAM", "HOOD", "QCOM", "CRWV", "IREN", "NCLD", "VST", "GLW", "COIN", "CRCL", "BABA", "DKS"]),
]
_OLD8 = {t: (lab, i) for lab, ns in _DEC8L.items() for i, t in enumerate(ns, 1)}
_NOTE = ("Moved within", "Back on your lists", "New on your lists", "Moved from the", "In your Top 5")
for _key, _lab, _names in LISTS:
    for _i, _t in enumerate(_names, 1):
        _cats = [x for x in S[_t].get("catalysts", []) if not x.startswith(_NOTE)]
        if _t not in _OLD8:
            _h = [f"Back on your lists Dec 10: {_lab} #{_i} of {len(_names)} (you had removed it Dec 2)"] if _t == "TER" else [f"New on your lists Dec 10: {_lab} #{_i} of {len(_names)}"]
        elif _OLD8[_t][0] != _lab:
            _h = [f"Moved from the {_OLD8[_t][0]} to your {_lab} (#{_i} of {len(_names)}) Dec 10"]
        elif _OLD8[_t][1] != _i:
            _h = [f"Moved within your {_lab} to #{_i} of {len(_names)} (from #{_OLD8[_t][1]}) Dec 10"]
        else:
            _h = []
        S[_t]["catalysts"] = _h + _cats[: 5 - len(_h)]

# AVGO: Dec 9 fiscal Q4 report
S["AVGO"]["results"] = "Fiscal Q4 2026 (reported Dec 9): revenue $35.44B, $550M above estimates; adjusted EPS $3.91 vs $3.83 expected; AI chip revenue $22.3B, up 245%; semiconductor sales +140% y/y and software $8.9B (Seeking Alpha, MarketWatch)."
S["AVGO"]["guide"] = "Fiscal Q1 2027 revenue $38.7B vs $37.2B expected, with about $26B from AI chips; fiscal 2027 AI revenue target raised to $125B from $115B; new $20B buyback (WSJ) and the quarterly dividend raised 10.8% to $0.72 (Seeking Alpha, Bloomberg)."
S["AVGO"]["catalysts"] = [c for c in S["AVGO"]["catalysts"] if c.startswith(_NOTE)][:1] + [
    "Dec 9 beat and raise: Broadcom touted gains against Nvidia GPUs in its AI outlook (Bloomberg); the stock rose about 8% intraday Dec 10 on a down day (Seeking Alpha)",
    "Citi named it a top semiconductor pick for 2027 (Barron's, Seeking Alpha)",
    "Reported Dec 9, so new options no longer run into a report until early March",
    "Read-through for MRVL, CRDO, CLS, GLW, APH, CSCO, LYTE: custom-ASIC and AI-networking demand"]
S["AVGO"]["src"] = [("Seeking Alpha · Broadcom raises FY27 AI target to $125B", SA + "broadcom-fiscal-2027-ai-125b"), ("Bloomberg · Broadcom touts gains against Nvidia chips", "https://www.bloomberg.com/news/articles/2026-12-09/broadcom-forecast-tops-estimates")][:0] + S["AVGO"].get("src", [])[:4]
# TER and ALAB: December news
_news3("TER", ["Dec 4: fell 8% with chips (Seeking Alpha); Dec 8 GF Securities highlighted it among equipment names despite sector worries, while a Seeking Alpha author flagged tough competition and over-optimistic expectations",
               "Next report: about Feb 1 (Nasdaq estimate, not confirmed)"])
_news3("ALAB", ["Dec 2: fell after its chairman sold stock (Seeking Alpha); Barron's (Nov 30) named it a possible S&P 500 addition",
                "Presented at Raymond James (Dec 8) and Barclays (Dec 9); Broadcom's Dec 9 AI beat supports AI-rack connectivity, while Nscale's data-center pause weighed Dec 10",
                "Next report: early February (date not set)"])
for _t in ("TER", "ALAB"):
    _c = S[_t]["catalysts"]; _h = [x for x in _c if x.startswith(_NOTE)]
    S[_t]["catalysts"] = _h + [x for x in _c if x not in _h][: 5 - len(_h)]
S["TER"]["risks"] = "Revenue swings with concentrated AI test orders; tough competition (Advantest); about 56% off its high, so it moves hard with chip-equipment sentiment (Seeking Alpha)."
S["ALAB"]["risks"] = "Customer concentration; insider selling (its chairman sold stock Dec 2, Seeking Alpha); a high valuation; about 62% off its high, so it swings hard with AI-hardware sentiment."
# Dec 9–10 news
_news3("NVDA", ["Dec 9: filed its delayed 10-Q with no restatement but warned export-control fines tied to Taiwan deliveries and one customer could be 'material'; grand jury subpoena over Megaspeed; Huang's salary cut to $1 (Bloomberg, WSJ). Canaccord started it at Buy, $180 (CNBC)"])
_news3("NBIS", ["Dec 10: Nvidia-backed Nscale paused its ~$45B Anthropic data center in West Virginia over a funding holdup (WSJ, FT), hitting the neoclouds; Dec 9 it rose 8% after Canaccord started CoreWeave at Buy (CNBC)"])
_news3("CRWV", ["Dec 9: Canaccord started it at Buy, $80 target (CNBC); Dec 10 proposed a 192.5 MW Florida campus (Seeking Alpha) as Nscale's pause hit the group"])
_news3("LYTE", ["Dec 10: top holding Ciena beat on revenue ($1.8B) but missed on EPS by $0.19 and announced a $5B buyback; it fell ~6% (Seeking Alpha)"])
_news3("GLW", ["Dec 10: fell ~6% after Ciena's mixed quarter amid the AI selloff (Barron's)"])
_news3("EWT", ["Dec 10: TSMC's November revenue rose ~64% y/y on AI demand (Bloomberg)"])
_news3("ASX", ["Dec 9: November revenue rose 61.6% y/y to NT$95.03B on AI advanced packaging (Seeking Alpha)"])
_news3("MRVL", ["Dec 9: CEO Matt Murphy said the combined Marvell–Lumentum targets >$35 EPS by FY2031 (CNBC); presented at Barclays; Broadcom's beat is a custom-ASIC read-through"])
_news3("DRAM", ["Dec 9: Micron +10% as a CHIPS Act buyback restriction lifted, freeing $35.16B of buyback capacity (Seeking Alpha, CNBC); Micron reports Dec 17"])
_news3("SKHY", ["Dec 9: +4.7% with Micron's buyback jump; Bloomberg says it keeps its China plant while reviewing packaging operations"])
_news3("COIN", ["Dec 9: +8.8% as a Google quantum paper eased encryption fears and bitcoin reclaimed $50K (CNBC); Dec 10 bitcoin slid back below $48K on the Fed's hike path"])
_news3("SPCX", ["Dec 10: an Arizona county zoning commission cleared its $50B, 6 GW Colossus 3 data-center site (Bloomberg); an analyst Sell targets $100 (Barron's)"])
_news3("ORCL", ["Dec 9: Truist started it at Buy, $150 target (Seeking Alpha); reports Mon Dec 14 after the close"])
_news3("DOCN", ["Dec 9: Morgan Stanley called the selloff an attractive entry point (Seeking Alpha); presented at Barclays Dec 10"])
_news3("HOOD", ["Dec 9: Piper Sandler called the 40% three-month drop overdone, target $110 (CNBC)"])
for _key, _lab, _names in LISTS:
    for _t in _names:
        _c = S[_t].get("catalysts", []); _h = [x for x in _c if x.startswith(_NOTE)]
        S[_t]["catalysts"] = _h[:1] + [x for x in _c if x not in _h][: 5 - len(_h[:1])]

# ---------------- TSM (new on his Dip list Dec 11) ----------------
SEC_TSM = "https://www.sec.gov/Archives/edgar/data/1046179/000104617926000726/a3q26e_withguidancexfinal.htm"
S["TSM"] = dict(
 name="Taiwan Semiconductor (TSMC)", what="World's largest contract chipmaker (Taiwan ADR): builds the leading-edge chips for Nvidia, AMD, Broadcom and Apple, plus CoWoS advanced packaging for AI accelerators.",
 results="Q3 2026 (reported Oct 15): revenue US$46.72B, up 41.2% y/y and 16.2% q/q (NT$1,494.24B, +50.9%); gross margin 66.4%, operating margin 58.7%; net income NT$763.06B (about US$23.9B), +68.7%; EPS US$4.60 per ADR. 3nm was 33% of wafer revenue and 2nm 8%; 7nm-and-below 79%. Free cash flow NT$476.56B (about US$14.9B) (SEC 6-K). November sales NT$561.91B (about US$17.7B), +63.5% y/y; January–November +45.3% (SEC 6-K, Dec 10).",
 guide="Q4 2026: revenue US$52.3–54.3B (+14% q/q and +58% y/y at the midpoint, CNBC), gross margin 65–67%, operating margin 56.5–58.5%. Full-year 2026 revenue growth raised to about 44% in US dollars, from 'slightly above 40%' in July (SEC 6-K). It says demand remains well above its capacity (CNBC). Q3 dividend NT$9.0 a share.",
 capex="2026: NT$1,289.97B (about US$40.7B) in the first 9 months: Q1 US$11.1B, Q2 US$15.7B, Q3 US$13.9B (company cash-flow statements, SEC 6-Ks). On Nov 10 the board approved about US$40.93B of new capital appropriations (SEC 6-K). Nikkei Asia reported a record plan of up to US$56B for 2026 in January, and TSMC expects 2026–2028 capex to be significantly higher than the previous three years (CNBC).",
 partners=["Builds Nvidia's GPUs, Broadcom's and Marvell's custom AI chips, AMD and Apple processors", "Nov 10 board: up to US$500M in Anthropic shares at its IPO price and up to US$500M of OpenAI preferred stock (SEC 6-K)", "Arizona fabs (groundbreaking with Trump Dec 4; US investment pledge raised to $365B, Bloomberg); ASML high-NA EUV photomask initiative; Sony image-sensor joint venture"],
 catalysts=["November sales +63.5% y/y (Dec 10), the read-through that lifted chip equipment Dec 11 (Seeking Alpha, Wedbush)",
            "Dec 11: the ADR rose 2.1% to $330.97 even as Taiwan's market fell 5.1% (CNBC)",
            "Next report: Q4 about Thu Jan 21 (est.); December sales about Jan 10",
            "Micron Dec 17 and Nvidia/Broadcom AI demand reads"],
 macro="AI-accelerator demand, the Taiwan dollar, US tariffs on chips, export controls and cross-strait risk; it is about a quarter of your EWT and sets the pace for ASX.",
 risks="Taiwan geopolitical risk; customer concentration in Nvidia and Apple; AI-financing stress at data-center builders (Nscale's pause); margin dilution from higher-cost overseas fabs; a leak of employee data (SEC 6-K, Nov 12); about 32% off its Oct 5 high.",
 src=[("SEC 6-K · Q3 2026 results and Q4 guidance", SEC_TSM),
      ("SEC 6-K · November 2026 revenue", "https://www.sec.gov/Archives/edgar/data/1046179/000104617926000870/tsm-revenue20261210.htm"),
      ("SEC 6-K · Nov 10 board: capex, Anthropic and OpenAI stakes", "https://www.sec.gov/Archives/edgar/data/1046179/000104617926000797/tsm-boardx202611xx.htm"),
      ("CNBC · TSMC posts record profit, raises outlook", "https://www.cnbc.com/2026/10/15/tsmc-third-quarter-profit-global-ai-.html")])
S["TSM"]["profile"] = "Taiwan Semiconductor Manufacturing Co. (Hsinchu, Taiwan; NYSE ADRs) pioneered the pure-play foundry model in 1987 and makes most of the world's leading-edge chips, including Nvidia's AI GPUs and the custom AI chips Broadcom and Marvell design. Its 3nm and new 2nm processes and CoWoS packaging are the bottleneck of the AI build-out; it is building fabs in Arizona, Japan and Germany."

# ---------------- DEC 11 LISTS (46 names): Top 10 reordered (BE and LRCX up; AVGO #3, SKHY #4); Portfolio 16 (NVDA #1 and NBIS #10 down from the Top 10); Dip 20 (TSM new #2) ----------------
_DEC10L = {lab: list(ns) for _, lab, ns in LISTS}
LISTS = [
 ("top5", "Top 10", ["AMZN", "BE", "AVGO", "SKHY", "LRCX", "HPE", "MRVL", "DRAM", "LYTE", "SPCX"]),
 ("portfolio", "2026 Portfolio", ["NVDA", "AMAT", "KLAC", "ASX", "TER", "DOCN", "EWT", "CRDO", "ARM", "NBIS", "VRT", "APH", "IONQ", "INTC", "VICR", "CSCO"]),
 ("dips", "15–50% Dip", ["ALAB", "TSM", "CLS", "DDOG", "NOW", "HOOD", "SNDK", "CBRS", "ORCL", "AKAM", "QCOM", "CRWV", "IREN", "NCLD", "VST", "GLW", "COIN", "CRCL", "BABA", "DKS"]),
]
_OLD10 = {t: (lab, i) for lab, ns in _DEC10L.items() for i, t in enumerate(ns, 1)}
for _key, _lab, _names in LISTS:
    for _i, _t in enumerate(_names, 1):
        _cats = [x for x in S[_t].get("catalysts", []) if not x.startswith(_NOTE)]
        if _t not in _OLD10:
            _h = [f"New on your lists Dec 11: {_lab} #{_i} of {len(_names)}"]
        elif _OLD10[_t][0] != _lab:
            _h = [f"Moved from the {_OLD10[_t][0]} to your {_lab} (#{_i} of {len(_names)}) Dec 11"]
        elif _OLD10[_t][1] != _i:
            _h = [f"Moved within your {_lab} to #{_i} of {len(_names)} (from #{_OLD10[_t][1]}) Dec 11"]
        else:
            _h = []
        S[_t]["catalysts"] = _h + _cats[: 5 - len(_h)]

_CN11 = ("CNBC · Friday's biggest analyst calls", "https://www.cnbc.com/2026/12/11/fridays-biggest-analyst-calls.html")
_NS11 = ("CNBC · Nscale is scrambling for financing", "https://cnbc.com/2026/12/11/the-tech-download-nscale-financing.html")
_news3("AMZN", ["Dec 11: plans a $3B Ohio data center (Seeking Alpha); headwind: a New York City bill would upend its delivery business and other cities may follow (WSJ). +1.0% Friday"],
       [("Seeking Alpha · Amazon to invest $3B for data center in Ohio", "https://seekingalpha.com/news/4681682")])
_news3("BE", ["Dec 11: −2.4% on an up day as Nscale's financing scramble hit AI-power names (CNBC); a Seeking Alpha author upgraded it ('I may have underestimated the upside')"], [_NS11])
_news3("AVGO", ["Dec 11: +8.7% to $350.80, a 4th straight gain after the beat; investors bought it as the AI leader in the selloff (CNBC)"])
_news3("SKHY", ["Dec 11: will build a chip-packaging plant in Malaysia to meet AI demand (Nikkei Asia); fell more than 8% in Seoul on the Nscale scare, but the US shares rose 3.4%"],
       [("Nikkei Asia · SK Hynix to build chip-packaging plant in Malaysia", "https://asia.nikkei.com/business/tech/semiconductors/south-korea-s-sk-hynix-to-build-chip-packaging-plant-in-malaysia")])
_news3("LRCX", ["Dec 11: +2.4% as TSMC's November sales (+64%) showed AI spending continues (Seeking Alpha, Wedbush); Micron's Dec 17 report is the next memory-capex read"])
_news3("HPE", ["Dec 11: −3.7% on an up day as Dell fell about 8% on Nvidia's supply shift and a weaker PC outlook (Seeking Alpha, Barron's)"],
       [("Seeking Alpha · Dell falls nearly 8% amid Nvidia's supply shift", "https://seekingalpha.com/news/4681740-dell-falls-nearly-8-amid-nvidias-supply-shift-weakened-pc-market-outlook")])
_news3("SPCX", ["Dec 11: Morgan Stanley reiterated Overweight (under 12x 2028 earnings) and Barron's said it is behaving like a haven in the AI selloff; +4.0% to $144.76"],
       [_CN11, ("Barron's · Why SpaceX stock is behaving like a haven", "https://www.barrons.com/articles/spacex-stock-haven-ai-selloff-d1e1c179")])
_news3("TER", ["Dec 11: led the chip-equipment rebound, +6.8%, on TSMC's November sales (+64%) (Seeking Alpha, Wedbush)"])
_news3("NBIS", ["Dec 11: −6.6% as Nscale's financing scramble kept hitting the neoclouds (CNBC, FT)"], [_NS11])
_news3("CRWV", ["Dec 11: −7.2%; Nscale paused its 8 GW campus pending financing and Wells Fargo said credit risk is turning into project delays (CNBC)"], [_NS11])
_news3("IREN", ["Dec 11: −12.2%, the weakest on your lists; the FT says indebted AI builders face a financing squeeze"],
       [("FT · Low tide approaches for indebted AI builders", "https://www.ft.com/content/691b8278-63bc-494b-94fd-1854e84d4357")])
_news3("AKAM", ["Dec 11: Jefferies upgraded peer Cloudflare to Buy on an AI-inference inflection (CNBC); AKAM +1.3%"], [_CN11])
_news3("ORCL", ["Reports Mon Dec 14 after the close: guide adj EPS $1.85–$1.93, revenue +30–34%; cloud revenue and cash burn in focus (Seeking Alpha)"],
       [("Seeking Alpha · Oracle Q2 earnings on deck", "https://seekingalpha.com/news/4681656-oracle-q2-earnings-on-deck-cloud-revenue-cash-burn-in-focus")])
_news3("COIN", ["Dec 11: reported delays on some wire and direct-deposit transactions (Seeking Alpha); −3.0% with bitcoin near $46.7K"])
for _key, _lab, _names in LISTS:
    for _t in _names:
        _c = S[_t].get("catalysts", []); _h = [x for x in _c if x.startswith(_NOTE)]
        _h = sorted(_h, key=lambda x: 0 if "Dec 11" in x else 1)[:1]
        S[_t]["catalysts"] = _h + [x for x in _c if x not in _h and not x.startswith(_NOTE)][: 5 - len(_h)]

# ---------------- NOK (new on his Dip list Dec 15) ----------------
SEC_NOK = "https://www.sec.gov/Archives/edgar/data/924613/000110465926117972/tm2628115d1_6k.htm"
S["NOK"] = dict(
 name="Nokia", what="Network equipment (Finland; NYSE ADR): IP routing, optical networking (Infinera) and fixed access for AI data centers and telecoms, plus mobile radio (5G, AI-RAN).",
 results="Q3 2026 (reported Oct 22): net sales EUR 5.15B (about US$5.88B), +10% (+9% in constant currency); Network Infrastructure +15%, led by IP Networks +43% and Optical +18%; sales to AI & Cloud customers +123% and orders +118% (EUR 1.5B of new AI & Cloud orders). Comparable operating margin 11.7% (+220 bp); comparable EPS EUR 0.09 (reported EUR 0.03 after restructuring). Operating cash flow only EUR 95M vs EUR 597M a year ago; net cash EUR 2.58B (SEC 6-K). US$ at Nokia's 1.14 planning rate.",
 guide="2026 comparable operating profit EUR 2.1–2.6B (about US$2.4–3.0B), with the full year above the midpoint and Q4 sales +20–24% q/q; Network Infrastructure +12–14%. Free-cash-flow conversion cut to 35–55% as it adds EUR 400M of working capital and accelerates restructuring (EUR 1.1B of charges). Expects combined Optical and IP Networks to grow 25–30% in 2027 (SEC 6-K).",
 capex="2026 plan: EUR 750–850M (about US$855–970M), lowered on real-estate changes and timing; optical manufacturing expansion on track. Spent EUR 476M (about US$543M) in the first 9 months vs EUR 458M a year ago (SEC 6-K cash-flow statement).",
 partners=["Nvidia: AI-RAN platform; first AI-RAN call on a live network with T-Mobile and Nvidia (SEC 6-K)", "Google: optical and IP networks for its EUR 13B investment in Finland", "Infinera (acquired): integration done by end-2026, a year early, EUR 200M of net synergies"],
 catalysts=["Q4 report Thu Jan 28 (confirmed in Nokia's 2027 financial calendar, SEC 6-K Dec 1)",
            "Fell about 15% after its Oct 22 report on weak free cash flow (Seeking Alpha); among Europe's biggest losers Dec 11 on AI-chip worries (Bloomberg)",
            "Hyperscaler AI-networking orders; Ciena, Coherent and Arista reads"],
 macro="AI data-center networking spend, telecom operator capex, the euro, and US–China tariffs and export controls.",
 risks="Weak cash conversion and heavy restructuring; mobile radio is low-growth; telecom capex cycles; about 55% off its June high, so sentiment is fragile.",
 src=[("SEC 6-K · Q3 2026 interim report and 2026 outlook", SEC_NOK),
      ("SEC 6-K · 2027 financial calendar", "https://www.sec.gov/Archives/edgar/data/924613/000110465926132970/tm2630981d1_6k.htm"),
      ("Seeking Alpha · Nokia: crashing below the buy zone", "https://seekingalpha.com/article/4975722-nokia-crashing-below-the-buy-zone")])
S["NOK"]["profile"] = "Nokia (Espoo, Finland; NYSE ADRs) is one of the big three telecom-equipment makers. After buying Infinera it is repositioning around AI data-center connectivity: IP routers and optical links for hyperscalers, which more than doubled its AI & Cloud sales in 2026, alongside its legacy mobile-radio business, where it is building AI-RAN with Nvidia."

# ---------------- DEC 15 LISTS (47 names): Top 10 (LRCX #3, SPCX #5, NVDA up; HPE down); Portfolio 16 (NBIS #1, HPE #2); Dip 21 (NOK new #5, QCOM #4) ----------------
_DEC11L = {lab: list(ns) for _, lab, ns in LISTS}
LISTS = [
 ("top5", "Top 10", ["AMZN", "BE", "LRCX", "AVGO", "SPCX", "SKHY", "NVDA", "DRAM", "LYTE", "MRVL"]),
 ("portfolio", "2026 Portfolio", ["NBIS", "HPE", "AMAT", "KLAC", "TER", "ASX", "DOCN", "ARM", "VRT", "EWT", "APH", "CRDO", "INTC", "IONQ", "VICR", "CSCO"]),
 ("dips", "15–50% Dip", ["ALAB", "TSM", "CLS", "QCOM", "NOK", "DDOG", "NOW", "HOOD", "SNDK", "CBRS", "ORCL", "AKAM", "CRWV", "IREN", "NCLD", "VST", "GLW", "COIN", "CRCL", "BABA", "DKS"]),
]
_OLD11 = {t: (lab, i) for lab, ns in _DEC11L.items() for i, t in enumerate(ns, 1)}
for _key, _lab, _names in LISTS:
    for _i, _t in enumerate(_names, 1):
        _cats = [x for x in S[_t].get("catalysts", []) if not x.startswith(_NOTE)]
        if _t not in _OLD11:
            _h = [f"New on your lists Dec 15: {_lab} #{_i} of {len(_names)}"]
        elif _OLD11[_t][0] != _lab:
            _h = [f"Moved from the {_OLD11[_t][0]} to your {_lab} (#{_i} of {len(_names)}) Dec 15"]
        elif _OLD11[_t][1] != _i:
            _h = [f"Moved within your {_lab} to #{_i} of {len(_names)} (from #{_OLD11[_t][1]}) Dec 15"]
        else:
            _h = []
        S[_t]["catalysts"] = _h + _cats[: 5 - len(_h)]

_news3("ORCL", ["Dec 14 after the close: FQ2 revenue $22.1B vs $21.32B expected, adj. EPS $2.04 vs $1.89 (helped by a $2.7B Ampere-stake gain), cloud +80%, OCI +146%, Q3 guide above; about +6% after hours (CNBC). RPO $638B missed ~$692B; it says FY2030 plans are fully funded (WSJ)"],
       [("CNBC · Oracle beats, shares rise after hours", "https://www.cnbc.com/quotes/ORCL")][:0])
_news3("MRVL", ["Dec 14: BofA upgraded it to Buy with a $200 target, calling it a share gainer and saying the slide overcompensated for Lumentum-deal risk (CNBC, Seeking Alpha; Barron's: 'Why BofA loves Marvell after a 41% slide')"])
_news3("AMZN", ["Dec 14: Wells Fargo raised its target to $360 from $326 (Overweight) and sees hyperscaler capex accelerating in 2027 (CNBC); expanding data-center capacity in Singapore (MarketWatch)"])
_news3("SPCX", ["Dec 14: Wells Fargo kept Overweight but cut its target to $240 from $275 (CNBC); EU budget cuts may delay Europe's push to replace Starlink (Bloomberg); Starship Flight 16 targeted Dec 16 (FAA pending)"])
_news3("NVDA", ["Dec 14: BofA cut its target to $180 from $280 (Buy) and Evercore to $151; senators want Lutnick to revoke export licenses before his Dec 17 hearing (Washington Post, MarketWatch). −3.1%"])
_news3("CRWV", ["Dec 14: closed a $4.3B investment-grade financing facility backed by contracted demand (Barron's); leaves the Nasdaq-100 at the Dec 18 close"])
_news3("SKHY", ["Dec 14: −3.7% on a report that Samsung will start HBM4E production about three months early (Seeking Alpha); Nikkei Asia flags peak memory prices and China's CXMT as threats"])
_news3("DDOG", ["Dec 14: +6.4% as money rotated into software from chips, with no company news (Seeking Alpha)"])
for _t in ("LRCX", "AMAT", "KLAC"):
    _news3(_t, ["Dec 14: chip equipment led the selloff (LRCX −4.2%, AMAT −4.1%, KLAC −4.8%) on export-control pressure, the MATCH Act over ASML's China sales and the G20 (CNBC, MarketWatch)"])
for _key, _lab, _names in LISTS:
    for _t in _names:
        _c = S[_t].get("catalysts", []); _h = [x for x in _c if x.startswith(_NOTE)]
        _h = sorted(_h, key=lambda x: 0 if "Dec 15" in x else 1)[:1]
        S[_t]["catalysts"] = _h + [x for x in _c if x not in _h and not x.startswith(_NOTE)][: 5 - len(_h)]
_news3("QCOM", ["Dec 14: −4.7% with the chip selloff on export-control headlines and the Nvidia license fight (CNBC, MarketWatch)"])
S["ORCL"]["results"] = "Fiscal Q2 2027 (reported Dec 14 after the close): revenue $22.1B (+38%) vs $21.32B expected; adjusted EPS $2.04 vs $1.89, helped by a $2.7B gain on its Ampere stake; cloud revenue $14.3B (+80%) and OCI infrastructure +146% (CNBC). Remaining performance obligations $638B vs about $692B expected (WSJ). Shares rose about 6% after hours (CNBC)."
S["ORCL"]["guide"] = "Fiscal Q3 guidance above estimates on revenue and cloud (CNBC). Oracle says its investment plans through fiscal 2030 are fully funded with no new capital needed, and its Texas data center is complete (WSJ)."
for _t in ("QCOM", "ORCL"):
    _c = S[_t]["catalysts"]; _h = [x for x in _c if x.startswith(_NOTE)][:1]
    S[_t]["catalysts"] = _h + [x for x in _c if x not in _h and not x.startswith(_NOTE)][: 5 - len(_h)]
S["ORCL"]["catalysts"] = [c for c in S["ORCL"]["catalysts"] if not c.startswith("Reports Mon Dec 14")]
S["NOK"]["risks"] += " Nasdaq's consensus target ($16, 5 analysts) looks stale against a $7.49 price after the selloff, so treat it with caution."

# ---------------- SAP and BKNG (new on his Dip list Dec 18) ----------------
SEC_SAP = "https://www.sec.gov/Archives/edgar/data/1000184/000110465926118617/tm2628113d1_ex99-1.htm"
S["SAP"] = dict(
 name="SAP", what="The largest enterprise-software maker (Walldorf, Germany; NYSE ADR): cloud ERP (RISE/GROW with SAP), finance, supply-chain and HR apps, plus Business AI (Joule).",
 results="Q3 2026 (reported Oct 21): total revenue EUR 10.27B (about US$11.7B), +13% (+12% constant currency), the first quarter above EUR 10B; cloud revenue EUR 6.67B, +26%; Cloud ERP Suite +29%; current cloud backlog EUR 24.1B, +28%. Non-IFRS operating profit EUR 3.03B, +18% (margin 29.5%); free cash flow EUR 1.72B, +36% (SEC 6-K). US$ at about $1.14 per euro.",
 guide="2026: cloud revenue toward the upper end of EUR 25.8–26.2B (+23–25% constant currency); cloud and software revenue toward the upper end of EUR 36.3–36.8B; non-IFRS operating profit EUR 11.8–12.2B; free cash flow about EUR 10B. Expects total revenue growth to accelerate in 2027 (SEC 6-K).",
 capex="2026: EUR 521M (about US$0.6B) on intangible assets and property in the first 9 months vs EUR 559M a year ago (SEC 6-K cash-flow statement). Light, software-style capex; it spent EUR 1.83B on acquisitions and EUR 4.12B on buybacks in the same period.",
 partners=["Business AI (Joule agents) across its cloud ERP suite", "Hyperscaler partners for RISE with SAP cloud hosting", "Acquisitions: EUR 1.83B of business combinations in the first 9 months of 2026"],
 catalysts=["Q4 report late January (date not set; est.)", "Cloud backlog growth and 2027 guidance", "The AI-agents-vs-software-seats debate weighing on enterprise apps (see NOW)"],
 macro="Enterprise IT budgets, the euro, and fears that AI agents reduce software seat demand.",
 risks="Support revenue is shrinking as customers move to the cloud; AI-disruption worries for seat-based software; currency; about 20% off its 1-year high.",
 src=[("SEC 6-K · Q3 2026 quarterly statement and 2026 outlook", SEC_SAP)])
S["SAP"]["profile"] = "SAP SE (Walldorf, Germany; NYSE ADRs) makes the enterprise resource planning (ERP) software that runs finance, supply chains and HR at most large companies. It is moving customers to cloud subscriptions (RISE with SAP), where revenue grows about 25% a year, and adding Joule AI agents across the suite."

SEC_BKNG = "https://www.sec.gov/Archives/edgar/data/1075531/000107553126000044/q3-26bkngearningsrelease.htm"
S["BKNG"] = dict(
 name="Booking Holdings", what="The largest online-travel company: Booking.com, Priceline, Agoda, Kayak and OpenTable.",
 results="Q3 2026 (reported Nov 3): gross bookings $54.5B, +10%; room nights 345M, +7%; revenue $8.9B, −1% after a $900M FTC-related reduction (adjusted revenue $9.8B, +9%); adjusted EPS $4.66, +17%; adjusted EBITDA $4.6B, +9%; free cash flow $1.1B, −22% (SEC 8-K). Shares split 25-for-1 on Apr 2, 2026.",
 guide="Q4 2026: room nights +1–3%, gross bookings +2–4%, adjusted revenue +0–2%, adjusted EBITDA about flat; full-year 2026 gross bookings and adjusted revenue up high single digits, adjusted EPS up low-to-mid teens. Demand moderated late in Q3 and October was hit by Middle East disruptions and higher airfares (SEC 8-K).",
 capex="2026: $251M of property and equipment in the first 9 months vs $249M a year ago (SEC 8-K cash-flow statement). Asset-light; it returned $2.1B in buybacks in Q3 with $12.4B left, plus a $0.42 quarterly dividend.",
 partners=["AI trip-planning tools and collaborations with leading AI platforms (company release)", "Hotel, airline and restaurant partners across Booking.com, Priceline, Agoda, OpenTable"],
 catalysts=["Q4 report about late February (est.)", "Nov 13: issued new senior notes (SEC 8-K)", "Travel demand vs the Middle East conflict and airfares"],
 macro="Consumer travel spending, the dollar, oil and airfares, and Middle East disruption.",
 risks="Softer international travel and the Middle East conflict (company guidance); an FTC matter ($900M revenue reduction plus a $100M accrued loss); AI agents could disintermediate online travel agencies; about 30% off its 1-year high.",
 src=[("SEC 8-K · Q3 2026 results and Q4 guidance", SEC_BKNG)])
S["BKNG"]["profile"] = "Booking Holdings (Norwalk, Connecticut) runs Booking.com, the world's largest hotel and lodging marketplace, plus Priceline, Agoda, Kayak and OpenTable. It earns commissions on about $200B a year of travel bookings and is building AI trip-planning into its apps."

# ---------------- DEC 18 LISTS (42 names) ----------------
_DEC15L = {lab: list(ns) for _, lab, ns in LISTS}
LISTS = [
 ("top5", "Top 10", ["NVDA", "AVGO", "BE", "SKHY", "HPE", "NBIS", "DOCN", "LRCX", "MRVL", "LYTE"]),
 ("portfolio", "2026 Portfolio", ["AMZN", "SPCX", "CRDO", "DRAM", "ARM", "QCOM", "INTC", "AMAT", "KLAC", "ASX", "VRT", "APH", "IONQ", "IREN", "EWT"]),
 ("dips", "15–50% Dip", ["TER", "VICR", "NOK", "HOOD", "CRWV", "NOW", "SAP", "ORCL", "TSM", "CLS", "SNDK", "NCLD", "VST", "COIN", "BABA", "GLW", "BKNG"]),
]
_OLD15 = {t: (lab, i) for lab, ns in _DEC15L.items() for i, t in enumerate(ns, 1)}
for _key, _lab, _names in LISTS:
    for _i, _t in enumerate(_names, 1):
        _cats = [x for x in S[_t].get("catalysts", []) if not x.startswith(_NOTE)]
        if _t not in _OLD15:
            _h = [f"New on your lists Dec 18: {_lab} #{_i} of {len(_names)}"]
        elif _OLD15[_t][0] != _lab:
            _h = [f"Moved from the {_OLD15[_t][0]} to your {_lab} (#{_i} of {len(_names)}) Dec 18"]
        elif _OLD15[_t][1] != _i:
            _h = [f"Moved within your {_lab} to #{_i} of {len(_names)} (from #{_OLD15[_t][1]}) Dec 18"]
        else:
            _h = []
        S[_t]["catalysts"] = _h + _cats[: 5 - len(_h)]

_news3("NVDA", ["Dec 17: +11.8%, its best day since Huang's reinstatement, after Lutnick told the Senate Huang should not be indicted (CNBC); later Lutnick said Nvidia risks penalties (Bloomberg); senators want its board to testify by Jan 29"])
_news3("AVGO", ["Dec 17: +7.9% as Wells Fargo named it a top 2027 chip pick (Seeking Alpha, MarketWatch); Musk denied a Reuters report that SpaceX is building an AI chip with Broadcom (Bloomberg)"])
_news3("SKHY", ["Dec 17–18: Micron beat (revenue $63.61B) and guided Q2 to $68B ±$1.5B, a narrow beat; memory sold off Friday (CNBC), though Micron says HBM is sold out for 2027"])
_news3("LRCX", ["Dec 16–17: Samsung's up-to-$133B Texas plan, TSMC's $22.6B Texas fab and Micron's $25B New York site are equipment demand (Bloomberg, NYTimes, WSJ)"])
_news3("MRVL", ["Dec 17: +11% as Barron's named it a leader of the Anthropic-driven AI rally"])
_news3("AMZN", ["Dec 17: NYC passed the delivery-worker bill 41–8; Amazon warned of price increases (Bloomberg, WSJ)"])
_news3("SPCX", ["Dec 18: TD Cowen reiterated Buy ahead of Sunday's Starship launch window (CNBC)"])
_news3("CRDO", ["Dec 17: +15.7%, leading the S&P 500 (Barron's), after Piper's Overweight initiation"])
_news3("IREN", ["Dec 18: won ERCOT base-load classification for 3.2 GW of Texas projects (Seeking Alpha)"])
_news3("DRAM", ["Dec 18: −5% pre-market as memory fell after Micron's narrow guide beat (CNBC)"])
for _key, _lab, _names in LISTS:
    for _t in _names:
        _c = S[_t].get("catalysts", []); _h = [x for x in _c if x.startswith(_NOTE)]
        _h = sorted(_h, key=lambda x: 0 if "Dec 18" in x else 1)[:1]
        S[_t]["catalysts"] = _h + [x for x in _c if x not in _h and not x.startswith(_NOTE)][: 5 - len(_h)]

# ---------------- OKLO (new on his Dip list Dec 19) ----------------
SEC_OKLO = "https://www.sec.gov/Archives/edgar/data/1849056/000162828026071319/oklo-20260930.htm"
SEC_OKLO8K = "https://www.sec.gov/Archives/edgar/data/1849056/000184905626000055/oklo-20261111.htm"
S["OKLO"] = dict(
 name="Oklo", what="Advanced-nuclear developer (Santa Clara, California): Aurora metal-fueled fast-reactor powerhouses (15–75 MWe each), plus nuclear fuel recycling and fabrication and radioisotope production.",
 results="Q3 2026 (10-Q filed Nov 6): revenue $1.9M (radioisotopes; no power revenue yet); operating expenses $84.3M (R&D $41.6M, G&A $41.6M); loss from operations $71.0M; net loss $41.7M ($0.22 a share) after $27.9M of interest income. Cash, cash equivalents and marketable securities about $3.13B at Sep 30 (plus $81.9M restricted), up from $1.41B at Dec 31, after $2.25B net raised by selling 32.6M shares at the market this year at an average $70 (SEC 10-Q).",
 guide="No revenue or earnings guidance. Targets its first Aurora powerhouse (Aurora-ID, at Idaho National Laboratory) in 2028–2029, and says its cash covers at least the next 12 months (SEC 10-Q).",
 capex="2026: $280.9M of property, plant and equipment in the first 9 months vs $6.3M a year ago, plus $46.0M accrued but not yet paid at Sep 30 (SEC 10-Q cash-flow statement), for Aurora-ID, the Groves test reactor and fuel facilities. Spending ramps as Aurora-ID and the 1.2 GW Meta campus in Ohio move into construction.",
 partners=["Meta: Jan 5 prepayment agreement for a 1.2 GW power campus in Pike County, Ohio (SEC 10-Q)",
           "Switch: 12 GW master power agreement (Dec 2024); letters of intent with Equinix, Diamondback Energy and Prometheus Hyperscale",
           "Centrus: HALEU fuel deals Sep 30 (for Meta) and Nov 11 ($35M of prepayments, take-or-pay deliveries 2029–2031) (SEC 8-K)",
           "Kiewit, lead constructor for Aurora-ID; DOE and Los Alamos on fuel and reactor work; Lightbridge fuel collaboration (expanded Dec 17)"],
 catalysts=["Dec 17–18: +8.7% then +8.3% to $21.89 after an expanded Lightbridge collaboration on uranium supply, fuel testing at the Groves reactor, isotope-reactor fuel and recycling (Seeking Alpha)",
            "Groves Isotope Test Reactor (Lockhart, Texas) reached first criticality Aug 5, the first reactor under DOE's Reactor Pilot Program (SEC 10-Q)",
            "Aurora-ID approvals so far: DOE nuclear safety design (Feb), NRC principal design criteria (Apr), DOE preliminary safety analysis (Jun) (SEC 10-Q)",
            "Analysts: Guggenheim upgraded to Buy, $38 (Nov 20, CNBC); JPMorgan cut its target to $34 from $83 (Dec 11, CNBC via TipRanks)",
            "Q4 results and 10-K: date not set"],
 macro="AI data-center power demand, DOE and NRC licensing speed, HALEU fuel supply and interest rates: a long-dated, pre-revenue story.",
 risks="No power revenue until its first plant (2028–2029 target): first-of-a-kind cost and schedule risk, plus fuel supply. Heavy dilution (32.6M shares sold this year) and frequent insider sales (Form 4 and 144 filings through Dec 18). About $3.1B of cash backs a market value near $4.3B (195M shares). Down 79% from its Jan 9 high close of $105.31.",
 src=[("SEC 10-Q · Q3 2026", SEC_OKLO), ("SEC 8-K · Centrus HALEU agreement, Nov 17", SEC_OKLO8K),
      ("Seeking Alpha · Oklo posts another gain, climbs 9% (Dec 18)", "https://seekingalpha.com/news/4684755-oklo-posts-another-gain-climbs-9"),
      ("CNBC · Friday's biggest analyst calls (Nov 20)", "https://www.cnbc.com/2026/11/20/fridays-biggest-analyst-calls-like-anthropic.html")])
S["OKLO"]["profile"] = "Oklo (Santa Clara, California) is developing Aurora, small metal-fueled fast-reactor power plants of 15–75 megawatts each, to sell electricity to data centers, the military and industry under long-term contracts. It also recycles used nuclear fuel and makes radioisotopes. No plant runs yet: the first is targeted for 2028–2029 at Idaho National Laboratory, and Meta is backing a 1.2 GW campus in Ohio."

# Names added while Nasdaq's feed is down: no Nasdaq consensus, option data or earnings date yet
NOFEED = {"SAP", "BKNG", "OKLO"}

# ---------------- DEC 19 LISTS (43 names) ----------------
_DEC18L = {lab: list(ns) for _, lab, ns in LISTS}
LISTS = [
 ("top5", "Top 10", ["NVDA", "AVGO", "BE", "LRCX", "ORCL", "SKHY", "HPE", "IREN", "LYTE", "AMZN"]),
 ("portfolio", "2026 Portfolio", ["ARM", "DRAM", "SPCX", "MRVL", "DOCN", "QCOM", "NBIS", "IONQ", "AMAT", "KLAC", "ASX", "SNDK", "CRDO", "INTC", "VRT", "APH", "EWT"]),
 ("dips", "15–50% Dip", ["TER", "VICR", "NOK", "HOOD", "CRWV", "NOW", "OKLO", "SAP", "TSM", "CLS", "NCLD", "VST", "COIN", "BABA", "GLW", "BKNG"]),
]
_OLD18 = {t: (lab, i) for lab, ns in _DEC18L.items() for i, t in enumerate(ns, 1)}
for _key, _lab, _names in LISTS:
    for _i, _t in enumerate(_names, 1):
        _cats = [x for x in S[_t].get("catalysts", []) if not x.startswith(_NOTE)]
        if _t not in _OLD18:
            _h = [f"New on your lists Dec 19: {_lab} #{_i} of {len(_names)}"]
        elif _OLD18[_t][0] != _lab:
            _h = [f"Moved from the {_OLD18[_t][0]} to your {_lab} (#{_i} of {len(_names)}) Dec 19"]
        elif _OLD18[_t][1] != _i:
            _h = [f"Moved within your {_lab} to #{_i} of {len(_names)} (from #{_OLD18[_t][1]}) Dec 19"]
        else:
            _h = []
        S[_t]["catalysts"] = _h + _cats[: 5 - len(_h)]

# ================= JANUARY EDITION (built Dec 27; data at the Thu Dec 24 close) =================
NOFEED = set()  # consensus, option data and dates now come from the second data feed for every name
SECX = "https://www.sec.gov/Archives/edgar/data/"

# ---------------- XE (new on his Dip list Dec 21) ----------------
SEC_XE = SECX + "2088896/000119312526456633/xe-ex99_1.htm"
SEC_XEQ = SECX + "2088896/000119312526456659/xe-20260930.htm"
S["XE"] = dict(
 name="X-Energy", what="Advanced-nuclear developer: the Xe-100 high-temperature gas-cooled small modular reactor (80 MWe units, usually built in packs of four) and its own TRISO-X fuel. Backed by Amazon; listed in April 2026.",
 results="Q3 2026 (reported Nov 12): revenue and grant income $66.3M vs $30.4M a year ago; net loss $83.7M ($59.4M attributable, $0.21 a Class A share). Liquidity about $1.8B (cash $1.0B, short-term investments $0.5B, long-term $0.3B) with no debt (SEC 8-K).",
 guide="No revenue or earnings guidance: it is pre-commercial. Key dates are licensing and construction steps, not quarterly numbers. Next report about Mar 18 (est.).",
 capex="2026: $178.1M of property, plant and equipment in the first 9 months (SEC 10-Q cash-flow statement), mainly the TX-1 fuel plant in Oak Ridge, Tennessee, where vertical construction is complete (SEC 8-K).",
 partners=["Amazon: investor and customer; Dec 21 plan with Vistra for up to 12 Xe-100s (up to 960 MW) at Beaver Valley, Pennsylvania (Bloomberg, Seeking Alpha)",
           "Dow: NRC construction permit for the Long Mott plant at Seadrift, Texas, issued ahead of schedule (SEC 8-K)",
           "AEP: joint development agreement for a 960 MW Indiana project supported by Amazon; Fluor chosen for its second Xe-100 project (SEC 8-K)",
           "Centrica (UK Hartlepool project; UK design-assessment entry), Doosan and Alleima on reactor parts (SEC 8-K)"],
 catalysts=["Dec 21: up as much as 19% intraday on the Amazon/Vistra 12-reactor Pennsylvania plan, a study-stage agreement (Bloomberg)",
            "Dec 24: +7.39% to $10.75, extending a monthly gain of nearly 26%, with UK support for Hartlepool in the background (Seeking Alpha)",
            "UBS cut its target to $18 from $34 (Oct 21, CNBC via TipRanks); consensus $19.54 from 11 analysts",
            "Q4 report about Mar 18 (est.)"],
 macro="AI data-center power demand, NRC licensing speed, federal nuclear support and interest rates: a long-dated, pre-revenue story.",
 risks="No commercial power revenue until its first plants late this decade: first-of-a-kind cost and schedule risk, fuel supply and likely further share sales. About 71% below its post-IPO high.",
 src=[("SEC 8-K · Q3 2026 results", SEC_XE), ("SEC 10-Q · Q3 2026", SEC_XEQ),
      ("Bloomberg · X-Energy jumps on Amazon deal for 12 reactors (Dec 21)", "https://www.bloomberg.com/news/articles/2026-12-21/x-energy-surges-on-deal-to-power-amazon-s-ai-with-12-reactors"),
      ("Seeking Alpha · X-Energy advances 9% (Dec 24)", "https://seekingalpha.com/news/4686649-x-energy-advances-9-extending-strong-monthly-gains")])
S["XE"]["profile"] = "X-Energy (Rockville, Maryland) designs the Xe-100, a small high-temperature gas-cooled nuclear reactor, and makes its own TRISO-X pebble fuel. Amazon is an investor and anchor customer; Dow, AEP, Vistra and Centrica are project partners. It has no power revenue yet and lives on its $1.8B of cash."

# ---------------- BMNR (new on his Dip list Dec 21) ----------------
SEC_BMNR = SECX + "1829311/000149315226057580/ex99-1.htm"
SEC_BMNRK = SECX + "1829311/000162828026072846/bmnr-20260831.htm"
S["BMNR"] = dict(
 name="Bitmine Immersion", what="An ether-treasury company: it raises money by selling stock and buys and stakes ether (ETH), aiming to own 5% of the supply.",
 results="Fiscal 2026 (year to Aug 31; 10-K filed Nov 10): revenue $124.8M vs $6.1M, digital assets $14.58B at fair value, cash $545M, equity $15.12B (SEC 10-K). Dec 21 update: 6,115,953 ETH (5.00% of supply) plus 216 BTC, $211M of cash and securities and $285M of other stakes: $9.8B in total at $1,518 per ETH (SEC 8-K).",
 guide="No earnings guidance: value moves with ether. 5,227,037 ETH is staked ($7.9B), earning staking income through its MAVAN validator network (SEC 8-K). Next report about Jan 12 (est.).",
 capex="Negligible property spending ($0.4M in Sep 2025–May 2026, SEC 10-Q). Its real 'capex' is ether: holdings grew to 6.12M ETH by Dec 20 from the stock it sells (SEC 8-K).",
 partners=["Investors named by the company: ARK's Cathie Wood, Founders Fund, Pantera, Galaxy Digital, Kraken, DCG, Bill Miller III (SEC 8-K)",
           "MAVAN (Made in America Validator Network) staking operation",
           "Stakes in Beast Industries ($180M) and Eightco (ORBS, $54M) (SEC 8-K)"],
 catalysts=["Dec 21: reached its goal of 5% of all ether 17 months after starting; bought back 10,276 BMNP preferred shares ($0.97M) (SEC 8-K)",
            "Dec 23–24: chairman Tom Lee defended a $188M pay package (75% incentive-based) with shares down about 51% this year and about $11B of unrealized ether losses (CNBC)",
            "Dec 24: +3.40% with ether (+1.92%) (CNBC)",
            "Fiscal Q1 report about Jan 12 (est.); weekly Monday holdings 8-Ks"],
 macro="The ether price, crypto risk appetite, rates and the dollar.",
 risks="Ether volatility (about $1,518 at the Dec 20 count); a discount to net assets that can widen; share sales dilute holders; heavy pay for the chairman; only two analysts cover it (consensus $45.30). About 59% below its January high.",
 src=[("SEC 8-K · ETH holdings update (Dec 21)", SEC_BMNR), ("SEC 10-K · fiscal 2026", SEC_BMNRK),
      ("CNBC · Tom Lee defends $188M Bitmine pay package (Dec 23)", "https://www.cnbc.com/2026/12/23/tom-lee-bitmine-pay-package.html")])
S["BMNR"]["profile"] = "Bitmine Immersion Technologies (Norwalk, Connecticut), chaired by Tom Lee, turned from bitcoin mining into an ether treasury in mid-2025. It owns about 6.1M ETH, 5% of the supply, stakes most of it for income, and funds purchases by selling stock. Its share price trades with ether."

# ---------------- Results refresh (filed since the December edition) ----------------
SEC_HPE = SECX + "1645590/000164559026000097/ex-991x11232026x8k.htm"
S["HPE"]["results"] = "Fiscal Q4 2026 (Nov 23; quarter to Oct 31): revenue $14.5B, +50%; non-GAAP EPS $1.43 above its $1.20–1.30 outlook (GAAP $1.26); non-GAAP operating margin 16.9%; free cash flow $1.9B. Cloud & AI $11.3B (+68.6%; servers $8.8B, +94.7%; storage $1.5B, +33.8%); networking $3.1B (+12.3%) (SEC 8-K)."
S["HPE"]["guide"] = "Fiscal Q1 2027: revenue $14.0–14.6B (+51–57%), GAAP EPS $0.88–0.98; it said it is raising fiscal 2027 guidance (SEC 8-K). Memory costs are the margin swing. Next report about Mar 2 (est.)."
S["HPE"]["capex"] = "Fiscal 2026 (Oct year-end): $2.70B vs $2.29B in fiscal 2025 (SEC 10-K, filed Dec 14). It builds AI racks to order."
S["HPE"]["src"] = [("SEC 8-K · fiscal Q4 2026 results", SEC_HPE)] + S["HPE"]["src"][:3]
SEC_CIEN = SECX + "936395/000162828026078279/ex9912026q4earningspressre.htm"
S["CIEN"]["results"] = "Fiscal Q4 2026 (Dec 10): revenue $1.80B, +33%; fiscal 2026 revenue $6.47B, +36%. Adjusted EPS $1.89 vs about $2.07 expected (GAAP $1.47); adjusted gross margin 41.5% after an inventory charge of about 3.4 points (SEC 8-K, Seeking Alpha). Shares fell 6–11% that day (Seeking Alpha, CNBC)."
S["CIEN"]["guide"] = "Raised fiscal 2027 revenue guidance to $8.60B ±$200M (+33%); fiscal Q1 $1.85B ±$50M. New $5B buyback (SEC 8-K). Next report about Mar 11 (est.)."
S["CIEN"]["capex"] = "Fiscal 2026 (Oct year-end): $259.8M vs $140.8M in fiscal 2025 (SEC 10-K, filed Dec 11), adding optical capacity for AI demand. It also launched a $200M venture fund."
S["CIEN"]["catalysts"] = ["Dec 22: −7.4% as Coherent (−14%) and Lumentum (−10%) broke down; no Ciena news (Seeking Alpha)",
                          "Dec 10: fiscal Q4 missed on EPS (inventory charge) but raised fiscal 2027 revenue to $8.6B and added a $5B buyback (SEC 8-K)",
                          "Peer read: the Marvell–Lumentum deal review (Barron's: a possible China retaliation target)",
                          "Next report about Mar 11 (est.)"]
S["CIEN"]["src"] = [("SEC 8-K · fiscal Q4 2026 results", SEC_CIEN), ("Seeking Alpha · Ciena sinks amid mixed Q4 (Dec 10)", "https://seekingalpha.com/news/4681155-ciena-sinks-amid-mixed-q4-results-company-announces-new-5b-buyback"),
                    ("Seeking Alpha · Coherent slides 14% (Dec 22)", "https://seekingalpha.com/news/4685825-coherent-slides-14-amid-sector-retreat")]
SEC_BABA = SECX + "1577552/000110465926130115/tm2630263d1_ex99-1.htm"
S["BABA"]["results"] = "September quarter (Nov 19, 6-K): revenue RMB271.52B (US$40.50B), +10%; AI Cloud & Compute +53% (external cloud +64%), cloud EBITA margin 14.5%; net income RMB64.42B (US$9.61B), +213%; non-GAAP net income RMB19.91B (US$2.97B); free cash outflow RMB34.47B (US$5.14B) (SEC 6-K)."
S["BABA"]["guide"] = "Keeps spending beyond its 3-year AI plan; launched the T-Head Zhenwu V900 chip. CEO Wu expects cloud growth to slow to 30–45% before returning to 50%+ in 2028 (Bloomberg). Next report about Feb 17 (est.)."
S["BABA"]["capex"] = "September quarter: RMB50.48B (US$7.53B), +60% (SEC 6-K), mostly AI data centers and chips. As a foreign filer it reports quarterly via 6-K."
S["BABA"]["catalysts"] = ["Dec 23: the US–China trade truce was extended to Jul 10, 2027, removing the Jan 10 deadline (Seeking Alpha)",
                          "Dec 23–24: WSJ report of banned Nvidia hardware inside China; Megaspeed records include an Alibaba unit Washington blacklisted last month, which Alibaba disputes (Nikkei Asia)",
                          "Trump to sign the AI-chip export bill; Beijing threatens countermeasures (Nikkei Asia)",
                          "Next report about Feb 17 (est.)"]
S["BABA"]["src"] = [("SEC 6-K · September-quarter results", SEC_BABA), ("Seeking Alpha · US, China extend trade truce (Dec 23)", "https://seekingalpha.com/news/4686476-us-china-agree-to-extend-trade-truce-by-six-months")] + S["BABA"]["src"][:2]

# ---------------- Back on his lists Dec 21: BAC, C, MSTR, DDOG, CIEN (content refresh) ----------------
S["BAC"]["guide"] = "Expects 2027 net interest income up 8% or more (Seeking Alpha). Q4 report Fri Jan 15, before the open (confirmed)."
S["BAC"]["catalysts"] = ["Dec 23: Evercore named it a top financial pick for 2027, a value play with improving returns, 28% off its August high (CNBC)",
                         "Dec 22: the Fed kept its 2027 capital surcharge at the 2026 level (WSJ); Moynihan is raising AI-defense spending by $200M a quarter (Bloomberg)",
                         "Dec 17: JPMorgan cut its target to $56.50 from $59.50 (CNBC via TipRanks)",
                         "Q4 report Fri Jan 15, before the open: no options held into it"]
S["BAC"]["src"] = [("CNBC · Evercore 2027 picks, live updates (Dec 23)", "https://www.cnbc.com/2026/12/22/stock-market-today-live-updates.html"),
                   ("WSJ · BofA, JPMorgan capital requirements left unchanged (Dec 22)", "https://www.wsj.com/finance/regulation/bank-of-america-jpmorgan-capital-requirements-left-unchanged-ahead-of-new-rule-75ce5c1f")] + S["BAC"]["src"][:2]
S["BAC"]["capex"] = "Not a driver for a bank: it doesn't break out capex in its cash-flow statement. Moynihan says AI-defense (cyber) spending is rising by $200M a quarter (Bloomberg, Dec 22)."
S["C"]["guide"] = "Expects 2026 RoTCE above 11% with an efficiency ratio below 60% (Seeking Alpha). Q4 report Thu Jan 14, before the open (confirmed)."
S["C"]["catalysts"] = ["Dec 18: Oppenheimer upgraded to Outperform with a $156 target, calling it cheap near tangible book (CNBC)",
                       "Dec 3: Baird started it at Outperform, $145 (CNBC)",
                       "Bank stocks came off a record losing streak in mid-December (CNBC); the 10-year yield is above 5%",
                       "Q4 report Thu Jan 14, before the open: no options held into it"]
S["C"]["src"] = [("CNBC · Bank stocks get another upgrade (Dec 18)", "https://www.cnbc.com/2026/12/18/bank-stocks-get-upgrade-after-record-losing-streak-makes-them-cheap.html"),
                 ("CNBC · Baird starts Citigroup at Outperform (Dec 3)", "https://www.cnbc.com/2026/12/03/citigroup-baird-outperform-price-target.html")] + S["C"]["src"][:2]
SEC_MSTR = SECX + "1050446/000119312526504333/mstr-20261221.htm"
S["MSTR"]["capex"] = "Negligible property spending ($3.2M Jan–Sep, SEC 10-Q). Its real 'capex' is bitcoin: 855,000 BTC held at Dec 20, bought for $64.42B ($75,340 each). Week of Dec 14–20: bought 1,500 BTC for $68.3M and sold 10.9M MSTR shares for $629.5M, using $328.3M to buy back STRC preferred (SEC 8-K)."
S["MSTR"]["catalysts"] = ["Dec 24: +7.31% as bitcoin rebounded toward $50K; it later slipped to about $48,400 (Seeking Alpha)",
                          "Dec 22: +6.1% as bitcoin rallied on Anthropic research easing quantum-computing fears (CNBC)",
                          "Dec 21: 855,000 BTC at an average $75,340, above bitcoin's price, so the holdings sit at a loss; $1.0B of MSTR buyback room remains (SEC 8-K)",
                          "Q4 report about Feb 4 (est.); weekly Monday 8-Ks"]
S["MSTR"]["src"] = [("SEC 8-K · ATM and BTC update (Dec 21)", SEC_MSTR), ("Seeking Alpha · Strategy climbs 7% (Dec 24)", "https://seekingalpha.com/news/4686671-strategy-climbs-7-as-bitcoin-rebounds"),
                    ("CNBC · Bitcoin rallies on Anthropic research (Dec 22)", "https://www.cnbc.com/2026/12/22/bitcoin-rallies-after-as-anthropic-research-tempers-quantum-jitters.html")] + S["MSTR"]["src"][:1]
S["DDOG"]["catalysts"] = ["Dec 22: −3.8% with software and tech; no company news found",
                          "Dec 16: Mizuho cut its target to $275",
                          "Q4 report about Feb 11 (est.)",
                          "The AI-agents-vs-software-seats debate (see NOW, SAP)"]

# ---------------- The week of Dec 21–25 (his 16 outlets) ----------------
_W = [
 ("NVDA", ["Dec 21–24: Congress passed the chip-export package (House 331–0); S&P cut Nvidia to AA- (negative outlook); Trump told NBC 'I'm not going to do a veto' and will keep selling older chips (CNBC, Bloomberg, Euronews)",
           "Dec 23: +4.36% on a NYTimes report that SpaceX is on track to buy about $250B of Nvidia chips in 2027 (CNBC, Seeking Alpha); UBS reiterated Buy; Gerstner bought back in; Burry exited",
           "Mon Dec 28: Singapore charges Megaspeed (Nvidia is not charged) (Bloomberg, Nikkei Asia)"],
  [("CNBC · Nvidia credit rating cut by S&P (Dec 22)", "https://www.cnbc.com/2026/12/22/nvidia-nvda-downgrade.html"), ("Seeking Alpha · SpaceX on track to buy $250B of Nvidia chips (Dec 23)", "https://seekingalpha.com/news/4686028-spacex-on-track-to-buy-250b-nvidia-chips-next-year"), ("Bloomberg · Trump tells NBC he will sign chip export measure (Dec 24)", "https://www.bloomberg.com/news/articles/2026-12-24/trump-to-sign-new-export-controls-legislation-soon-nbc-reports")]),
 ("AVGO", ["Dec 23–24: Erste upgraded to Buy, UBS reiterated Buy; Michael Burry bought shares and long-dated calls; Wedbush says validating Samsung packaging gives it leverage (CNBC, Seeking Alpha)",
           "Dec 21–24: CEO Hock Tan sold about $17.2M of stock (Seeking Alpha); management did not reaffirm its $230B fiscal-2028 AI target (Seeking Alpha author)",
           "Dec 21: Morgan Stanley sees positive signs for the OpenAI 'Jalapeño' chip; JPMorgan named it a top 2027 chip pick (Seeking Alpha)"],
  [("CNBC · Burry buys Broadcom (Dec 24)", "https://www.cnbc.com/2026/12/24/michael-burry-buys-broadcom-says-it-is-natural-winner-as-nvidias-reign-fades.html"), ("Seeking Alpha · Erste upgrade (Dec 23)", "https://seekingalpha.com/news/4686109-broadcom-upgraded-to-buy-as-revenue-surges-margins-remain-stable-erste")]),
 ("BE", ["Dec 24: Barron's: an analyst calls Bloom his 'single best idea' for 2027; the stock still fell 2.34%",
         "Dec 21: UBS kept Buy and a $350 target, calling Oracle's Project Jupiter start-up an important catalyst (CNBC)",
         "Dec 23: +5.03% with no company news found"],
  [("Barron's · Bloom Energy 'single best idea' for 2027 (Dec 24)", "https://www.barrons.com/articles/bloom-energy-stock-2027-ai-nvidia-ed3f8cd4")]),
 ("LRCX", ["Dec 21–22: −3.1% then −5.8% as the MATCH Act would block chip-tool sales and servicing to China; Citi turned cautious and cut estimates 5–10% (Seeking Alpha, CNBC)",
           "Dec 24: Trump says he will sign; Seeking Alpha ranks Lam the most exposed tool maker (China about 35% of sales); rules not due until about May 2027",
           "Dec 23: ASML is lobbying for case-by-case licenses instead of a blanket ban (CNBC)"],
  [("Seeking Alpha · Lam sheds 7% on chip-export legislation (Dec 22)", "https://seekingalpha.com/news/4685932-lam-research-sheds-7-percent-amid-new-u-s-chip-export-legislation"), ("CNBC · ASML lobbying push (Dec 23)", "https://www.cnbc.com/2026/12/23/asml-ai-chip-export-bill-china.html")]),
 ("SKHY", ["Dec 24: −2.40% after committing about $10B (₩13.4T) to an outside-managed AI and semiconductor fund in 2027 (Bloomberg, CNBC)",
           "Dec 22: −4.6% after a 5.17% fall in Seoul on the export bill (CNBC)",
           "Korea's early-December exports stayed strong on AI chip demand (Bloomberg)"],
  [("Bloomberg · SK Hynix to commit $10B to AI fund (Dec 23)", "https://www.bloomberg.com/news/articles/2026-12-23/sk-hynix-to-commit-10-billion-to-ai-semiconductor-fund")]),
 ("HPE", ["Dec 24: +1.94% with no company news; it held up far better than chips during the Dec 22 selloff",
          "Nov 23: fiscal Q4 beat ($1.43 adjusted EPS) and it is raising fiscal 2027 guidance (SEC 8-K)"], []),
 ("AMZN", ["Dec 21: Instinct deal lets an outside AI agent shop Amazon; the FT says Meta and OpenAI tie-ins are being discussed, a possible threat to ad revenue (CNBC, FT)",
           "Dec 21: joined the X-Energy/Vistra plan for up to 12 reactors in Pennsylvania (Seeking Alpha); BofA and UBS reiterated Buy (CNBC)",
           "Dec 22: a judge blocked NYC's delivery-driver law (CNBC); near its 52-week high"],
  [("CNBC · Amazon strikes AI shopping deal with Instinct (Dec 21)", "https://www.cnbc.com/2026/12/21/amazon-instinct-ai-agent.html"), ("FT · Amazon opens door to AI shopping assistants", "https://www.ft.com/content/6489947b-c3c4-41b2-a175-f8d1b5427191")]),
 ("ORCL", ["Dec 21: Evercore ISI named Oracle a best 2027 idea after a +24% week (CNBC); the Project Jupiter gas pipeline slipped to May 2027",
           "Dec 24: +1.88% on a year-end return to tech (CNBC); debt ($163B) and OpenAI exposure stay the risks (Seeking Alpha)"],
  [("CNBC · Monday's biggest analyst calls (Dec 21)", "https://www.cnbc.com/2026/12/21/monday-big-wall-street-calls-from-stocks-like-nvidia.html")]),
 ("DRAM", ["Dec 22: −4.3% with SK Hynix and SanDisk on the export bill (CNBC); Dec 24: −1.27% with SK Hynix's fund news"], []),
 ("LYTE", ["Dec 22: −9.8% as Coherent (−14%) and Lumentum (−10%) broke down on curbs on Chinese use of US data centers (Seeking Alpha, CNBC)"],
  [("Seeking Alpha · Coherent slides 14% (Dec 22)", "https://seekingalpha.com/news/4685825-coherent-slides-14-amid-sector-retreat")]),
 ("NOW", ["Dec 24: +2.6% in the year-end tech bid; two Seeking Alpha authors disagree (one Strong Buy, one Hold); no company news"], []),
 ("IREN", ["Dec 21: Cantor cut its target to $24 from $47 (CNBC via TipRanks) as it downgraded neocloud peers; −4.8%",
           "Dec 24: +8.62% with no company news, after falling almost 11% in five days (Seeking Alpha)"],
  [("Seeking Alpha · IREN climbs 8% (Dec 24)", "https://seekingalpha.com/news/4686650-iren-limited-climbs-8-as-it-hopes-to-extend-its-gain")]),
 ("MRVL", ["Dec 22: −7.6% with Lumentum (−10%); Dec 23: Barron's says China could retaliate against the $115B Lumentum deal"],
  [("Barron's · China's retaliation target might be Marvell's Lumentum deal (Dec 23)", "https://www.barrons.com/articles/marvell-stock-lumentum-china-chip-exports-b06148a4")]),
 ("ARM", ["Dec 22: −5.1% with chips after the House passed the export package; no company news (CNBC)"], []),
 ("SPCX", ["Dec 22: first full Starship recovery (booster and ship caught) on Flight 16 (CNBC); BofA reiterated Buy, $275",
           "Dec 23: Stifel raised its target to $225 from $190 and Yorkville Ives to $250 from $225; CNBC lists six firms at $210–$300; +3.03%",
           "SpaceX confirmed it throttled Starlink in Ukraine; a House bill would pause its federal funds (CNBC, Barron's)"],
  [("CNBC · SpaceX double catch: what analysts say (Dec 23)", "https://www.cnbc.com/2026/12/23/spacex-historic-double-catch-analyst-reaction.html"), ("Seeking Alpha · Yorkville Ives ups target (Dec 23)", "https://seekingalpha.com/news/4686066-spacex-in-spotlight-as-yorkville-ives-ups-price-target-on-ai-prospects")]),
 ("NBIS", ["Dec 21: Cantor cut it to Neutral on capacity limits, the second downgrade in a week after Baird; −6.4% (CNBC)",
           "Dec 22: Reuters reported a $780M six-year AI-computing deal with Israel; the stock fell with neoclouds anyway"],
  [("Seeking Alpha · Nebius downgraded by Cantor (Dec 21)", "https://seekingalpha.com/news/4685054")]),
 ("IONQ", ["Dec 22: −9.0% after filing to register 3,450,179 shares for resale, following a 41% one-month gain (Seeking Alpha)"],
  [("Seeking Alpha · IonQ retreats on prospectus supplement (Dec 22)", "https://seekingalpha.com/news/4685841-ionq-retreats-about-8-amid-prospectus-supplement-filing")]),
 ("AMAT", ["Dec 21–22: −3.2% then −5.6% on the MATCH Act's tool-export limits and Citi's late-cycle caution; China is about 25% of sales (Seeking Alpha)"],
  [("Seeking Alpha · Applied retreats 6% (Dec 22)", "https://seekingalpha.com/news/4685931-applied-materials-retreats-6-percent-amid-citis-semiconductor-caution-and-chip-export-vote")]),
 ("KLAC", ["Dec 21–22: −3.8% then −5.9% on the same export bill and Citi's caution; China is about 35% of sales (Seeking Alpha)"],
  [("Seeking Alpha · Citi turns defensive on semiconductors (Dec 22)", "https://seekingalpha.com/news/4685691-citi-turns-defensive-on-semiconductors-as-cycle-enters-late-innings")]),
 ("VST", ["Dec 21: joint development agreement with Amazon and X-Energy for up to 12 Xe-100 reactors (960 MW) at Beaver Valley, Pennsylvania; CNBC had it up more than 6%"],
  [("Seeking Alpha · X-energy, Amazon, Vistra team up (Dec 21)", "https://seekingalpha.com/news/4684950-x-energy-amazon-vistra-team-up-on-960-mw-nuclear-project-in-pennsylvania")]),
 ("ASX", ["Dec 22: −4.6% with chips; packaging peer Amkor fell 7% (Seeking Alpha)"], []),
 ("SNDK", ["Dec 22: −6.0% with memory on the export bill; Micron recovered to −3.3% (CNBC)"], []),
 ("VRT", ["Dec 21: Trane agreed to buy cooling-tower maker Baltimore Aircoil for $6.75B, a data-center cooling read-through (Seeking Alpha); Dec 22: −6.9% with tech"],
  [("Seeking Alpha · Trane to buy Baltimore Aircoil (Dec 21)", "https://seekingalpha.com/news/4685020-trane-technologies-to-buy-baltimore-aircoil-in-6_75b-deal")]),
 ("CRDO", ["Dec 22: −7.5% in the optics selloff; Dec 23: +3.94%, and it named Jeff Richardson an independent director"], []),
 ("INTC", ["Dec 22: Reuters reported non-binding Chinese commitments (ByteDance, Alibaba, Tencent) for more than 2M Crescent Island AI chips, worth up to $22B; the stock fell anyway on the export bill (Seeking Alpha)"],
  [("Seeking Alpha · Intel wins China commitments up to $22B (Dec 22)", "https://seekingalpha.com/news/4685615-intel-wins-china-purchase-commitments-for-ai-chips-worth-up-to-22b-report")]),
 ("CLS", ["Dec 22: −6.9% with AI hardware, now more than 50% off its high; a Seeking Alpha author cut it to Hold on SB Energy and OpenAI schedules"], []),
 ("TER", ["Dec 22: −8.4%, among the largest drops on your lists, now 53.7% off its high, on the export bill (Seeking Alpha)"],
  [("Seeking Alpha · Teradyne slides 9% (Dec 22)", "https://seekingalpha.com/news/4685750-teradyne-slides-9-percent-amid-pressure-on-technology-and-semiconductor-shares")]),
 ("HOOD", ["Dec 21: the House cleared a ban on prediction contracts tied to war or death (Bloomberg); Dec 24: Barron's reports a Tesla-style CEO pay plan; November equity volume +7%, crypto −12% (Seeking Alpha)"], []),
 ("EWT", ["Dec 22: −4.1% as TSMC, its largest holding, fell about 3% in New York on the export bill"], []),
 ("CRWV", ["Dec 21: Cantor named it a top 2027 neocloud pick as it left the Nasdaq-100 (CNBC)",
           "Dec 23: +6.64% after Altimeter's Brad Gerstner said he bought back in after a 75% fall (CNBC)"],
  [("CNBC · Gerstner back into Nvidia and CoreWeave (Dec 23)", "https://www.cnbc.com/2026/12/23/nvidia-and-coreweave-too-cheap-to-ignore-says-altimeters-gerstner.html")]),
 ("OKLO", ["Dec 21: Barron's says Amazon's X-Energy project throws beaten-down nuclear names a lifeline; Dec 22: −6.8% with no news"],
  [("Barron's · Amazon throws X-Energy, Oklo a lifeline (Dec 21)", "https://www.barrons.com/articles/x-energy-stock-amazon-vistra-nuclear-bf8e5bab")]),
 ("SAP", ["Dec 22: in exclusive talks to buy AI planning startup Pigment for about $3B, its biggest deal under CEO Klein; closing expected in the first half of 2027 (CNBC, Bloomberg)"],
  [("CNBC · SAP looks to catch up in AI with Pigment deal (Dec 22)", "https://www.cnbc.com/2026/12/22/sap-agrees-to-buy-ai-business-planning-startup-pigment.html")]),
 ("TSM", ["Q4 report confirmed for Thu Jan 14, 2027 (2:00 PM Taiwan, 1:00 AM ET); quiet period Jan 4–13; Q4 revenue guide $52.3–54.3B (company IR)",
          "Dec 22: −3.1% on the export package (CNBC)"], []),
 ("NCLD", ["Dec 21–22: −5.5% and −4.3% with Nebius, IREN and CoreWeave; Dec 23: +4.03% as its holdings rebounded"], []),
 ("COIN", ["Dec 22: KBW cut it to Market Perform on valuation and prefers Bullish (CNBC)",
           "Dec 24: +3.4% as bitcoin rose about 5.5% toward $49,750; it published a 2027 outlook on tokenization and stablecoins (CNBC, Seeking Alpha)"],
  [("CNBC · KBW downgrades Coinbase (Dec 22)", "https://www.cnbc.com/2026/12/22/kbw-downgrades-coinbase.html")]),
 ("GLW", ["Dec 22: −3.4% with optics after Coherent and Lumentum fell; no company news. Q4 report Tue Jan 27, before the open"], []),
 ("BKNG", ["No company news in the outlets Dec 21–24; travel demand and the Middle East remain the swing factors"], []),
]
for _t, _items, _srcs in _W:
    _news3(_t, _items, _srcs)

# ---------------- DEC 21 LISTS (50 names) ----------------
_DEC19L = {lab: list(ns) for _, lab, ns in LISTS}
LISTS = [
 ("top5", "Top 10", ["NVDA", "AVGO", "BE", "LRCX", "SKHY", "HPE", "AMZN", "DRAM", "ORCL", "LYTE"]),
 ("portfolio", "2026 Portfolio", ["NOW", "IREN", "MRVL", "ARM", "SPCX", "NOK", "DOCN", "QCOM", "NBIS", "IONQ", "AMAT", "KLAC", "VST", "ASX", "SNDK", "VRT", "CRDO", "INTC", "APH"]),
 ("dips", "15–50% Dip", ["CLS", "CIEN", "DDOG", "TER", "VICR", "HOOD", "EWT", "XE", "CRWV", "OKLO", "SAP", "TSM", "NCLD", "BAC", "C", "COIN", "BABA", "GLW", "BKNG", "BMNR", "MSTR"]),
]
_OLD19 = {t: (lab, i) for lab, ns in _DEC19L.items() for i, t in enumerate(ns, 1)}
for _key, _lab, _names in LISTS:
    for _i, _t in enumerate(_names, 1):
        _cats = [x for x in S[_t].get("catalysts", []) if not x.startswith(_NOTE)]
        if _t not in _OLD19:
            _h = [f"New on your lists Dec 21: {_lab} #{_i} of {len(_names)}"]
        elif _OLD19[_t][0] != _lab:
            _h = [f"Moved from the {_OLD19[_t][0]} to your {_lab} (#{_i} of {len(_names)}) Dec 21"]
        elif _OLD19[_t][1] != _i:
            _h = [f"Moved within your {_lab} to #{_i} of {len(_names)} (from #{_OLD19[_t][1]}) Dec 21"]
        else:
            _h = []
        S[_t]["catalysts"] = _h + _cats[: 5 - len(_h)]

S["NOK"]["risks"] = S["NOK"]["risks"].split(" Nasdaq's consensus target")[0]
S["TER"]["catalysts"] = [x.replace("(Nasdaq estimate, not confirmed)", "(est., not confirmed)") for x in S["TER"]["catalysts"]]

# ---------------- DEC 30 LISTS (51 names) ----------------
# BIDU new on his Dip list; ALAB back on it; BKNG not on his Dec 30 screenshots (removed pending his confirmation).
SEC_BIDU = SEC_ + "1329099/000119312526462286/d767848dex991.htm"
SEC_BIDUD = SEC_ + "1329099/000119312526492626/d187459dex991.htm"
S["BIDU"] = dict(
 name="Baidu", what="China's search leader turned full-stack AI company: ERNIE models, AI Cloud Infra (GPU cloud, Qianfan model platform), its own Kunlunxin AI chips and the Apollo Go robotaxi; also owns most of iQIYI.",
 results="Q3 2026 (Nov 16, SEC 6-K): revenue RMB30.8B ($4.60B), −1%; Baidu General Business RMB25.0B, +1%, back to growth. AI Cloud Infra RMB8.2B, +94% (GPU Cloud +191%); online marketing RMB11.9B, −22%. Operating margin 2% (non-GAAP 6%); non-GAAP EPS RMB6.78 ($1.01) per ADS; operating cash flow RMB2.8B ($414M).",
 guide="No numeric guidance. Management will keep 'investing decisively' in AI with a focus on returns; Kunlunxin's M100 inference chip is due for volume production by the end of 2026. Next report about Feb 25 (est.).",
 capex="2026: Q3 capex RMB7.3B ($1.10B) vs RMB3.4B a year ago, after RMB11.4B in Q2 (SEC 6-K cash-flow table), so free cash flow was −RMB4.6B in Q3. Spending is AI data centers and chips; as a foreign filer it reports quarterly via 6-K.",
 partners=["Qianfan MaaS: external token usage +1,159% y/y; Token Exchange marketplace for AI model providers launched at Baidu World (Nov)",
           "Apollo Go robotaxi: Shenzhen driverless rides +170% q/q, Dubai fleet doubled, open-road testing in London (Q3 release)"],
 catalysts=["New on your lists Dec 30: 15–50% Dip #19 of 22",
            "Dec 10: first-ever cash dividend, about $150M or $0.44 per ADS, record date Dec 31, ADS payment about Feb 3 (SEC 6-K); shares rose 8% the next day (Seeking Alpha)",
            "Buybacks continuing through December (HKEX returns filed as 6-Ks Dec 16, 22 and 30); $373M returned in 2026 through Q3",
            "Q4 report about Feb 25 (est.)"],
 macro="China's economy and ad market, US–China chip policy (the Jan 1 US export law; China expected to retaliate in small steps, Bloomberg) and access to AI chips, which is why it builds its own.",
 risks="Online marketing is shrinking fast (−22%), margins are thin while AI spending runs ahead of cash flow, and US export rules limit its chip supply. At its Dec 24 close it was about 62% below its Jan 2026 high and set a new 52-week low on Dec 29 (CNBC quote page).",
 src=[("SEC 6-K · Q3 2026 results", SEC_BIDU), ("SEC 6-K · inaugural cash dividend (Dec 10)", SEC_BIDUD),
      ("Seeking Alpha · Baidu climbs 8% after inaugural dividend", "https://seekingalpha.com/news/4681723-baidu-climbs-8-percent-a-day-after-announcing-inaugural-cash-dividend"),
      ("Seeking Alpha · Baidu and Alibaba: from breakouts to breakdowns", "https://seekingalpha.com/article/4968899-baidu-alibaba-from-breakouts-to-breakdowns")])
S["BIDU"]["profile"] = "Baidu (Beijing) runs China's largest search engine and has rebuilt itself around AI: its ERNIE foundation models, AI Cloud Infra (GPU cloud rental and the Qianfan model platform), in-house Kunlunxin AI chips and Apollo Go, one of the world's largest robotaxi services. It also controls the iQIYI video platform."
PROFILE["BIDU"] = S["BIDU"]["profile"]
CAPEX26["BIDU"] = S["BIDU"]["capex"]

_news3("ALAB", ["Dec 15–16: Piper Sandler started it at Overweight with a $220 target and it jumped 12% in a tech rally; a four-day run took it to $240.62 on Dec 18 (Seeking Alpha)",
                "Dec 21: fell 8%, giving back part of that run (Seeking Alpha); closed $207.05 Dec 24"],
       [("Seeking Alpha · Piper Sandler initiation, +12% (Dec 16)", "https://seekingalpha.com/news/4683544-astera-labs-gains-12-amid-tech-rally-piper-sandler-coverage-initiation"),
        ("Seeking Alpha · Astera Labs retreats 8% (Dec 21)", "https://seekingalpha.com/news/4685188-astera-labs-retreats-8-giving-back-part-of-recent-four-day-gain")])
S["ALAB"]["risks"] = "Customer concentration; insider selling (directors sold Dec 1–4, Seeking Alpha); a high valuation; about 59% below its June high, and it swings 5–15% a day with AI-hardware sentiment (20-day realized volatility near 100%)."
S["ALAB"]["guide"] = S["ALAB"]["guide"].replace("Aries 7 sampling in Q4.", "Aries 7 sampling in Q4. Next report about Feb 9 (est.).")

_DEC21L = {lab: list(ns) for _, lab, ns in LISTS}
LISTS = [
 ("top5", "Top 10", ["NVDA", "AVGO", "BE", "SPCX", "AMZN", "MRVL", "HPE", "LRCX", "SKHY", "DRAM"]),
 ("portfolio", "2026 Portfolio", ["INTC", "IREN", "AMAT", "ARM", "LYTE", "ORCL", "NOW", "DOCN", "NBIS", "VRT", "VST", "NOK", "QCOM", "IONQ", "SNDK", "KLAC", "ASX", "CRDO", "APH"]),
 ("dips", "15–50% Dip", ["ALAB", "EWT", "DDOG", "CLS", "CIEN", "TSM", "TER", "VICR", "HOOD", "OKLO", "CRWV", "XE", "SAP", "NCLD", "BAC", "C", "COIN", "BABA", "BIDU", "GLW", "BMNR", "MSTR"]),
]
_OLD21 = {t: (lab, i) for lab, ns in _DEC21L.items() for i, t in enumerate(ns, 1)}
for _key, _lab, _names in LISTS:
    for _i, _t in enumerate(_names, 1):
        _cats = [x for x in S[_t].get("catalysts", []) if not x.startswith(_NOTE)]
        if _t not in _OLD21:
            _h = [f"{'Back' if _t == 'ALAB' else 'New'} on your lists Dec 30: {_lab} #{_i} of {len(_names)}"]
        elif _OLD21[_t][0] != _lab:
            _h = [f"Moved from the {_OLD21[_t][0]} to your {_lab} (#{_i} of {len(_names)}) Dec 30"]
        elif _OLD21[_t][1] != _i:
            _h = [f"Moved within your {_lab} to #{_i} of {len(_names)} (from #{_OLD21[_t][1]}) Dec 30"]
        else:
            _h = []
        S[_t]["catalysts"] = _h + _cats[: 5 - len(_h)]
