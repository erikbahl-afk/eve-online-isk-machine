# Summary · Tue 15 Dec 00:00 PST

Updated every ~2 hours. **Your real character** is the first section; everything after it is the **practice trader** (pretend ISK, real market data). Each section starts with a line on how to read it.

## ⚠ Alerts
_Automatic red flags from this run. The daily analysis must deal with each one: fix it, or explain why it's fine._


- 🟠 Liquidation value is 65% of net worth (3.31B of 5.11B): much of the stock couldn't be sold quickly without a big loss. _(open 39 days)_
- 🟠 Golem Exoplanets Hunter SKIN is 8.0% of net worth (409.06M).
- 🟠 Typhoon Fleet Issue Capsuleer Elite XX SKIN is 8.6% of net worth (440.10M). _(open 39 days)_
- 🟠 Sell order for Shrapnel Bomb in amarr still has 28 left after 28 days. _(open 21 days)_
- 🔵 10,000 unallocated SP on the trading character. _(open 12 days)_
- 🔵 Sell order for State Security Token in jita still has 1 left after 11 days (small: under the dust line). _(open 4 days)_
- 🔵 Sell order for 'Cartel' Power Diagnostic System I in amarr still has 7 left after 39 days (repriced 1 d ago: step-down working). _(open 31 days)_
- 🔵 Sell order for Void XL in amarr still has 2,257 left after 31 days (repriced 1 d ago: step-down working). _(open 24 days)_
- 🔵 Sell order for Limited Expanded 'Archiver' Cargo in amarr still has 1 left after 28 days (repriced 1 d ago: step-down working). _(open 21 days)_
- 🔵 Sell order for Caldari Drone Specialization in amarr still has 5 left after 28 days (small: under the dust line). _(open 21 days)_
- 🔵 Sell order for Legion Mjolnir Auto-Targeting Light Missile in amarr still has 128 left after 28 days (small: under the dust line). _(open 21 days)_
- 🔵 Sell order for Low-grade Nomad Gamma in jita still has 1 left after 11 days (repriced 1 d ago: step-down working). _(open 4 days)_
- 🔵 1 × Cartesian Temporal Coordinator unsold in the jita hangar for 16 days. _(open 7 days)_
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

- **Net worth:** 5.11B (+2.17% in 47.6 days) · liquidation 3.31B
- **Where the ISK is:** cash 495.32M · locked in buy orders 504.12M · stock 2.70B · on a courier 1.41B
- **Profit so far (realized):** 108.44M. That's completed sales minus every fee paid. Fees: broker 236.99M, relist 110.38M, sales tax 101.73M, courier 414.00M
- **Location:** jita · import hub amarr · shipments on the way 1
- **What's limiting profit** (near 100% = the bottleneck): order slots 36/113 · ISK in use 90% · your time last plan 24 of 25 min

## 3. Results by strategy
_station = buy and sell in the same hub · import = buy in Jita, ship, sell elsewhere · spec = bets ahead of patches. Realized stays at 0 until items actually sell._

| Strategy | Spent buying | Sold for | Fees | Realized profit |
|---|---|---|---|---|
| import | 4.42B | 2.03B | 629.19M | 167.26M |
| station | 1.73B | 983.48M | 132.18M | -58.82M |

## 4. Strategy experiments
_Separate pretend portfolios trading the same market with the same logins but different settings. Whichever wins for about 2 weeks gets adopted by the main one._

