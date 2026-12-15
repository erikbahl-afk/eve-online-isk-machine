# Summary · Tue 15 Dec 12:00 PST

Updated every ~2 hours. **Your real character** is the first section; everything after it is the **practice trader** (pretend ISK, real market data). Each section starts with a line on how to read it.

## ⚠ Alerts
_Automatic red flags from this run. The daily analysis must deal with each one: fix it, or explain why it's fine._


- 🟠 Liquidation value is 63% of net worth (3.19B of 5.09B): much of the stock couldn't be sold quickly without a big loss. _(open 40 days)_
- 🟠 Golem Exoplanets Hunter SKIN is 8.0% of net worth (409.06M). _(open 1 days)_
- 🟠 Black Market 'Valdimar' Drone Navigation DN-701 is 8.0% of net worth (408.16M).
- 🟠 Typhoon Fleet Issue Capsuleer Elite XX SKIN is 8.6% of net worth (440.10M). _(open 40 days)_
- 🟠 Sell order for Shrapnel Bomb in amarr still has 28 left after 28 days. _(open 21 days)_
- 🔵 10,000 unallocated SP on the trading character. _(open 13 days)_
- 🔵 Sell order for State Security Token in jita still has 1 left after 11 days (small: under the dust line). _(open 4 days)_
- 🔵 Sell order for 'Cartel' Power Diagnostic System I in amarr still has 7 left after 40 days (repriced 0 d ago: step-down working). _(open 32 days)_
- 🔵 Sell order for Void XL in amarr still has 2,257 left after 32 days (repriced 2 d ago: step-down working). _(open 25 days)_
- 🔵 Sell order for Limited Expanded 'Archiver' Cargo in amarr still has 1 left after 28 days (repriced 0 d ago: step-down working). _(open 21 days)_
- 🔵 Sell order for Caldari Drone Specialization in amarr still has 5 left after 28 days (repriced 0 d ago: step-down working). _(open 21 days)_
- 🔵 Sell order for Legion Mjolnir Auto-Targeting Light Missile in amarr still has 128 left after 28 days (small: under the dust line). _(open 21 days)_
- 🔵 Sell order for Low-grade Nomad Gamma in jita still has 1 left after 11 days (repriced 2 d ago: step-down working). _(open 4 days)_
- 🔵 1 × Cartesian Temporal Coordinator unsold in the jita hangar for 17 days. _(open 8 days)_
- 🔵 5 × Compressed Veldspar IV-Grade unsold in the jita hangar for 8 days.
- 🔵 41 × Compressed Mercoxit II-Grade unsold in the jita hangar for 22 days. _(open 15 days)_
- 🔵 1 × Compressed Mordunium IV-Grade unsold in the jita hangar for 8 days.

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

- **Net worth:** 5.09B (+1.85% in 48.1 days) · liquidation 3.19B
- **Where the ISK is:** cash 400.48M · locked in buy orders 404.20M · stock 2.38B · on a courier 1.91B
- **Profit so far (realized):** 92.63M. That's completed sales minus every fee paid. Fees: broker 262.77M, relist 114.73M, sales tax 120.21M, courier 483.00M
- **Location:** amarr · import hub amarr · shipments on the way 2
- **What's limiting profit** (near 100% = the bottleneck): order slots 42/113 · ISK in use 92% · your time last plan 21 of 25 min

## 3. Results by strategy
_station = buy and sell in the same hub · import = buy in Jita, ship, sell elsewhere · spec = bets ahead of patches. Realized stays at 0 until items actually sell._

| Strategy | Spent buying | Sold for | Fees | Realized profit |
|---|---|---|---|---|
| import | 4.86B | 2.47B | 717.30M | 153.54M |
| station | 1.92B | 1.09B | 143.21M | -60.91M |

## 4. Strategy experiments
_Separate pretend portfolios trading the same market with the same logins but different settings. Whichever wins for about 2 weeks gets adopted by the main one._

