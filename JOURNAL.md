# Journal

## 2026-10-28 · setup
- Built v1: 3-hourly snapshots of five hubs, trade inference, a paper portfolio of 5B at Jita
  4-4, simulated sessions (1–2 weekday + 1–2 weekend, PT), slow station-trading strategy.
- Assumptions to validate against live data: `alpha=0.6`, `gone_weight=0.8`, 48 h session gap.
- Data warmup: no trading until 20 h of data has been collected; stats get better over 7 days.
- Next review: check that the runs are healthy, that the trade counts look plausible (compare
  Jita's daily units with known volumes for common items), and which hubs score best.

## 2026-10-28 · cadence
- The repo is public during practice (unlimited free Actions minutes), so collection runs every 2 hours.
  Before going live: make it private and switch back to 3-hourly (see README).
- First live runs: about 600k orders across the five hubs, about 90 s per run, about 916 ESI calls.

## 2026-10-28 · v2: imports, time of day, faster checklist, speculation
- The first live diff worked: about 6.4k inferred trades in Jita over 1.2 h; the other hubs scale down as expected.
- Added the import strategy (Jita → auto-chosen hub, jump clone each session, courier estimates),
  rival activity per 6-hour UTC block weighted by your session times, checklists grouped and
  sorted to match the in-game windows with exact prices, spec positions via `state/spec.json`,
  and results split by strategy.
- Reset `state/metrics.csv` to the new columns (it held only no-trade warmup rows).
- Next: once warmed up, check that the import candidates are real items with sane m³ and margins,
  and verify the courier prices (CHECKS.md section 6).

## 2026-10-28 · real courier prices
- PushX (pushx.net/rates.php): 1.5M/warp up to 1.5B collateral → per contract from Jita: Amarr 69M,
  Dodixie 24M, Rens 39M, Hek 30M. Red Frog API: 73M / 35M / 53M / 43M (≤1.5B, ≤845k m³, up to 7 days).
- The model now charges per contract (≤1.5B, ≤62.5k m³ each), up to 2 contracts per session, and ships
  only when the contracts are ≥60% full. The old guesses badly underpriced Amarr (about 4.6% of
  cargo value per full contract versus 1.6% for Dodixie), so expect Dodixie or Hek to win the import-hub choice.

## 2026-10-28 · hub market sizes (user asked to weigh volume, not just shipping cost)
- ESI region history, last 30 days, 160 typical import items (1M–1B ISK/unit): daily ISK traded as a share
  of Jita: Amarr 8.2%, Dodixie 3.5%, Hek 1.7%, Rens 1.3%. Median item per day: Amarr 465M, Dodixie 146M,
  Hek 88M, Rens 79M.
- Full PushX contract cost as a share of cargo value: Amarr 4.6%, Dodixie 1.6%, Hek 2.0%, Rens 2.6%.
- Import scoring already scales by destination sales × time on top of the book; the summary now also
  shows each hub's market size. Added `python -m trader.calibrate` to check our inferred volumes
  against the official history (weekly, in REVIEW.md).
- Hypothesis: Dodixie (cheap shipping, mid volume) or Amarr (big but pricey to ship) will win;
  Rens and Hek only if their margins are much wider. Check the hub comparison after 2–3 days of data.

## 2026-10-28 · shelf-space ranking (user's store analogy)
- New items are now ranked by profit/day ÷ the item's largest share of a scarce resource: order slots
  (station 2, import 1), ISK tied up (stock covering the gaps between sessions), or player seconds per
  session. Fast, low-margin sellers win when slots or time bind; high-margin ones win when ISK binds.
- The summary shows shelf use (slots, ISK deployed, plan minutes) and which resource each top candidate
  leans on. Watch which one sits near 100%; that's where more capacity (Wholesale skills, more capital,
  a smaller checklist) would pay.

## 2026-10-28 · deep dive changes
- Added guards: plan sell prices capped at recent trade VWAP + 5% (anti-pump), no new buys when trade
  prices fell >10% (falling knives), and selling into buy orders when that nets ≥97% of listing.
- Added parallel experiments: `no_imports` and `loose` portfolios trade the same data and sessions.
  Promote whatever beats main for about 2 weeks.
- Queued in STRATEGY.md: exports (reverse trip), seeding empty markets, Perimeter structure buy orders,
  and the sales-tax question (7.5% vs 8% base).

## 2026-10-28 · cornerability scanner (read-only)
- The user asked when market manipulation becomes viable. Answer: not now. Supply refills, we can't
  defend a corner with 2–4 logins a week, and paper trading can't simulate the market's reaction.
  Revisit at about 20B with a small live test (about 5%).
- Added `trader/corners.py`: per hub, the cheapest buy-out of up to 20 sell orders, relisted just under
  the next order (capped at import parity, or 1.5× VWAP in Jita). Flags ROI ≥15%, sells within 10 days
  of demand, ≤3 rival updates/day. Top 10 in the summary; daily top 50 in data/corners/.
- Later: compare flagged items' prices 1–2 weeks on. Did they hold (cornerable) or refill?

## 2026-10-29 · schedule and skills
- GitHub's schedule only started firing after the user edited market.yml (00:00 and 05:49 UTC runs), and it
  still drops slots. Asked the user to add an odd-hour backup cron line themselves.
- Skill plan from ESI data: about 4.04M SP (Trade/Retail/Marketing/Daytrading/Accounting/BR/ABR V,
  Wholesale IV, IP I, IS III, Social I, Contracting II). About 80 days on Omega with a Cha/Mem remap.
  AIR gives 0.75–1.5M SP. Alpha can't train Retail or Accounting, so the trader must be Omega.

## 2026-11-03 · review (recovered: the review's push was refused, so this entry was copied from its transcript)
- Health OK. Net worth 4.98B (−0.48% over 5.9 d), realized −24.2M (broker fees only, no sales yet); 95% of ISK
  deployed (1.6B escrow, 3.1B in transit to Amarr), 7/113 slots. Last session Sat 31 Oct.
- Calibration: median inferred/official ratio 0.42 (Jita), 0.43 (Amarr). Stable and below 1; gone_weight unchanged.
- Variants: no_imports −1.42% vs main −0.48%; loose identical to main. Too early to promote anything.
- Fixed since: calibrate crash (numpy int), and a checklist crash on a blank item name (failed runs 16–17 on Oct 31).
- Infra: GitHub starts the workflow only about every 6 h despite the 2 h cron (asked the user for the
  cron-job.org trigger). The review routine has no repo source, so it can't push (user to add the repo).
- 2026-11-04 · review push test OK

## 2026-11-04 · in-game checks
- Verified: 3% broker / 7.5% tax base, the 4-significant-figure price rule, and a relist charge of 50% × broker × new value
  at ABR 0. The fee model in config.toml needs no change. A jump clone looks installable in Jita 4-4.

## 2026-11-04 · SSO connection
- Training option A: the account's single training slot moves to the trader (no MCT).
- Added `trader/sso.py` (login link, code exchange, refresh) and `trader/character.py` (skills, queue,
  attributes, standings, jump clones → state/character.json, with no name or ID), plus `sso-connect.yml`
  for the one-time code exchange. The refresh token is stored AES-GCM encrypted in state/sso_token.enc
  with a key derived from the ESI_CLIENT_SECRET Actions secret. The summary shows plan progress and ETA.

## 2026-11-05 · bootstrap scenario
- The user says the live start may be as little as 1B ISK, and the session times are a floor: more time in the
  first weeks. Added variants `start_1b` (1B, normal sessions) and `start_1b_more_time` (1B, 60-min sessions,
  2–3 weekday logins). Imports now wait until net worth ≥4B (`import_min_nw`).
- Use these two to set expectations: weeks to grow 1B → 4B, and whether extra early time pays.

## 2026-11-05 · AIR Career Program
- An Omega character earns up to 1.5M SP (750k base + 750k Omega track, per patch 23.01 and the EVE University table);
  Alpha gets 750k. CCP says the program moves into Paragon Services around Fractured Skies (launches Nov 10) and all
  progress resets, so it can be run again; unclaimed rewards are lost at the move. Exact move date and post-reset
  SP not confirmed. Each 1M SP saves about 20 days of training (about 50k SP/day at Cha 27/Mem 21).
- Confirmed on eveonline.com: with Fractured Skies (10 Nov) the ACP moves into Achievements, "all current progress will be
  reset, meaning all capsuleers can complete it again, for rewards and achievements". CCP's advice: claim unfinished
  rewards before the move. The user will fully complete it before and after (2 × 1.5M SP), so expect the trader ready
  around late November or early December instead of late January. Pull the go-live tasks forward to mid-November.

## 2026-11-05 · liquidation gap → import guards
- Practice book value 4.98B, liquidation 2.54B. The 3.1B of Amarr imports would fetch about 0.7B if dumped: the picker had
  chosen SKINs (best bids 0–4% of cost), clothing (1%), a Standup rig (7%) and rare modules (19–46%). Their Amarr asks
  are about 2× our cost, so they're big winners only if they sell. Nothing has listed yet (next simulated login Thu evening).
- Fixes: SKIN and Apparel categories excluded; imports need destination bid × (1 − tax) ≥ 60% of all-in cost
  (`min_exit_frac`). Existing stock is left alone: next week shows whether those thin items actually sell.
- Pipeline: 31 runs since cron-job.org went live, average gap 1.2 h, max 2.0 h.

## 2026-11-05 · player-time features
- Checklist in priority blocks (must / should / if time), ranked by estimated ISK over the next gap per second of
  player time. Paste-ready Multibuy list for import purchases.
- Steps worth less than 0.02% of net worth per minute of player time are left out (`min_step_value_frac`), as
  the user asked (tied to net worth, not PvE income). The number is a guideline for Monday probes.