| Experiment | Kind | Net worth | Change | Liquidation | Realized profit | What it tests |
|---|---|---|---|---|---|---|
| main | main | 5.11B | +2.17% | 65% | 108.44M | current settings (drives INSTRUCTIONS.md) |
| control_fresh | regular | 5.17B | +3.42% | 86% | 171.02M | fresh 5B on current settings from 12-03: fair baseline for the fresh probes (main carries the 10-31 legacy lot) |
| start_1b | regular | 1.09B | +9.14% | 86% | 91.37M | 1B starting capital, normal sessions: the likely live start |
| imports_only | bold | 5.08B | +1.51% | 83% | 75.34M | BOLD (clock restarts 12-04: 0 trades to 12-03, see journal): no Jita station bids at all, so cash stays free for full import contracts (main: station -52M, import +173M) |
| start_1b_defer | regular | 1.01B | +0.63% | 99% | 6.35M | flex probe (12-10): 1B start + maint_defer_rate 5M/min: upkeep under 5 M/min waits until after new buys (start_1b spends 27-34% of capped sessions on it) |
| stale_step_20 | regular | 5.11B | +2.12% | 89% | 105.90M | risk probe: stale_step 0.20 (vs 0.10): faster step-down of stale sells frees capital sooner; judged on liq, unsold, realized |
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
| jita | 5.59T | 815 | 355.77M | - | - |
| amarr | 631.13B | 135 | 129.85M | 100 | 284.75M |
| dodixie | 190.07B | 17 | 24.80M | 108 | 403.09M |
| rens | 33.56B | 4 | 6.03M | 29 | 213.31M |
| hek | 79.64B | 9 | 11.05M | 40 | 147.45M |

## 8. Best items to trade inside Jita
_Buy at the highest buy price + 1 tick, sell at the lowest sell price − 1 tick. Margin is after all fees. On top = how much of the time between your logins our order would stay the best price before a rival undercuts it (sell side / buy side). Limited by = which resource it eats most: order slots, ISK, or your time._

| Item | Buy → sell price | Margin | Sold per day | On top (sell/buy) | Profit/day | Limited by |
|---|---|---|---|---|---|---|
| Arabellata SW-900-I | 4.59M → 6.36M | 30.3% | 12.9 | 33% / 31% | 17.53M | ISK |
| Historic Yoiul Festival SKIN Crate | 7.01M → 11.90M | 60.0% | 3.4 | 32% / 38% | 13.94M | time |
| Potent Conquest Glamourex Booster | 53.08M → 68.16M | 20.6% | 1.9 | 31% / 33% | 19.82M | ISK |
| Arch Angel EMP XL | 3.50k → 4.46k | 19.6% | 18839.5 | 33% / 34% | 12.49M | time |
| Imperial Navy Mega Pulse Laser | 92.88M → 174.50M | 77.2% | 0.2 | 36% / 34% | 12.29M | time |
| 50000MN Quad LiF Restrained Microwarpdrive | 70.27M → 95.58M | 27.9% | 0.6 | 35% / 55% | 11.45M | time |
| Dragonfly II | 7.82M → 11.52M | 38.7% | 4.2 | 35% / 33% | 12.32M | time |
| Strong Drop Booster | 14.64M → 20.62M | 32.5% | 2.6 | 35% / 31% | 12.32M | time |
| Dread Guristas Shield Boost Amplifier | 7.89M → 12.99M | 55.0% | 2.9 | 33% / 32% | 12.32M | time |
| Compressed Eifyrium | 1.81k → 3.17k | 64.9% | 10383.2 | 34% / 36% | 12.08M | time |
| Compressed Kernite IV-Grade | 192.20 → 275.40 | 34.8% | 183681.4 | 34% / 35% | 12.03M | time |
| Standup Manufacturing Plant I | 146.30M → 184.60M | 18.5% | 0.4 | 35% / 43% | 11.74M | ISK |

## 9. Best items to import Jita → Amarr
_Buy from Jita sellers, ship by courier, sell just under the cheapest seller there. Margin is after shipping and fees. m³ = cargo volume per unit._

