# Summary · Tue 15 Dec 08:00 PST

Updated every ~2 hours. **Your real character** is the first section; everything after it is the **practice trader** (pretend ISK, real market data). Each section starts with a line on how to read it.

## ⚠ Alerts
_Automatic red flags from this run. The daily analysis must deal with each one: fix it, or explain why it's fine._


- 🟠 Liquidation value is 61% of net worth (3.11B of 5.08B): much of the stock couldn't be sold quickly without a big loss. _(open 40 days)_
- 🟠 Golem Exoplanets Hunter SKIN is 8.1% of net worth (409.06M).
- 🟠 Black Market 'Valdimar' Drone Navigation DN-701 is 8.0% of net worth (408.16M).
- 🟠 Typhoon Fleet Issue Capsuleer Elite XX SKIN is 8.7% of net worth (440.10M). _(open 40 days)_
- 🟠 Sell order for Shrapnel Bomb in amarr still has 28 left after 28 days. _(open 21 days)_
- 🔵 10,000 unallocated SP on the trading character. _(open 13 days)_
- 🔵 Sell order for State Security Token in jita still has 1 left after 11 days (small: under the dust line). _(open 4 days)_
- 🔵 Sell order for 'Cartel' Power Diagnostic System I in amarr still has 7 left after 39 days (repriced 0 d ago: step-down working). _(open 32 days)_
- 🔵 Sell order for Void XL in amarr still has 2,257 left after 32 days (repriced 2 d ago: step-down working). _(open 25 days)_
- 🔵 Sell order for Limited Expanded 'Archiver' Cargo in amarr still has 1 left after 28 days (repriced 0 d ago: step-down working). _(open 21 days)_
- 🔵 Sell order for Caldari Drone Specialization in amarr still has 5 left after 28 days (repriced 0 d ago: step-down working). _(open 21 days)_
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

- **Net worth:** 5.08B (+1.58% in 47.9 days) · liquidation 3.11B
- **Where the ISK is:** cash 55.94M · locked in buy orders 562.06M · stock 2.55B · on a courier 1.91B
- **Profit so far (realized):** 79.24M. That's completed sales minus every fee paid. Fees: broker 262.77M, relist 114.73M, sales tax 108.17M, courier 483.00M
- **Location:** amarr · import hub amarr · shipments on the way 2
- **What's limiting profit** (near 100% = the bottleneck): order slots 45/113 · ISK in use 99% · your time last plan 8 of 25 min

## 3. Results by strategy
_station = buy and sell in the same hub · import = buy in Jita, ship, sell elsewhere · spec = bets ahead of patches. Realized stays at 0 until items actually sell._

| Strategy | Spent buying | Sold for | Fees | Realized profit |
|---|---|---|---|---|
| import | 4.86B | 2.22B | 717.30M | 149.07M |
| station | 1.76B | 987.24M | 143.21M | -69.83M |

## 4. Strategy experiments
_Separate pretend portfolios trading the same market with the same logins but different settings. Whichever wins for about 2 weeks gets adopted by the main one._

| Experiment | Kind | Net worth | Change | Liquidation | Realized profit | What it tests |
|---|---|---|---|---|---|---|
| main | main | 5.08B | +1.58% | 61% | 79.24M | current settings (drives INSTRUCTIONS.md) |
| control_fresh | regular | 5.15B | +2.92% | 83% | 146.14M | fresh 5B on current settings from 12-03: fair baseline for the fresh probes (main carries the 10-31 legacy lot) |
| start_1b | regular | 1.09B | +8.87% | 86% | 88.74M | 1B starting capital, normal sessions: the likely live start |
| imports_only | bold | 5.09B | +1.88% | 82% | 94.10M | BOLD (clock restarts 12-04: 0 trades to 12-03, see journal): no Jita station bids at all, so cash stays free for full import contracts (main: station -52M, import +173M) |
| start_1b_defer | regular | 1.00B | +0.37% | 99% | 3.65M | flex probe (12-10): 1B start + maint_defer_rate 5M/min: upkeep under 5 M/min waits until after new buys (start_1b spends 27-34% of capped sessions on it) |
| stale_step_20 | regular | 5.10B | +2.07% | 85% | 103.64M | risk probe: stale_step 0.20 (vs 0.10): faster step-down of stale sells frees capital sooner; judged on liq, unsold, realized |
| min_history_30 | regular | 4.98B | -0.47% | 93% | -23.60M | audit probe (12-14): pick_min_history_days 30: no new buys in items with <30 d of official history (main holds 0.96B = 19% NW in 6-day-old Wightstorm/Cryo items); judged vs control_fresh on realized, liq, worst position |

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
| Compressed Hezorime III-Grade (jita) | 61,352 | 54,010 | 1.74M | 8.05M |
| Low-grade Crystal Epsilon (amarr) | 0 | 2 | 12.38M | -60.47M |
| 'Cartel' Power Diagnostic System I (amarr) | 0 | 0 | 25.69M | -25.69M |
| Dread Guristas Rocket Launcher (amarr) | 0 | 0 | 25.40M | -25.40M |
| Typhoon Fleet Issue Capsuleer Elite XX SKIN (amarr) | 0 | 0 | 23.82M | -23.82M |
| Standup M-Set Basic Small Ship Manufacturing Material Efficiency I (amarr) | 0 | 0 | 20.35M | -20.35M |

