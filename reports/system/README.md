# Scan system: focus algorithm (focus-v6, Dec 21 2026)

These are copies of the code the app's scan jobs load from the DB (`code/newsfeed`, `code/buildscan`, `code/scanguide`).

- `newsfeed.py` harvests news **name-first**:
  - Every listed name gets its own searches: three for each Top 10 name, two for the others.
  - Outlet feeds are kept only when a headline mentions a listed name, a key peer, or a Rule-3/policy macro item.
  - Each headline is scored, and all 43 names are ranked in a FOCUS table.
  - Each name gets a signal: LEAD (news not yet priced in), DIVERGENCE (news and price disagree), UNEXPLAINED (a 3%+ move with no cause), PRICED, or QUIET.
- `buildscan.py` builds the scan doc:
  - It attaches the FOCUS table.
  - It drops idea cards for names that aren't on the lists.
  - It refuses to finish until every lead is addressed, with either a card or a "checked" note.
  - It fills in 52-week highs and earnings dates from the lists/conviction meta when the price doc lacks them.
- `scanguide.md` holds the shared instructions the Morning, Midday and Close scans follow.
