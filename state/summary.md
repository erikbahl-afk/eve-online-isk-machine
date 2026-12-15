# Summary · Tue 15 Dec 06:00 PST

Updated every ~2 hours. **Your real character** is the first section; everything after it is the **practice trader** (pretend ISK, real market data). Each section starts with a line on how to read it.

## ⚠ Alerts
_Automatic red flags from this run. The daily analysis must deal with each one: fix it, or explain why it's fine._


- 🟠 Liquidation value is 62% of net worth (3.16B of 5.11B): much of the stock couldn't be sold quickly without a big loss. _(open 40 days)_
- 🟠 Golem Exoplanets Hunter SKIN is 8.0% of net worth (409.06M).
- 🟠 Typhoon Fleet Issue Capsuleer Elite XX SKIN is 8.6% of net worth (440.10M). _(open 40 days)_
- 🟠 Sell order for Shrapnel Bomb in amarr still has 28 left after 28 days. _(open 21 days)_
- 🔵 10,000 unallocated SP on the trading character. _(open 13 days)_
- 🔵 Sell order for State Security Token in jita still has 1 left after 11 days (small: under the dust line). _(open 4 days)_
- 🔵 Sell order for 'Cartel' Power Diagnostic System I in amarr still has 7 left after 39 days (repriced 2 d ago: step-down working). _(open 32 days)_
- 🔵 Sell order for Void XL in amarr still has 2,257 left after 32 days (repriced 2 d ago: step-down working). _(open 25 days)_
- 🔵 Sell order for Limited Expanded 'Archiver' Cargo in amarr still has 1 left after 28 days (repriced 2 d ago: step-down working). _(open 21 days)_
- 🔵 Sell order for Caldari Drone Specialization in amarr still has 5 left after 28 days (small: under the dust line). _(open 21 days)_
- 🔵 Sell order for Legion Mjolnir Auto-Targeting Light Missile in amarr still has 128 left after 28 days (small: under the dust line). _(open 21 days)_
- 🔵 Sell order for Low-grade Nomad Gamma in jita still has 1 left after 11 days (repriced 2 d ago: step-down working). _(open 4 days)_
- 🔵 1 × Cartesian Temporal Coordinator unsold in the jita hangar for 16 days. _(open 8 days)_
- 🔵 5 × Compressed Veldspar IV-Grade unsold in the jita hangar for 7 days.
- 🔵 41 × Compressed Mercoxit II-Grade unsold in the jita hangar for 22 days. _(open 15 days)_
- 🔵 1 × Compressed Mordunium IV-Grade unsold in the jita hangar for 7 days.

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

- **Net worth:** 5.11B (+2.19% in 47.8 days) · liquidation 3.16B
- **Where the ISK is:** cash 677.40M · locked in buy orders 474.10M · stock 2.55B · on a courier 1.41B
- **Profit so far (realized):** 109.36M. That's completed sales minus every fee paid. Fees: broker 236.99M, relist 110.38M, sales tax 108.09M, courier 414.00M
- **Location:** jita · import hub amarr · shipments on the way 1
- **What's limiting profit** (near 100% = the bottleneck): order slots 35/113 · ISK in use 87% · your time last plan 24 of 25 min

## 3. Results by strategy
_station = buy and sell in the same hub · import = buy in Jita, ship, sell elsewhere · spec = bets ahead of patches. Realized stays at 0 until items actually sell._

| Strategy | Spent buying | Sold for | Fees | Realized profit |
|---|---|---|---|---|
| import | 4.42B | 2.22B | 629.19M | 168.18M |
| station | 1.76B | 984.92M | 132.18M | -58.81M |

## 4. Strategy experiments
_Separate pretend portfolios trading the same market with the same logins but different settings. Whichever wins for about 2 weeks gets adopted by the main one._

