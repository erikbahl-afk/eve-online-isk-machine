# Summary · Wed 16 Dec 20:00 PST

Updated every ~2 hours. **Your real character** is the first section; everything after it is the **practice trader** (pretend ISK, real market data). Each section starts with a line on how to read it.

## ⚠ Alerts
_Automatic red flags from this run. The daily analysis must deal with each one: fix it, or explain why it's fine._


- 🟠 Liquidation value is 63% of net worth (3.19B of 5.05B): much of the stock couldn't be sold quickly without a big loss. _(open 41 days)_
- 🟠 Golem Exoplanets Hunter SKIN is 8.1% of net worth (409.06M). _(open 2 days)_
- 🟠 Black Market 'Valdimar' Drone Navigation DN-701 is 8.1% of net worth (408.16M). _(open 1 days)_
- 🟠 Typhoon Fleet Issue Capsuleer Elite XX SKIN is 8.7% of net worth (440.10M). _(open 41 days)_
- 🟠 Sell order for Shrapnel Bomb in amarr still has 24 left after 30 days. _(open 22 days)_
- 🔵 10,000 unallocated SP on the trading character. _(open 14 days)_
- 🔵 Sell order for State Security Token in jita still has 1 left after 12 days (small: under the dust line). _(open 5 days)_
- 🔵 Sell order for 'Cartel' Power Diagnostic System I in amarr still has 7 left after 41 days (repriced 0 d ago: step-down working). _(open 33 days)_
- 🔵 Sell order for Limited Expanded 'Archiver' Cargo in amarr still has 1 left after 30 days (repriced 0 d ago: step-down working). _(open 22 days)_
- 🔵 Sell order for Caldari Drone Specialization in amarr still has 5 left after 30 days (repriced 1 d ago: step-down working). _(open 22 days)_
- 🔵 Sell order for Legion Mjolnir Auto-Targeting Light Missile in amarr still has 128 left after 30 days (small: under the dust line). _(open 22 days)_
- 🔵 1 × Cartesian Temporal Coordinator unsold in the jita hangar for 18 days. _(open 9 days)_
- 🔵 629 × Compressed Brimful Bitumens unsold in the jita hangar for 8 days.
- 🔵 5 × Compressed Veldspar IV-Grade unsold in the jita hangar for 9 days. _(open 2 days)_
- 🔵 41 × Compressed Mercoxit II-Grade unsold in the jita hangar for 24 days. _(open 16 days)_
- 🔵 1 × Compressed Mordunium IV-Grade unsold in the jita hangar for 9 days. _(open 2 days)_

## 1. Your trading character
_Read from the game over SSO. Shows how far the skill plan is and what needs your attention._

- **Skill plan:** 1.1% done · 3,994,345 SP to go · about **79.2 days** of training left
- **Training now:** Broker Relations 2, Broker Relations 3, Broker Relations 4, Accounting 1 · next plan skill: Trade → 5
- **Unallocated SP:** 10,000 ← apply these (Retail, Broker Relations or Trade first)
- **Skill books still to buy and inject:** Daytrading, Advanced Broker Relations, Wholesale, Infomorph Psychology, Infomorph Synchronizing, Contracting
- Attributes Cha 27 / Mem 21 / Wil 17 · free remaps 2 · jump clones 0 · total SP 420,335
- Broker fee in Jita 4-4 with today's skills: 2.7% (goal 1.5%)

## 2. Practice portfolio
_The paper trader started with 5.00B on 28 Oct. Net worth counts stock at what we paid; liquidation is the worst case if we dumped everything into buy orders right now._

- **Net worth:** 5.05B (+1.00% in 49.4 days) · liquidation 3.19B
- **Where the ISK is:** cash 220.74M · locked in buy orders 563.62M · stock 2.35B · on a courier 1.91B
- **Profit so far (realized):** 49.79M. That's completed sales minus every fee paid. Fees: broker 274.12M, relist 119.77M, sales tax 124.94M, courier 483.00M
- **Location:** jita · import hub amarr · shipments on the way 2
- **What's limiting profit** (near 100% = the bottleneck): order slots 50/113 · ISK in use 96% · your time last plan 16 of 25 min

## 3. Results by strategy
_station = buy and sell in the same hub · import = buy in Jita, ship, sell elsewhere · spec = bets ahead of patches. Realized stays at 0 until items actually sell._

