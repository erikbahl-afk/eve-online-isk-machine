# Summary · Wed 16 Dec 10:24 PST

Updated every ~2 hours. **Your real character** is the first section; everything after it is the **practice trader** (pretend ISK, real market data). Each section starts with a line on how to read it.

## ⚠ Alerts
_Automatic red flags from this run. The daily analysis must deal with each one: fix it, or explain why it's fine._


- 🟠 Liquidation value is 63% of net worth (3.21B of 5.10B): much of the stock couldn't be sold quickly without a big loss. _(open 41 days)_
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

- **Net worth:** 5.10B (+2.00% in 49.0 days) · liquidation 3.21B
- **Where the ISK is:** cash 466.60M · locked in buy orders 292.05M · stock 2.43B · on a courier 1.91B
- **Profit so far (realized):** 100.12M. That's completed sales minus every fee paid. Fees: broker 262.77M, relist 114.73M, sales tax 122.51M, courier 483.00M
- **Location:** amarr · import hub amarr · shipments on the way 2
- **What's limiting profit** (near 100% = the bottleneck): order slots 39/113 · ISK in use 91% · your time last plan 23 of 25 min

## 3. Results by strategy
_station = buy and sell in the same hub · import = buy in Jita, ship, sell elsewhere · spec = bets ahead of patches. Realized stays at 0 until items actually sell._

| Strategy | Spent buying | Sold for | Fees | Realized profit |
|---|---|---|---|---|
| import | 4.86B | 2.51B | 717.30M | 159.17M |
| station | 2.03B | 1.13B | 143.21M | -59.05M |

## 4. Strategy experiments
_Separate pretend portfolios trading the same market with the same logins but different settings. Whichever wins for about 2 weeks gets adopted by the main one._

| Experiment | Kind | Net worth | Change | Liquidation | Realized profit | What it tests |
|---|---|---|---|---|---|---|
| main | main | 5.10B | +2.00% | 63% | 100.12M | current settings (drives INSTRUCTIONS.md) |
| control_fresh | regular | 5.20B | +3.91% | 86% | 195.37M | fresh 5B on current settings from 12-03: fair baseline for the fresh probes (main carries the 10-31 legacy lot) |
| start_1b | regular | 1.10B | +10.42% | 88% | 104.21M | 1B starting capital, normal sessions: the likely live start |
| imports_only | bold | 5.14B | +2.87% | 82% | 143.51M | BOLD (clock restarts 12-04: 0 trades to 12-03, see journal): no Jita station bids at all, so cash stays free for full import contracts (main: station -52M, import +173M) |
| start_1b_defer | regular | 1.01B | +1.03% | 100% | 10.31M | flex probe (12-10): 1B start + maint_defer_rate 5M/min: upkeep under 5 M/min waits until after new buys (start_1b spends 27-34% of capped sessions on it) |
| stale_step_20 | regular | 5.17B | +3.36% | 88% | 168.17M | risk probe: stale_step 0.20 (vs 0.10): faster step-down of stale sells frees capital sooner; judged on liq, unsold, realized |
| min_history_30 | regular | 4.98B | -0.47% | 85% | -23.60M | audit probe (12-14): pick_min_history_days 30: no new buys in items with <30 d of official history (main holds 0.96B = 19% NW in 6-day-old Wightstorm/Cryo items); judged vs control_fresh on realized, liq, worst position |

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
| jita | 5.50T | 770 | 284.04M | - | - |
| amarr | 620.37B | 144 | 133.98M | 111 | 353.77M |
| dodixie | 187.38B | 13 | 26.11M | 99 | 257.83M |
| rens | 32.20B | 1 | 2.63M | 21 | 105.13M |
| hek | 76.46B | 4 | 7.40M | 35 | 153.39M |

## 8. Best items to trade inside Jita
_Buy at the highest buy price + 1 tick, sell at the lowest sell price − 1 tick. Margin is after all fees. On top = how much of the time between your logins our order would stay the best price before a rival undercuts it (sell side / buy side). Limited by = which resource it eats most: order slots, ISK, or your time._

| Item | Buy → sell price | Margin | Sold per day | On top (sell/buy) | Profit/day | Limited by |
|---|---|---|---|---|---|---|
| Arabellata SW-900-I | 5.14M → 7.65M | 40.1% | 7.5 | 23% / 21% | 15.12M | time |
| Corpum C-Type Medium Energy Neutralizer | 79.81M → 121.30M | 43.1% | 0.4 | 22% / 21% | 12.49M | time |
| 'Aergia' Hobgoblin SW-300 | 2.00M → 3.47M | 63.4% | 7.5 | 45% / 77% | 9.46M | time |
| Kerr Sequencer | 401.70 → 671.70 | 57.6% | 53045.7 | 22% / 23% | 12.07M | time |
| 50000MN Quad LiF Restrained Microwarpdrive | 70.35M → 95.54M | 27.7% | 0.5 | 46% / 54% | 9.57M | time |
| Centum C-Type Medium Armor Repairer | 90.51M → 122.80M | 27.6% | 0.5 | 23% / 21% | 11.90M | ISK |
| Compact Compounds | 205.90k → 311.50k | 42.4% | 133.5 | 22% / 21% | 11.41M | time |
| Shadow Serpentis Neutron Blaster Cannon | 29.83M → 53.64M | 69.6% | 0.5 | 51% / 50% | 9.31M | time |
| Mid-grade Rapture Gamma | 122.10M → 153.60M | 18.2% | 0.4 | 48% / 71% | 8.45M | time |
| Syndicate 800mm Steel Plates | 72.57M → 95.98M | 24.3% | 0.5 | 46% / 52% | 9.04M | time |
| ORE White Salvage Package | 16.78M → 21.00M | 17.5% | 3.0 | 61% / 47% | 8.65M | time |
| Centus A-Type EM Armor Hardener | 117.30M → 210.20M | 69.0% | 0.1 | 46% / 48% | 8.92M | time |