| Experiment | Kind | Net worth | Change | Liquidation | Realized profit | What it tests |
|---|---|---|---|---|---|---|
| main | main | 5.11B | +2.19% | 62% | 109.36M | current settings (drives INSTRUCTIONS.md) |
| control_fresh | regular | 5.17B | +3.43% | 82% | 171.41M | fresh 5B on current settings from 12-03: fair baseline for the fresh probes (main carries the 10-31 legacy lot) |
| start_1b | regular | 1.09B | +9.14% | 86% | 91.37M | 1B starting capital, normal sessions: the likely live start |
| imports_only | bold | 5.08B | +1.66% | 82% | 82.79M | BOLD (clock restarts 12-04: 0 trades to 12-03, see journal): no Jita station bids at all, so cash stays free for full import contracts (main: station -52M, import +173M) |
| start_1b_defer | regular | 1.01B | +0.81% | 99% | 8.05M | flex probe (12-10): 1B start + maint_defer_rate 5M/min: upkeep under 5 M/min waits until after new buys (start_1b spends 27-34% of capped sessions on it) |
| stale_step_20 | regular | 5.11B | +2.26% | 84% | 112.81M | risk probe: stale_step 0.20 (vs 0.10): faster step-down of stale sells frees capital sooner; judged on liq, unsold, realized |
| min_history_30 | regular | 5.00B | +0.00% | 100% | 0.00 | audit probe (12-14): pick_min_history_days 30: no new buys in items with <30 d of official history (main holds 0.96B = 19% NW in 6-day-old Wightstorm/Cryo items); judged vs control_fresh on realized, liq, worst position |

## 5. Recent simulated logins
_When the practice 'you' logged in, which hubs it visited, and how much of the checklist it got through. Partial = the session was cut short on purpose, to test that._

| When (PT) | Hubs | Steps done / planned | Minutes | Cut short |
|---|---|---|---|---|
| Mon 23 Nov 20:15 | jita → amarr | 35 / 35 | 24 |  |
| Sat 28 Nov 19:48 | amarr → jita | 35 / 39 | 21 | yes |
| Fri 04 Dec 07:08 | jita → amarr | 40 / 40 | 25 |  |
| Sun 06 Dec 22:06 | amarr → jita | 38 / 38 | 25 |  |
| Mon 07 Dec 19:05 | jita | 23 / 23 | 14 | yes |
| Fri 11 Dec 06:24 | jita → amarr | 30 / 30 | 24 |  |
| Sun 13 Dec 11:11 | amarr → jita | 32 / 32 | 24 |  |
| Sun 13 Dec 15:56 | jita | 25 / 25 | 18 |  |

## 6. Best and worst items
_Per item: units bought and sold, fees paid, and realized profit. Items bought but not sold yet show 0 profit and only their fees._

| Item (hub) | Bought | Sold | Fees | Realized profit |
|---|---|---|---|---|
| Capital I-a Enduring Armor Repairer (amarr) | 0 | 3 | 11.87M | 263.04M |
| Limited Expanded 'Archiver' Cargo (amarr) | 0 | 2 | 4.44M | 40.16M |
| Improved 'Guise' Cloaking Device II (amarr) | 0 | 2 | 1.79M | 31.97M |
| Low-grade Virtue Epsilon (jita) | 1 | 1 | 6.92M | 23.25M |
| Legion Mjolnir Auto-Targeting Light Missile (amarr) | 0 | 14,123 | 720.03k | 15.35M |
| Polarized Light Neutron Blaster (amarr) | 0 | 8 | 1.19M | 12.23M |
| Gravid Vorton Tuning System Mutaplasmid (amarr) | 0 | 2 | 10.59M | 11.53M |
| Compressed Hezorime III-Grade (jita) | 61,352 | 54,010 | 1.74M | 8.05M |
| Low-grade Crystal Epsilon (amarr) | 0 | 2 | 12.38M | -60.47M |
| Dread Guristas Rocket Launcher (amarr) | 0 | 0 | 25.40M | -25.40M |
| 'Cartel' Power Diagnostic System I (amarr) | 0 | 0 | 24.27M | -24.27M |
| Typhoon Fleet Issue Capsuleer Elite XX SKIN (amarr) | 0 | 0 | 23.82M | -23.82M |
| Standup M-Set Basic Small Ship Manufacturing Material Efficiency I (amarr) | 0 | 0 | 20.35M | -20.35M |