| Experiment | Kind | Net worth | Change | Liquidation | Realized profit | What it tests |
|---|---|---|---|---|---|---|
| main | main | 5.09B | +1.85% | 63% | 92.63M | current settings (drives INSTRUCTIONS.md) |
| control_fresh | regular | 5.17B | +3.46% | 85% | 173.05M | fresh 5B on current settings from 12-03: fair baseline for the fresh probes (main carries the 10-31 legacy lot) |
| start_1b | regular | 1.10B | +10.06% | 88% | 100.64M | 1B starting capital, normal sessions: the likely live start |
| imports_only | bold | 5.10B | +2.04% | 82% | 102.22M | BOLD (clock restarts 12-04: 0 trades to 12-03, see journal): no Jita station bids at all, so cash stays free for full import contracts (main: station -52M, import +173M) |
| start_1b_defer | regular | 1.01B | +0.52% | 99% | 5.16M | flex probe (12-10): 1B start + maint_defer_rate 5M/min: upkeep under 5 M/min waits until after new buys (start_1b spends 27-34% of capped sessions on it) |
| stale_step_20 | regular | 5.15B | +2.91% | 87% | 145.63M | risk probe: stale_step 0.20 (vs 0.10): faster step-down of stale sells frees capital sooner; judged on liq, unsold, realized |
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
| jita | 5.59T | 805 | 336.77M | - | - |
| amarr | 639.17B | 143 | 134.59M | 103 | 337.40M |
| dodixie | 190.37B | 11 | 22.97M | 111 | 407.72M |
| rens | 34.08B | 4 | 8.01M | 21 | 140.68M |
| hek | 80.87B | 5 | 8.07M | 36 | 140.89M |

## 8. Best items to trade inside Jita
_Buy at the highest buy price + 1 tick, sell at the lowest sell price − 1 tick. Margin is after all fees. On top = how much of the time between your logins our order would stay the best price before a rival undercuts it (sell side / buy side). Limited by = which resource it eats most: order slots, ISK, or your time._

| Item | Buy → sell price | Margin | Sold per day | On top (sell/buy) | Profit/day | Limited by |
|---|---|---|---|---|---|---|
| Corpus C-Type Heavy Energy Neutralizer | 183.20M → 247.10M | 26.8% | 0.2 | 51% / 63% | 11.65M | time |
| Wightstorm Nirvana Booster IV | 18.57M → 29.68M | 50.5% | 1.5 | 31% / 31% | 13.66M | ISK |
| 50000MN Quad LiF Restrained Microwarpdrive | 70.28M → 95.58M | 27.9% | 0.6 | 36% / 55% | 12.14M | time |
| Entosis Link II | 121.30M → 156.90M | 21.5% | 0.4 | 39% / 57% | 11.04M | time |
| Compressed Kernite IV-Grade | 193.30 → 275.40 | 34.0% | 184420.8 | 34% / 35% | 11.88M | time |
| Corelum B-Type Medium Armor Repairer | 99.24M → 125.20M | 18.5% | 0.7 | 36% / 33% | 11.74M | time |
| Compact Compounds | 203.70k → 312.70k | 44.5% | 132.4 | 32% / 31% | 11.79M | time |
| 100MN Analog Booster Afterburner | 102.00M → 148.40M | 36.9% | 0.3 | 33% / 31% | 11.69M | time |
| Republic Mobility Booster III | 36.01M → 45.98M | 20.0% | 1.6 | 33% / 35% | 11.33M | time |
| Historic Yoiul Festival SKIN Crate | 7.01M → 9.80M | 31.3% | 5.2 | 32% / 38% | 11.19M | time |
| Signal-15 'Needlejack' Filament | 5.04M → 8.79M | 64.4% | 3.5 | 31% / 34% | 11.24M | time |
| Breacher Pod Launcher Operation | 36.42M → 56.99M | 47.4% | 0.7 | 35% / 32% | 11.12M | time |

## 9. Best items to import Jita → Amarr
_Buy from Jita sellers, ship by courier, sell just under the cheapest seller there. Margin is after shipping and fees. m³ = cargo volume per unit._

