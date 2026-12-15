# Summary · Mon 14 Dec 20:00 PST

Updated every ~2 hours. **Your real character** is the first section; everything after it is the **practice trader** (pretend ISK, real market data). Each section starts with a line on how to read it.

## ⚠ Alerts
_Automatic red flags from this run. The daily analysis must deal with each one: fix it, or explain why it's fine._


- 🟠 Liquidation value is 67% of net worth (3.42B of 5.11B): much of the stock couldn't be sold quickly without a big loss. _(open 39 days)_
- 🟠 Golem Exoplanets Hunter SKIN is 8.0% of net worth (409.06M).
- 🟠 Typhoon Fleet Issue Capsuleer Elite XX SKIN is 8.6% of net worth (440.10M). _(open 39 days)_
- 🟠 Sell order for Shrapnel Bomb in amarr still has 28 left after 27 days. _(open 20 days)_
- 🔵 10,000 unallocated SP on the trading character. _(open 12 days)_
- 🔵 Sell order for State Security Token in jita still has 1 left after 10 days (small: under the dust line). _(open 3 days)_
- 🔵 Sell order for 'Cartel' Power Diagnostic System I in amarr still has 7 left after 39 days (repriced 1 d ago: step-down working). _(open 31 days)_
- 🔵 Sell order for Void XL in amarr still has 2,257 left after 31 days (repriced 1 d ago: step-down working). _(open 24 days)_
- 🔵 Sell order for Limited Expanded 'Archiver' Cargo in amarr still has 1 left after 27 days (repriced 1 d ago: step-down working). _(open 20 days)_
- 🔵 Sell order for Caldari Drone Specialization in amarr still has 5 left after 27 days (small: under the dust line). _(open 20 days)_
- 🔵 Sell order for Legion Mjolnir Auto-Targeting Light Missile in amarr still has 128 left after 27 days (small: under the dust line). _(open 20 days)_
- 🔵 Sell order for Low-grade Nomad Gamma in jita still has 1 left after 10 days (repriced 1 d ago: step-down working). _(open 3 days)_
- 🔵 1 × Cartesian Temporal Coordinator unsold in the jita hangar for 16 days. _(open 7 days)_
- 🔵 41 × Compressed Mercoxit II-Grade unsold in the jita hangar for 22 days. _(open 14 days)_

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

- **Net worth:** 5.11B (+2.17% in 47.4 days) · liquidation 3.42B
- **Where the ISK is:** cash 495.32M · locked in buy orders 546.16M · stock 2.66B · on a courier 1.41B
- **Profit so far (realized):** 108.44M. That's completed sales minus every fee paid. Fees: broker 236.99M, relist 110.38M, sales tax 101.73M, courier 414.00M
- **Location:** jita · import hub amarr · shipments on the way 1
- **What's limiting profit** (near 100% = the bottleneck): order slots 36/113 · ISK in use 90% · your time last plan 25 of 25 min

## 3. Results by strategy
_station = buy and sell in the same hub · import = buy in Jita, ship, sell elsewhere · spec = bets ahead of patches. Realized stays at 0 until items actually sell._

| Strategy | Spent buying | Sold for | Fees | Realized profit |
|---|---|---|---|---|
| import | 4.42B | 2.03B | 629.19M | 167.26M |
| station | 1.69B | 983.48M | 132.18M | -58.82M |

## 4. Strategy experiments
_Separate pretend portfolios trading the same market with the same logins but different settings. Whichever wins for about 2 weeks gets adopted by the main one._