## 7. Which hub is best
_Market size = ISK spent per day buying from sell orders in that station. Items = how many pass our filters. Profit/day = expected daily profit from the best 30. Station = trading inside that hub; Import = buying in Jita and selling there._

| Hub | Market size/day | Station items | Station profit/day | Import items | Import profit/day |
|---|---|---|---|---|---|
| jita | 5.57T | 813 | 347.53M | - | - |
| amarr | 631.55B | 129 | 134.51M | 105 | 327.70M |
| dodixie | 188.90B | 11 | 23.24M | 105 | 409.24M |
| rens | 33.70B | 4 | 6.39M | 22 | 124.05M |
| hek | 79.55B | 4 | 6.47M | 40 | 152.23M |

## 8. Best items to trade inside Jita
_Buy at the highest buy price + 1 tick, sell at the lowest sell price − 1 tick. Margin is after all fees. On top = how much of the time between your logins our order would stay the best price before a rival undercuts it (sell side / buy side). Limited by = which resource it eats most: order slots, ISK, or your time._

| Item | Buy → sell price | Margin | Sold per day | On top (sell/buy) | Profit/day | Limited by |
|---|---|---|---|---|---|---|
| Wightstorm Nirvana Booster IV | 18.32M → 29.88M | 53.6% | 1.5 | 31% / 31% | 14.60M | ISK |
| Arabellata SW-900-I | 4.74M → 6.37M | 26.4% | 13.4 | 33% / 31% | 16.28M | ISK |
| Corpum C-Type Medium Energy Neutralizer | 80.93M → 115.50M | 34.3% | 0.7 | 32% / 31% | 20.32M | ISK |
| Imperial Navy Mega Pulse Laser | 92.92M → 174.50M | 77.1% | 0.2 | 36% / 34% | 12.25M | time |
| Republic Hardpoint Booster III | 32.01M → 43.91M | 29.0% | 1.4 | 33% / 34% | 12.30M | time |
| Compressed Eifyrium | 1.81k → 3.17k | 64.7% | 10382.3 | 34% / 36% | 12.04M | time |
| 50000MN Quad LiF Restrained Microwarpdrive | 70.27M → 95.56M | 27.9% | 0.6 | 36% / 56% | 11.09M | time |
| Compressed Kernite IV-Grade | 192.60 → 275.40 | 34.5% | 182187.8 | 34% / 35% | 11.86M | time |
| Compact Compounds | 202.30k → 312.70k | 45.5% | 131.8 | 31% / 31% | 11.93M | time |
| Corelum B-Type Medium Armor Repairer | 99.16M → 124.80M | 18.2% | 0.7 | 36% / 33% | 11.49M | time |
| Republic Mobility Booster III | 36.16M → 46.76M | 21.5% | 1.5 | 33% / 35% | 11.45M | time |
| Strong Drop Booster | 14.78M → 20.61M | 31.1% | 2.6 | 35% / 31% | 11.52M | time |

## 9. Best items to import Jita → Amarr
_Buy from Jita sellers, ship by courier, sell just under the cheapest seller there. Margin is after shipping and fees. m³ = cargo volume per unit._

| Item | Jita price → sell price | m³ | Margin | Sold per day | On top | Profit/day | Limited by |
|---|---|---|---|---|---|---|---|
| Loki Defensive - Adaptive Defense Node | 42.41M → 75.31M | 40.0 | 64.3% | 0.8 | 38% | 21.26M | time |
| Crystalline Carbonide Armor Plate | 7.36k → 11.90k | 1.0 | 38.8% | 5808.2 | 36% | 16.45M | time |
| Limited Expanded 'Archiver' Cargo | 24.72M → 48.12M | 5.0 | 80.6% | 0.8 | 42% | 15.17M | time |
| Hound | 13.30M → 22.96M | 2,500.0 | 43.5% | 1.7 | 37% | 9.74M | time |
| Triplot Scan Acquisition Array | 264.90M → 386.20M | 5.0 | 34.1% | 0.1 | 63% | 12.47M | ISK |
| Ice Mining Laser II | 1.71M → 2.17M | 5.0 | 16.4% | 37.3 | 32% | 10.30M | ISK |
| 'Interruptive' Warp Disruptor | 28.78M → 44.61M | 5.0 | 42.8% | 0.6 | 69% | 7.62M | time |
| Large Industrial Core II | 65.86M → 85.94M | 3,500.0 | 18.3% | 0.7 | 35% | 7.89M | time |
| Caldari Navy Mjolnir Torpedo | 2.40k → 3.15k | 0.1 | 20.0% | 15958.4 | 35% | 7.56M | time |
| Zydrine | 895.00 → 1.11k | 0.0 | 13.4% | 265998.3 | 32% | 31.25M | ISK |
| Mid-grade Virtue Epsilon | 409.60M → 526.50M | 1.0 | 17.7% | 0.2 | 38% | 17.18M | ISK |
| Heavy Assault Missile Launcher II | 1.20M → 1.48M | 10.0 | 13.1% | 64.3 | 36% | 9.88M | ISK |

