# NOTES — news-image-20261125 r3

## What was built

A one-page newspaper, `entry.png` (1024×1024, drawn from scratch with
`render.py` + Pillow, DejaVu `.ttf` fonts in `fonts/`), summing up
Wednesday 25 November 2026 in 35 stories from 7 regions:

- Masthead "THE WORLD TODAY" + date, sub-headline, and the count proof
  "35 STORIES • 7 REGIONS • 13 DRAWN • 22 ALSO LISTED".
- A region bar whose segments add up to 35 (Middle East 5, North America 9,
  Asia 10, Europe 7, South America 2, Africa 1, Oceania 1).
- A big-number strip: 76 hostages freed, KOSPI −6.16%, 14 tariff partners,
  Brent $90.72 (−0.6%), 800+ charged.
- The consensus trio, drawn large: (1) two tankers mined and burning in the
  Strait of Hormuz, IRGC claim, third tanker claimed later, no independent
  confirmation; (2) the US Section 301 tariff proposal on 14 partners
  (China 20%, EU 15%, Vietnam 20%, India 17%; hearing 25 Jan 2027);
  (3) the Asia AI sell-off — KOSPI −6.16% to 4,697.51, Samsung −9.9%,
  SK Hynix −11.1%, SoftBank −14.8%; the US chip index SOX fell about 8%
  in the morning and closed near −0.7%; Nasdaq −0.62% at the close.
- "THE DAY IN UTC" timeline (5 timed items), 10 more drawn stories
  (13 drawn in total), a "WHERE IT HAPPENED" world map with numbered pins,
  and the numbered list "ALSO ON WEDNESDAY 25 NOVEMBER — 14–35".
- A red-framed DATE CHECK box naming stories deliberately left out because
  they were first reported before 25 Nov, plus items that had not happened
  yet. Every story carries a CONFIRMED / OFFICIAL / REPORTED / CLAIM pill
  and a named source; the footer explains the "HOW SURE" scale.

## What r3 fixes vs r2

r2 wrote, of the chip rout, "Nasdaq −0.62% after an 8% morning plunge" —
wrong on two counts: the ~8% morning plunge was the Philadelphia
Semiconductor Index (SOX), not the Nasdaq, and the clause repeated itself.
r3 states it correctly and footnotes it in the chart itself: SOX fell
about 8% in the morning and recovered to about −0.7% at the close;
Nasdaq −0.62% at the close, with no link to the morning plunge.

## Round-2 repair (Gemini second opinion, 26 Nov 2026)

- Grid short-blurbs that were cut with "…" on line 2 were rewritten so the
  wrap fits in two lines with room to spare (no `trunc()`/layout change):
  #5 "Police free all 76 hostages in Cartagena unhurt.", #7 "Huawei
  welcomes racketeering acquittal.", #9 "FinCEN probes a cyber incident
  after the CIA breach.", #12 "30+ nations tell Russia: stop chemicals."
  Verified: all 10 blurbs now wrap to 2 lines, line 2 max 107 px.
- Icons #5/#6 pulled back inside their 46x30 box: the #5 check tip moved
  from cx+23 to cx+20 (was 1 px past the box edge, 2 px from "AFP /
  Reuters"); the #6 antenna shortened so its beacon sits on the tower
  inside the box (it used to poke 5 px above the cell) and the burst
  dashes shortened 2 px (now 7 px clear of "Saudi Civil Defence").

- Huawei: convicted by a US jury Tue 24 Nov on 10 of 12 counts (Reuters,
  CNN); on Wed 25 Nov Huawei said from Shenzhen it welcomes the
  racketeering acquittal and will fight the remaining counts; sentencing
  set for 14 Sep 2027 (Reuters).
- FinCEN: the Treasury's Financial Crimes Enforcement Network said Wed
  25 Nov it is investigating a cyber incident, a limited set of its
  systems affected, a day after the CIA breach was reported
  (BleepingComputer, updated 25 Nov 12:09 EST).
- Huang: Nvidia's board reinstated Jensen Huang as CEO Mon 23 Nov
  (NY Post, ExecReview, DigitalTrends); his apology to staff was Tue
  24 Nov, so neither is a 25 Nov story and both are left out of the
  count — see the DATE CHECK box.
- SOX: fell about 8% in the morning Wed 25 Nov, then closed near -0.7%
  (TECHi); the -7.88% close on Tue 24 Nov was a different session.
- LUCAS: a real type of US drone per Iran's claim (IRIB / GlobalSecurity);
  announced Tue 24 Nov 21:45 GMT, widely reported 25 Nov.
- Hormuz: Reuters (25 Nov), IRNA via OilPrice/AnewZ; third tanker via
  Fars, quoted by Reuters 26 Nov. No independent confirmation anywhere.
- Tariffs: Reuters, CNN, USTR announcement 25 Nov; rates table via JD Supra
  (China 20% / up to 40% if the truce fails; EU 15% / up to 20%;
  Vietnam 20% / 35%; India 17% / 25%; hearing 25 Jan 2027).
- Markets: Korea Exchange via MoneyToday/TECHi (KOSPI −6.16% to 4,697.51;
  Samsung −9.87%; SK Hynix −11.05%; 5-minute sidecar halt at 09:09 Seoul);
  Nikkei −2.78% to 57,011.62, SoftBank −14.83%, Taiex −4.80% (AsiaToday);
  SOX −8.0% intraday to −0.65%/−0.7% close at 8,774.86, Nasdaq −0.62% to
  23,585.80, Dow +0.33%, S&P −0.25% (TECHi, TradingKey, Seeking Alpha).
- Brent $90.72, −0.60% (STARTRADER market graphic, 25 Nov).
- Cartagena: 76 hostages freed, 17-hour siege, 1 captor killed
  (AFP via Reuters; Arab News; Maximini).
- Shenzhou-24: launched 25 Nov 00:18 UTC, docked 03:56 UTC; crew Tang
  Hongbo, Wu Yi, Muhammad Zeeshan Ali — first Pakistani in orbit, first
  foreign astronaut on Tiangong (AP, CMSA, SpacePolicyOnline, Wikipedia).
- Remaining stories: Reuters wires of 25 Nov 2026 as listed per story
  (DOJ 800+ defendants / 400 cases; Bangladesh wage +36% to $139;
  Golden Dragon ~3,000 troops; 30+ nations on Russian chemical agents;
  CIA/ODNI breach; Houthi strike on Riyadh tower, 11 wounded; and others).

## Limits

- The "~60% of US imports" figure sometimes quoted for the tariff plan
  could not be verified against a primary source, so it is not on the cover.
- The Hormuz mine claims rest on Iranian statements only; the cover labels
  them CLAIM and says so in the trio blurb and the DATE CHECK.
- The world map is schematic (hand-drawn continent outlines), not a survey
  map; pin positions are approximate.
- Small-print items (the ALSO list, footer) are dense by design — the
  winner-cover pattern this entry follows is a dense broadsheet.
