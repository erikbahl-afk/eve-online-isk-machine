# Summary · Wed 16 Dec 14:00 PST

Updated every ~2 hours. **Your real character** is the first section; everything after it is the **practice trader** (pretend ISK, real market data). Each section starts with a line on how to read it.

## ⚠ Alerts
_Automatic red flags from this run. The daily analysis must deal with each one: fix it, or explain why it's fine._


- 🟠 Liquidation value is 63% of net worth (3.20B of 5.10B): much of the stock couldn't be sold quickly without a big loss. _(open 41 days)_
- 🟠 Golem Exoplanets Hunter SKIN is 8.0% of net worth (409.06M). _(open 2 days)_
- 🟠 Black Market 'Valdimar' Drone Navigation DN-701 is 8.0% of net worth (408.16M). _(open 1 days)_
- 🟠 Typhoon Fleet Issue Capsuleer Elite XX SKIN is 8.6% of net worth (440.10M). _(open 41 days)_
- 🟠 Sell order for Shrapnel Bomb in amarr still has 24 left after 29 days. _(open 22 days)_
- 🔵 10,000 unallocated SP on the trading character. _(open 14 days)_
- 🔵 Sell order for State Security Token in jita still has 1 left after 12 days (small: under the dust line). _(open 5 days)_
- 🔵 Sell order for 'Cartel' Power Diagnostic System I in amarr still has 7 left after 41 days (repriced 1 d ago: step-down working). _(open 33 days)_
- 🔵 Sell order for Limited Expanded 'Archiver' Cargo in amarr still has 1 left after 29 days (repriced 1 d ago: step-down working). _(open 22 days)_
- 🔵 Sell order for Caldari Drone Specialization in amarr still has 5 left after 29 days (repriced 1 d ago: step-down working). _(open 22 days)_
- 🔵 Sell order for Legion Mjolnir Auto-Targeting Light Missile in amarr still has 128 left after 29 days (small: under the dust line). _(open 22 days)_
- 🔵 Sell order for Low-grade Nomad Gamma in jita still has 1 left after 12 days (repriced 3 d ago: step-down working). _(open 5 days)_
- 🔵 1 × Cartesian Temporal Coordinator unsold in the jita hangar for 18 days. _(open 9 days)_
- 🔵 629 × Compressed Brimful Bitumens unsold in the jita hangar for 7 days.
- 🔵 5 × Compressed Veldspar IV-Grade unsold in the jita hangar for 9 days. _(open 2 days)_
- 🔵 41 × Compressed Mercoxit II-Grade unsold in the jita hangar for 23 days. _(open 16 days)_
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

- **Net worth:** 5.10B (+2.00% in 49.2 days) · liquidation 3.20B
- **Where the ISK is:** cash 466.60M · locked in buy orders 285.79M · stock 2.44B · on a courier 1.91B
- **Profit so far (realized):** 100.12M. That's completed sales minus every fee paid. Fees: broker 262.77M, relist 114.73M, sales tax 122.51M, courier 483.00M
- **Location:** amarr · import hub amarr · shipments on the way 2
- **What's limiting profit** (near 100% = the bottleneck): order slots 39/113 · ISK in use 91% · your time last plan 23 of 25 min

## 3. Results by strategy
_station = buy and sell in the same hub · import = buy in Jita, ship, sell elsewhere · spec = bets ahead of patches. Realized stays at 0 until items actually sell._

| Strategy | Spent buying | Sold for | Fees | Realized profit |
|---|---|---|---|---|
| import | 4.86B | 2.51B | 717.30M | 159.17M |
| station | 2.04B | 1.13B | 143.21M | -59.05M |

## 4. Strategy experiments
_Separate pretend portfolios trading the same market with the same logins but different settings. Whichever wins for about 2 weeks gets adopted by the main one._