## 10. Cornering watchlist (read-only, nothing is traded)
_Items where buying out the cheapest few sell orders and relisting higher would pay on paper. We only watch them, to learn whether such prices hold or get undercut._

| Hub | Item | Cheapest now | Buy out | Cost | Relist at | Paper profit | Return | Days to sell | Rival updates/day |
|---|---|---|---|---|---|---|---|---|---|
| jita | Zainou 'Gypsy' Long Range Targeting LT-803 | 18.30M | 3 orders / 22 units | 402.75M | 27.51M | 172.97M | 43% | 4.2 | 1.1 |
| jita | Abyssal Ore Processing | 24.70M | 2 orders / 16 units | 395.45M | 36.22M | 155.82M | 39% | 1.8 | 1.5 |
| jita | Vorton Arc Guidance | 34.00M | 4 orders / 11 units | 382.97M | 51.00M | 150.68M | 39% | 2.3 | 1.6 |
| jita | Dual Giga Beam Laser I | 50.00M | 4 orders / 7 units | 371.42M | 77.53M | 144.83M | 39% | 4.5 | 0.4 |
| jita | Medium Drone Durability Enhancer II | 11.30M | 5 orders / 31 units | 355.86M | 16.82M | 140.14M | 39% | 6.1 | 1.6 |
| jita | Crucifier Navy Issue | 9.99M | 4 orders / 35 units | 349.91M | 14.71M | 139.84M | 40% | 8.2 | 2.9 |
| jita | Standup M-Set Energy Neutralizer Economy I | 113.50M | 2 orders / 3 units | 340.60M | 165.60M | 131.98M | 39% | 2.7 | 0.9 |
| jita | Eifyr and Co. 'Gunslinger' Motion Prediction MR-702 | 7.50M | 4 orders / 34 units | 274.44M | 12.49M | 129.52M | 47% | 4.1 | 1.7 |
| jita | Scythe Fleet Issue Arkombine Arisen SKIN | 40.00M | 6 orders / 8 units | 373.65M | 65.40M | 124.04M | 33% | 7.8 | 2.5 |
| jita | 'Crop' Gas Cloud Scoop | 79.50M | 3 orders / 4 units | 329.50M | 119.00M | 123.30M | 37% | 7.7 | 0.4 |

## 11. Data health
_Is the market data flowing? Orders = orders seen in the station · Hours today = hours of data collected since 00:00 UTC · Trades seen = trades inferred since the last snapshot. Any note means something went wrong._

| Hub | Orders | Hours today | Trades seen | Note |
|---|---|---|---|---|
| jita | 384,851 | 16.0 | 3,988 |  |
| amarr | 131,358 | 16.0 | 876 |  |
| dodixie | 72,444 | 16.0 | 473 |  |
| rens | 34,033 | 16.0 | 126 |  |
| hek | 43,127 | 16.0 | 318 |  |

_This run took 47 s (market data 22 s, stats and character 4 s, experiments 19 s, main portfolio 2 s, cornering scan 0 s, ESI back-off 0 s; 1,468 ESI calls). A slow run usually means ESI rate limits (back-off) or a first-time lookup of many item types._