- `helper/ingame.py`: a local helper with the checklist, "Open in game" buttons (ESI ui/openwindow/marketdetails,
  PKCE login, token stays on the user's PC), tick logging, and a copyable session report. Tested here except
  the EVE login and the real window opening; the user tests it in-game in a few days.

## 2026-11-05 · analysis system (designed with the user)
- Daily Opus 5.5 session (about 15:40 PT) with a weekday topic: Sat risk, Sun fills, Mon picks, Tue competition,
  Wed open questions (then time efficiency), Thu experiments, Fri weekly review + memo by 5 PM PT with a push
  (monthly step-back on the first Friday). Runbook: ANALYSIS.md. Topics are graded weekly and can be reassigned.
- Built: automatic alerts (config [alerts], shown at the top of the summary; every session must address them),
  state/overrides.json avoid/exit lists, experiment kinds (1 bold slot reserved, 1 flex), and the first bold
  experiment `bold_dodixie_imports` (imports only, to Dodixie, no trading inside hubs).
- Usage: ~30 tool calls on weekdays, ~60 on Fridays. Ask the user before going deeper or if usage trends high.

## 2026-11-05 · ESI outage handling
- From about 21:50 UTC ESI returned 504s; runs spent 10–20 min in retries and committed empty data (all hubs "fetch failed").
  A profile confirmed ~100% of the run time was ESI back-off, not our code.
- Now: a quick ESI status check first. If ESI is down, or nothing could be downloaded, the run is skipped in seconds,
  the previous checklist and summary are kept, and an "esi_down" alert with a banner at the top of the summary is raised.
- Fixed: the alerts box reused the `days` variable, so the summary showed "in 0.0 days".

## 2026-11-05 · open questions front-loaded
- The user asked to front-load the open questions before go-live (about late Nov / early Dec). Wednesday now takes two a
  week until go-live, starting with standings and the Perimeter station. Live-only: fill accuracy, Wholesale, Perimeter fee.
- New experiments (one change each): `exports` (reverse trip, hub → Jita), `seeding` (sold-out items at the import hub;
  assumed 50% of the recent sales rate; fills only while no rival sells), and bold `rotation` (Dodixie + Amarr, least
  recently visited next). Retired `loose` (identical to main) and `bold_dodixie_imports`. Still at most 6.
- Code: generic shipping bundles (any src → dst, several per session), items remember their destination, couriers
  carry each item's tag, and portfolios track hub visits.

## 2026-11-05 · experiments (Thursday)
- New `python3 -m trader.scoreboard [--since YYYY-MM-DD]`: main vs variants over the same window (return, realized,
  liquidation, unsold, worst item, fees/turnover, trades, realized without best+worst item). Tested.
- Since 28 Oct: main -0.48% (realized -24M, all fees; liq 51%), no_imports -1.42% (-71M; fees 47% of turnover).
  start_1b_more_time -1.4% (11 buy fills, nothing sold yet). start_1b, exports, seeding, rotation started today and have no
  login yet (first sim login Thu 19:39 PT). Verdict for all six: **extend** (no sale anywhere yet; nothing to judge).
  Slots 6/6 (bold = rotation, flex = start_1b_more_time). Success measures: exports/seeding = realized ahead of main
  with liq ≥ main's; rotation = return ahead of main over 2 weeks at equal liq; start_1b pair = weeks to 4B, and whether the
  extra-time arm leads by more than its extra minutes are worth.
- Finding: broker fee is charged on the full bid at placement, and big thin-item bids barely fill: no_imports paid 71M
  broker on 4.7B of bids that filled 150M (3%) in 7 days. Idea for the next free slot (or Monday/Sunday): probe a
  minimum expected fill rate per bid, or smaller bid quantities on rare items.
- Alerts. Liquidation 51%: known (yesterday's import guards); acceptable until those imports list tonight and get a week.
  Typhoon FI SKIN 8.4%: over 8% only because courier cost entered its basis; Amarr best bid 16M vs 418M cost, the only
  Amarr ask is 816M. Dumping would lose 400M, so hold and list; no new SKINs (excluded). Recheck Saturday (risk day).
  7 idle buys (5 days): no sim login since 31 Oct; live books show 3 outbid (85668 Jita, 18688 and 41202 Amarr) and 4 still
  top in thin markets. Tonight's login reprices. Alerts fine as is.

## 2026-11-06 · weekly review (Friday, first-Friday step-back)
- Memo: reports/2026-11-06-memo.md. Main 4.89B (−2.3%), liq 50%, realized −113.9M (fees only), no sale in any portfolio.
- Alerts. Liquidation 50% and Typhoon FI SKIN 8.6%: the import stock was finally listed Thu (0.8 d ago); hold and give it a week,
  recheck Sat. 7 idle buys (6 d, 1.64B): Thu's login was cut at 56% and didn't reprice them. Live books show 4 outbid
  (85668, 18688, 41202, 47806). Official 30 d regional volume is 1–4/day, at prices near the ask. Our snapshots' bid
  "trades" on them were 0.8-unit events, so one vanished buy order (gone_weight 0.8) was read as a fill. Cause found.
- Changed: overrides avoid (until 2026-11-20) for 85668, 28792, 18688, 41202, 35923, 47806 → bids cancelled, ~1.54B freed.
  Kept 53301 Tetryon XL (7k units/day). Alert thresholds unchanged: every alert was useful.
- Next: Sun fills: count distinct bid events / use official volume before a thin station bid is fillable (with a probe).
  Mon picks: liquidity floor for station items. exports/seeding/rotation identical so far (no import-hub step yet).


## 2026-11-07 · risk and concentration (Saturday)
- Live books (ESI, 23:40 UTC) on every holding: stock costs 3.14B but dumps for only 0.45B (14%). With cash + escrow,
  liquidation is ~45% of 4.89B, not the summary's 50%. Bottom of the list (best bid ÷ cost): Golem Exoplanets SKIN 0%,
  Men's 'Precision' Boots 1%, Typhoon FI XX SKIN 4%, Standup M-Set ME I 7%, Gravid Vorton Mutaplasmid 9%, Capital I-a
  Enduring Armor Rep 18%, 'Cartel' PDS 20%, Low-grade Crystal Epsilon 22%, Valdimar DN-701 25%, Dread Guristas RL 31%.
  All are 31 Oct Amarr imports, bought before the 60% exit check existed; today's guards would block every one of them.
- Bug fixed (trader/sim.py `_liq`): an item with no buy order at all was valued at 50% of cost, which hid ~0.27B of
  stuck stock. Now 0 (the 50% guess stays only when a whole hub's data is missing). Test added. Liquidation will read lower.
- Concentration: top 5 = 37% of net worth, all Amarr imports (one hub, one strategy, one buying day). Only Typhoon SKIN is
  over 8% (8.6%, courier cost in basis). Stress: 3 largest −30% = 7.3% of net worth. No price fell >10% in the daily files.
- Domain 30 d history: real demand exists for Crystal Epsilon (34, avg 293M vs our 248M ask), Cartel PDS (48), Capital
  rep (45), Dread RL (90, but avg 49M vs our 99M ask), M-Set (14, avg 780M vs 700M), Gravid (33). Lottery tickets:
  Golem SKIN (2/30 d), Boots (3), Typhoon SKIN (1); their Jita asks are 95%, 88%, 95% of our cost. Dumping loses ~99%, so
  hold all: no exit entries. Alerts: liquidation and Typhoon 8.6% are true and known; thresholds unchanged.
  7 idle buys: 6 are on the avoid list and get cancelled at the next sim login; Tetryon XL kept (still top bid).
- Unlisted: 3,642 Infomorph Decryption Keys (6 d) and 2,434 Void XL in Amarr. Thursday's cut login missed them; the next
  login lists them. No probe started: 6/6 slots full (Thursday decides). Idea for a slot: a "ship stuck imports back to Jita"
  exit mode, and a min-regional-history (≥1 sale/day) import filter (Monday).

## 2026-11-08 · is the fill model realistic? (Sunday)
- Calibration (7 d, inferred station ÷ official region units): top-60 Jita median 0.64, Amarr 0.65; a random 80 thin items
  (<5 units/day, >5M) per hub: median 0.80 both. Implied bid share (official avg vs our best bid/ask) 22–27% vs inferred 18%
  on thin items, 35–50% vs 26–46% on liquid ones. In aggregate the market inference does not over-count.
- Our own fills do: of 34 paper fills (all portfolios) with official data for that day, 25 were at a price no official trade
  reached (buys below the day's lowest, sells above its highest). Examples: 2993 bought at 382k for 3 days while every
  trade was 646k; 13982 bid 26.6M vs low 38.5M; 1969 sold at 3.48M vs high 2.2M. Cause: in wide-spread markets most
  vanished top bids are cancels, and gone_weight 0.8 credits them as fills at a price nobody traded at.
- Changed: new `[sim] history_gate` (on) / `history_days = 14` and `market.PriceLevels`: every fill is scaled by the share of
  recent trading days whose official low (our buys) or high (our sells) reached our price; 0 blocks the fill; ESI error = no
  change. Test added; 22 pass. Back-test: 10 of 51 buy fills blocked, ISK-weighted reach 0.49 buys / 0.55 sells. Main's
  fills 69M → 22M, start_1b_more_time 436M → 244M. Paper results so far are roughly 2x optimistic on fills; the gate applies
  to every portfolio from tonight, so experiment comparisons stay fair from here (older fills are not rewritten).
- Alerts. Liquidation 51% and Typhoon SKIN 8.6%: unchanged, known (Sat entry), hold. Tetryon XL bid (6,602, 15k units, 99M,
  9 d): sellers hit the 6,601 bid on 2 of ~20 days (33k units on 29 Oct), asks trade at 11.3k: slow but real; keep.
- Not done (budget): time-on-top vs observed, 1 h vs 2 h spacing, gone_weight probe. With the gate in place, the bid-side
  gone_weight matters less; next Sunday measure fills/official volume per portfolio after a week of gated fills.
- Next: Mon picks: the gate's reach (share of days at our price) is a natural pick filter for station bids; consider it.

## 2026-11-09 · audit the picks (Monday)
- Rebuilt today's top 20 Jita station, 20 Amarr station and 20 Jita→Amarr import picks plus holdings, against 30 d official
  region history. Demand is real for most (19–29 trading days of 30) and no pick looks like a spike (7 d ÷ 90 d volume 0.4–2.7).
- The trap is price, not demand: on 33 of 60 picks the official daily high reached our ask (or the low reached our station
  bid) on under 25% of days. #1 import Mid-grade Virtue Omega (26M/day predicted): 0 of 19 days at our 1.04B ask. Gneiss IV
  ask 2,847 vs 30 d avg 2,423 (3%). Rattlesnake, Corpus B hardener, Triplot bids: no trade that low in 30 d. Only ~3 of 20 Jita
  station picks survive. The planner ranked by profits Sunday's fill gate will never pay.
- Changed: `strategy.apply_reach` + `[strategy] pick_min_reach = 0.25`, `pick_reach_top = 40`: the top 40 picks per hub (station,
  import, export) are scaled by that reach and dropped under 25% (one cached history call each, prefetched in parallel).
  Applies to every portfolio, as the fill gate does, so comparisons stay fair. 25% sits between the bad cluster (0–0.12) and the
  good one (0.3–1.0); probe it when a slot frees.
- Alert, stale Infomorph Decryption Keys (3,642, 8.6 d) and Void XL: never listed because a 45 s listing of a 12M stack is under
  min_step_value at 4.9B. New `list_after_days = 3`: stock older than that is always listed. Keys cost 3,356 vs avg 3,526.
- Alert, Tetryon XL idle bid (99M, 11 d): reach about 10%, under the new bar → avoid until 11-20 (bid cancelled). Liquidation 50% and
  Typhoon SKIN 8.6%: unchanged legacy imports (Sat entry), hold. Tests: 24 pass (2 new).
- Next: Tue: does reach shrink station profit/day in the summary, and by how much? Thu: a probe of pick_min_reach 0.15 vs 0.4.

## 2026-11-10 · competition and timing (Tuesday)
- Rival activity (near-top order updates per observed hour, 9 full days): busiest 12–18 UTC (04–10 PT) and 18–24 UTC
  (10–16 PT); quietest 00–06 UTC (16–22 PT). Jita 2,358 → 3,819/h, Amarr 578 → 859/h (~1.5x). Evening logins (18–22 PT)
  reprice into the quiet block, then face the busy stretch; morning logins (06–07 PT) land at its start. Weekdays: Wed/Sat
  busiest (Jita 8.5B/day inferred), Tue lowest (6.0B); one or two samples per weekday, so not yet a signal to act on.
- Our 102 order lines: 7 see 19–40 near-top updates/day in all four blocks (Remote Sensor Dampener II, Antikythera Element,
  Armor Plates, Chemal/Harvest/Tetrimon boosters, ElectroPunch); sells there were undercut 5 of 6 times. The model already gives
  them ~0 survival, so no avoid entries. 1–2 h snapshots can't separate a minute-level bot from busy humans.
- Time on top, live check (143 paper orders, ESI now vs `sim.hazard`): model predicts 12% still first in line, observed 41%.
  Survival is flat ~30% across hazard 3–44, not exponential; best single scale ≈ 0.1x the hazard. Undercut gap median 1.3%.
  One snapshot of correlated orders (most last repriced Sunday, ~50 h), so not adopted.
- Changed: `sim.top_check` + every run appends (portfolio, hub, type, side, age, pred, top) to `state/time_on_top.csv`
  (seeded with today's 143 rows). Test added; 25 pass. Thu/Sun: with ~1 week of rows, fit a hazard scale or a "floor" and
  run a probe (judged on official volume match). Slots are 6/6, so no probe started today.
- Alerts: liquidation 50%, Typhoon SKIN 8.6% (legacy imports, hold); Infomorph keys (listed at next login via list_after_days);
  Tetryon XL bid (avoid since Mon, cancelled at the next sim login; none since Sun). All acceptable; thresholds unchanged.
- Data gap: no collector runs 08 Nov 00:55–21:23 UTC (20 h > max_gap 12 h), so Sunday has 3.7 h of data. Watch for repeats.

## 2026-11-11 · open questions: standings, Perimeter Keepstar (Wednesday)
- Standings (Q2), closed. Character has 0.0 Caldari State / 0.0 Caldari Navy. Each faction point saves 0.03 pp of broker
  (2% of the 1.5% fee), each corp point 0.02 pp (1.3%). Paper broker fees per year: main 3.9B (89% Amarr import listings,
  which Caldari standings don't touch), no_imports 2.6B Jita, start_1b 1.0B Jita; roughly half after Sunday's fill gate.
  Corp 5 / faction 2 (-0.16 pp, 11%) is worth ~55–140M/yr; max 10/10 (-0.5 pp to the 1% floor) ~150–430M/yr. Cost: tens of
  hours of Navy missions on a 420k-SP trade-only character, delaying the 79-day skill plan. Not worth it; revisit when real
  Jita broker fees pass ~1B/yr (around 15B net worth). STRATEGY.md updated.
- Perimeter (Q3 + Q9), started. No ESI secret in this session, so the bot must read it: new `trader/structure.py` +
  `[structure]` config. Each run with SSO finds the Tranquility Trading Tower via the character's structure search
  (fallback id 1028858195912), pulls `/markets/structures/{id}/` and writes `state/structure.json`: median ask vs Jita,
  share of items cheaper than Jita, bids with range >= 1 jump that outbid Jita's best (Q9). Errors go to health, never
  break the run. Test added; 26 pass. Next Wednesday: judge from ~1 week of files (and check the scope was granted).
- Alerts: liquidation 50% and Typhoon SKIN 8.6% are the known legacy imports (Sat entry), hold. Stale Amarr stock (Keys, Void
  XL, 1 Legion missile) and the Tetryon XL bid (avoid since Mon): no sim login since Sun 08 Nov (next Thu 12 Nov 21:10 PT),
  so list_after_days and the avoid cancel haven't had a chance to act; expected to clear Thursday. Gneiss III idle bid is
  2.33k ISK: noise. Thresholds unchanged.
- Next: Thu experiments (slots 6/6; reach probe 0.15 vs 0.4 is waiting); Thu night confirm the stale stock got listed.

## 2026-11-12 · experiments (Thursday)
- Scoreboard since 11-05 23:02 UTC (only 2 sim logins in the window: Thu 05, Sun 08): main -1.88% (legacy imports, liq 50%),
  no_imports -0.15% (liq 100%), start_1b -1.40% (realized -14M), start_1b_more_time +4.48% (realized +30M, +20M without its best
  and worst item, 48 trades vs 19), exports -0.30% (liq 77%), seeding -0.64%, rotation -0.61% (both liq 88%). No import sold
  anywhere: the 11-05 variants' 12 Amarr imports (arrived 11-06) were never listed on Sunday (no Amarr sell broker fee).
- Exports and seeding: their plans now list that stock first (list_after_days, added Mon), so tonight's login (21:10 PT) fixes it.
- Bug, rotation: it ships to Amarr but the next login picked the least-visited hub, Dodixie, so ~2.9B of stock sits unlisted
  in Amarr while the sim is in Dodixie. New `Planner.next_import_hub`: go where unlisted stock is waiting or arriving, else the
  least-visited hub. Test added; 27 pass. Rotation still returns via Jita first, so its stock lists one session late.
- Verdicts: all six **extend** (two logins, nothing imported has sold; no basis to adopt or kill). Rotation's clock restarts
  today (fix); exports/seeding judged from tonight. start_1b pair: extra time leads by ~44M/week on 1B. Projection: at +3%/wk
  (more_time) 1B → 4B takes ~45 weeks, start_1b is flat to negative; one week, fill-gated only since Sun, so not yet a forecast.
- Caveat: main carries pre-11-05 legacy imports, so seeding/rotation (~-0.6%) are the best proxy for "fresh main".
- Slots 6/6 (bold rotation, flex start_1b_more_time); reach probe (pick_min_reach 0.15 vs 0.4) still waiting for a slot.
- Alerts: liquidation 50% and Typhoon SKIN 8.6% (legacy imports, hold, as Sat). Stale Amarr stock (Keys, Void XL, Legion missile)
  and the Tetryon XL bid (avoid): no sim login since Sun; tonight's login lists/cancels them. Gneiss III bid (2.33k): noise.
- Next: Fri review: confirm tonight listed main's and exports/seeding's Amarr stock; first import sales.

## 2026-11-13 · weekly review (Friday)
- **Outage:** every bot run since 13 Nov 04:00 UTC failed (≈10 runs, ~20 h): exports' first return courier Amarr → Jita hit
  `cfg["routes"]["jita"]` → KeyError, aborting main too; Thursday's 21:10 PT sim login never ran. Fixed: `Sim.courier` uses the
  source hub's route for return trips; `run.py` catches a variant failure, logs it to health (→ alert) and carries on. 28 pass (1 new).
- Week: main 4.88B (flat vs 4.89B on 11-06), realized −117.5M, liq 50%; scoreboard since 11-06 in the memo (more_time +4.48%,
  the rest −1.4% to −0.15%). 2 sim logins only (Thu 05, Sun 08). No import sold anywhere in 16 days.
- Live check of main's 10 Amarr sells (3.09B at cost): asks ~2x cost, mostly at or near the 30 d high; 30 d region trades 1–49.
  Low-grade Crystal Epsilon: best ask 137M vs ours 247.7M, cost 148.4M, 30 d high 394.7M → exit (fast). SKINs (Typhoon 419M,
  Golem 389M): 1 and 2 trades in 30 d, no bids: hold to Thu 19 Nov, then write off or reprice.
- Alerts: liquidation 50% / Typhoon SKIN 8.6%: see above (decision Thu). Stale Amarr stock, Tetryon XL avoid and the Gneiss bid
  were all waiting on Thursday's login, which the outage blocked; they should clear on the next run. Thresholds unchanged.
- Perimeter structure.json looks off (6,168 of 6,241 buys "reach Jita"; 370 sells; asks 99% under Jita): check the parser Wed.
- Verified: a manually triggered run at 23:44 UTC succeeded (no variant failures); exports ran its session (−15M → −67M realized).
  The 5 'gap 19.7h' data alerts come from the outage and clear themselves. Main's summary still lists no Thu 12 login: Sat checks
  whether the missed login was skipped for main. Memo: reports/2026-11-13-memo.md.

## 2026-11-14 · risk and concentration (Saturday)
- Live Amarr/Jita books vs main's holdings (3.91B at cost incl. 791M courier landing Tue 17): bid value 1.40B (36%). Bottom
  exits (bid/cost): both SKINs 0.00 (no bids, no other asks), Boots 0.01, M-Set ME 0.07, Cap I-a rep 0.20, Valdimar 0.26,
  Void XL 0.32, Crystal Epsilon 0.34, Dread Guristas RL 0.44. All 10 are pre-guard legacy imports (min_exit_frac 0.6 would block
  them today); the new courier's 10 items all pass (0.60–1.10). Top 5 = 37% of NW, 8 positions over 5%, Typhoon SKIN 8.6% (cost
  basis, can't trim). ~80% of NW sits in one hub/strategy (Amarr import). Stress: top 3 −30% = −356M = 7.3% of NW.
- Guard gap 1: `valuation` counted in-transit stock at full cost. Now valued at the destination's bids → liquidation drops from
  50.4% to ~48%: below the 50% push line (pushed). Guard gap 2: a sell order on top (or the only seller) was never repriced, so
  9 legacy asks sat at ~2x cost with 0 fills for 10.7 d. New `stale_step = 0.10`: past stale_days, unfilled, not repriced for a
  day → cut 10% per session, never below the stale floor (break-even −3%). Tests added; 29 pass. Crystal Epsilon exit still
  pending (our 154M vs best 137M): main hasn't been in Amarr since Fri's override; next Amarr visit fires it.
- Main's Thu 12 login did run (caught up Fri 13 15:43 PT after the outage, 32/32 steps, amarr→jita).
- Alerts: stale sells → step-down above; liquidation / Typhoon → legacy, the step-down is the remedy; idle bids (2.3k, 2.25M) noise.
  Thresholds unchanged. No risk probe: slots 6/6.
- Next: Sun/Thu check the step-down fired at the next Amarr visit and whether any legacy item sells; Thu 19 SKIN decision stands.

## 2026-11-15 · is the fill model realistic? (Sunday)
- Own fills since the history gate went live (09 Nov 04:00 UTC, all 7 portfolios) vs official region history: ISK-weighted
  97% at a price an official trade reached that day (last week 25 of 34 fills were outside). No fill took >30% of a day's
  official volume (median 0.05%). Main's one big sale, Cap I-a rep at 199.7M, matches 1-unit official trades at 199.8–199.9M.
  ~416M of today's fills can't be checked until CCP publishes 15 Nov history; recheck the Hezorime buys (5 portfolios, 23.8M each).
- Gate hole: history 404 ("Type not found", never traded) was treated as an ESI error (reach 1.0), so Chemal Tech Turret
  Booster III sold for 3.39M in start_1b_more_time with no trade ever recorded. 404 now = empty history = blocked.
- Calibration fell to 0.47 Jita / 0.54 Amarr, but 11-08 and 11-13 (outages) only had 17% / 25% coverage and counted as full
  days. `calibrate.full_days` now drops days under 60% of the window's median ISK: 0.665 Jita / 0.745 Amarr (5 days), in
  line with last week's 0.64 / 0.65. One Jita item at 2.05 (over-count), not chased. alpha / gone_weight left unchanged.
- Bug, Saturday's stale step-down: when we're the only seller (best ask NaN), the expected-fill "stale" check caught the order
  first and planned a same-price modify, so the 10% cut never ran (only Valdimar was cut, 249.8M → 224.8M). Now a modify that
  wouldn't change the price falls through to the step-down. Typhoon SKIN (815.9M ask, cost 418.5M) and the other only-seller
  asks now drop 10% per Amarr session down to their floor. Tests added (2); 31 pass.
- Alerts: liquidation 50% / Typhoon 8.4%: legacy imports, the step-down (now working) is the remedy, Thu 19 SKIN decision
  stands. Stale Amarr sells: same fix. Antikythera (Jita, 7 d) under stale_days. Idle bids 2.3k / 2.25M: noise. Thresholds kept.
- Not done (budget): time on top vs snapshots, 1 h vs 2 h spacing, gone_weight probe (slots 6/6 anyway).
- Next: Mon check the next Amarr session cut the SKIN/M-Set/Boots asks; Sun 22 recheck 15 Nov fills vs official history.

## 2026-11-16 · audit the picks (Monday)
- Checked 46 lines against live books and 30 d official history: the 10 items on the courier landing Tue 17 (722M), main's
  14 sell orders, today's 12 Jita station and 12 Jita→Amarr import picks.
- Courier is clean: every item traded 30 of 30 days, Amarr bid ÷ cost 0.66–0.95, reach 0.43–1.0. No spikes, no SKINs.
- Import picks look sound (reach 0.27–0.90, 30/30 trading days). #1 Republic Fleet Mining Survey Chipset is drifting down
  (90 d avg 281M → 30 d 247M → 7 d 216M; our ask 204M), but the margin is 77% and the Amarr bid is 0.7 of cost. Not a trap.
- **Gap found:** `apply_reach` only checked the top 40 picks. In Jita only 2 of those 40 passed, so rows 3–12 of the station
  table were never checked: Tachyon Beam Laser II (reach 0.00 over 14 d), Zealot (bid side 0.14) and others were being
  planned. Fix: check in chunks of 40 until 40 picks pass, up to 120 rows per list (`max_check`). Worst case is about
  +700 history calls per run, cached. Test added; 32 pass.
- Legacy holdings: Dread Guristas RL asks 99.2M vs a 7 d avg of 66.1M (reach 0.07). Antikythera (Jita) asks 996k vs 559k
  best, price down 37% in 90 d (6.8M total). The stale step-down covers both. Golem SKIN at 175M (2 trades ~295M) should sell.
- Alerts: liquidation 50% and Typhoon SKIN 8.4% are still the legacy imports; the SKIN decision stays Thu 19. The stale Amarr
  sells have had no Amarr session since Sat, so the step-down hasn't fired yet. Idle bids (2.3k, 2.25M) are noise.
  Thresholds kept.
- Next: Tue, check the Jita station count and profit/day after the fix, plus run time and ESI calls. Thu, the SKIN decision.

## 2026-11-17 · competition and timing (Tuesday)
- Time on top, 1 week of `state/time_on_top.csv` (22,463 rows, 13,942 unique by time/hub/item/side): model predicts 15% of
  our orders still first in line, observed 40%. Up to ~12 h the model is calibrated (age 6–12 h: pred 0.39/0.34, obs 0.40/0.38
  buy/sell). Past 24 h it predicts ~0.03–0.10 while observed stays 0.25–0.36: a floor, not a rate error.
- Fit P(top) = f + (1−f)·exp(−k·H): f 0.33, k 1.4 (log-loss 10.5k vs 53.7k as-is, 13.4k for a scale alone). By book: Jita buy
  f 0.30 k 0.9, Jita sell 0.25/0.5, Amarr sell 0.52/3.0, Amarr buy 0.08/0.5. Per item it's bimodal: of 146 items seen 10+
  times past 24 h, 66 never on top, 30 always. Rival rate barely separates them (median 0.18 vs 0.09 updates/h); the "busy"
  boosters from last week (Tetrimon, Chemal, Harvest, Antikythera) are always-on-top bids, so near-top updates overcount rivals.
- Timing: share on top past 24 h is flat by UTC block (0.40–0.41) and weekday (0.35 Mon to 0.51 Fri, n=354). No timing signal.
- Changed: `[sim] top_floor` / `hazard_scale` (defaults 0 / 1, so nothing changes) used by sim fills and planning survival, to
  allow a probe. Not adopted in main: it raises paper fills, and only 1 week of rows so far (11-10's snapshot agreed).
- Alert fix: the stale step-down skipped partly-filled orders forever (Cap I-a rep, 1 of 3 sold, untouched since 11-08). Now
  a partial fill blocks it only if the order was touched within stale_days. The Tue 06:56 Amarr session did step the others
  (Typhoon SKIN 815.9M → 734.3M, M-Set, Boots, Golem, Valdimar...). 34 tests pass.
- Alerts: liquidation 50% / Typhoon 8.5%: legacy, being stepped down, SKIN decision Thu 19. Antikythera (Jita, 9 d) under
  stale_days. Idle bids 2.3k / 2.25M: noise. Thresholds kept. Mon follow-up: run 43 s, 1,255 ESI calls: fine after the fix.
- Next, Thu: consider swapping a slot for a fill probe (top_floor 0.3, hazard_scale 1.0), judged by match to official volume.

## 2026-11-18 · open questions: Perimeter Keepstar (Q3), structure bids (Q9), Wholesale (Q4) (Wednesday)
- Perimeter reader ran 16 times since Mon 16 06:00 UTC (the scope got granted then). Stable: ~6,500 orders, only ~373 sells,
  median ask 1.05–1.07x Jita 4-4, 25–28% of shared types cheaper. Not a better place to buy or sell: Q3 closed.
- Buy side is the story: ~6,100 bids on ~3,850 types, 99% with range 1+ jumps, ~780 types bid above Jita 4-4's best. The
  public region feed (`/markets/10000002/orders/`) already carries these structure orders, but `station_book` kept only 4-4.
  Live check on main's 15 Jita bids: 11 (541M) have Perimeter bids (range 1-5, all system 30000144) above our price that the
  model didn't see, and on 2 (34595, 83471) a Perimeter bid is the real top. So the paper bids were being put "first in line"
  when they weren't: one more reason for optimistic paper fills.
- Changed: ESI order frames keep `system_id` / `range`; new `[reach] jita = {30000142 = 0, 30000144 = 1}` adds bids whose range
  covers 4-4 to the Jita book (queue, best bid, inferred volume). Test added; 36 pass. structure.py's top list now skips junk
  0.01 ISK Jita bids (the gap was 1e9x). Q9 answered (rivals do it); placing our own Perimeter bids waits for go-live (fee).
- Q4 Wholesale: 41/113 slots, ISK 97% in use: capital is the limit. Parked.
- Expect: Jita inferred volume up a little (Perimeter fills now count), so Sunday's calibration (0.665 Jita) should rise; paper
  Jita bid fills a little lower. Check Sun that calibration didn't overshoot 1.0 and the run time is unchanged.
- Alerts: same as Tue. Liquidation 50% / Typhoon SKIN 8.5%: legacy imports being stepped down, SKIN decision Thu 19. Stale
  Amarr sells: step-down fired Tue 06:56, next Amarr session continues it. Antikythera (Jita, 10 d): now at stale_days, step-down
  applies from here. Idle bids 2.3k / 2.25M: noise. Thresholds kept.

## 2026-11-19 · experiments (Thursday)
- Scoreboard since 11-05 23:02 UTC: main −0.25% (liq 50%, legacy), no_imports −0.79% (realized −110M, fees 23% of turnover),
  start_1b +0.60%, start_1b_more_time +4.70% (realized +32M, +23M w/o best+worst), exports −1.78%, seeding −1.89%, rotation
  −1.78% (liq 84–89%). Since 11-12 the 1B pair flipped: start_1b +2.03% vs more_time +0.21%, so the extra-time lead is noisy.
- The three "open question" variants are near-identical (realized −89 to −94M): each did 1 import courier of 12 items (11-05)
  and none since. Seeding placed **0** seeds in 14 days (it rides on imports). Rotation went to Dodixie once (1 bid), never
  shipped there. Exports bought 4 items in Amarr (1.01B, incl. 399M and 248M singles), sold 1 of 11 units (40M): 1B tied up.
- Verdicts: seeding **kill** (no signal possible until imports cycle). exports **extend** 1 week, kill Thu 26 unless the
  export stock sells (it lowers liq vs peers). rotation (bold) **extend**, kill Thu 26 if still no Dodixie courier. start_1b
  pair, no_imports **extend**. Open question for Sun/Mon: why no second import courier in 14 days with 0.25–0.6B cash.
- New slot: `fill_floor` (regular), `[sim] top_floor = 0.3` only (Tue fit f 0.33). Success = its paper fills per item closer
  to official volume × alpha than main's, without overshooting; profit not the measure. Slots 6/6 (bold rotation, flex more_time).
- Projection 1B start: more_time ~+2.3%/wk → 4B in ~60 weeks; start_1b ~+0.3%/wk → no forecast. Fill-gated, 2 weeks: weak.
- **SKIN decision** (Typhoon FI SKIN, cost 418.5M, ask 734.3M Amarr): live Amarr history = 1 trade in a year (778M, 10-29),
  no Amarr bids; Jita ~1–2 trades/month at 400–449M, asks 398–448M, best bid 142M. Dumping = −66%. Decision: no dump; the
  stale step-down keeps cutting 10% per Amarr session to the break-even floor (~5 sessions). Accept the 8.4% alert until then.
- Alerts: liquidation 50% / Typhoon 8.4%: legacy imports, above. Stale Amarr sells: step-down firing each Amarr visit (Tue).
  Antikythera (Jita, 11 d): step-down now applies. Idle bids 2.3k / 2.25M: noise. Thresholds kept. 35 tests pass.

## 2026-11-20 · weekly review (Friday)
- Week: main NW 4.877 → 4.953B (+1.55%), realized −122.6 → −47.1M (Cap I-a rep 199.7M legacy sale 11-14; Archiver 49.7M vs
  22.8M cost). Relists 45 / 41M this week (38M on Amarr legacy step-downs): realized slid −35.5 → −47.1M since Sun on fees.
- Scoreboard since 11-13: start_1b +2.45%, more_time −0.13%, no_imports −0.75%, rotation −1.35%, exports −1.73%, fill_floor −0.37%.
- Idle-bid alerts (8 Jita bids, 6 d): live Jita book (with Perimeter reach) has rivals ahead of 15 of main's 17 bids (2–23
  orders, ~0.84B of 1.08B escrow). Cause: maintenance keeps a bid that is still "selected" and re-bids at min(cap, tick_up(bb)),
  so a bid capped below the top sits forever (Entosis, Jaguar, Quad Pulse untouched 6 d). Fix: `[strategy] buy_stale_days = 5`
  cancels bids with remain == qty, older than 5 d, best bid ≥ ours and tick_up(best) > cap. Test added; 36 pass. ~0.56B frees at the next Jita login.
- Overrides: 7 avoid entries expired today, removed (reach filter + history gate cover them). Crystal Epsilon exit kept (2 left).
- Other alerts: liquidation 50% / Typhoon 8.4%: legacy, step-down continues (Thu decision). Stale Amarr sells: step-down each
  Amarr visit. Antikythera (Jita, 12 d): step-down applies. Thresholds kept.
- Grades: all 7 topics "changed something"; no reassignment. Usage ~22 calls/day, flat vs baseline.
- Memo: reports/2026-11-20-memo.md. Next: Sat check cancels freed escrow and new bids sit on top; Thu 26 exports/rotation kill.

## 2026-11-21 · risk and concentration (Saturday)
- Liquidation ratio by week: 0.503 (11-06) → 0.504 → 0.497 (11-15) → 0.499 → **0.515** today. Flat; stock 3.67B, of which the
  11 legacy Amarr sells (3.13B, 16 d) have no bid at all, so they count 0. New imports (4 d) exit at 0.82–0.99x cost: healthy.
- Concentration: top 5 = 36.5% of NW (Typhoon SKIN 8.4%, Golem SKIN 7.8%, Valdimar 7.6%, M-Set 6.7%, Crystal Eps 6.0%), all
  legacy; 99.8% of stock in Amarr, all import. Stress: top 3 −30% = 356M = 7.2% of NW. No push (liq > 50%, max 8.4% < 15%).
- Step-down check: legacy sells repriced 1.7 d ago (Thu 21:08 Amarr session) but still 1.1–2.3x cost (Cartel 2.26x, Dread
  2.10x, Typhoon 1.58x); at 10%/session and ~2 Amarr visits/week that's 2–4 more weeks to the floor. Idea for Thu 26 slot
  refill: probe `stale_step = 0.2`, judged on liq ratio and realized vs main.
- Falling: Zero-Point Mass Entangler (16, 137M) Amarr ask −10.3% in a week, exit still 0.90x. Watch Mon.
- Guards: nothing new got through; everything flagged predates the history gate / reach filter (11-05 import).
- Changed: Antikythera Element (Jita, 13 d untouched, ask 0.54x cost, below the stale floor so step-down can't act) → exit
  list, fast (~3M loss). Alert tuning: stale-sell alerts on orders repriced < `stale_handled_days = 3` days ago are now
  "info" with "step-down working", so untouched ones stand out. Test added; 37 pass.
- Alerts: liquidation 51% / Typhoon 8.4%: legacy, as above. Idle Jita bids (8, 0.84B): the buy_stale_days fix landed after
  the last Jita login (Thu 21:08), so they clear next Jita session — check Sun. Infomorph Key / Void XL / Mordunium (8 d) under
  strategy stale_days 10. Crystal Epsilon exit still working (2 left, 0.92x).

## 2026-11-22 · is the fill model realistic? (Sunday)
- Calibration (7 days, `full_days` filter): Jita median 0.662 (0.665 last Sun), Amarr 0.757 (0.745). The Perimeter reach
  (Wed) didn't move Jita and nothing overshoots 1.0 in Jita (max 0.985); one Amarr item at 1.67. alpha / gone_weight kept.
- Own fills since 11-15, all 7 portfolios (202 fills, 138 checkable, ±1 day vs region history): ISK-weighted 88% inside the
  official range, 11% conservative (sold lower / bought higher than any trade), 1% optimistic. Cap I-a rep 199.7M matches.
  Median fill = 1.4% of the day's volume, but Hezorime (82314) bids filled 30.6k units = **57%** of the 11-15 day, in 5
  portfolios at once (vanished big bids counted as trades). New `[sim] max_day_share = 0.3`: one paper fill takes at most 30%
  of the 14-day median official day volume (min 1 unit). Test added.
- Idle Jita bids still there after today's 09:08 Jita session (Fri's buy_stale fix): time_on_top shows Entosis Link II and
  Jaguar at 0% on top (288 / 432 checks), but their cap could still re-top them, so they got a modify step worth ~0 (bid-side
  rate ~0) that the planner dropped as low-value: untouched 8 days. `buy_stale_days` now cancels any never-filled bid behind a
  rival after 5 d, capped or not (test extended). Frees ~0.3B more at the next Jita login. Quad Pulse (90% on top, 0 fills in
  8 d) is a real no-sellers case and stays.
- Alerts: liquidation 51% / Typhoon 8.4%: legacy, step-down continues (Thu 19 decision). Idle Jita bids: fixed above. Stale
  Amarr sells: info, step-down working. Antikythera: on the exit list since Sat, next Jita session. Infomorph Key / Void XL /
  Mordunium (9 d) under stale_days 10. Thresholds kept. 38 tests pass.
- Not done (budget): time-on-top by time of day, 1 h vs 2 h spacing, gone_weight probe (slots 6/6).
- Next: Mon/Tue check Entosis/Jaguar/Siren/Bomb Launcher bids cancelled at the next Jita session and fill counts after the cap.

## 2026-11-23 · audit the picks (Monday)
- Checked 71 lines (main's 40 orders + 3 stock lots, 12 Jita station + 12 Jita→Amarr import picks) vs live books and 90 d history.
- **Bug:** exit-list sells at a loss have benefit ~0 (no profit over cost), so the planner's low-value filter dropped them:
  Antikythera (on the exit list since Sat) still asks 1.00M vs best 0.26M after two Jita sessions, untouched 15 d. New
  `Planner.forced()`: exit-list sell/cancel steps and avoid-list cancels always pass the filter. Test added; 39 pass.
- Import picks: 11/12 trade 15–30 of 30 days with Amarr bid ≥ 0.69x Jita cost. Watch two rising Amarr prices: Imperial Navy
  Small Armor Repairer (90 d avg 26M → 7 d 41.8M, 26 units/30 d; downside small, Amarr bid 16M ≈ Jita cost) and Corpus X-Type
  Thermal Hardener (356M → 482M, bid 0.69x cost). Neither is a trap yet; profit/day 3.4M / 5.5M.
- Station picks: Mid-grade Rapture Gamma's 84% margin rests on a 239.9M ask vs 7 d avg 200.6M / 30 d 168M (margin overstated,
  1.7M/day). Federation Mobility / State Defense Booster III and SARO booster have only 11–13 days of history (new event
  items); prices flat so far (Fed Mobility 7 d 39.7M vs 30 d 40.7M, but our sell target 52M). Idea: an age/history-days gate.
- Holdings: no new trap. 'Cartel' PDS last-7-day trades at 24.5M (the bid) vs our 68M ask; step-down continues. Gravid Vorton
  has no live Amarr seller (7 d avg 81M, ours 67.7M). Void XL / Infomorph Key asks sit above the best ask (small, ~20M total,
  low-value drops by design). No push: no large position looks like a new trap.
- Alerts: liquidation 53% / Typhoon 8.3%: legacy, step-down continues (Thu 19 decision). Stale Amarr sells: info, step-down
  working. Antikythera: fixed above. Idle Jita bids: buy_stale_days applies at the next Jita session. Thresholds kept.
- Next: Tue confirm Antikythera relisted at ~0.26M and Entosis/Jaguar bids cancelled; Thu slot refill candidates: stale_step 0.2, history-days gate.

## 2026-11-24 · competition and timing (Tuesday)
- Rival activity, 14 daily files (11-10..23): near-top updates/h per traded item by UTC block, Jita ask 0.22 / 0.26 / 0.38 /
  0.33 (00-06 / 06-12 / 12-18 / 18-24), bid 0.13 / 0.16 / 0.23 / 0.21; Amarr ask 0.11 → 0.19. Quietest block is 00-06 UTC,
  ~1.7x less than 12-18; the sim's per-block rates already carry this. By weekday rivals are flat (Jita 0.44 Tue – 0.51 Mon).
- Demand by weekday (traded ISK/day): Jita Tue 7.0T vs Sun 9.4T (+34%), Amarr 0.84T vs 0.98T, Sat/Sun top everywhere. Paper
  fills come from real snapshots, so the sim sees it; planning uses 14-day averages (fine at our ~4 sessions/week).
- Bots (≥1 near-top update/h in all 4 blocks on ≥5 of 7 days): 20 Jita books, none Amarr; none of main's 45 orders are on one.
  No avoid entries needed. Rising competition (last 3 d ≥2x prior 7): Zorya's Entropic Disintegrator bid (0.21 → 0.53/h,
  outbid 11 h after Mon's placement) and State Security Token bid (0.36 → 0.98/h, yet on top in every check): watch only.
- Time on top, out-of-sample since 11-23 00Z (1,335 main rows): the floor holds: age > 24 h obs 0.33–0.79 vs pred 0.08–0.35;
  refit f 0.28 k 0.5 (11-17: 0.33 / 1.4). Flat by UTC block (0.47–0.50). Jita buy 0.35 obs vs 0.04 pred; Amarr sell 0.65 vs 0.30.
- Why the near-top count misleads: State Security Token ~1 update/h yet always on top: most "updates" sit within 5% behind us.
  Changed: daily files now also log `ask_beat` / `bid_beat` (updates priced strictly better than the previous snapshot's best,
  i.e. real undercuts). Logged only, no model change; Day cache rows from before are reindexed. Test added; 39 pass.
- Follow-ups: Antikythera relisted 996k → 197.9k at Mon 20:15 (forced() fix works). Entosis/Jaguar bids cancelled (not in orders).
- Alerts: liquidation 55% / Typhoon 8.2%: legacy, step-down continues (Thu 19 decision). Stale Amarr sells (10 medium, 7–19 d):
  step-down each Amarr visit; Golem SKIN / Gravid Vorton untouched-flagged but at or under best ask (Mon audit). Idle Jita bids
  (Bomb Launcher 40.5M on top in 59% of 175 checks and now: no sellers, like Quad Pulse, kept; Fullerite 11.2M 7 d, dust).
  Thresholds kept.
- Next: Thu judge fill_floor (2 weeks of floor evidence now), refill slots (stale_step 0.2, history-days gate). Tue 12-01: fit
  P(top) on beat-rate vs near-top rate with a week of `*_beat` data; switch lam to beats if it fits better.

## 2026-11-25 · open questions: import hub (Q1) + outage (Wednesday)
- **Outage, my regression:** all 12 bot runs from Tue 24 22:01Z to Wed 22:00Z failed with KeyError ['ask_beat','bid_beat']
  at the day-rollover flush. The cached 11-24 Day held rows built before Tuesday's change, and `Day.frame` didn't fill
  missing columns (only `add` reindexed). Fixed in e7ed9e9 (frame fills missing SUM_COLS with 0), with a regression test that
  fails on the old code. Pushed ~23:50Z. Push sent. Lost ~1 day of snapshots; no sim login missed (next Sat 28 19:48 PT).
  Lesson: a schema change to cached state needs a test that loads the old shape.
- Q1 (which import hub?): import profit/day from the best 30: Dodixie 104.5M vs Amarr 79.5M in the last summary. Amarr led on
  11-22 (131M vs 109M), Dodixie on 11-23/24. Can't check "2 weeks running": summary history before 11-22 got squashed, and
  nothing else logs per-hub numbers. Changed: main now appends `state/hubs.csv` each run (per hub: station/import items and
  top-30 profit/day). Test added; 40 pass. Also the rotation experiment (Dodixie+Amarr) is −2.49% vs main +2.41%, but it has
  barely run a Dodixie courier (Thu 26 kill date). Q1 stays open: judge from 2 weeks of hubs.csv (~Wed 12-09).
- Second question skipped (budget spent on the outage). Next Wed: Q4 Wholesale recheck, or a new question from the
  history-days gate idea (Mon).
- Alerts: same 29 as Tue, no new data since then (outage). Liquidation 55% / Typhoon 8.2%: legacy, step-down continues (Thu 19
  decision). Stale Amarr sells: step-down each Amarr visit. Idle Jita bids: Bomb Launcher on top with no sellers (Tue), others
  are dust. Thresholds kept.
- Next: Thu check the first runs after the fix committed data (daily 11-25 file, ask_beat present); judge fill_floor and the
  rotation kill date.

## 2026-11-26 · experiments (Thursday)
- Scoreboard from 11-20 (fill_floor's start): main +3.16% (liq 54%, legacy), start_1b +1.84%, start_1b_more_time +0.02%,
  no_imports −0.81% (fees 16.5% of turnover), exports −0.38%, rotation −0.72%, fill_floor −1.09% (realized −54M, mostly fees on new stock).
- **Why imports stall (Q from 11-19):** main has shipped 2 couriers in 29 d (10-31, 11-13), fill_floor 1, exports/rotation 1 each.
  A contract needs min_contract_fill 0.6 × 1.5B = 0.9B of cargo, but main has 450M cash with 1.01B in Jita station bids
  (station realized −52M vs import +173M). The 0.6 gate is right on cost (Amarr fee 69M ≈ 7.7% of 0.9B), so cash is the issue.
- Verdicts: exports **kill** (1.04B Amarr export stock, 126M sold in 20 d, 248M + 399M singles untouched). rotation (bold)
  **kill** (1 Dodixie bid, 0 Dodixie couriers in 21 d). fill_floor **extend** to Tue 12-01: the floor holds out of sample
  (Tue refit f 0.28 vs 0.33), but paper fills come from prints, so it only changes picks; adopt top_floor 0.3 in main then if
  the beat-rate fit agrees. start_1b pair, no_imports **extend**.
- New: `station_enabled` knob (new_buys skips station bids; test added). Bold `imports_only` (station_enabled false). Success
  by Thu 12-10: ≥1 courier/week, return and realized above main over the same dates, liq ≥ main. Flex `stale_step_20` (Mon's
  idea): success = lower unsold share and higher liq than main without realized falling below main's (shows from ~12-06).
  e2e test now adds its own rotation variant so that code stays covered. Slots 6/6 (bold imports_only, flex stale_step_20).
- Projection 1B start: start_1b ~+0.8%/wk, more_time ~+1.1%/wk → 4B in 2.5–3.5 years. Both are station-only by design
  (import_min_nw 4B), and station trading is the weak leg. Idea for next Thu: a 1B variant with import_min_nw 1B, 1 contract.
- Alerts (29): liquidation 54% / Typhoon 8.2%: legacy, step-down continues (Thu 19 decision). Stale Amarr sells: step-down each
  Amarr visit. Idle Jita bids: Bomb Launcher kept (on top, no sellers), the others are dust. 11-25 daily file missing = the outage
  day (confirmed). Thresholds kept.
- Next: Fri memo: raise the station-vs-import capital split with the user; Sat check imports_only/stale_step_20 started cleanly.

## 2026-11-27 · weekly review and memo (Friday)
- Week: main NW 4.95B → 5.12B (+3.4%; +2.41% since 10-28), realized −47.1M → +120.6M, liq 50% → 54%. Capital I-a Enduring
  Armor Repairer sold its last 2 units at 179.7M (11-23/24) after one 10% step: +263M on the item; w/o best+worst −121.5M.
  Relists 55 (38.6M), broker 18.1M. All time import +173M vs station −52M. 3 sim logins (58 min). Memo: reports/2026-11-27-memo.md.
- Found: 1.01B in Jita bids while imports are cash-gated (0.45B free vs 0.9B contract). Six 1-unit bids placed Mon 11-24 04Z
  (52236 232M, 85656 173M, 57119 123M, 41525 65M, 98440 23M, + 12076) were on top in 0 of the last 24 checks. At 5 days they
  turn stale 11-29 04Z, minutes after Sat's 03:48Z login, so they'd sit to the next session (~7 d). Changed: strategy
  `buy_stale_days` 5 → 4 (main + all variants; logic-gap fix like 11-20, no probe). 41 tests pass.
- Alerts (30): liquidation 54% / Typhoon 8.2%: legacy, step-down continues (Thu 19 decision), under push lines. Stale Amarr
  sells: step-down each Amarr visit. Idle Jita bids: Bomb Launcher and Nomad Gamma (new, 92.5M) are on top (24/24, 17/24) with
  no sellers yet, so they're kept; behind-rival ones go at 4 d now; Gneiss/Dark Glitter/Fullerite are dust. Thresholds kept.
- Grades: all topics changed something except Tue (marginal). No reassignment. Usage flat (avg 22/day vs 22 baseline).
- Asked the user: shift main's capital from station to imports before imports_only reports (~12-10)?
- Next: Sat check the Mon bids got cancelled and whether a courier ships with the freed cash.

## 2026-11-28 · risk and concentration (Saturday)
- Exit value (best bid ÷ cost, Amarr/Jita books 23:38Z): stock 3.67B at cost, 1.34B at bids. 10 holdings under 50% = 2.39B,
  all from the 10-31 Amarr courier except Antikythera. No bids at all: Typhoon SKIN 418M, Golem SKIN 389M, Void XL; then
  Boots 0.01, M-Set 0.07, Crystal Epsilon 0.13 (exit list), Valdimar 0.28, Antikythera 0.41, Dread Guristas 0.44. Liq/NW 54% (50% a week ago).
- Concentration: top 5 = 35.5% of NW. Only Typhoon is over 8% (8.17%, bought before the SKIN exclusion). 94% of stock is
  Amarr imports. Stress: top 3 −30% = 6.9% of NW. Age: 3.57B of stock > 7 d, 2.75B > 14 d (the 10-31 courier lot).
- Step-down is working: ledger shows −10% per Amarr visit on the lot (Typhoon ask 816M → 535M, 1.28× cost; M-Set 700M → 459M).
  It reaches the floor in ~2–3 more visits. Then those orders stop being repriced and alert again, which is the useful signal.
- Falling prices: State Defense Booster III (Jita stock, 26.2M) fell −46% (bid −81%) in 6 d. It got past the trend filter as a
  station bid placed before the fall. Exit-listed (fast). Antikythera (exit fast for 6 d): our ask 0.23× sits below the best bid
  0.41×, so switched to `dump`.
- Alerts (33): the 24 stale-sell alerts are false alarms while the step-down acts, because `stale_handled_days` 3 < the 4–6 d gap
  between Amarr visits. Changed to 7. Liquidation 54% / Typhoon 8.2%: legacy, accepted, no push (lines are 50% / 15%).
  Hezorime III 196 u (152k) and idle Jita bids are dust. Mon's 1-unit bids (0.84B): behind a rival, cancelled at tonight's 03:48Z login (buy_stale_days 4).
- No new probe: slots 6/6 (stale_step_20 is already the risk probe). Process note: I ran `trader.run --help` by mistake, and it does a
  full run with no argument parsing. Its local state edits were left uncommitted and the bot owns state.
- Next: Sun confirm Mon bids cancelled + 98425/34575 sold; next Sat track liq/NW and lot step-down progress.

## 2026-11-29 · is the fill model realistic? (Sunday)
- Calibration (6 full days 11-22..28, 11-25 outage skipped): Jita median **0.796** (0.662 last Sun), Amarr 0.712 (0.757); Jita max
  1.26 (one item), Amarr max 0.97. Per-day Jita: 0.59–0.65 up to 11-18, 0.74–0.86 from 11-19 = the Perimeter reaching-bid merge
  (11-18). Expected and not an overcount (region history includes Perimeter). Paper Jita fills are now ~20% more generous vs
  official than when alpha 0.6 was set; kept alpha/gone_weight, watch Jita ratio stays < 0.9.
- Own fills since 11-22, all portfolios (280; 205 checkable before today, ±1 d vs region history): ISK-weighted 90% in range,
  8.6% conservative, 1.1% optimistic (last Sun 88/11/1). Today's 1.7B of fills look 12% optimistic only because 11-29 history
  isn't out yet (e.g. 30024 bid 159k: daily low reached it on 15/20 days). Median fill 1.0% of day volume.
- Time on top since 11-22 (28.3k checks): predicted 0.13 vs observed 0.46; observed plateaus at 0.41–0.45 after 24 h while the
  plain model decays to 0.04–0.10. Floor fit now 0.37 (bias 0) / 0.4 (MSE): supports adopting top_floor ~0.3–0.35 at Tue's
  fill_floor decision. No time-of-day effect (0.42–0.49 per 6 h block). Snapshot gaps median 1.7 h, p90 2.0 h: spacing fine.
- Alerts: 9 medium stale sells are orders the step-down skipped. Gap: `new > floor` check froze orders whose 10% cut would cross
  the floor (Valdimar 134.8M vs floor ~130M, 24 d). Changed: step goes to the floor instead (test added, 42 pass). 18/49/55 are
  partial fills waiting for the 10-day idle rule; 28/53 (station/import, never repriced) and 14 (Golem SKIN) need a look Mon.
  Liquidation 55% / Typhoon 8.2%: legacy, accepted (push lines 50%/15%). Idle Jita bids: dust or on-top no-sellers. Thresholds kept.
- Sat's check: Mon 1-unit bids cancelled (41525, 85656, 57119, 52236, 98440). 98425 listed (exit fast), not sold yet.
- Next: Mon look at why oid 14/28/53 never stepped; Tue adopt top_floor in main if beat-rate fit agrees.

## 2026-11-30 · audit the picks (Monday)
- Holdings vs 90 d official history (ESI, region): the 1.06B at cost in 3 legacy Amarr items barely trade there: Typhoon SKIN
  (1 trading day in 90), Golem SKIN (2), Men's Boots (2). That's 21% of NW with no bids. SKIN and Apparel are already excluded
  (categories 30/91), so nothing new can get in that way. Known legacy (10-31 lot), so no push. NW overstates them.
- Other holdings have real demand. Dread Guristas RL trades 67/90 d (3.4/d), but our ask 72.2M is above the 7 d avg 65M, so the step-down
  will close the gap. Zero-Point Mass Entangler: 15/d in the region, yet 0 fills in 13 d at the cheapest Amarr ask. Region volume
  isn't station volume, so the sim is right to be stingy.
- Mon look at oid 9/14/53: today's plan already steps them to the floor (126.6M / 130.2M / 8.57M), so Sun's fix works. oid 28
  (Infomorph Key, 12M) is skipped as low value. It's dust.
- Candidates (12 station + 12 import in the summary): all traded on 7/7 days. Spike flags (7 d ÷ 90 d avg price): Core C-Type
  Thermal Hardener 2.14 (station, 106% margin), Shadow Serpentis 10MN AB 1.67 (import, 123%), Corpus A-Type 1.55, Precursor
  Dread 1.42. New boosters/tokens have only 15–19 d of history. Our implant bids (Nomad γ/δ, Virtue ε) sit at 0.73–0.84 of the 90 d avg, so they're falling.
- Changed: avoid Cartesian Temporal Coordinator to 12-14 (7 d avg 195k vs 90 d 65k, a 3.0× spike; held 156 + bid 309 = 74M). Alerts:
  new `[alerts] stale_min_frac` 0.005. Stale stock/sells under 0.5% of NW at cost are now info (6 of 14 medium were <15M dust:
  Mordunium 100 ISK, Hezorime, Mercoxit, Infomorph, Caldari Drone Spec). Test added, 42 pass.
- Alerts: liquidation 55% / Typhoon 8.2%: legacy, accepted (push lines 50%/15%). The other medium stale sells get stepped to the floor next
  Amarr visit. Idle Jita bids: dust, or on top with no sellers (Bomb Launcher, Nomads).
- Idea for Thu: a spike-guard probe (skip buys whose 7 d official avg is > 1.4× the 90 d avg) in fill_floor's slot if Tue adopts top_floor.
- Next: Tue fill_floor/top_floor decision. Sat check whether Golem/Typhoon freeze at the floor, then decide on a deeper stale_loss for no-market items.

## 2026-12-01 · competition and timing (Tuesday)
- First look at `ask_beat`/`bid_beat` (6 full days 11-25..30): real undercuts are 87% (ask) / 93% (bid) of near-top updates, so
  last week's "most updates sit behind us" was the exception (State Security Token), not the rule. Beat rate ranks time on top
  no better than plain updates (rank corr −0.29 both, 194 item-sides with 8+ checks past 24 h).
- Time on top past 24 h by beats/h: ≤0.01 obs 0.70 (pred 0.54), 0.01–0.05 0.55 (0.16), 0.05–0.15 0.46 (0.04), 0.15–0.4 0.27
  (0.005), >0.4 0.24 (0.001). Busy books keep a ~0.25 floor. Row fit since 11-25 (15.7k): best f 0.35 k 0.5 (log-loss 10.37k),
  f 0.3 k 1 10.59k, plain 41.4k. Third consistent week (0.33, 0.28, Sun 0.37, 0.35). Still bimodal: 89 of 194 never on top.
- **Changed: `[sim] top_floor` 0 → 0.3 in main (and all variants); fill_floor killed (adopted).** 0.3 is under the 0.35 fit and
  near the busy-book 0.24, so planning doesn't over-favour bot books. fill_floor +0.95% vs main +0.55% since 11-27, liq 85%.
  Slot free for Thu (spike guard). Only picks change (fills come from prints). e2e test pinned to plain model: with the floor its
  synthetic book never shipped a courier; live fill_floor kept 2.1B free (1 courier/11 d), so watch main's imports. 42 pass.
- Bots by beats (≥1 undercut/h on 5 of 6 days): 39 Jita ask + 68 Jita bid books, Amarr 1 + 2. Main sits on 3: Neurotoxin
  Control bid (0/48 on top), 50MN MWD II bid (0/48, part-filled so buy_stale_days skips it, 41.7M), State Security Token sell
  (1/44). Neurotoxin (never filled, 4.96 d at Sat's login) was one of the 4 low-value steps Sat's 74% session dropped; next
  Jita session cancels it. No avoid entries: the rules cover them. Rival timing by block/weekday unchanged from 11-24, not redone.
- Alerts (35): liquidation 55% / Typhoon 8.1%: legacy 10-31 lot, accepted (push lines 50%/15%). Medium stale Amarr sells: Sun's
  fix steps them to the floor next Amarr visit (Mon verified plan). Zeolites 36.8k Jita sell 9 d: under 10-day idle rule. Idle
  Jita bids: dust, or on top with no sellers; Neurotoxin above. Antikythera dump hasn't run: main has had no Jita session since
  Mon 11-23 (Sat ran Amarr→Jita at 74%). Thresholds kept.
- Next: Thu fill the 6th slot; watch if main's picks shift toward busy books after top_floor (share of new bids on bot books).

## 2026-12-02 · open questions: import hub (Q1), Wholesale (Q4), then time efficiency (Wednesday)
- Q1 (import hub) from 8 days of `state/hubs.csv`: under the old fill model Dodixie led on top-30 import profit/day 7 of 7 days
  (11-25..12-01 noon: 89–105M vs Amarr 57–91M, 1.1–1.55×). Since `top_floor` 0.3 (12-01 16:00) every hub jumped ~2× and
  Amarr ≈ Dodixie (176M vs 176M at 14:00 today, Amarr ahead 6 of 10 runs). The ranking depends on the fill model, so the
  pre-12-01 rows don't count. Keep Amarr; judge again Wed 12-16 on 2 weeks of post-floor rows only.
- Also from hubs.csv: Jita station candidates 20–37 → 545 after top_floor (predicted 213M/day). Today's plan still only
  places 4 new Jita bids (~9.3M/day profit each), so no capital rush onto bot books yet. Thu: check the share of new bids on bot books.
- Q4 (Wholesale IV): slots 40/113, ISK 77%, time 24/25 min. Slots aren't the limit. Stays parked. The rest of the list is
  live-only (Q6, Q9 structure fee) or running as experiments. **List exhausted pre-go-live → Wed turns to time efficiency.**
- Time, today's Jita→Amarr plan (1345 s + 120 overhead of 1500): new buys earn 18.5 M/min, Amarr undercut sells 11–23,
  low tail 1–6. Two leaks: (1) 3 aged Jita dust sells (Hezorime 5k, 152k, Mercoxit 0.8M) forced through for 135 s at ~0.1 M/min;
  (2) all sell repricing is tier 1 and admitted before new buys whatever its rate (~9 steps under 6 M/min ≈ 250 s ≈ 4 bids, ~70M).
- **Changed:** `[strategy] aged_min_frac` 0.0002: aged stock under 0.02% of NW at cost (~1M) is no longer forced. Test added.
  (2) is a strategy change: Thu probe candidate (defer maintenance under ~5 M/min until after new buys) if a slot is free.
- Alerts (35): same as Tue. Liquidation 55% / Typhoon 8.1%: legacy 10-31 lot, accepted (push lines 50%/15%). Medium stale Amarr
  sells: today's plan steps them all (Amarr leg). Idle Nomad γ/δ bids (215M): the plan cancels both next Jita session (bot books).
  Zeolites 36.8k Jita sell: 10-day idle rule. Dust: info. Thresholds kept.
- Next: Thu spike guard / maintenance-deferral probes; Wed 12-09 check secs_* against Sat session reports.

## 2026-12-03 · experiments (Thursday)
- Scoreboard since 11-26 (book NW): main +0.69% (realized +35M, liq 54%), start_1b +0.21% (+2M, liq 93%), start_1b_more_time
  +4.15% (+43M, liq 88%; since start +7.55% vs start_1b +2.67%), stale_step_20 −0.52% (−26M, 1 session), imports_only 0.00%, no_imports −0.32% (−15M).
- **Bug: imports_only never traded.** At Sat 11-28's login its plan had 0 steps. Over 7 days ~1 in 4 runs planned nothing (11-27 10–20h,
  11-28 18–23h, 11-30 14h–12-01 08h). Cause in `ship_bundle`: a load of 1.5–1.8B needs 2 contracts, each <60% full
  (`min_contract_fill`), so the whole shipment was dropped instead of shipping one full contract. **Fixed:** trim the load to n−1 contracts
  (greedy, in rank order) before the fill gate. Test added. Main (Amarr) is affected too whenever its load lands in that band.
- Decisions: **no_imports killed** (answered: 36 d −3.30% / −165M realized vs main +3.12%; e2e test now defines it itself).
  **control_fresh started** (regular): fresh 5B on current settings, the fair baseline for the fresh probes (main carries the 10-31 lot).
  Success measure: none, it's the reference. imports_only **extended**, clock restarts at Fri 12-04's login. Judge it vs control_fresh on
  return, liq and courier fees by Thu 12-17. stale_step_20 **extend** (1 session so far; judge vs control_fresh on liq/unsold). start_1b /
  start_1b_more_time **extend**: more time leads by 4.9 pts after 36 d; one more week then write it up for go-live (Fri memo).
- Slots: 5 of 6 (bold imports_only; regular control_fresh, start_1b, start_1b_more_time, stale_step_20). Flex slot open: spike guard
  (7 d avg > 1.4× 90 d) or maintenance deferral (<5 M/min after new buys) both need code; build one next Thu. Over budget for today.
- No login since Sat 11-28: random schedule (only 1 weekday logon drawn, next Fri 07:08), not a fault.
- Alerts (35): same set as Wed. Liquidation 54% / Typhoon 8.1%: legacy 10-31 lot, accepted (push lines 50%/15%). Stale Amarr sells
  step to the floor on the next Amarr leg. Idle Jita bids: dust, or the Nomad/Neurotoxin bot books cancelled next Jita session. Thresholds kept.
- Projection 1B: start_1b +2.67%/36 d ≈ 0.5%/wk → 4B is out of reach at this pace; start_1b_more_time ≈ 1.5%/wk ≈ 93 wks. Not a plan yet.
- Next: Fri check imports_only ships a courier; Sat whether main's import load now ships more often.

## 2026-12-04 · weekly review and memo (Friday, first of the month: step-back)
- Week (book NW 11-27→12-04 14:00): main 5.121→5.165B (+0.86%, realized +44M, liq 54%); start_1b_more_time +6.2%, start_1b +2.0%,
  stale_step_20 −0.4%, control_fresh −0.5%, imports_only 0% (first courier today, 2.99B / 48M fee: Thu's trim fix works).
- **Bug: main shipped no courier at Fri 07:08 Jita→Amarr with 1.25B cash.** Bundle sized to 2 full contracts (~3B, like imports_only)
  > free cash ~1.14B (cash − 2% reserve), so `b["cash"] <= cash` dropped it whole and 0.7B went to new Jita bids (escrow 0.34→1.05B).
  **Fixed:** `ship_bundle(..., cash)` caps load value at free cash − max_contracts × contract_fee, so it sizes down to 1 contract
  (≥0.9B fill) instead. Test added, 45 pass. Applies to main and all variants. Explains much of "imports cash-gated" since 11-20.
- Alerts (33): same set as Thu. Liquidation 54% / Typhoon 8.1%: legacy 10-31 lot, accepted (push lines 50%/15%). 10k unallocated SP:
  a user action, asked in the memo. Stale Amarr sells: step-down acting. Idle Jita bids / hangar dust: info. Thresholds kept.
- Step-back (memo): fills 0.80 Jita calib, fees 547M vs 165M realized, 107 Jita bot books; go-live not ready (skills 1.1%, broker 2.7%).
- Grades: all 6 days changed something; no reassignment. Usage week avg 27 calls (+21% vs baseline), under the 50% line.
- Next: Sat confirm main ships a courier at its next Jita login (load ≈ free cash, 1 contract); Thu flex probe.

## 2026-12-05 · risk and concentration (Saturday)
- Exit value (best bid ÷ cost, 12-04 daily, 31 holdings): 11 under 50% for 2.98B at cost, almost all from the 10-31 legacy lot in Amarr.
  8 of them have **no Amarr bids or asks at all** (Typhoon/Golem SKIN, Valdimar, Standup M-Set, Dread RL, Boots, Gravid, Crystal ε).
  They've been at their floor (≈1.00× cost) for days, so the step-down is finished. Liquidation 50.1% (11-21) → 53.6% (11-28) → 54.0% today.
- Concentration: top 5 = 35.1% of NW (Typhoon SKIN 8.1%, Golem 7.5%, Valdimar 7.3%, Standup 6.5%, Crystal 5.7%). Amarr 57.5%, Jita 3.9%;
  import 57%. Age: 3.02B of 3.17B stock is over 7 d old, 2.98B over 14 d. Stress test: top 3 −30% = 6.9% of NW. Push lines (50% / 15%) not hit.
- Falling asks (11-28→12-04): Nomad γ −16% (92M, Jita), Shrapnel Bomb −20%, State Defense Booster III −23%, State Security Token −44% (16.5M).
  All small and already on the step-down; no exits added.
- Jita check on the lot: 3 items trade in Jita above cost. Valdimar ask 149.9M vs cost 126.1M, Standup ask 397.5M (bid 311.6M) vs 333.8M,
  Gravid Vorton ask 84.8M / bid 57.8M vs 54.3M. **Built `exit` mode "move"** (`"to": "jita"`): cancel the sell order and courier the stock
  to the other hub in the same session; it lands as normal stock and sells there. Test added. **Moved all 3** (~870M at cost, one 69M
  contract). Estimated +80M after fees, and the Jita bids lift liquidation by ~0.4B. The rest (SKINs, Dread, Boots) are below cost in Jita: they stay.
- Guard review: none of this got past today's guards. The lot predates exclude_categories and the audit filters (10-31).
- Alerts (31): liquidation 54% / Typhoon 8.1%: legacy lot, partly acted on above. Push lines not hit. Stale Amarr sells sit at their floor.
  Idle Jita bids are either dust or bot books the next Jita session cancels. 10k SP: waiting on the user. Thresholds kept.
- Next: at main's next Amarr session, check the cancel+courier ran (ledger "courier amarr->jita"). Remove the 3 entries once they've sold in Jita.
  Fri: decide whether to take the loss on the SKINs and Dread RL (Jita asks 0.75–0.93× cost) instead of holding at 0 return.

## 2026-12-06 · is the fill model realistic? (Sunday)
- Calibration (6 days to 12-04): Jita median **0.808** (0.796 last Sun), Amarr **0.811** (0.712); Jita 90th pct 0.97, max 1.46; Amarr
  max 1.97 (one item, 2 under 0.3). Jita steady since the Perimeter merge; Amarr's rise is new: watch that it stays < 0.9. alpha/gone_weight kept.
- Own fills 11-29..12-05, all portfolios (344, 5.49B), vs region history ±1 d: ISK 78.6% in range, 10.6% conservative, 10.7% optimistic
  (last Sun 90/9/1, but then the latest days had no history yet). Most "optimistic" ISK is within a tick or two (30024 159k vs low 160k).
  Over 2% outside the official range: 45 fills, 148M = **2.7% of fill ISK**: main 1.9%, start_1b 2.6%, **start_1b_more_time 7.3%** (~7M overstated,
  ~0.7 pt of its lead). Worst: bids at 496/607 when nothing traded under 869/1097 (3685, 23041); asks 15–60% above the day's high (97549, 97555, 27369).
- Cause: the history gate looks back 14 days, so a price reached 10 days ago still counts after the market has moved (3685 reach 0.29, 23041 0.5).
  Replayed on the same fills: 7 d keeps 77% of phantom ISK, **5 d keeps 40%**, 3 d 15%; in-range fills keep 100% / 100% / 108%.
- **Changed:** `[sim] reach_days = 5` (new; `PriceLevels(reach_days=)`), used by the price check in fills and picks; day volume
  (max_day_share) still uses history_days 14. Test added, 46 pass. Applies to main and every variant from the next run.
- Time on top since 11-29 (20.6k checks): observed 0.41; plain pred 0.088 (logged without the floor) → with floor 0.3 ≈ 0.36. By age: 0–6 h 0.66
  vs 0.68, 6–24 h 0.42 vs 0.42, 3–7 d 0.32 vs 0.41: floor still slightly conservative (old orders fit ~0.38). Keep 0.3. No time-of-day effect (0.40–0.43).
- Alerts (31): same set as Sat. Liquidation 54% / Typhoon 8.1%: legacy lot, accepted (push lines 50%/15%). Stale Amarr sells at their floor;
  3 being moved to Jita. Idle Jita bids: dust or bot books. 10k SP: waiting on the user. Thresholds kept.
- Sat's move (54534 etc.): no main session since, so no courier amarr->jita yet. Check at the next one.
- Next: Thu judge start_1b_more_time's lead after reach_days (phantom share was 3x main's); next Sun re-run this check, want < 1% of fill ISK > 2% outside.

## 2026-12-07 · audit the picks (Monday)
- **Bot down 12-05 22:01 → 12-07 ~00:00 UTC (every run failed, ~24 runs).** Cause: Sat's `exit` mode "move" emits a sell-order
  `cancel` step without `mine`; render's "Cancel buy orders" table did `s['mine']` → KeyError after the plan was built. Sat's test
  covered the planner, not the render. **Fixed:** the step carries `mine`/`side`, group 5 is now "Cancel orders" and marks moved sells
  "(sell order: ships to …)", render tolerates a missing price. Render test added, 47 pass. The run handles the 48 h snapshot gap
  (max_gap_hours restart), so no inferred-volume spike. Lesson: a new step shape needs a render test too.
- Gap: nothing alerts when the bot itself stops (alerts are written by the bot). Idea for Wed: a check in this session (last "run" commit > 6 h).
- Candidates (summary from 12-05, 12 station + 12 import) vs 90 d region history: 21/24 have 90 d of history and real repeat demand
  (Jita 1.9–90 trades/d; Amarr imports 1.1–8.7). Flags: **Sver's Modified Salvager** (Jita, 513M → 888M, 63%): only 14 d of history,
  7 d avg 0.72× its own avg, one unit ≈10% of NW → **avoid to 12-21**. **Dual Heavy Pulse Laser II** (Amarr import, 123%): 1.72× spike → **avoid to 12-21**.
  Republic/Federation Hardpoint Booster II: 24–25 d old, 0.75× but 33–42 trades/d, cheap: kept (max_trend_drop guards new buys).
  Corpus C-Type Thermal Hardener 98.7% at 1.9 trades/d, 1.17×: kept, thin; watch. Holdings: unchanged since Sat (no data), not re-audited.
- Idea (needs code, Thu flex): a min-history guard (skip items with < 30 d of official history, or < 0.8× own avg), the mirror of the spike guard.
- Alerts (30): stale since Sat (no bot runs). Liquidation 54% / Typhoon 8.1%: legacy lot, accepted (push lines 50%/15%). Rest as Sun. Thresholds kept.
- Next: confirm the 00:00 UTC run succeeds and main's next Amarr session runs the move cancel + courier (ledger "courier amarr->jita").

## 2026-12-08 · competition and timing (Tuesday)
- Rival timing, 7 daily files (11-29..12-05; 12-06/07 lost to the bot outage): near-top updates/h per traded item by UTC block ask 0.21 / 0.23 /
  0.32 / 0.30, bid 0.21 / 0.26 / 0.35 / 0.33 (00-06 quietest again, ~1.6x under 12-18). By weekday flat (ask 0.25–0.29, bid 0.28–0.31, Sun top).
  Same shape as 11-24; the sim's per-block rates already carry it. Main's time on top since 12-01 (3.7k rows) flat by block 0.42–0.46.
- Bots (≥1 real undercut/h on 5 of 7 days): Jita 91 ask + 142 bid books, Amarr 4 + 3. Per day ~250–340 Jita ask / 335–440 bid books cross 1/h
  with no trend since 11-26, but the 5-of-N set churns (only ~87 of 241 also in the 11-26..12-01 window): books flicker around the line.
- Exposure: 1 of main's 37 orders on a bot book (State Security Token sell, 17.2M, on top 2/51 checks since 12-04, 2nd week flagged).
  New orders placed since top_floor (12-01): 1/9 asks, 0/9 bids on bot books (11-15..30: 1/21, 1/35), so the floor didn't push picks onto busy books.
  Next plan's 6 new orders: none on bot books. **Changed:** avoid State Security Token (96517) to 12-31 (bot book, trade price −44%); the held unit steps down.
- Rising competition (last 3 d ≥2x prior 4) on main's books: Hyperflurite bid 270M (0.02→0.31 beats/h, on top 0–20%) and Dromi II bid 246M
  (0.10→0.46): the current plan already cancels both (outbid). Scorch Bomb ask, Hezorime bid: small. No time-on-top probe: top_floor covers it.
- Follow-up: Sat's 3 "move" exits haven't run. Sun's Amarr session replayed a plan made before Mon's render fix, so it relisted o9/o12/o18
  rather than cancelling them. Not a bug; the next Amarr session should cancel and courier them (check ledger "courier amarr->jita").
- Alerts (32): liquidation 53% / Typhoon 8.1%: legacy 10-31 lot, accepted (push lines 50%/15% not hit). Caesium Amarr sell 21 d (medium) and the
  info stale Amarr sells: step-down acting. Idle Jita bids: dust or outbid; the plan cancels the big ones. 10k SP: waiting on the user. Thresholds kept.
- Next: Wed bot-down check (last "run" commit > 6 h); Fri decide on the SKINs/Dread RL loss; confirm the move courier.

## 2026-12-09 · open questions (none due; Q1 re-judge 12-16) → time efficiency (Wednesday)
- Bot heartbeat (Mon's idea): runs every ~2 h today, last 22:02 UTC; no gap. Still no automatic check: this session looks at `git log` each day.
- Move exits (Valdimar/Standup/Gravid): still waiting. No main session since Mon 19:05 (Jita→Jita). Today's plan has the Amarr leg with all 3
  cancels (13–30 M/min) + the courier, so they go at the next session.
- Sessions (17): full ones run 1445–1500 s (8 of 17 reach plan_seconds 1500); 3 partial (0.56–0.76). Main's plan today 1165 s, 27 steps:
  new Jita bids 32 M/min, cancels 20–23, Amarr reprices 17, Jita reprices 5.8, low tail (6 steps, 170 s) 1–2 M/min worth 3.7M. 19 skipped (< 1.03 M/min).
- **Leak confirmed (from 12-02):** start_1b's plan is at the 1500 s cap in 31 of its last 32 versions, with 385–510 s (27–34%) on upkeep under
  5 M/min (~8M total) while new bids earn 6–86 M/min. Same for no_imports (590 s) and start_1b_more_time (775 s of 2365). Main's time is not tight.
- **Built** `[strategy] maint_defer_rate` (ISK/min, default 0 = off): upkeep under the rate (not aged, not forced) is admitted after new buys.
  `Planner.split_maintenance` + test. No behaviour change until a variant sets it.
- secs_* can't be checked before live (no real session logs); click estimates unchanged. min_step_value_frac 0.0002 kept (the tail is small).
- Alerts (34): unchanged from Tue. Liquidation 53% / Typhoon 8.1%: legacy 10-31 lot, accepted (push lines 50%/15% not hit). Stale Amarr sells at their
  floor or on the step-down; 3 moving to Jita. Idle Jita bids: dust or outbid (plan cancels Dromi/Hyperflurite/Standup Reactor, 763M). 10k SP: user. Thresholds kept.
- Next: Thu experiments: slots full (6). Start a `start_1b` + maint_defer_rate 5e6 probe if a slot frees; success = more new bids per session and higher
  realized at equal liq/unsold over 2 wks. Fri: SKINs/Dread RL loss decision.

## 2026-12-10 · experiments (Thursday)
- Scoreboard since 12-04 (book NW): main −0.29% (realized 140.9M all-time, liq 56%), control_fresh −0.71% (liq 85%), start_1b +4.98%,
  **start_1b_more_time +9.59%** (all-time +17.85% vs +7.78%), stale_step_20 0.00% (liq 92%, unsold 45%), imports_only 0.00% (liq 80%, unsold 90%).
- No sim login since Mon 12-07 19:05 (random schedule), so this week's moves come from resting orders.
- more_time lead holds after Sun's reach_days fix (since 12-07: +8.52% vs +3.65%). It's spread across items (top item 21.8M; realized without
  best+worst 160M vs 76M) and 55 vs 30 sells since 12-04. Extra early time ≈ 2× return at 1B. **Extend to Fri**, then write it up for go-live and kill it.
- imports_only: courier 1 (3.04B) reached **Dodixie** 12-08, courier 2 (1.43B) lands today. 0 orders: no session since then, and the current plan
  jumps to Dodixie and lists 12 sells. Not a bug. ~89% of its NW is in one hub. **Extend**; judge vs control_fresh on Thu 12-17.
- stale_step_20 vs control_fresh (same dates since 12-04): 0.00% vs −0.71%, liq 92% vs 85%, unsold 45% vs 62%: better on risk. **Extend** to 12-17 (2-week bar).
- **Started start_1b_defer** (flex, regular): 1B start + `maint_defer_rate` 5M/min. Success = more new bids per session and higher realized
  at equal liq/unsold vs start_1b over the same dates (fresh start, so compare plan mix first, then return from ~12-17). Slots 6/6.
- Alerts (34): unchanged from Wed. Liquidation 56% / Typhoon 8.1%: legacy 10-31 lot, accepted (push lines 50%/15% not hit). Move exits and
  stale Amarr sells wait on main's next Amarr session. Idle Jita bids: dust or outbid (the plan cancels the 763M). 10k SP: waiting on the user. Thresholds kept.
- Projection 1B: start_1b ≈ 1.5%/wk → ~95 wks to 4B; more_time ≈ 3.4%/wk → ~42 wks. Extra time is worth the most early on.
- Next: Fri memo: more_time write-up, the SKIN/Dread RL loss decision. Check that start_1b_defer initialised at the next run.

## 2026-12-11 · weekly review (Friday)
- Week (book NW): main −0.76% (5.164→5.125B, realized −39M: 138M courier fees for 2 contracts), liq **54%→62%** (Sat's 3 moves cancelled +
  couriered to Jita today; 763M outbid Jita bids cancelled). Main's first import courier in 4 wks (12-08, 802M) landed 12-11, listed: cash-cap fix confirmed.
  more_time +7.68%, start_1b +4.31%, stale_step_20 −0.23%, control_fresh −1.06%, imports_only −1.07% (Dodixie stock unlisted, no session), defer −1.44% (1 session).
- **Legacy loss decision:** Typhoon SKIN (Amarr: 1 trade in 90 d; Jita 46, ask 394.9M), Golem SKIN (2 vs 111, ask 117.9M), Boots (3 vs 88, ask 35.8M)
  → **exit mode move to Jita** (~0.93B, one ~69M contract; ~40M loss on the Typhoon accepted). Dread RL (2.5/d in Amarr) and Cartel PDS (0.7/d) stay on step-down.
- **Killed start_1b_more_time** (answered: 44 d +17.8% vs start_1b +9.0%). Slot free for Thu: the min-history guard probe (needs code).
- Alerts (28): liquidation 62% and Typhoon 8.2% now acted on (move). Hyperspherical Housing 8.0% (new, Jita bid 411M): 31 d old item but
  ~190k/day traded vs our 6.8k, price rising 45k→80k: accepted at the cap. Golem SKIN stale: moving. Shrapnel Bomb (29 left, 24 d), Low-grade
  Nomad Gamma (7 d): real-demand items on the step-down, fine. Idle Jita bids: dust. 10k SP: asked again in memo. Thresholds kept.
- Memo: reports/2026-12-11-memo.md. Next: Sat check the move exits run at the next Amarr session; liquidation trend.

## 2026-12-12 · risk and concentration (Saturday)
- Liquidation 61% of NW (3.14B of 5.15B; 11-28 54%, 12-05 54%, 12-11 62%): over the 50% push line. Stock 2.90B, of which ~1.03B sellable at the
  hub's best bid. Nearly all of the gap is the legacy 10-31 Amarr lot (no Amarr buyers). Amarr holds 51% of NW as stock, Jita 6%. Courier (875M, the 12-05 moves) lands Mon 12-14.
- Top 5 = 33% of NW: Typhoon SKIN 8.2% (alert; the move to Jita is in the current plan: cancel o13/o14/o16 + courier), Golem SKIN 7.7% (moving), Naga Navy
  Issue 7.1% (new import; Amarr 5.8/d at ~231M vs cost 180M, but the live Amarr ask is 174.9M, now under cost: the import margin is shrinking, watch it),
  Dread RL 5.6%, Boots 4.9% (moving). Stress test: the top 3 falling 30% = 6.9% of NW. Nothing over 15%.
- **Dread Guristas RL**: 39 d, 0 trades seen at the Amarr station in 14 d, even though our 52.6M ask is the station's lowest (next ask 98.7M). Fri's "2.5/d in Amarr"
  was region-wide history. Jita sold 63 in 14 d at ~34M. **Exit move → Jita** (rides the same contract; ~40M loss). Cartel PDS stays (2 station trades at 67.7M ≈ our ask).
- **Low-grade Nomad Gamma** (Jita, 92.5M): 30 d avg 95M → 7 d avg 65M, best bid 0.16M, our ask 96M. **Exit fast** (~30M loss). Crystal Epsilon: fast exit since 11-28, 1 left at 128.7M.
- Falling prices (best ask −10% or more in 6 d): Hyperspherical Housing −15% (exit 1.00 at the bid, liquid, fine), DHPL II −15% (avoided type; 47M, exit 0.75), Naga −14% (above).
- Guard review: none of these got past a guard. The legacy lot predates the guards; Nomad fell after we bought it. Gap: idle bids **on top** never expire. The behind-rival rule
  can't fire for them, so 6 Jita bids (ore, Neurotoxin Control: 19–37 d, ~27M) sat there. **Built `buy_idle_days` = 14** (any zero-fill bid gets cancelled) + test.
- Alerts (27): liquidation/Typhoon: acted (moves, see above); no push, since the 50% line counts liquidation under 50% and 61% is above it. Golem SKIN: moving. Shrapnel Bomb: Amarr 161 units/14 d,
  our ask at break-even, fine. Nomad: exit. Idle Jita bids: cleared by buy_idle_days. Stale-stock Hezorime/Mercoxit: sells listed in the plan. 10k SP: user. Thresholds kept.
- No probe started: 5/6 slots used and the free one is held for Thu's min-history guard. Next: check the moves ran + the Mon courier; watch Naga's Amarr ask vs cost.

## 2026-12-13 · is the fill model realistic? (Sunday)
- Calibration (5 days): Jita median **0.793** (0.808 last Sun), 90th pct 0.89, max 1.07; Amarr **0.760** (0.811), max 5.4 (one item). Steady; alpha/gone_weight kept.
- Own fills 12-06..12-13, all portfolios (538, 7.10B) vs region history ±1 d: **1.5% of ISK > 2% optimistic** (2.7% last week before reach_days 5):
  main 1.7%, start_1b 4.6%, defer 8.5% (2 fills today, history for 12-13 not out yet). The rest is in range; "below the low" fills are all within 0.5%
  (tolerance artefact). reach_days fix confirmed: keep 5.
- Day-volume share: 0 fills over 100% of the official day; 23% of ISK took >50%, all 1-unit items with 1 trade that day (Dodixie 19038/16004 at
  404M/141M, Amarr 33926 exit) where we were the lowest ask at the traded price: plausible. Caveat: control_fresh and imports_only both "sold" the
  same single unit; variants are independent paper books, so compare them to main, not summed.
- Time on top since 12-06 (14.7k checks): observed 0.346, plain pred 0.106 → with floor 0.3 ≈ 0.374 (slightly optimistic this week; fit floor 0.27;
  weekly fits 0.33/0.28/0.35/0.38/0.27, mean 0.32). By age 0–6 h 0.60 vs 0.62, 6–72 h ~0.27 vs ~0.37, 3–7 d 0.50 vs 0.32. By 6-h UTC block 0.31–0.38. Keep 0.3.
- Snapshot spacing / gone_weight probes: no free slot (held for the min-history guard), skipped.
- Alerts (22): liquidation 66% (61% Sat) and Typhoon 8.6%: the move ran, 1.34B courier Amarr→Jita sent 12-13, lands ~12-17 (no push: 50%/15% lines not hit).
  Hyperspherical Housing 8.0%: bid filled, now a 6.8k Jita sell; liquid, accepted. Shrapnel Bomb: real demand, break-even step-down. Idle Jita
  bids: buy_idle_days 14 should cancel them at main's next session. Stale stock Mercoxit/Cartesian: small. 10k SP: user. Thresholds kept.
- Changed nothing. Next: Mon audit Naga Navy Issue Amarr ask vs cost; check idle bids got cancelled; Thu: verify both couriers listed in Jita.

## 2026-12-14 · audit the picks (Monday)
- Audited 24 summary picks (12 Jita station + 12 Amarr import) + all 62 holdings vs 90 d region history (days of history, orders/d, 30 d and 7 d avg ÷ 90 d avg).
- **Finding: new-release cluster.** Main holds **0.96B = 18.8% of NW** in items with only **6 days** of history (Wightstorm Sunyata/Rapture/Vitarka IV boosters,
  Cryostatic Suppressor, Cryograph Resolver), each under the 8% cap. Demand is real and rising (IV boosters 98–142/d, Cryo 335–465/d), and the IV prices have held 4 days
  (Sunyata 36M vs cost 27.6M). But the lower tiers are sliding (Rapture II 2.8M → 0.6M) and Cryostatic dropped 45.9M → 7.5M on day 2. Not a trap (no push); it's a concentration risk.
  **Built `pick_min_history_days`** (PriceLevels.age_days + apply_reach drop, test) and started the **min_history_30** probe (6th slot, regular, as planned 12-07). Main stays at 0.
  Success = realized ≥ control_fresh with better worst position and liquidation, from 12-15 to ~12-28.
- Spikes and crashes among the picks → **avoid to 12-28**: Small Energy Neutralizer II (Amarr 7 d 2.74× the 90 d avg), Centum C-Type Thermal Energized Membrane (Jita 1.85×),
  Republic Fleet Mining Survey Chipset (0.34×: 214M → 70M). Cartesian avoid (expired today) **extended to 12-28**: still 2.6×. Watch: Ice Mining Laser II 1.60×, Crystalline Carbonide 1.45×,
  Mobility Booster III (30 d old, 0.74–0.84×; the trend guard covers it). The other 18 picks: 90 d of history, 1.6–44 orders/d, 0.9–1.3×. Fine.
- Holdings: Naga ask 187M vs cost 180M (back above cost, OK). Exigent Drone Firepower Mutaplasmid 7 d 0.69× (cost 27.1M, last 25M, 5 held): watch. Boots 0.43× (moving, loss accepted).
- Alerts (20): liquidation 67% / Typhoon 8.6% / Golem 8.0%: the 1.34B move courier lands ~12-17 (50%/15% push lines not hit). Shrapnel Bomb: 33/d, ask at break-even, fine.
  Idle Jita bids (2k–11M): the planner drops their cancel as low-value, so they never clear. **The idle_buy alert now skips bids under the dust line** (0.5% NW). 10k SP: user. Stale sells: step-down.
- Next: Tue check min_history_30 initialised. Thu: probe vs control_fresh; Wightstorm IV prices vs our costs (exit if they fall below cost).

## 2026-12-15 · competition and timing (Tuesday)
- Rival timing, 7 days 12-08..12-14 (all rows): near-top updates/h per item by UTC block ask 0.15 / 0.17 / 0.24 / 0.22, bid 0.10 / 0.12 / 0.16 / 0.15.
  Same shape as 12-08 and 11-24: 00-06 UTC quietest, ~1.5x under 12-18. Absolute levels aren't comparable with 12-08 (different row set). By weekday flat (ask 0.19–0.20, Mon/Sat top).
- Bots (≥1 undercut/h on ≥5 of 7 days): Jita 105 ask + 124 bid books, Amarr 3 ask, Dodixie 2 (12-08: 91+142 / 4+3). Per day 287–364 ask / 295–360 bid books: no trend.
- **Exposure rose:** 5 of main's 24 new orders since 12-08 sit on bot books (12-08: 1/18). These are Heat Sink II bid (on top 2% of checks), Arabellata bid (0%), Wightstorm Rapture IV bid
  (26%, 147M), Wightstorm Nirvana IV bid (0%, 55M) and the Cryostatic sell (12%). Bots moved into the new-release books from day 2 (beats/h 0.1 → 1–2.3).
- Cause: the fill model's top_floor 0.3 assumed 30% uncontested time on every book. Observed ToT (33k checks, 11-29..12-14) by book activity: bids on quiet books (<0.25 upd/h) 0.47 / 0.41 (wk1/wk2),
  busy books 0.07–0.24; sells quiet 0.53 / 0.50, busy 0.20–0.38. Both weeks agree. So 0.3 was too low for quiet books and about 2x too high for busy ones, which pushed picks onto bot books.
- **Changed:** [sim] `top_floor_busy` 0.2 for books with mean rival updates/h ≥ `top_floor_busy_rate` 0.25, and `top_floor` 0.3 → 0.4 for the rest (surv/surv_avg/fill path + test). This is a realism fix
  judged on match to observed ToT (2 weeks of data), so no probe. It applies to every portfolio alike. Expect fewer bids on busy books and slightly more fills on quiet ones.
- Rising competition on main's books: Compressed Hezorime bid 0.09 → 0.70 beats/h (21M, on top 52%): small, the outbid rule covers it. min_history_30 initialised (−0.47%, entry broker fees).
- Alerts (17): liquidation 63% / Typhoon 8.6% / Golem 8.0%: 1.34B move courier lands ~12-17. **Valdimar 8.0% (new)**: legacy lot moved to Jita, 3 × 141.6M ask vs 136.1M cost, thin book
  (Jita bid 65.8M on 12-12 = exit 0.48). Accepted at the cap with the step-down running; Sat re-checks it. Shrapnel Bomb / Cartel / Void XL / Archiver / Drone Spec / Nomad: step-down working.
  Stale Jita ore stock: dust. 10k SP: waiting on the user. No push lines hit. Thresholds kept.
- Next: Sun fill check: ToT obs vs the new two-floor prediction; Thu: watch the share of new orders on bot books (target ≤ 1 in 10).

## 2026-12-16 · open questions: import hub (Q1) re-judged → closed (Wednesday)
- Q1 on post-top_floor `state/hubs.csv` only (12-02..12-16, 13 days, 199 runs; bot gap 12-06/07): top-30 import profit/day by daily mean,
  Amarr led 7 days and Dodixie 6 (runs 95 vs 104). Longest streak 2 days. Levels: Amarr 155–468M, Dodixie 172–411M, Hek 101–208M, Rens 54–166M.
  Both hubs rose ~2× since 12-08 (new-release items and the 12-15 quiet-book floor 0.4), and they rose together.
- Realized cross-check, 12-03→now: fresh 5B variants that auto-picked Dodixie: control_fresh +3.93% (197M), stale_step_20 +3.94%, imports_only +3.25%.
  start_1b (Amarr, 1B) +7.59%. Main (Amarr) −1.09%, all from the legacy lot. Different capital and books, so no hub signal.
- **Closed Q1: keep Amarr** (the 2-weeks-running rule isn't met). `import_hub = "auto"` stays for go-live. STRATEGY.md updated, reopen at a 14-day streak.
  Idea for Thu (slots 6/6): a start_1b_dodixie probe, if a slot frees up, to settle the hub question at the likely live capital.
- Open-question list: exhausted pre-go-live (Q4 parked, Q5/6/9 live-only), so Wednesdays stay on time efficiency. No new session logs to test secs_*.
- Alerts (17), unchanged since Tue: liquidation 63% / Typhoon 8.6% / Golem 8.0%: the 1.34B move courier is in transit and arrives ~12-17 10:40 UTC.
  Valdimar 8.0%: accepted Tue (step-down). Shrapnel Bomb: real demand, break-even. New: Compressed Brimful Bitumens 629 units = 0.73M, dust (info).
  Other stale sells: step-down working or dust. 10k SP: waiting on the user. No push lines hit (liq ≥ 50%, no position > 15%). Thresholds kept.
- Changed: STRATEGY.md only. Next: Thu: courier listed in Jita? liq should rise. start_1b_defer vs start_1b; share of new orders on bot books (≤ 1 in 10).

## 2026-12-17 · experiments (Thursday)
- Scoreboard 12-04→12-17 (book NW): main −1.55% (legacy lot; realized −80M), control_fresh **+4.61%** (realized 231M, liq 84%, stock 48% NW), stale_step_20 +4.38% (218M, 85%, 41%),
  imports_only +3.09% (154M, 79%, 95%), start_1b +8.17% (84M, 86%, 31%). Since 12-15: start_1b_defer +1.31%, min_history_30 −0.47% (entry fees, 1 sell).
- Robustness (realized minus best and worst item): control_fresh 230→**86M** (one Dodixie item 91174 = 154M), stale_step_20 192→**103M**, imports_only 154→**117M**.
- **Adopt stale_step 0.20 in main** (2 weeks, consistent with 12-10): profit level with control (−0.23 pt, ahead after removing best/worst, station +14M vs −58M) and less unsold stock (41% vs 48%; 12-10: 45% vs 62%). Probe killed.
- **imports_only (bold): extend to 12-24.** Behind on return and 95% NW in stock, but best on robust realized and ahead since 12-15 (+1.63% vs +1.16%). Kill if its stock hasn't converted by then.
- **start_1b_defer: extend to 12-24**, low value so far: its sessions run 915–1390 s, under the 1500 s cap, so deferral never kicks in. It sits on 468M cash (46% NW) with 27 orders vs start_1b's 41 (fresh-start ramp). Kill if still uncapped.
- min_history_30: 3 days, too early (to ~12-28). control_fresh and start_1b are baselines.
- **New probe start_1b_imports** (free slot): 1B, import_min_nw 0.5B, hub Dodixie. start_1b has never imported (import_min_nw 4B), so Wed's start_1b_dodixie idea would have been a clone. This one tests whether imports pay at the live capital.
  Success = return ≥ start_1b with liq ≥ 75% and no position > 15%, judged ~12-31. Slots 6/6 (bold: imports_only; flex: start_1b_defer).
- Alerts (16): the 1.34B move courier **arrived in Jita 12-17 10:40 UTC** (Typhoon/Golem SKINs, Valdimar etc.). It lists at main's next session, and liquidation stays 61% until then (SKINs have thin bids anywhere). Typhoon 8.7% / Golem 8.1% / Valdimar 8.0% are just over the cap
  because NW fell, not because we added. Accepted, step-down now 20%. Shrapnel Bomb: real demand, break-even. Other stale sells: step-down or dust. Jita ore stock: dust. 10k SP: waiting on the user. No push lines hit.
- Projection 1B: start_1b +11.05% in 6 wks ≈ 1.8%/wk → ~78 wks to 4B. Bot-book share of new orders not checked (budget). Next: Fri memo; Sat: did the Jita listings lift liq?

## 2026-12-18 · weekly review (Friday)
- Week: main NW 5.13B → 5.09B (−0.61%), realized −31M (138M courier fees: the 12-13 legacy move + the 12-15 import), liq flat at 62%. Fresh variants: control_fresh +6.63%, imports_only +4.54%,
  stale_step_20 +4.53%, start_1b_defer +4.31%, start_1b +3.29%. Main's realized without its best and worst item is −108M (legacy lot, 79% NW unsold).
- **Found:** the next plan lists the moved legacy lot in Jita at break-even, far above the market (Typhoon 457.8M vs ask 392.0M, Golem 141.9 vs 110.9, Valdimar 141.6 vs 100.0,
  13933 51.5 vs 38.0, Boots 54.2 vs 26.8; Jita history: Typhoon trades 270–449M, Golem ~120M, Valdimar 150M → 100M in 2 d). The step-down stops at break-even, so ~1.2B could never sell.
- **Changed:** overrides `move` can take `then` (exit mode once in the target hub), and any exit can take `min_frac` (floor = cost × frac). Code is in run.load_overrides and the strategy exit floor, with a test; 52 pass.
  All 5 moved items set to then fast, min_frac 0.75. Typhoon, Golem and 13933 sell at market (~−190M), Valdimar and Boots wait at the floor. Worst case ~−360M (7% NW). The user is asked in the memo.
- Alerts (21): liq 62% and Typhoon/Golem/Valdimar 8.0–8.6% are the same lot and clear as it sells (no push: 50%/15% lines not hit). Shrapnel Bomb: break-even, real demand, kept.
  Stale Amarr components (13 Quantum Microprocessor etc.), Jita ore, Cartesian 1 unit: dust. 10k SP: user (memo). Thresholds kept.
- Grades: Sat/Mon/Tue/Thu/Fri changed, Wed marginal, Sun nothing (1st week): no reassignment. Usage week average 18.5 calls (baseline 22).
- Next: Sat: did the moved items list at market and sell? Liquidation up? Tue: bot-book share of new orders. Thu 12-24: imports_only / start_1b_defer kill-or-keep.

## 2026-12-19 · risk and concentration (Saturday)
- Liquidation 62% of NW (Saturdays: 11-28 54%, 12-05 54%, 12-12 62%, 12-19 62%). Stock 3.90B at cost. **The moved legacy lot is not listed yet:** main's last session was Wed 12-16 19:17 PT,
  before the courier landed (12-17), and the next one is Sun 12-20 22:41 PT. So Fri's then=fast / min_frac 0.75 fix hasn't run yet. That's the logon schedule, not a bug.
- Live Jita vs the 0.75 floors: Typhoon ask 392.0M (floor 330M; 16 trades in 14 d at 254M avg, so it may not fill), Golem 109.6M (floor 102M) and 13933 38.1M (floor 37.1M) sell at market.
  Valdimar 99.0M (floor 102M) and Boots 24.6M (floor 39.1M) hold. Standup M-Set: our 374.7M ask is the cheapest (next real ask 599.7M, 26 trades in 14 d at 376M): fine.
- Top 5 = 37% NW: Typhoon 8.6%, Golem 8.0%, Valdimar 8.0%, M-Set 7.1%, 13933 5.8%. All are the legacy lot and over the cap because NW fell. Stress test: top 3 −30% = 377M = 7.4% NW. Nothing over 15%, and liq is over 50%, so no push.
- **New risk: the Wightstorm IV boosters** (Sunyata 9, Vitarka 5, Rapture 4, Nirvana 3 = 516M = 10% NW, all bought 12-13..15). Jita trade averages halved in 5 days
  (Sunyata 37.2 → 15.6M, Vitarka 34.0 → 14.7M, Rapture 31.0 → 17.0M, Nirvana 26.0 → 8.7M) on ~100 trades/day. Bids 0.15–0.44× cost. Our break-even asks sit above the market.
  **Exit fast, min_frac 0.5** for all four (liquid now, still falling). Guard review: bought at the day-4..6 peak of a new release, when prices were rising, so the falling-price filter couldn't fire.
  That's the case min_history_30 tests (judged ~12-28 vs control_fresh). Exit ratios at the bid elsewhere: Boots 0.33, State Sec Token 0.36 (avoided), and the rest ≥ 0.72.
- Age: sells >14 d: Cartel PDS 46 d (station trades at our ask), Archiver/Shrapnel 33 d, State Sec Token 21 d: step-down or dust. Bids with 0 fills >5 d: ore dust, cancel skipped as low value. Accepted.
- Alerts (20): liq / Typhoon / Golem: legacy lot, sells from Sun's session. Other stale sells/stock: step-down or dust (Amarr components 13 Quantum Microprocessor etc. <1M). 10k SP: user. Thresholds kept.
- No probe: slots 6/6. Next: Sun/Mon: did the legacy lot and Wightstorm list at market and sell? Liq should rise. Thu 12-24: imports_only / start_1b_defer decision.

## 2026-12-20 · is the fill model realistic? (Sunday)
- Calibration (inferred ÷ official volume): Jita median **0.809** (0.793 last Sun), 90th pct 0.91. Amarr **0.803** (0.760), max 2.9 (one item). Steady, so alpha 0.6 / gone_weight 0.8 stay.
- Own fills 12-13..12-19, all portfolios (368 fill-days) vs inferred day volume: 3 over 100% (3.1% of ISK), all single units on a 0.8-unit inferred day (the gone_weight 0.8 × 1 unit). Plausible. 10 over 50% (9.5% ISK).
- **First check of Tue's two-floor ToT model**, rows split by book activity (near-top updates/h over 12-06..12-19, busy ≥ 0.25). Fitted floor, pre (12-06..12-15) / post (12-15..12-20, 19.1k checks):
  asks quiet 0.44 / 0.39 (model 0.4), asks busy 0.25 / 0.18 (model 0.2): fine. **Bids quiet 0.26 / 0.20 (model 0.4), bids busy 0.20 / 0.13 (model 0.2): too optimistic.**
  Post-period bids on quiet books: observed on top 0.262 vs predicted 0.448. Bids at > 0.5 upd/h are on top only 0–10% of the time.
  By 6 h UTC block it's flat (quiet 0.36–0.42, busy 0.14–0.20 observed), so the misfit comes from the side, not the time of day.
- **Changed:** `[sim] top_floor_buy = 0.25`, `top_floor_busy_buy = 0.15` (new `side` argument through surv/surv_avg, used for the station bid survival `sb`, Strategy.rate and sim bid fills; test added, 53 pass).
  This is a realism fix on 2 consistent windows, the same footing as 12-15, so no probe; it applies to all portfolios. Expect fewer station-flip picks that depend on bids (q = min(A·sa, B·sb)) and fewer paper bid fills.
- Watch: share of new orders on busy books went **up**, not down: all portfolios 61% → 72% and main 52% → 80% (n = 10, small). Tue (bot books) should check whether picks still land on contested books.
- start_1b_imports: 0 sessions since 12-17. It follows the shared logon schedule (first one tonight, Sun 22:41 PT, same as main). Not a bug, but its judging date moves to ~01-03.
- Alerts (19): liquidation 64% / Typhoon 8.6%: the legacy lot and the Wightstorm exits run at main's session tonight (22:41 PT), the first since 12-16. Stale sells: step-down or dust. Amarr components and Jita ore: dust. 10k SP: user. No push lines hit. Thresholds kept.
- Next: Mon: check that the legacy lot and Wightstorm listed and sold, and that liquidation rose. Next Sun: bid ToT vs the 0.25/0.15 floors.

## 2026-12-21 · audit the picks (Monday)
- Audited the 24 summary picks (12 Jita station + 12 Amarr import) and 21 holdings over 0.4% of NW against 90 d official history (trading days, orders/d, 7 d and 30 d avg ÷ 90 d avg).
- **Spikes again (3rd Monday running):** Unstable Heat Sink Mutaplasmid (Jita station, 7 d 1.72×: 48.7M → 78.2M since 12-13, and in tonight's plan) and Outrider (Amarr import 47%: Amarr 49M → 97–123M since 12-11; Jita spiked the same way and is back to 60M).
  **Built `pick_max_spike = 1.6`** (PriceLevels.spike_ratio: 7 d VWAP ÷ 90 d VWAP, needs ≥ 30 trading days; apply_reach drops the pick; test, 54 pass). It's on in main and every variant, because it automates
  the manual spike avoids of 12-07/12-14 (DHPL II 30 d 1.56× → 7 d 1.08×: that spike did revert). Avoid 49729 to 12-28 and Outrider to 01-04. **Domination Medium Cap Battery** (99.9%) avoided to 01-04: ~1 trade every 3 days, split 30–54M and 70–90M, so the 87M sell price is the top of the range.
- The other 21 picks have 31–90 d of history, 1–75 orders/d and 0.81–1.35×. Watch: Navy Salvager (Amarr, 33 d old, 46M → ~20M, flat for 7 d), Navy Cap Booster 400 1.35×, Crystalline Carbonide 1.33× (held, 260M, 5.2%: selling at 12k, last trade 12k, OK).
- Expired avoids removed: Sver's Salvager (567M → ~305M, flat for 6 d, now 47 d old) and DHPL II (reverted).
- **Legacy lot listed at Sun's 22:40 PT session:** Typhoon 391.9M, Golem 107.9M, 13933 at market. Valdimar (102.0M) and Boots (39.1M) wait at the 0.75 floor. Wightstorm: Vitarka and Rapture sold out (−69M / −39M), Sunyata 9 at 18.79M and Nirvana 3 at 15.99M still listed, with sells filling. Liq 65% (from 62–64%).
- **Typhoon SKIN looks like a trap:** official Jita history has only 41 trading days in 90 and **no trade since 11-21** (90 d avg 215M, last 142M). Our 391.9M ask (floor 330M) is above anything it has traded at. Boots 7 d 0.43× (23.9M vs 39.1M floor). Pushed: the floor needs the user's call (memo question).
- Alerts (22): liq 65% / Typhoon 8.8% / Golem 8.2% / Valdimar 8.2% are the legacy lot, now listed (Golem/Valdimar 8.2% only because NW fell). Shrapnel Bomb: at break-even, real demand. Other stale sells: step-down or dust. Amarr components / Jita ore: dust. 10k SP: user. Thresholds kept.
- Patterns: import realized +128M vs station −144M (legacy station lot). Predicted vs actual margin not checked (budget).
- Next: Tue: bot-book share of new orders. Thu 12-24: imports_only / start_1b_defer kill-or-keep. Next Mon: how many picks the spike guard dropped (look for a probe at 2.0 if it cuts good items).

## 2026-12-22 · competition and timing (Tuesday)
- Rival timing, 7 days 12-15..12-21: near-top updates/h per item by UTC block ask 0.145 / 0.168 / 0.236 / 0.212, bid 0.089 / 0.117 / 0.150 / 0.147. Same shape as the last 3 weeks: 00-06 UTC quietest, ~1.6x under 12-18.
  By weekday it's flat (ask 0.17–0.20, Wed lowest, Sat/Sun top). Bots (≥1 undercut/h on ≥5 of 7 days): Jita 89 ask + 103 bid books, Amarr 8, Dodixie 4 (12-15: 105+124 / 3 / 2). No trend.
- **Share of new orders on bot books, after the 12-15 and 12-20 floor fixes** (12-20 bid floors first ran at Sun's 12-21 06:40 UTC session): main 2/15, and both are forced (Nirvana exit ask, Caldari Navy Antimatter L bid 3.6M).
  All portfolios together: 10/109 = 9% (12-15..12-20: main 10/24, incl. Wightstorm exits). The ≤ 1 in 10 target is met, so no ToT-filter probe (and slots are 6/6 anyway).
- Our open orders, ToT predicted vs observed since 12-15: mostly in line. Exceptions: (1) **Loki Defensive - Adaptive Defense Node** (Amarr, 5 × 51.07M ask, cost 49.1M, 255M): never on top (0/27). Amarr beats/h 0.16 → 0.64,
  and Amarr price 110M → 45M from 12-19 as rivals imported (1-tick undercuts 7–18×/day). Jita is 37.5M on 40–70 trades/day, which caps it. Rising competition = exit: **exit fast, min_frac 0.85** (~−21M at 44.87M).
  (2) **'Cartel' PDS I** (Amarr, 7 × 67.02M, cost 30.2M, 47 d): on top 8% of checks with "0 beats" because the item isn't in the daily scan. Live book: a 1-unit undercut ladder (66.96–66.99M, 4 orders reissued today) vs ~1 trade/week.
  **Avoid to 02-28** (no re-buys). The stock stays on step-down. The bid is 24.5M (0.81 cost), so no exit. Note: the bot detector is blind to items outside the daily scan (Cartel, Typhoon, Golem).
- Legacy lot: a new rival undercut Typhoon at 391.6M (12-22 00:52). Three asks sit at ~392M, the bid is 11M, and the last trade was 11-21. Valdimar's floor is 102M vs a 99M ask, and the last trade (12-21) was 67M into a bid. Both wait on the user's floor call (pushed Mon).
- Alerts (26): liq 66% / Typhoon 8.8% / Golem 8.2% / Valdimar 8.2%: the legacy lot, listed (over 8% only because NW fell). **Standup M-Set 7 d (new, medium)**: ours is the cheapest ask (374.7M vs next 599.7M), on top 73% of checks, 26 trades/14 d at ~376M: fine.
  Other stale sells: step-down or dust. Amarr components and Jita ore stock: dust. 10k SP: user. No push lines hit. Thresholds kept.
- Next: Thu 12-24: imports_only / start_1b_defer kill-or-keep. Sat: did Loki clear? Is liq up? Later: add held items to the daily scan so rival detection covers them.

## 2026-12-23 · open questions (none due) → time efficiency + held-item scan (Wednesday)
- Open questions: none to do before go-live (Q4 parked; Q5/6/9 only once live). Added Tue's gap as a small question and closed it today: held items that trade little were missing from rival detection.
- **Cause:** `Day.flush` dropped every row under `daily_min_isk` (1M/day traded), so held items with thin books (Cartel PDS, Typhoon, Golem) never reached `data/daily/` and showed "0 beats".
  **Fixed:** `Day.keep` gets the types every portfolio holds or has orders on (`run.held_types`, after each portfolio runs). Those rows are stored whatever their volume. Test added, 54 pass. Rival counts on held items are accurate from tomorrow's file on.
- Time, main sessions: the last 7 were all full (frac 1.0, 1055–1490 s). Today's plan: 31 steps, 1205 s of 1500, 33 skipped under 1.0 M/min. Rates: Amarr/Jita reprices 2–131 M/min, new buys 5–34 M/min, and a tail
  (steps 27–30, 100 s) at 0.7–1.5 M/min worth 1.7M. Main isn't short of time, so min_step_value_frac 0.0002 stays.
- Variants: time-capped at 1455–1490 s are control_fresh, fill_floor, no_imports, stale_step_20, start_1b. Upkeep under 5 M/min uses 270–620 s per plan (no_imports 620 s for 26M).
  start_1b_defer runs at 1270 s with 325 s still under 5 M/min, because deferring only reorders the steps and there's slack. Judge it Thu against start_1b (realized, new bids per session).
  secs_* can't be checked until we have real session logs.
- Next main session: **Fri 12-25 18:25 PT** (the last one was Sun 12-20). Loki exit (Tue), Golem/Valdimar/13933/Boots and the Wightstorm leftovers move only then. Typhoon (1 @ 391.9M) still waits on the user's floor call.
- Alerts (26), same as Tue: liq 66% / Typhoon 8.8% / Golem 8.2% / Valdimar 8.2%: the legacy lot, listed, no session since. Standup M-Set: cheapest ask, fine. Other stale sells: step-down or dust.
  Amarr components / Jita ore: dust. 10k SP: user. No push lines hit (liq ≥ 50%, no position > 15%). Thresholds kept.
- Next: Thu 12-24: imports_only / start_1b_defer kill-or-keep. Tue: re-run bot detection with held items in the files (Cartel, Typhoon).

## 2026-12-24 · experiments (Thursday)
- Scoreboard (book NW) since 12-04: control_fresh +3.89% (realized 195M, liq 88%, unsold 40%), **imports_only +4.64%** (232M, 82%, 80%), start_1b +10.46% (134M, 86%, 24%), main −2.96% (legacy lot).
  Since 12-17: start_1b_defer +2.78% vs start_1b +2.66%, control_fresh −0.04%, imports_only +1.31%, min_history_30 −0.31%, start_1b_imports −1.44% (6 trades: entry fees, first session was 12-20).
- Robust realized (minus best and worst item): imports_only **195M** vs control_fresh 166M (last week 117M vs 86M), fees/turnover 3.9% vs 4.6%. Its stock is converting: unsold 95% → 80% NW, realized 154M → 232M.
- **imports_only (bold): extend to 12-31, with an adoption rule.** Now ahead on return, realized and robust realized, but behind on liq (82% vs 88%) and still 80% NW in stock. The 12-17 kill test ("not converting") failed: it is converting.
  Adopt `station_enabled = false` in main on 12-31 if it's still ahead of control_fresh on return and robust realized with unsold < 60%.
- **start_1b_defer: killed.** Its sessions never reach the 1500 s cap (915–1390 s; Wed: 1270 s), so deferral only reorders steps. 12-10..12-24 it made +3.89% vs start_1b +5.22%, and it's level since 12-17. The 12-17 kill rule ("still uncapped") applied.
- **New flex probe spike_2** (fresh 5B, `pick_max_spike = 2.0` vs main's 1.6): Mon's guard went in without a probe. Does it cut good items? Success = realized ≥ control_fresh with no worse worst item and liq within 3 pt, judged ~01-07 → loosen to 2.0.
  Slots 6/6: bold imports_only, flex spike_2, regular control_fresh / start_1b (baselines), start_1b_imports (~01-03), min_history_30 (~12-28).
- Projection 1B: start_1b +13.41% in 7 wks ≈ 1.8%/wk → ~78 wks to 4B. The last 3 weeks ran 3.5%/wk (~40 wks) and the last week 2.7%/wk. So extra active weeks matter more than any single setting tested so far.
- Alerts (25), unchanged since Wed, and no main session since 12-20 (next **Fri 12-25 18:25 PT**): liq 67% / Typhoon 8.8% / Golem 8.2% / Valdimar 8.2% are the listed legacy lot (Typhoon floor waits on the user).
  Standup M-Set (medium): cheapest ask, real demand (Tue). Compressed Eifyrium and the other stale sells: step-down or dust. Amarr components / Jita ore: dust. 10k SP: user. No push lines hit. Thresholds kept.
- Next: Sat: did Fri's session clear Loki / Golem / Valdimar and lift liq? 12-28: min_history_30 verdict. 12-31: imports_only adopt-or-kill.

## 2026-12-25 · weekly review (Friday)
- Week 12-18 → 12-25 (book NW): main 5.09B → 5.00B (−1.78%, realized −91M: Wightstorm exits −108M), liq 62% → 67%. imports_only +1.45% (+75M), start_1b +0.76%, control_fresh −0.98% (−51M: Jita station losers vs Dodixie import winners), min_history_30 −0.32%, start_1b_imports −1.44%.
- Only 1 main session this week (Sun 12-20). Next: tonight 18:25 PT, Sun 12-27 ×2. Exits set Tue (Loki) run tonight.
- Legacy lot, live ESI: Typhoon 6 Jita trades since Aug (81–449M), new rival ask 379.9M, bid 21M; floor 330M stays pending the user. Golem asks 102.5M ≥ floor 102.3M (can sell tonight). Valdimar trades 67–80M vs floor 102M: waits; memo asks the user.
- Grades: all six day topics changed something. No reassignment. Usage week avg 17.8 calls (baseline 22).
- No changes. Memo: reports/2026-12-25-memo.md. Alerts (25) unchanged since Thu: legacy lot (listed), Standup M-Set (fine), step-down/dust, 10k SP (user). No push line hit.
- Next: Sat: did tonight's session clear Golem/13933/Loki/Wightstorm and lift liq? 12-28 min_history_30 verdict; 12-31 imports_only adopt-or-kill.

## 2026-12-26 · risk and concentration (Saturday)
- Fri 18:44 PT session ran: Sunyata 7 sold at 15.6M (cost 27.6M) and Nirvana 1 at 11.2M. That's −111M book NW (5.00 → 4.89B), the planned Wightstorm exits. Liq 3.29B = 67% (62% on 12-19, 61% on 12-12), up only because the worst stock sold.
- Exit value (live best bid ÷ cost): Typhoon 0.05, Sunyata 0.18 (2 left, floor 0.5), State Sec Token 0.25 (dust), Boots 0.34, Cryograph Resolver 0.34, Golem 0.37, Valdimar 0.49, Dread Guristas RL 0.56, Standup M-Set 0.71, Shrapnel/Loki 0.73. The rest is ≥ 0.76.
- Concentration: top 5 = 39.1% NW. Typhoon 9.0%, Golem 8.4%, Valdimar 8.3%, Standup M-Set 7.4%. Stock: Jita import 2.35B, Amarr import 0.80B, Jita station 0.14B. Stress test (3 largest −30%) = 377M = 7.7% NW.
- **Legacy lot vs its 0.75 floors (official Jita trades over 30 d):** Golem 0.85–0.88 (our 0.75 ask is the best ask, should clear). Dread Guristas RL 0.56–0.77 on 236 trades (ours 0.76, moving). **Boots 0.44–0.62, Valdimar 0.49–0.59, Typhoon last 0.32**: none can clear at 0.75.
  Those three are 1.11B = 23% NW. Cutting the floors to ~0.55 would realize ~−0.45B, so it stays the user's call (memo 12-25). Holding costs no ISK while cash isn't the bottleneck (ISK in use 84%).
- **Guard gap fixed: the step-down ignored the next rival ask.** Fri cut Standup M-Set 374.7M → 361.6M under a 599.7M rival ask, and the official trades on 12-24/25 were 601–648M (1.67–1.80x cost).
  Added `stale_step_max_gap = 0.25`: no step-down when the next ask is ≥ 25% above ours (test added). Separate lead for Sun (fills): on 12-24 an inferred 0.8-unit sale at ~600M didn't fill our cheaper 1-unit paper ask. Do thin-market 1-unit orders fill too rarely in the model?
- **Cryograph Resolver → exit fast, min_frac 0.6** (6 at 6.9M, 41M): trades 1.03–1.23x through 12-25, but the live ask fell to 0.77x and the bid to 0.34x. It's a new release (the Wightstorm pattern), and our ask (1.28x) sits far above the market.
- Loki: ours (0.91) is now the best ask, 4 trades/day at ~0.9: clearing. Gravid Vorton trades 1.44x, our ask 1.45x: fine. Old small Jita bids (Hezorime 14.7M, Heat Sink II 12.1M, 34–50 d) are on top, so not idle.
- Alerts (25): liq 67% / Typhoon 9.0% / Golem 8.4% / Valdimar 8.3%: the legacy lot above (user's call on floors). Caracal Navy Issue bid 6 d (81M): on top in a thin market, info. Other stale sells: step-down or dust. Amarr components / Jita ore: dust. 10k SP: user.
  No push (liq ≥ 50%, max position 9.0% < 15%). Thresholds kept. No new risk probe: slots 6/6, and min_history_30 (new-release guard, the Cryograph/Wightstorm lesson) gets its verdict 12-28.
- Next: Sun: the thin 1-unit fill question above. Mon 12-28: min_history_30 verdict. 12-31: imports_only adopt-or-kill. Next Sat: did Golem / Dread RL / Loki / Cryograph clear?

## 2026-12-27 · is the fill model realistic? (Sunday)
- Calibration (inferred ÷ official, top 60 items): Jita median **0.808** (0.809 last Sun), Amarr **0.822** (0.803). Thin items too (70 random items each, 0.2–3 units/day, ≥ 5M): Jita 0.85 median / 0.83 pooled,
  Amarr 0.80 / 0.72; mid items (3–30/day) 0.88 / 0.84. So gone_weight 0.8 holds for thin books too. alpha 0.6 / gone_weight 0.8 stay.
- Fill sanity, sell fill-days 12-20..12-26, all portfolios (103 with official data): none over 50% of the official day's volume. The 18 with no data are today's (history not published yet).
- **Sat's lead (thin 1-unit asks fill too rarely?): yes, on paper.** I rebuilt each sell order's daily price from the ledgers and joined time_on_top and official history.
  On days with ≤ 3 units traded in the region, all at or above our ask, and our ask on top ≥ 80% of checks: paper filled on **28% of days (26/153 units)**; Jita 10% (21 days), Amarr 33%.
  On 87 of those days there was an inferred sale at the hub, and we filled 0.20 units per inferred unit. Fills track alpha × raw predicted survival (0.32), at 0.68x, while the observed top was 0.91.
  Cause: a print at or above our ask already means no real rival was cheaper at that moment, so the survival discount partly double-counts. Liquid items aren't affected (elig ≫ remain, so fills cap at remain).
  Unconditionally the ask floors still fit (1–3 trades/day: observed top 0.41–0.50 vs model ~0.6; 3–10/day 0.50–0.55 vs ~0.45). **No model change:** rivals reacting to a real order can't be measured
  on paper, and under-filling thin books is the safe direction before go-live. Logged under STRATEGY Q6 as the first live check: compare real 1-unit fills on thin books with paper. Implication: paper is pessimistic on clearing times for thin stock (Standup M-Set, Golem).
- Alerts (25): liq 66% / Typhoon 9.1% / Golem 8.4% / Valdimar 8.4%: the legacy lot (floors are the user's call, memo 12-25). Mjolnir Torpedo 60 × 8 d (new) and the Amarr components / Jita ore: dust.
  Other stale sells: step-down or dust. 10k SP: user. No push lines. Thresholds kept.
- Next: Mon 12-28: min_history_30 verdict (frees a slot?) and audit. 12-31: imports_only adopt-or-kill. Next Sun: bid ToT vs the 0.25/0.15 floors (skipped today for the thin-ask question).

## 2026-12-28 · audit the picks (Monday)
- **min_history_30 verdict: adopted** (`pick_min_history_days = 30` in main and every variant). In its window control_fresh bought <30 d items 12-13..12-17 and lost **191M** on them (98251 −125M, 98235 −85M, 98239 −20M, 98243 −18M; winners 98275 +40M, 98283 +14M).
  The probe made +34M on young items. Without the worst item that's still −66M vs +6M. Since 12-15: probe −0.57% / realized −29M / liq 87%, vs control_fresh −1.05% / −55M / 80%. This repeats main's Wightstorm (−206M) and Cryograph lessons. Probe killed, slot freed.
- Audited the 24 summary picks (12 Jita station + 12 Amarr import) against 90 d official history. The new guard would drop 3 of them: Unusual Icebound Salvage (15 d old, #2 Jita pick) and Potent / Extended 'Brainfreeze' Cerebral Accelerator (20 d, event items: supply is seeded by the event, so the price only goes down).
- **Falling prices pass the guards:** Federal Equilibrium Token (#1 Jita pick, 7 d avg 0.59x the 90 d avg; our 7.32M sell price is above the 7 d avg of ~5.5M) and Extended Brainfreeze (0.67x). The 14 d reach check accepts them because of older highs.
  **Built `pick_min_spike`** (apply_reach drops a pick whose 7 d ÷ 90 d avg is under it). Off in main (0.0). Test added. New regular probe **drop_07** (fresh 5B, 0.7). Success = realized ≥ control_fresh with no worse worst item and liq within 3 pt, judged ~01-11.
- The other 19 picks: 33–422 d old, 1.6–69 orders/day, 7 d avg 0.88–1.32x. Watch 'Augmented' Infiltrator (Amarr import, 1.58x, just under the 1.6 guard), Corelum B-Type MWD 1.32x and Cenotaph 1.29x (~2 trades/day, ISK-limited).
- Main holdings outside the legacy lot are small (Jita ore/compressed dust, Amarr components). No new trap among the large positions, so no push. The legacy lot is unchanged and still waits on the user's floor call (memo 12-25).
- Alerts (32): liq 67% / Typhoon 9.1% / Golem 8.4% / Valdimar 8.4% are the legacy lot. Valdimar is stale 13 d and Boots (new, medium) stale 8 d: both are held at the 0.75 floor, which they can't reach (user's call, Sat). Other stale sells are stepping down or dust.
  Stale stock (Mjolnir Torpedo, Amarr components, Jita ore) is dust. 10k SP is for the user. No push line hit. Thresholds kept.
- Slots 6/6: bold imports_only, flex spike_2, regular control_fresh / start_1b / start_1b_imports / drop_07. Not checked (budget): predicted vs actual margin.
- Next: 12-31 imports_only adopt-or-kill. ~01-03 start_1b_imports. Next Mon: did min_history_30 in main cut any good picks, and how many picks does drop_07 drop?

## 2026-12-29 · competition and timing (Tuesday)
- Rival timing, 12-22..12-28 (6 days, **12-25 missing**): near-top updates/h per item by UTC block ask 0.138 / 0.180 / 0.244 / 0.218, bid 0.082 / 0.120 / 0.157 / 0.145. Same shape for the 4th week: 00-06 UTC quietest, ~1.8x under 12-18.
  By weekday it's flat (ask 0.18–0.21, Sun/Mon top, Tue/Thu lowest). Bot books (≥ 1 undercut/h on ≥ 5 of 6 days): Jita 72 ask + 61 bid, Amarr 4, Dodixie 1. Busy books per day rose over the holiday weekend (ask 266–314 → 384 / 447 / 370 on 12-26..28). Watch whether that holds next week.
- Share of new orders on bot books since 12-22: **5/132 = 3.8%** across all portfolios (last week 9%). Main 1/25, a 0.8M Unusual salvage ask. The floor fixes hold.
- Legacy lot, live Jita: **Golem: two rivals now 1-tick each other hourly at 99.66 / 99.69M** (issued 12-29), under our 102.3M floor (0.75), and 3 trades on 12-27 averaged 50.2M. Sat's "should clear" no longer applies.
  Boots: rivals at 35.9M vs our 39.1M floor, trades 17.5–32M. Valdimar trades 67–99M vs the 102M floor. Typhoon: ours 379.4M is the best ask (rivals 379.5–379.9M), no trade since 11-21. Floors are still the user's call (memo 12-25), unchanged.
- **Ops bug found and fixed: queued runs replayed stale state.** 6 market runs failed at the push step since 12-18 (12-18 ×2, 12-25 06:00, 12-26 00:00, 12-29 ×2). A run queued behind another (concurrency group) checks out the commit from its *trigger* time, so it trades on an old portfolio and its push conflicts.
  The 12-26 00:00 one was the rollover run: it flushed 12-25's daily file, saved the cache (already on 12-26), then failed to push, so **12-25's file is lost** for good. Fixes: the workflow checks out `ref: github.ref_name` (branch head at run time).
  New `run.roll_day` keeps a cached copy of each flushed day (last 7) and rewrites any that git lost (test added). Side note: 12-24 has 25.5 h (block 3 7.5 h), likely overlap from the same race. Minor.
- Alerts (32): liq 65% / Typhoon 9.1% / Golem 8.4% / Valdimar 8.4% are the legacy lot. Valdimar stale 14 d and Boots 9 d (medium) are held at floors they can't reach (user's call). Other stale sells: step-down or dust. Amarr components and Jita ore: dust. 10k SP: user. Thresholds kept.
- Next: Wed: confirm no market-run push failures after the checkout fix. 12-31: imports_only adopt-or-kill. Sat: Golem price war vs its floor.

## 2026-12-30 · open questions (none due) → time efficiency (Wednesday)
- Tue's fix holds: all 29 market runs since 12-29 16:00 UTC succeeded. The one failure was 12-29 14:00 UTC, before the fix. The 12-28 and 12-29 daily files are complete (15.5k / 16.6k rows).
- Open questions: none due (Q4 parked; Q5/6/9 only once live). Q1 reopen test: since 12-16 Amarr led import profit on 10 of 15 days and Dodixie on 5, with at most 5 days in a row (12-24..12-28). That's far short of 14, so Amarr stays.
- Time, simulated main sessions: 12-25 and 12-27 12:40 were full. **12-27 20:53 was partial** (frac 0.56, 26/35 steps) and stopped before the jump, so it ended amarr→amarr and Jita went unrepriced until Tue. 12-29 was frac 0.82, 32/32 steps.
  Today's plan: 29 steps, 1085 of 1800 s, 43 steps skipped under 0.97 M/min. Main isn't time-limited, so min_step_value_frac stays.
- **Is the step order robust to early stops?** Across the 13 current plans, I compared the share of plan benefit done when a session stops at 30/50/70/90% with a greedy benefit-per-second order inside each hub.
  The block order captures nearly the same: main 0.83/0.93/1.00/1.00 vs greedy 0.85/0.93/1.00/1.00. The worst gap is 6 pt (min_history_30 and start_1b_more_time at 30–50%).
  What's lost at 30% (control_fresh 0.39, spike_2 0.50) is the other hub's steps after the jump, and that's structural. **No change:** assign_blocks already does the job.
- secs_* still can't be checked without real session logs. Stale plan.json files of killed variants are still in state/variants/ (harmless).
- Alerts (32): same set as Tue. Liq 66% / Typhoon 9.1% / Golem 8.4% / Valdimar 8.4% and the Valdimar (15 d) and Boots (10 d) stale sells are the legacy lot at floors that are the user's call (memo 12-25).
  Other stale sells are stepping down or dust. Amarr components and Jita ore: dust. 10k SP: user. No push line. Thresholds kept.
- Next: Thu 12-31: imports_only adopt-or-kill. Sat: Golem price war vs its floor. Fri memo: the partial-session stranding (jump not reached) as a session-habit note for go-live (do the jump before the tail).

## 2026-12-31 · experiments (Thursday)
- Scoreboard 12-04..12-31: control_fresh +1.44% (realized 72M, ex best+worst 44M, liq 84%, unsold 90%), imports_only +4.21% (210M / 176M, 83%, 83%), start_1b +13.56% (166M, 84%, 29%),
  spike_2 −1.44% since 12-24 (−72M, 86%), start_1b_imports +2.18% since 12-18 (22M, liq 100%), drop_07 −0.30% (−15M, 2 days, 3.0B in transit). Main −6.12% (legacy lot).
- **imports_only killed** (bold, due today). It's ahead on return and robust realized, but it fails unsold < 60% (83%), and the thesis is refuted: its import realized (210M) is *below* control_fresh's own import leg (+324M).
  The lead is control_fresh's station leg (−252M, of which −277M on four <30 d items 98251/98235/98239/98243, now blocked by min_history_30). 2.4B of its 4.35B stock has been listed > 14 d at ask/cost 1.00–1.05. Realized +46M since 12-17.
- **start_1b_imports reworked:** 0 couriers in 13 days. At min_contract_fill 0.6 a contract needs ~0.9B free, and station bids held 929M of 1.02B. It was a station clone (52 trades).
  Now station_enabled false + min_contract_fill 0.3 (450M contracts): a 1B imports-only test vs start_1b, judged ~01-14 (clock restarts today).
- **New bold fast_turn** (fresh 5B): min_margin 0.10 / import 0.15, stale_days 5, stale_loss 0.06. Hypothesis: unsold stock (83–90% NW in every 5B book, liq 66% in main) is the core drag, so enter only on wide margins and cut sooner.
  Success ~01-21 vs control_fresh: liq ≥ 90%, unsold < 60% NW, return not below control_fresh. Slots 6/6: bold fast_turn, flex spike_2 (~01-07), regular control_fresh / start_1b / start_1b_imports (~01-14) / drop_07 (~01-11).
- 1B projection (start_1b): 56 d +16.6% → 1.93%/wk → ~73 weeks to 4B. On the last 2 weeks (+2.7%/wk) ~52 weeks. That's still a long road, so the live plan shouldn't count on reaching 4B within a year.
- Alerts (33): new Gistum A-Type bid idle 6 d (98M, info): on top in a thin book, and buy_idle_days 14 cancels it. Fine. Liq 66% / Typhoon 9.1% / Golem 8.5% / Valdimar 8.4% and the Valdimar (16 d) / Boots (11 d) stale sells are the legacy lot, held at floors that are the user's call (memo 12-25).
  Other stale sells: step-down or dust. Amarr components and Jita ore: dust. 10k SP: user. No push line. Thresholds kept.
- Next: Fri memo: imports_only lesson (the mix beats either pure approach: no_imports and imports_only are both killed). Sat: Golem price war. Thu 01-07: spike_2 verdict, first fast_turn read.

## 2027-01-01 · weekly review and memo (Friday, first of the month: step-back)
- **Found: the character has trained nothing since 12-10.** The last queued skill (Trade 5) finished 2026-12-10 13:10 UTC. ESI keeps finished entries in /skillqueue/ until login, so `queue_empty = not q` never fired and the summary kept showing "Training now: Broker Relations 2…" (all finished in Nov).
  Fixed: `character.active_queue` (only entries finishing in the future count; paused entries have no finish date). `queue_empty` now uses it, and alert and summary show the last finish date. Test added. Memo question 1 asks the user to log in and queue skills.
- Week (book NW 12-25 → 01-01): main 5.003 → 4.840B (−3.26%, realized −163M: Fri 12-25 Wightstorm exits ~−111M, relist −20M, broker −31M), liq 67%. start_1b +2.8%, start_1b_imports +3.6%, spike_2 −1.3%,
  control_fresh −2.4% (−125M, young items), imports_only −0.7% (killed Thu). fast_turn untraded: no login since 12-31, next 18:43 PT tonight.
- Step-back: fees 1.15B vs gross ~+0.99B in main (courier 42%). At liquidation every 5B book is under 5B, and start_1b is at 0.97B. The 1B book beats every 5B book, so the method is capacity-limited.
  A second character beats more capital (parked until after go-live). Go-live: not ready (queue empty, broker 2.7%).
- Grades: Sat/Mon/Tue/Thu/Fri changed, Sun marginal, Wed nothing (1st week, no reassignment). Usage week avg 21.0 calls (baseline 22), about 26 today.
- Alerts (36): same as Thu. Legacy lot liq 67% / Typhoon 9.1% / Golem 8.5% / Valdimar 8.4% plus the Valdimar/Boots stale sells at floors they can't reach (user's call, asked again).
  New idle bids (Barrage XL, Glorified Entropic Muta, Alchemist BY-805, Amulet Delta, 5 d): info, buy_idle_days 14 handles them. The rest: step-down or dust. 10k SP: user. No push line. Thresholds kept.
- Memo: reports/2027-01-01-memo.md. Next: confirm the char_queue alert fires on the next run. Sat: Golem war, liq. Thu 01-07: spike_2 verdict, first fast_turn read.