| Item | Jita price → sell price | m³ | Margin | Sold per day | On top | Profit/day | Limited by |
|---|---|---|---|---|---|---|---|
| Loki Defensive - Adaptive Defense Node | 42.48M → 75.31M | 40.0 | 64.0% | 0.8 | 38% | 20.38M | time |
| Crystalline Carbonide Armor Plate | 7.36k → 11.76k | 1.0 | 37.0% | 5574.7 | 36% | 15.06M | time |
| Limited Expanded 'Archiver' Cargo | 24.69M → 48.12M | 5.0 | 80.8% | 0.7 | 42% | 14.82M | time |
| Hound | 13.33M → 22.94M | 2,500.0 | 43.0% | 1.7 | 37% | 9.63M | time |
| Triplot Scan Acquisition Array | 265.70M → 386.20M | 5.0 | 33.7% | 0.1 | 64% | 12.13M | ISK |
| Heavy Assault Missile Launcher II | 1.17M → 1.49M | 10.0 | 16.2% | 63.3 | 36% | 11.83M | ISK |
| Small Hyperspatial Velocity Optimizer II | 2.80M → 3.53M | 5.0 | 15.4% | 23.3 | 34% | 9.89M | ISK |
| Ice Mining Laser II | 1.70M → 2.15M | 5.0 | 15.3% | 36.5 | 32% | 9.35M | ISK |
| 'Interruptive' Warp Disruptor | 28.78M → 44.61M | 5.0 | 42.8% | 0.6 | 69% | 7.43M | time |
| Mid-grade Virtue Epsilon | 407.30M → 526.30M | 1.0 | 18.3% | 0.2 | 38% | 17.17M | ISK |
| Large Industrial Core II | 65.74M → 85.92M | 3,500.0 | 18.4% | 0.6 | 35% | 7.71M | time |
| Republic Fleet EMP L | 1.34k → 1.71k | 0.0 | 16.8% | 44411.9 | 34% | 9.82M | ISK |

## 10. Cornering watchlist (read-only, nothing is traded)
_Items where buying out the cheapest few sell orders and relisting higher would pay on paper. We only watch them, to learn whether such prices hold or get undercut._

| Hub | Item | Cheapest now | Buy out | Cost | Relist at | Paper profit | Return | Days to sell | Rival updates/day |
|---|---|---|---|---|---|---|---|---|---|
| jita | Cryo-Convergence - Unlimited | 105.00M | 2 orders / 2 units | 225.00M | 249.70M | 250.05M | 111% | 4.1 | 0.8 |
| jita | Zainou 'Gypsy' Long Range Targeting LT-803 | 18.30M | 3 orders / 22 units | 402.75M | 27.51M | 172.97M | 43% | 4.2 | 1.0 |
| jita | Abyssal Ore Processing | 24.70M | 2 orders / 16 units | 395.45M | 36.22M | 155.82M | 39% | 1.9 | 1.4 |
| jita | Low-grade Wedge Gamma | 94.67M | 3 orders / 4 units | 397.47M | 140.90M | 138.65M | 35% | 7.1 | 0.3 |
| jita | Standup M-Set Energy Neutralizer Economy I | 113.50M | 2 orders / 3 units | 340.60M | 165.60M | 131.98M | 39% | 2.8 | 0.9 |
| jita | 'Crop' Gas Cloud Scoop | 79.50M | 3 orders / 4 units | 329.50M | 119.00M | 123.30M | 37% | 7.7 | 0.4 |
| amarr | Domination Large Shield Booster | 16.79M | 1 orders / 23 units | 386.17M | 22.65M | 109.38M | 28% | 6.7 | 0.5 |
| jita | Medium Auxiliary Thrusters I | 1.14M | 9 orders / 271 units | 311.28M | 1.62M | 107.37M | 34% | 9.4 | 2.6 |
| jita | Vorton Projector Operation | 26.15M | 2 orders / 15 units | 392.80M | 34.97M | 106.18M | 27% | 3.1 | 1.8 |
| jita | Arch Angel Fusion XL | 2.99k | 5 orders / 92,033 units | 275.20M | 4.32k | 103.35M | 38% | 8.5 | 1.0 |

## 11. Data health
_Is the market data flowing? Orders = orders seen in the station · Hours today = hours of data collected since 00:00 UTC · Trades seen = trades inferred since the last snapshot. Any note means something went wrong._

| Hub | Orders | Hours today | Trades seen | Note |
|---|---|---|---|---|
| jita | 384,285 | 22.0 | 9,592 |  |
| amarr | 131,766 | 22.0 | 2,793 |  |
| dodixie | 72,757 | 22.0 | 1,422 |  |
| rens | 34,129 | 22.0 | 463 |  |
| hek | 43,345 | 22.0 | 664 |  |

_This run took 63 s (market data 26 s, stats and character 5 s, experiments 29 s, main portfolio 2 s, cornering scan 0 s, ESI back-off 0 s; 1,491 ESI calls). A slow run usually means ESI rate limits (back-off) or a first-time lookup of many item types._