| Experiment | Kind | Net worth | Change | Liquidation | Realized profit | What it tests |
|---|---|---|---|---|---|---|
| main | main | 5.11B | +2.17% | 67% | 108.44M | current settings (drives INSTRUCTIONS.md) |
| control_fresh | regular | 5.17B | +3.42% | 89% | 170.98M | fresh 5B on current settings from 12-03: fair baseline for the fresh probes (main carries the 10-31 legacy lot) |
| start_1b | regular | 1.09B | +9.14% | 86% | 91.36M | 1B starting capital, normal sessions: the likely live start |
| imports_only | bold | 5.08B | +1.51% | 83% | 75.34M | BOLD (clock restarts 12-04: 0 trades to 12-03, see journal): no Jita station bids at all, so cash stays free for full import contracts (main: station -52M, import +173M) |
| start_1b_defer | regular | 1.01B | +0.63% | 99% | 6.35M | flex probe (12-10): 1B start + maint_defer_rate 5M/min: upkeep under 5 M/min waits until after new buys (start_1b spends 27-34% of capped sessions on it) |
| stale_step_20 | regular | 5.11B | +2.12% | 92% | 105.87M | risk probe: stale_step 0.20 (vs 0.10): faster step-down of stale sells frees capital sooner; judged on liq, unsold, realized |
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
| jita | 5.62T | 838 | 362.65M | - | - |
| amarr | 631.76B | 142 | 145.45M | 104 | 323.74M |
| dodixie | 191.56B | 16 | 25.18M | 105 | 384.48M |
| rens | 32.88B | 3 | 4.42M | 27 | 218.44M |
| hek | 79.76B | 7 | 9.44M | 44 | 155.72M |

## 8. Best items to trade inside Jita
_Buy at the highest buy price + 1 tick, sell at the lowest sell price − 1 tick. Margin is after all fees. On top = how much of the time between your logins our order would stay the best price before a rival undercuts it (sell side / buy side). Limited by = which resource it eats most: order slots, ISK, or your time._

| Item | Buy → sell price | Margin | Sold per day | On top (sell/buy) | Profit/day | Limited by |
|---|---|---|---|---|---|---|
| Arabellata SW-900-I | 4.57M → 6.36M | 30.9% | 13.2 | 33% / 31% | 18.23M | ISK |
| Historic Yoiul Festival SKIN Crate | 7.01M → 11.90M | 60.0% | 3.4 | 32% / 38% | 14.18M | time |
| Potent Conquest Glamourex Booster | 53.03M → 68.15M | 20.7% | 1.9 | 31% / 33% | 20.42M | ISK |
| Dread Guristas Shield Boost Amplifier | 7.88M → 13.19M | 57.7% | 2.9 | 33% / 32% | 13.13M | time |
| Dragonfly II | 7.81M → 11.54M | 39.0% | 4.3 | 35% / 33% | 12.76M | time |
| Strong Drop Booster | 14.55M → 20.65M | 33.5% | 2.7 | 35% / 31% | 12.82M | time |
| Arch Angel EMP XL | 3.50k → 4.46k | 19.8% | 19265.2 | 33% / 34% | 12.89M | ISK |
| Compressed Kernite IV-Grade | 192.10 → 275.40 | 34.9% | 187720.7 | 34% / 35% | 12.32M | time |
| Consortium Small Tractor Beam | 58.46M → 74.86M | 20.3% | 1.1 | 34% / 32% | 12.44M | time |
| Republic Mobility Booster III | 36.14M → 46.82M | 21.7% | 1.6 | 33% / 35% | 12.05M | time |
| Imperial Navy Mega Pulse Laser | 92.86M → 172.40M | 75.1% | 0.2 | 36% / 34% | 11.98M | time |
| Standup Manufacturing Plant I | 146.00M → 184.60M | 18.8% | 0.5 | 35% / 45% | 12.48M | ISK |

## 9. Best items to import Jita → Amarr
_Buy from Jita sellers, ship by courier, sell just under the cheapest seller there. Margin is after shipping and fees. m³ = cargo volume per unit._