## 7. Which hub is best
_Market size = ISK spent per day buying from sell orders in that station. Items = how many pass our filters. Profit/day = expected daily profit from the best 30. Station = trading inside that hub; Import = buying in Jita and selling there._

| Hub | Market size/day | Station items | Station profit/day | Import items | Import profit/day |
|---|---|---|---|---|---|
| jita | 5.58T | 835 | 343.67M | - | - |
| amarr | 632.75B | 139 | 135.38M | 103 | 315.76M |
| dodixie | 189.46B | 10 | 22.46M | 107 | 409.92M |
| rens | 33.87B | 4 | 6.64M | 24 | 135.57M |
| hek | 79.56B | 5 | 7.96M | 37 | 145.40M |

## 8. Best items to trade inside Jita
_Buy at the highest buy price + 1 tick, sell at the lowest sell price − 1 tick. Margin is after all fees. On top = how much of the time between your logins our order would stay the best price before a rival undercuts it (sell side / buy side). Limited by = which resource it eats most: order slots, ISK, or your time._

| Item | Buy → sell price | Margin | Sold per day | On top (sell/buy) | Profit/day | Limited by |
|---|---|---|---|---|---|---|
| Wightstorm Nirvana Booster IV | 18.41M → 29.79M | 52.4% | 1.5 | 31% / 31% | 14.18M | ISK |
| Arch Angel EMP XL | 3.50k → 4.45k | 19.5% | 18926.7 | 33% / 34% | 12.45M | ISK |
| Imperial Navy Mega Pulse Laser | 92.94M → 174.50M | 77.1% | 0.2 | 36% / 34% | 12.24M | time |
| Entosis Link II | 121.30M → 157.00M | 21.6% | 0.4 | 39% / 56% | 11.20M | time |
| Compressed Kernite IV-Grade | 193.00 → 275.40 | 34.2% | 188161.0 | 34% / 35% | 12.17M | time |
| Compressed Eifyrium | 1.81k → 3.17k | 64.7% | 10389.9 | 34% / 36% | 12.05M | time |
| Republic Hardpoint Booster III | 32.01M → 43.85M | 28.8% | 1.3 | 33% / 34% | 12.10M | time |
| 100MN Analog Booster Afterburner | 101.60M → 148.40M | 37.4% | 0.3 | 33% / 31% | 12.07M | time |
| 50000MN Quad LiF Restrained Microwarpdrive | 70.27M → 95.56M | 27.9% | 0.6 | 36% / 56% | 10.98M | time |
| Corelum B-Type Medium Armor Repairer | 99.17M → 125.10M | 18.5% | 0.7 | 36% / 33% | 11.54M | time |
| Republic Mobility Booster III | 36.15M → 46.77M | 21.6% | 1.5 | 33% / 35% | 11.53M | time |
| Compact Compounds | 203.20k → 312.70k | 44.9% | 130.4 | 31% / 31% | 11.68M | time |

## 9. Best items to import Jita → Amarr
_Buy from Jita sellers, ship by courier, sell just under the cheapest seller there. Margin is after shipping and fees. m³ = cargo volume per unit._