| Experiment | Kind | Net worth | Change | Liquidation | Realized profit | What it tests |
|---|---|---|---|---|---|---|
| main | main | 5.10B | +2.00% | 63% | 100.12M | current settings (drives INSTRUCTIONS.md) |
| control_fresh | regular | 5.20B | +3.93% | 86% | 196.74M | fresh 5B on current settings from 12-03: fair baseline for the fresh probes (main carries the 10-31 legacy lot) |
| start_1b | regular | 1.10B | +10.42% | 88% | 104.21M | 1B starting capital, normal sessions: the likely live start |
| imports_only | bold | 5.16B | +3.25% | 83% | 162.32M | BOLD (clock restarts 12-04: 0 trades to 12-03, see journal): no Jita station bids at all, so cash stays free for full import contracts (main: station -52M, import +173M) |
| start_1b_defer | regular | 1.01B | +1.03% | 100% | 10.31M | flex probe (12-10): 1B start + maint_defer_rate 5M/min: upkeep under 5 M/min waits until after new buys (start_1b spends 27-34% of capped sessions on it) |
| stale_step_20 | regular | 5.17B | +3.40% | 88% | 170.03M | risk probe: stale_step 0.20 (vs 0.10): faster step-down of stale sells frees capital sooner; judged on liq, unsold, realized |
| min_history_30 | regular | 4.98B | -0.47% | 91% | -23.60M | audit probe (12-14): pick_min_history_days 30: no new buys in items with <30 d of official history (main holds 0.96B = 19% NW in 6-day-old Wightstorm/Cryo items); judged vs control_fresh on realized, liq, worst position |

## 5. Recent simulated logins
_When the practice 'you' logged in, which hubs it visited, and how much of the checklist it got through. Partial = the session was cut short on purpose, to test that._

| When (PT) | Hubs | Steps done / planned | Minutes | Cut short |
|---|---|---|---|---|
| Sat 28 Nov 19:48 | amarr → jita | 35 / 39 | 21 | yes |
| Fri 04 Dec 07:08 | jita → amarr | 40 / 40 | 25 |  |
| Sun 06 Dec 22:06 | amarr → jita | 38 / 38 | 25 |  |
| Mon 07 Dec 19:05 | jita | 23 / 23 | 14 | yes |
| Fri 11 Dec 06:24 | jita → amarr | 30 / 30 | 24 |  |
| Sun 13 Dec 11:11 | amarr → jita | 32 / 32 | 24 |  |
| Sun 13 Dec 15:56 | jita | 25 / 25 | 18 |  |
| Tue 15 Dec 06:35 | jita → amarr | 33 / 33 | 24 |  |

## 6. Best and worst items
_Per item: units bought and sold, fees paid, and realized profit. Items bought but not sold yet show 0 profit and only their fees._

| Item (hub) | Bought | Sold | Fees | Realized profit |
|---|---|---|---|---|
| Capital I-a Enduring Armor Repairer (amarr) | 0 | 3 | 11.87M | 263.04M |
| Limited Expanded 'Archiver' Cargo (amarr) | 0 | 2 | 4.59M | 40.02M |
| Improved 'Guise' Cloaking Device II (amarr) | 0 | 2 | 1.79M | 31.97M |
| Low-grade Virtue Epsilon (jita) | 1 | 1 | 6.92M | 23.25M |
| Legion Mjolnir Auto-Targeting Light Missile (amarr) | 0 | 14,123 | 720.03k | 15.35M |
| Polarized Light Neutron Blaster (amarr) | 0 | 8 | 1.19M | 12.23M |
| Gravid Vorton Tuning System Mutaplasmid (amarr) | 0 | 2 | 10.59M | 11.53M |
| Compressed Hezorime III-Grade (jita) | 61,352 | 61,352 | 1.74M | 9.43M |
| Low-grade Crystal Epsilon (amarr) | 0 | 2 | 12.38M | -60.47M |
| 'Cartel' Power Diagnostic System I (amarr) | 0 | 0 | 25.69M | -25.69M |
| Dread Guristas Rocket Launcher (amarr) | 0 | 0 | 25.40M | -25.40M |
| Typhoon Fleet Issue Capsuleer Elite XX SKIN (amarr) | 0 | 0 | 23.82M | -23.82M |
| Standup M-Set Basic Small Ship Manufacturing Material Efficiency I (amarr) | 0 | 0 | 20.35M | -20.35M |