| Strategy | Spent buying | Sold for | Fees | Realized profit |
|---|---|---|---|---|
| import | 4.86B | 2.51B | 720.36M | 156.11M |
| station | 2.06B | 1.20B | 156.54M | -106.32M |

## 4. Strategy experiments
_Separate pretend portfolios trading the same market with the same logins but different settings. Whichever wins for about 2 weeks gets adopted by the main one._

| Experiment | Kind | Net worth | Change | Liquidation | Realized profit | What it tests |
|---|---|---|---|---|---|---|
| main | main | 5.05B | +1.00% | 63% | 49.79M | current settings (drives INSTRUCTIONS.md) |
| control_fresh | regular | 5.19B | +3.74% | 86% | 186.93M | fresh 5B on current settings from 12-03: fair baseline for the fresh probes (main carries the 10-31 legacy lot) |
| start_1b | regular | 1.10B | +10.08% | 88% | 100.79M | 1B starting capital, normal sessions: the likely live start |
| imports_only | bold | 5.14B | +2.77% | 79% | 138.60M | BOLD (clock restarts 12-04: 0 trades to 12-03, see journal): no Jita station bids at all, so cash stays free for full import contracts (main: station -52M, import +173M) |
| start_1b_defer | regular | 1.01B | +0.83% | 100% | 8.29M | flex probe (12-10): 1B start + maint_defer_rate 5M/min: upkeep under 5 M/min waits until after new buys (start_1b spends 27-34% of capped sessions on it) |
| stale_step_20 | regular | 5.14B | +2.81% | 88% | 140.38M | risk probe: stale_step 0.20 (vs 0.10): faster step-down of stale sells frees capital sooner; judged on liq, unsold, realized |
| min_history_30 | regular | 4.97B | -0.65% | 91% | -32.35M | audit probe (12-14): pick_min_history_days 30: no new buys in items with <30 d of official history (main holds 0.96B = 19% NW in 6-day-old Wightstorm/Cryo items); judged vs control_fresh on realized, liq, worst position |

## 5. Recent simulated logins
_When the practice 'you' logged in, which hubs it visited, and how much of the checklist it got through. Partial = the session was cut short on purpose, to test that._

| When (PT) | Hubs | Steps done / planned | Minutes | Cut short |
|---|---|---|---|---|
| Fri 04 Dec 07:08 | jita → amarr | 40 / 40 | 25 |  |
| Sun 06 Dec 22:06 | amarr → jita | 38 / 38 | 25 |  |
| Mon 07 Dec 19:05 | jita | 23 / 23 | 14 | yes |
| Fri 11 Dec 06:24 | jita → amarr | 30 / 30 | 24 |  |
| Sun 13 Dec 11:11 | amarr → jita | 32 / 32 | 24 |  |
| Sun 13 Dec 15:56 | jita | 25 / 25 | 18 |  |
| Tue 15 Dec 06:35 | jita → amarr | 33 / 33 | 24 |  |
| Wed 16 Dec 19:17 | amarr → jita | 36 / 36 | 25 |  |

## 6. Best and worst items
_Per item: units bought and sold, fees paid, and realized profit. Items bought but not sold yet show 0 profit and only their fees._

| Item (hub) | Bought | Sold | Fees | Realized profit |
|---|---|---|---|---|
| Capital I-a Enduring Armor Repairer (amarr) | 0 | 3 | 11.87M | 263.04M |
| Limited Expanded 'Archiver' Cargo (amarr) | 0 | 2 | 4.73M | 39.87M |
| Improved 'Guise' Cloaking Device II (amarr) | 0 | 2 | 1.79M | 31.97M |
| Low-grade Virtue Epsilon (jita) | 1 | 1 | 6.92M | 23.25M |
| Legion Mjolnir Auto-Targeting Light Missile (amarr) | 0 | 14,123 | 720.03k | 15.35M |
| Polarized Light Neutron Blaster (amarr) | 0 | 8 | 1.19M | 12.23M |
| Gravid Vorton Tuning System Mutaplasmid (amarr) | 0 | 2 | 10.59M | 11.53M |
| Compressed Hezorime III-Grade (jita) | 61,352 | 61,352 | 1.74M | 9.43M |
| Low-grade Crystal Epsilon (amarr) | 0 | 2 | 12.38M | -60.47M |
| Low-grade Nomad Gamma (jita) | 1 | 1 | 3.56M | -38.06M |
| 'Cartel' Power Diagnostic System I (amarr) | 0 | 0 | 27.10M | -27.10M |
| Dread Guristas Rocket Launcher (amarr) | 0 | 0 | 25.40M | -25.40M |
| Typhoon Fleet Issue Capsuleer Elite XX SKIN (amarr) | 0 | 0 | 23.82M | -23.82M |