| Item | Jita price → sell price | m³ | Margin | Sold per day | On top | Profit/day | Limited by |
|---|---|---|---|---|---|---|---|
| Loki Defensive - Adaptive Defense Node | 42.40M → 75.31M | 40.0 | 64.4% | 0.8 | 38% | 21.06M | time |
| Republic Fleet EMP L | 1.13k → 1.70k | 0.0 | 38.8% | 44879.5 | 35% | 19.55M | ISK |
| Crystalline Carbonide Armor Plate | 7.31k → 11.89k | 1.0 | 39.6% | 5740.8 | 36% | 16.48M | time |
| Limited Expanded 'Archiver' Cargo | 24.71M → 48.12M | 5.0 | 80.6% | 0.8 | 42% | 15.06M | time |
| Hound | 13.35M → 22.95M | 2,500.0 | 42.9% | 1.8 | 37% | 10.01M | time |
| Triplot Scan Acquisition Array | 266.40M → 386.20M | 5.0 | 33.3% | 0.1 | 63% | 12.17M | ISK |
| Ice Mining Laser II | 1.71M → 2.17M | 5.0 | 16.0% | 37.0 | 32% | 9.96M | ISK |
| 'Interruptive' Warp Disruptor | 28.78M → 44.61M | 5.0 | 42.8% | 0.6 | 69% | 7.55M | time |
| Large Industrial Core II | 65.83M → 85.94M | 3,500.0 | 18.3% | 0.7 | 35% | 7.83M | time |
| Mid-grade Virtue Epsilon | 407.50M → 526.30M | 1.0 | 18.3% | 0.2 | 37% | 17.44M | ISK |
| Heavy Assault Missile Launcher II | 1.19M → 1.48M | 10.0 | 13.6% | 63.5 | 36% | 10.17M | ISK |
| Republic Fleet Target Painter | 22.83M → 34.34M | 5.0 | 38.5% | 0.9 | 32% | 7.65M | time |

## 10. Cornering watchlist (read-only, nothing is traded)
_Items where buying out the cheapest few sell orders and relisting higher would pay on paper. We only watch them, to learn whether such prices hold or get undercut._

| Hub | Item | Cheapest now | Buy out | Cost | Relist at | Paper profit | Return | Days to sell | Rival updates/day |
|---|---|---|---|---|---|---|---|---|---|
| jita | Cryo-Convergence - Unlimited | 105.00M | 2 orders / 2 units | 225.00M | 249.70M | 250.05M | 111% | 4.0 | 0.8 |
| jita | Zainou 'Gypsy' Long Range Targeting LT-803 | 18.30M | 3 orders / 22 units | 402.75M | 27.51M | 172.97M | 43% | 4.2 | 1.0 |
| jita | Vorton Arc Guidance | 33.00M | 4 orders / 11 units | 371.97M | 51.00M | 161.68M | 43% | 2.3 | 1.8 |
| jita | Abyssal Ore Processing | 24.70M | 2 orders / 16 units | 395.45M | 36.22M | 155.82M | 39% | 1.9 | 1.4 |
| jita | Low-grade Wedge Gamma | 94.67M | 3 orders / 4 units | 397.47M | 140.90M | 138.65M | 35% | 6.9 | 0.3 |
| jita | Standup M-Set Energy Neutralizer Economy I | 113.50M | 2 orders / 3 units | 340.60M | 165.60M | 131.98M | 39% | 2.7 | 0.9 |
| jita | Blood Multifrequency M | 1.73M | 5 orders / 139 units | 262.81M | 2.97M | 129.77M | 49% | 9.7 | 3.0 |
| jita | Scythe Fleet Issue Arkombine Arisen SKIN | 40.00M | 6 orders / 8 units | 373.65M | 65.40M | 124.04M | 33% | 7.9 | 2.5 |
| jita | 'Crop' Gas Cloud Scoop | 79.50M | 3 orders / 4 units | 329.50M | 119.00M | 123.30M | 37% | 7.7 | 0.4 |
| jita | Eifyr and Co. 'Gunslinger' Motion Prediction MR-702 | 7.50M | 4 orders / 36 units | 354.49M | 13.70M | 114.67M | 32% | 4.0 | 1.7 |

## 11. Data health
_Is the market data flowing? Orders = orders seen in the station · Hours today = hours of data collected since 00:00 UTC · Trades seen = trades inferred since the last snapshot. Any note means something went wrong._

| Hub | Orders | Hours today | Trades seen | Note |
|---|---|---|---|---|
| jita | 384,132 | 18.0 | 9,588 |  |
| amarr | 131,693 | 18.0 | 2,857 |  |
| dodixie | 72,811 | 18.0 | 1,321 |  |
| rens | 34,077 | 18.0 | 451 |  |
| hek | 43,204 | 18.0 | 691 |  |

_This run took 51 s (market data 22 s, stats and character 5 s, experiments 22 s, main portfolio 2 s, cornering scan 0 s, ESI back-off 0 s; 1,477 ESI calls). A slow run usually means ESI rate limits (back-off) or a first-time lookup of many item types._