## 7. Which hub is best
_Market size = ISK spent per day buying from sell orders in that station. Items = how many pass our filters. Profit/day = expected daily profit from the best 30. Station = trading inside that hub; Import = buying in Jita and selling there._

| Hub | Market size/day | Station items | Station profit/day | Import items | Import profit/day |
|---|---|---|---|---|---|
| jita | 5.52T | 780 | 273.90M | - | - |
| amarr | 626.66B | 150 | 141.01M | 110 | 390.16M |
| dodixie | 189.90B | 13 | 27.05M | 102 | 286.49M |
| rens | 32.56B | 2 | 4.98M | 25 | 129.88M |
| hek | 76.76B | 5 | 8.37M | 35 | 161.56M |

## 8. Best items to trade inside Jita
_Buy at the highest buy price + 1 tick, sell at the lowest sell price − 1 tick. Margin is after all fees. On top = how much of the time between your logins our order would stay the best price before a rival undercuts it (sell side / buy side). Limited by = which resource it eats most: order slots, ISK, or your time._

| Item | Buy → sell price | Margin | Sold per day | On top (sell/buy) | Profit/day | Limited by |
|---|---|---|---|---|---|---|
| Arabellata SW-900-I | 5.15M → 7.64M | 39.7% | 7.5 | 23% / 21% | 14.94M | time |
| Corpum C-Type Medium Energy Neutralizer | 80.17M → 121.30M | 42.4% | 0.4 | 22% / 21% | 12.12M | time |
| Mid-grade Rapture Gamma | 122.10M → 153.80M | 18.3% | 0.4 | 48% / 72% | 9.15M | time |
| 50000MN Quad LiF Restrained Microwarpdrive | 70.34M → 95.53M | 27.7% | 0.5 | 45% / 55% | 9.38M | time |
| Centum C-Type Medium Armor Repairer | 91.17M → 123.00M | 26.8% | 0.5 | 23% / 21% | 11.44M | ISK |
| Shadow Serpentis Neutron Blaster Cannon | 29.85M → 53.64M | 69.4% | 0.4 | 51% / 49% | 9.18M | time |
| Kerr Sequencer | 401.80 → 649.90 | 52.4% | 52540.2 | 22% / 23% | 10.86M | time |
| Syndicate 800mm Steel Plates | 72.57M → 95.98M | 24.3% | 0.5 | 46% / 52% | 8.83M | time |
| Low-grade Virtue Beta | 31.11M → 64.73M | 96.4% | 0.3 | 46% / 50% | 8.70M | time |
| Centus A-Type EM Armor Hardener | 117.30M → 210.10M | 68.9% | 0.1 | 45% / 48% | 8.74M | time |
| Compressed Hezorime | 505.40 → 919.80 | 71.6% | 25541.0 | 51% / 25% | 9.15M | time |
| 19280 | 94.96M → 117.40M | 16.1% | 0.5 | 49% / 88% | 7.13M | time |

## 9. Best items to import Jita → Amarr
_Buy from Jita sellers, ship by courier, sell just under the cheapest seller there. Margin is after shipping and fees. m³ = cargo volume per unit._

| Item | Jita price → sell price | m³ | Margin | Sold per day | On top | Profit/day | Limited by |
|---|---|---|---|---|---|---|---|
| Imperial Navy Infiltrator | 1.64M → 2.56M | 10.0 | 44.2% | 52.5 | 45% | 37.72M | ISK |
| Triplot Scan Acquisition Array | 280.00M → 397.90M | 5.0 | 30.6% | 0.2 | 69% | 17.56M | ISK |
| Loki Defensive - Adaptive Defense Node | 42.47M → 80.62M | 40.0 | 76.0% | 0.5 | 26% | 14.67M | time |
| Limited Expanded 'Archiver' Cargo | 21.85M → 48.08M | 5.0 | 104.7% | 0.6 | 51% | 13.09M | time |
| True Sansha Reactor Control Unit | 8.89M → 19.99M | 5.0 | 109.3% | 1.2 | 47% | 12.06M | time |
| Mid-grade Virtue Epsilon | 399.70M → 523.80M | 1.0 | 20.1% | 0.3 | 47% | 25.86M | ISK |
| Federation Navy 5MN Microwarpdrive | 28.49M → 43.98M | 10.0 | 42.2% | 0.7 | 93% | 8.94M | time |
| Crystalline Carbonide Armor Plate | 7.36k → 11.75k | 1.0 | 36.9% | 3876.3 | 27% | 10.42M | time |
| Sisters Combat Scanner Probe | 470.00k → 617.50k | 1.0 | 20.4% | 164.6 | 23% | 15.53M | ISK |
| Republic Fleet 1MN Afterburner | 43.02M → 83.93M | 5.0 | 81.0% | 0.2 | 87% | 7.76M | time |
| 'Interruptive' Warp Disruptor | 28.42M → 44.61M | 5.0 | 44.7% | 0.6 | 70% | 7.77M | time |
| Heavy Assault Missile Launcher II | 1.14M → 1.52M | 10.0 | 22.2% | 31.6 | 26% | 7.89M | time |