## 7. Which hub is best
_Market size = ISK spent per day buying from sell orders in that station. Items = how many pass our filters. Profit/day = expected daily profit from the best 30. Station = trading inside that hub; Import = buying in Jita and selling there._

| Hub | Market size/day | Station items | Station profit/day | Import items | Import profit/day |
|---|---|---|---|---|---|
| jita | 5.41T | 774 | 303.83M | - | - |
| amarr | 615.78B | 151 | 144.30M | 94 | 359.93M |
| dodixie | 184.36B | 15 | 25.85M | 108 | 475.40M |
| rens | 30.22B | 1 | 1.01M | 24 | 115.61M |
| hek | 69.25B | 8 | 10.78M | 38 | 161.12M |

## 8. Best items to trade inside Jita
_Buy at the highest buy price + 1 tick, sell at the lowest sell price − 1 tick. Margin is after all fees. On top = how much of the time between your logins our order would stay the best price before a rival undercuts it (sell side / buy side). Limited by = which resource it eats most: order slots, ISK, or your time._

| Item | Buy → sell price | Margin | Sold per day | On top (sell/buy) | Profit/day | Limited by |
|---|---|---|---|---|---|---|
| Arabellata SW-900-I | 5.18M → 7.63M | 38.8% | 7.3 | 23% / 21% | 14.32M | time |
| Corpum C-Type Medium Energy Neutralizer | 80.47M → 136.70M | 60.1% | 0.3 | 22% / 21% | 13.23M | time |
| Unstable Heat Sink Mutaplasmid | 46.56M → 67.91M | 37.2% | 1.0 | 21% / 21% | 17.78M | ISK |
| Mid-grade Rapture Gamma | 122.10M → 153.70M | 18.2% | 0.5 | 48% / 76% | 9.89M | ISK |
| Low-grade Rapture Beta | 55.01M → 78.98M | 35.1% | 0.5 | 48% / 82% | 8.72M | time |
| True Sanshas Xray L | 5.00M → 10.55M | 99.2% | 1.8 | 70% / 57% | 8.73M | time |
| Large Core Defense Field Purger I | 2.56M → 4.54M | 67.5% | 5.0 | 53% / 71% | 8.52M | time |
| Pith A-Type EM Shield Hardener | 94.96M → 117.40M | 16.1% | 0.6 | 50% / 93% | 8.32M | ISK |
| Low-grade Virtue Beta | 31.14M → 64.85M | 96.6% | 0.3 | 45% / 49% | 9.37M | time |
| Compressed Eifyrium | 1.82k → 3.21k | 66.8% | 8255.7 | 27% / 50% | 9.89M | time |
| Mosquito EV-600-I | 1.21M → 1.74M | 35.0% | 24.0 | 25% / 47% | 9.99M | time |
| Syndicate 800mm Steel Plates | 72.58M → 96.76M | 25.3% | 0.5 | 48% / 51% | 8.89M | time |

## 9. Best items to import Jita → Amarr
_Buy from Jita sellers, ship by courier, sell just under the cheapest seller there. Margin is after shipping and fees. m³ = cargo volume per unit._