## 9. Best items to import Jita → Amarr
_Buy from Jita sellers, ship by courier, sell just under the cheapest seller there. Margin is after shipping and fees. m³ = cargo volume per unit._

| Item | Jita price → sell price | m³ | Margin | Sold per day | On top | Profit/day | Limited by |
|---|---|---|---|---|---|---|---|
| Triplot Scan Acquisition Array | 280.90M → 397.90M | 5.0 | 30.1% | 0.2 | 68% | 17.60M | ISK |
| Loki Defensive - Adaptive Defense Node | 42.44M → 80.62M | 40.0 | 76.1% | 0.5 | 27% | 15.09M | time |
| Limited Expanded 'Archiver' Cargo | 21.85M → 48.08M | 5.0 | 104.7% | 0.6 | 51% | 13.31M | time |
| True Sansha Reactor Control Unit | 9.00M → 20.88M | 5.0 | 116.1% | 1.3 | 48% | 13.24M | time |
| Hound | 13.29M → 22.46M | 2,500.0 | 40.0% | 2.2 | 45% | 11.59M | time |
| Mid-grade Virtue Epsilon | 399.80M → 524.50M | 1.0 | 20.2% | 0.3 | 48% | 26.76M | ISK |
| Crystalline Carbonide Armor Plate | 7.36k → 11.77k | 1.0 | 37.1% | 3898.2 | 27% | 10.55M | time |
| Imperial Navy Infiltrator | 1.94M → 2.55M | 10.0 | 20.2% | 52.9 | 45% | 20.57M | ISK |
| Republic Fleet 1MN Afterburner | 43.02M → 83.93M | 5.0 | 81.0% | 0.2 | 87% | 7.90M | time |
| Republic Fleet Medium Cap Battery | 18.68M → 24.51M | 10.0 | 20.2% | 2.4 | 26% | 8.84M | time |
| Heavy Assault Missile Launcher II | 1.14M → 1.54M | 10.0 | 24.3% | 31.8 | 27% | 8.65M | time |
| 'Interruptive' Warp Disruptor | 28.77M → 44.61M | 5.0 | 42.9% | 0.6 | 70% | 7.67M | time |

## 10. Cornering watchlist (read-only, nothing is traded)
_Items where buying out the cheapest few sell orders and relisting higher would pay on paper. We only watch them, to learn whether such prices hold or get undercut._

| Hub | Item | Cheapest now | Buy out | Cost | Relist at | Paper profit | Return | Days to sell | Rival updates/day |
|---|---|---|---|---|---|---|---|---|---|
| jita | Zainou 'Deadeye' Target Navigation Prediction TN-902 | 6.80M | 5 orders / 53 units | 391.70M | 11.33M | 179.51M | 46% | 7.1 | 1.5 |
| jita | Eifyr and Co. 'Gunslinger' Motion Prediction MR-702 | 7.49M | 5 orders / 44 units | 349.33M | 12.49M | 173.44M | 50% | 4.7 | 1.9 |
| jita | Heavy Interdiction Cruisers | 37.40M | 1 orders / 10 units | 374.00M | 55.00M | 149.19M | 40% | 5.0 | 0.9 |
| jita | Abyssal Ore Processing | 24.60M | 3 orders / 15 units | 370.35M | 36.30M | 147.61M | 40% | 1.9 | 1.4 |
| jita | Felsic Magma | 6.47 | 5 orders / 61,051,976 units | 397.77M | 9.23 | 138.27M | 35% | 7.9 | 2.9 |
| jita | Advanced Armor Layering | 15.81M | 3 orders / 22 units | 367.55M | 23.80M | 130.52M | 36% | 4.2 | 2.2 |
| jita | Zainou 'Snapshot' Light Missiles LM-902 | 6.46M | 4 orders / 49 units | 316.80M | 9.25M | 114.35M | 36% | 9.9 | 0.6 |
| jita | Blood Multifrequency M | 1.73M | 4 orders / 132 units | 250.73M | 2.87M | 109.77M | 44% | 9.6 | 2.3 |
| jita | Vindicator Penumbral Shadows SKIN | 50.00M | 6 orders / 6 units | 375.88M | 84.55M | 106.69M | 28% | 8.2 | 1.5 |
| amarr | Domination Large Shield Booster | 16.79M | 1 orders / 22 units | 369.38M | 22.62M | 104.00M | 28% | 7.5 | 0.4 |

## 11. Data health
_Is the market data flowing? Orders = orders seen in the station · Hours today = hours of data collected since 00:00 UTC · Trades seen = trades inferred since the last snapshot. Any note means something went wrong._

| Hub | Orders | Hours today | Trades seen | Note |
|---|---|---|---|---|
| jita | 381,099 | 20.4 | 3,654 |  |
| amarr | 132,395 | 20.4 | 834 |  |
| dodixie | 72,622 | 20.4 | 486 |  |
| rens | 34,442 | 20.4 | 175 |  |
| hek | 43,476 | 20.4 | 158 |  |

_This run took 69 s (market data 23 s, stats and character 14 s, experiments 29 s, main portfolio 3 s, cornering scan 0 s, ESI back-off 0 s; 1,467 ESI calls). A slow run usually means ESI rate limits (back-off) or a first-time lookup of many item types._