## 10. Cornering watchlist (read-only, nothing is traded)
_Items where buying out the cheapest few sell orders and relisting higher would pay on paper. We only watch them, to learn whether such prices hold or get undercut._

| Hub | Item | Cheapest now | Buy out | Cost | Relist at | Paper profit | Return | Days to sell | Rival updates/day |
|---|---|---|---|---|---|---|---|---|---|
| jita | Zainou 'Deadeye' Target Navigation Prediction TN-902 | 6.80M | 5 orders / 53 units | 391.70M | 11.33M | 179.51M | 46% | 7.3 | 1.5 |
| jita | Eifyr and Co. 'Gunslinger' Motion Prediction MR-702 | 7.49M | 5 orders / 42 units | 334.35M | 12.49M | 164.66M | 49% | 4.5 | 1.9 |
| jita | Heavy Interdiction Cruisers | 37.40M | 1 orders / 10 units | 374.00M | 55.00M | 149.19M | 40% | 5.1 | 0.9 |
| jita | Felsic Magma | 6.47 | 5 orders / 61,051,975 units | 397.77M | 9.23 | 138.27M | 35% | 9.0 | 2.9 |
| jita | Advanced Armor Layering | 15.80M | 3 orders / 21 units | 351.53M | 23.79M | 123.70M | 35% | 4.0 | 2.3 |
| jita | Zainou 'Snapshot' Light Missiles LM-902 | 6.46M | 4 orders / 48 units | 310.34M | 9.25M | 112.01M | 36% | 9.7 | 0.6 |
| jita | Blood Multifrequency M | 1.73M | 4 orders / 132 units | 250.73M | 2.87M | 109.77M | 44% | 9.8 | 2.3 |
| jita | Heavy Compact Entropic Disintegrator | 19.77M | 8 orders / 15 units | 298.02M | 28.49M | 108.50M | 36% | 7.8 | 1.4 |
| jita | Vindicator Penumbral Shadows SKIN | 50.00M | 6 orders / 6 units | 375.88M | 84.55M | 106.69M | 28% | 8.3 | 1.5 |
| jita | Torpedo Specialization | 5.45M | 8 orders / 63 units | 375.32M | 7.88M | 97.04M | 26% | 8.3 | 1.6 |

## 11. Data health
_Is the market data flowing? Orders = orders seen in the station · Hours today = hours of data collected since 00:00 UTC · Trades seen = trades inferred since the last snapshot. Any note means something went wrong._

| Hub | Orders | Hours today | Trades seen | Note |
|---|---|---|---|---|
| jita | 382,407 | 24.0 | 8,933 |  |
| amarr | 132,230 | 24.0 | 2,914 |  |
| dodixie | 72,536 | 24.0 | 1,560 |  |
| rens | 34,385 | 24.0 | 501 |  |
| hek | 43,488 | 24.0 | 684 |  |

_This run took 58 s (market data 25 s, stats and character 5 s, experiments 26 s, main portfolio 2 s, cornering scan 0 s, ESI back-off 0 s; 1,482 ESI calls). A slow run usually means ESI rate limits (back-off) or a first-time lookup of many item types._