| Item | Jita price → sell price | m³ | Margin | Sold per day | On top | Profit/day | Limited by |
|---|---|---|---|---|---|---|---|
| Crystalline Carbonide Armor Plate | 7.37k → 11.93k | 1.0 | 39.1% | 6148.2 | 36% | 17.56M | time |
| Limited Expanded 'Archiver' Cargo | 24.72M → 48.12M | 5.0 | 80.6% | 0.8 | 41% | 15.77M | time |
| Ice Mining Laser II | 1.71M → 2.37M | 5.0 | 26.9% | 37.8 | 32% | 17.22M | ISK |
| Republic Fleet Gyrostabilizer | 66.64M → 88.96M | 5.0 | 22.4% | 2.1 | 32% | 30.87M | ISK |
| Caldari Navy Mjolnir Heavy Missile | 1.20k → 1.59k | 0.0 | 21.9% | 60944.1 | 36% | 15.79M | ISK |
| 'Interruptive' Warp Disruptor | 28.79M → 44.62M | 5.0 | 42.8% | 0.7 | 72% | 8.46M | time |
| Medium Warhead Rigor Catalyst II | 16.97M → 22.67M | 10.0 | 22.5% | 2.4 | 34% | 8.92M | time |
| Hound | 13.35M → 22.98M | 2,500.0 | 43.1% | 1.5 | 37% | 8.66M | time |
| Large Industrial Core II | 65.98M → 85.95M | 3,500.0 | 18.1% | 0.7 | 35% | 8.23M | time |
| Caldari Navy Mjolnir Torpedo | 2.40k → 3.15k | 0.1 | 20.0% | 16551.3 | 35% | 7.86M | time |
| Mid-grade Virtue Epsilon | 409.70M → 526.60M | 1.0 | 17.7% | 0.3 | 40% | 19.35M | ISK |
| Photon Microprocessor | 33.23k → 42.61k | 1.0 | 17.4% | 2633.8 | 33% | 14.98M | ISK |

## 10. Cornering watchlist (read-only, nothing is traded)
_Items where buying out the cheapest few sell orders and relisting higher would pay on paper. We only watch them, to learn whether such prices hold or get undercut._

| Hub | Item | Cheapest now | Buy out | Cost | Relist at | Paper profit | Return | Days to sell | Rival updates/day |
|---|---|---|---|---|---|---|---|---|---|
| jita | Medium Drone Durability Enhancer II | 11.30M | 5 orders / 33 units | 378.46M | 16.82M | 149.54M | 40% | 6.3 | 1.7 |
| jita | Dual Giga Beam Laser I | 50.00M | 4 orders / 7 units | 371.42M | 77.53M | 144.83M | 39% | 4.2 | 0.4 |
| jita | Inherent Implants 'Squire' Capacitor Systems Operation EO-602 | 6.47M | 5 orders / 50 units | 323.46M | 9.70M | 138.04M | 43% | 6.3 | 2.2 |
| jita | Eifyr and Co. 'Gunslinger' Motion Prediction MR-702 | 7.50M | 4 orders / 34 units | 274.55M | 12.49M | 129.41M | 47% | 3.9 | 1.5 |
| jita | Cryo-Convergence - Unlimited | 120.00M | 1 orders / 1 units | 120.00M | 249.70M | 117.53M | 98% | 1.9 | 0.7 |
| jita | Abyssal Ore Processing | 24.75M | 1 orders / 12 units | 297.00M | 36.16M | 115.77M | 39% | 1.4 | 1.4 |
| jita | Large Energy Burst Aerator II | 6.89M | 9 orders / 42 units | 291.89M | 10.14M | 113.23M | 39% | 3.8 | 1.1 |
| jita | Arch Angel Fusion XL | 2.98k | 7 orders / 99,421 units | 297.27M | 4.32k | 110.82M | 37% | 8.9 | 1.1 |
| jita | Low-grade Snake Alpha | 20.05M | 12 orders / 18 units | 393.32M | 29.22M | 107.00M | 27% | 8.7 | 2.5 |
| jita | 'Integrated' Ogre | 928.20k | 12 orders / 323 units | 316.51M | 1.37M | 103.20M | 33% | 8.9 | 2.4 |

## 11. Data health
_Is the market data flowing? Orders = orders seen in the station · Hours today = hours of data collected since 00:00 UTC · Trades seen = trades inferred since the last snapshot. Any note means something went wrong._

| Hub | Orders | Hours today | Trades seen | Note |
|---|---|---|---|---|
| jita | 382,823 | 6.0 | 7,244 |  |
| amarr | 131,039 | 6.0 | 2,151 |  |
| dodixie | 72,207 | 6.0 | 1,194 |  |
| rens | 33,912 | 6.0 | 435 |  |
| hek | 43,364 | 6.0 | 578 |  |

_This run took 69 s (market data 41 s, stats and character 7 s, experiments 19 s, main portfolio 1 s, cornering scan 0 s, ESI back-off 1 s; 1,474 ESI calls). A slow run usually means ESI rate limits (back-off) or a first-time lookup of many item types._