| Item | Jita price → sell price | m³ | Margin | Sold per day | On top | Profit/day | Limited by |
|---|---|---|---|---|---|---|---|
| Limited Expanded 'Archiver' Cargo | 21.50M → 48.08M | 5.0 | 108.1% | 0.6 | 54% | 14.58M | time |
| Loki Defensive - Adaptive Defense Node | 42.45M → 86.88M | 40.0 | 90.1% | 0.3 | 26% | 11.97M | time |
| Mid-grade Virtue Alpha | 77.96M → 110.80M | 1.0 | 30.6% | 0.5 | 57% | 13.02M | ISK |
| Federation Navy 5MN Microwarpdrive | 28.48M → 43.98M | 10.0 | 42.3% | 0.8 | 93% | 9.78M | time |
| Mid-grade Virtue Epsilon | 399.30M → 523.40M | 1.0 | 20.1% | 0.3 | 51% | 22.60M | ISK |
| Eifyr and Co. 'Gunslinger' Surgical Strike SS-903 | 17.27M → 28.46M | 1.0 | 52.2% | 1.1 | 46% | 9.85M | time |
| Crystalline Carbonide Armor Plate | 7.36k → 11.72k | 1.0 | 36.5% | 3703.1 | 26% | 9.84M | time |
| Dread Guristas Rapid Heavy Missile Launcher | 36.19M → 46.39M | 20.0 | 17.3% | 1.4 | 64% | 8.84M | time |
| True Sansha Reactor Control Unit | 8.99M → 17.98M | 5.0 | 85.7% | 1.2 | 47% | 9.17M | time |
| 'Augmented' Acolyte | 16.48M → 23.85M | 5.0 | 33.1% | 3.1 | 46% | 17.03M | ISK |
| Medium Auxiliary Nano Pump II | 14.39M → 20.76M | 10.0 | 32.6% | 2.2 | 22% | 10.23M | ISK |
| Large Asteroid Ore Compressor I | 13.85M → 22.20M | 1,000.0 | 44.5% | 1.4 | 50% | 8.81M | time |

## 10. Cornering watchlist (read-only, nothing is traded)
_Items where buying out the cheapest few sell orders and relisting higher would pay on paper. We only watch them, to learn whether such prices hold or get undercut._

| Hub | Item | Cheapest now | Buy out | Cost | Relist at | Paper profit | Return | Days to sell | Rival updates/day |
|---|---|---|---|---|---|---|---|---|---|
| jita | Eifyr and Co. 'Gunslinger' Motion Prediction MR-702 | 7.49M | 5 orders / 39 units | 311.87M | 12.49M | 151.50M | 49% | 3.9 | 2.2 |
| jita | Vorton Arc Guidance | 32.70M | 5 orders / 10 units | 337.87M | 51.00M | 147.27M | 44% | 2.1 | 2.2 |
| jita | Heavy Compact Entropic Disintegrator | 19.75M | 10 orders / 18 units | 357.29M | 28.49M | 130.53M | 37% | 9.4 | 1.8 |
| jita | Advanced Armor Layering | 15.80M | 3 orders / 21 units | 351.53M | 23.68M | 121.51M | 35% | 4.0 | 2.1 |
| jita | Zainou 'Snapshot' Light Missiles LM-902 | 6.46M | 4 orders / 47 units | 303.88M | 9.25M | 109.68M | 36% | 9.5 | 0.6 |
| jita | Heavy Interdiction Cruisers | 37.40M | 1 orders / 7 units | 261.80M | 55.00M | 104.43M | 40% | 3.1 | 0.6 |
| jita | Capital Blaster Specialization | 36.00M | 2 orders / 9 units | 325.99M | 50.00M | 102.07M | 31% | 7.6 | 0.4 |
| jita | Glorified Gravid Ballistic Control System Mutaplasmid | 47.04M | 7 orders / 7 units | 340.87M | 66.31M | 100.67M | 30% | 5.0 | 1.7 |
| jita | Standup M-Set Energy Neutralizer Economy I | 113.50M | 3 orders / 3 units | 377.10M | 166.80M | 98.91M | 26% | 2.7 | 0.8 |
| jita | Advanced Spaceship Command | 52.94M | 4 orders / 6 units | 334.85M | 75.01M | 93.27M | 28% | 0.9 | 2.9 |

## 11. Data health
_Is the market data flowing? Orders = orders seen in the station · Hours today = hours of data collected since 00:00 UTC · Trades seen = trades inferred since the last snapshot. Any note means something went wrong._

| Hub | Orders | Hours today | Trades seen | Note |
|---|---|---|---|---|
| jita | 381,409 | 6.0 | 7,368 |  |
| amarr | 132,414 | 6.0 | 2,098 |  |
| dodixie | 72,465 | 6.0 | 981 |  |
| rens | 34,514 | 6.0 | 295 |  |
| hek | 43,552 | 6.0 | 696 |  |

_This run took 58 s (market data 23 s, stats and character 6 s, experiments 26 s, main portfolio 2 s, cornering scan 0 s, ESI back-off 0 s; 1,475 ESI calls). A slow run usually means ESI rate limits (back-off) or a first-time lookup of many item types._