| Item | Jita price → sell price | m³ | Margin | Sold per day | On top | Profit/day | Limited by |
|---|---|---|---|---|---|---|---|
| Crystalline Carbonide Armor Plate | 7.36k → 11.93k | 1.0 | 39.1% | 6010.8 | 36% | 17.18M | time |
| Loki Defensive - Adaptive Defense Node | 41.70M → 72.09M | 40.0 | 59.8% | 0.7 | 39% | 16.32M | time |
| Limited Expanded 'Archiver' Cargo | 24.72M → 48.12M | 5.0 | 80.6% | 0.8 | 41% | 15.53M | time |
| Loki Core - Immobility Drivers | 33.48M → 45.13M | 40.0 | 23.6% | 1.4 | 37% | 10.85M | ISK |
| Ice Mining Laser II | 1.71M → 2.20M | 5.0 | 17.6% | 37.9 | 32% | 11.25M | ISK |
| 'Interruptive' Warp Disruptor | 28.74M → 44.62M | 5.0 | 43.1% | 0.7 | 73% | 8.36M | time |
| Loki Offensive - Projectile Scoping Array | 33.61M → 43.99M | 40.0 | 19.9% | 1.3 | 45% | 8.83M | time |
| Medium Warhead Rigor Catalyst II | 16.98M → 22.67M | 10.0 | 22.4% | 2.3 | 34% | 8.72M | time |
| Hound | 13.35M → 22.96M | 2,500.0 | 42.9% | 1.5 | 37% | 8.56M | time |
| Large Industrial Core II | 65.94M → 85.95M | 3,500.0 | 18.1% | 0.7 | 35% | 8.11M | time |
| Caldari Navy Mjolnir Torpedo | 2.40k → 3.15k | 0.1 | 19.9% | 16116.7 | 35% | 7.62M | time |
| Mid-grade Virtue Epsilon | 409.70M → 526.60M | 1.0 | 17.7% | 0.3 | 38% | 17.99M | ISK |

## 10. Cornering watchlist (read-only, nothing is traded)
_Items where buying out the cheapest few sell orders and relisting higher would pay on paper. We only watch them, to learn whether such prices hold or get undercut._

| Hub | Item | Cheapest now | Buy out | Cost | Relist at | Paper profit | Return | Days to sell | Rival updates/day |
|---|---|---|---|---|---|---|---|---|---|
| jita | Medium Drone Durability Enhancer II | 11.30M | 5 orders / 33 units | 378.46M | 16.82M | 149.54M | 40% | 6.4 | 1.6 |
| jita | Dual Giga Beam Laser I | 50.00M | 4 orders / 7 units | 371.42M | 77.53M | 144.83M | 39% | 4.3 | 0.4 |
| jita | Crucifier Navy Issue | 9.99M | 4 orders / 35 units | 349.91M | 14.71M | 139.84M | 40% | 8.0 | 3.0 |
| jita | Scythe Fleet Issue Arkombine Arisen SKIN | 39.99M | 6 orders / 8 units | 364.73M | 65.75M | 135.63M | 37% | 8.0 | 2.6 |
| dodixie | Corelum C-Type Medium Remote Armor Repairer | 29.74M | 6 orders / 6 units | 194.09M | 56.98M | 131.12M | 68% | 6.7 | 1.0 |
| jita | Inherent Implants 'Squire' Capacitor Systems Operation EO-602 | 6.47M | 5 orders / 47 units | 304.06M | 9.70M | 129.75M | 43% | 5.8 | 2.2 |
| jita | Eifyr and Co. 'Gunslinger' Motion Prediction MR-702 | 7.50M | 4 orders / 34 units | 274.45M | 12.49M | 129.51M | 47% | 3.9 | 1.6 |
| jita | Cryo-Convergence - Unlimited | 120.00M | 1 orders / 1 units | 120.00M | 249.70M | 117.53M | 98% | 1.9 | 0.7 |
| jita | Abyssal Ore Processing | 24.75M | 1 orders / 12 units | 297.00M | 36.16M | 115.77M | 39% | 1.4 | 1.4 |
| jita | Large Energy Burst Aerator II | 6.89M | 9 orders / 42 units | 291.89M | 10.14M | 113.23M | 39% | 3.9 | 1.1 |

## 11. Data health
_Is the market data flowing? Orders = orders seen in the station · Hours today = hours of data collected since 00:00 UTC · Trades seen = trades inferred since the last snapshot. Any note means something went wrong._

| Hub | Orders | Hours today | Trades seen | Note |
|---|---|---|---|---|
| jita | 383,604 | 10.0 | 6,786 |  |
| amarr | 130,925 | 10.0 | 2,163 |  |
| dodixie | 72,047 | 10.0 | 1,155 |  |
| rens | 33,913 | 10.0 | 334 |  |
| hek | 43,191 | 10.0 | 516 |  |

_This run took 85 s (market data 34 s, stats and character 13 s, experiments 34 s, main portfolio 3 s, cornering scan 0 s, ESI back-off 0 s; 1,479 ESI calls). A slow run usually means ESI rate limits (back-off) or a first-time lookup of many item types._
