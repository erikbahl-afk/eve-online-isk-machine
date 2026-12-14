# Summary · Mon 14 Dec 06:06 PST

Updated every ~2 hours. **Your real character** is the first section; everything after it is the **practice trader** (pretend ISK, real market data). Each section starts with a line on how to read it.

## ⚠ Alerts
_Automatic red flags from this run. The daily analysis must deal with each one: fix it, or explain why it's fine._


- 🟠 Liquidation value is 64% of net worth (3.28B of 5.13B): much of the stock couldn't be sold quickly without a big loss. _(open 39 days)_
- 🟠 Typhoon Fleet Issue Capsuleer Elite XX SKIN is 8.6% of net worth (440.10M). _(open 39 days)_
- 🟠 Sell order for Shrapnel Bomb in amarr still has 28 left after 27 days. _(open 20 days)_
- 🔵 10,000 unallocated SP on the trading character. _(open 12 days)_
- 🔵 Buy order for Compressed Gneiss III-Grade in jita hasn't filled at all in 38 days (2.33k tied up). _(open 33 days)_
- 🔵 Buy order for Compressed Dark Glitter in jita hasn't filled at all in 36 days (2.25M tied up). _(open 31 days)_
- 🔵 Buy order for Compressed Fullerite-C540 in jita hasn't filled at all in 27 days (11.22M tied up). _(open 22 days)_
- 🔵 Buy order for Compressed Glistening Zeolites in jita hasn't filled at all in 21 days (4.24M tied up). _(open 16 days)_
- 🔵 Buy order for Compressed Ytirium IV-Grade in jita hasn't filled at all in 21 days (1.50k tied up). _(open 16 days)_
- 🔵 Buy order for Neurotoxin Control in jita hasn't filled at all in 20 days (8.90M tied up). _(open 15 days)_
- 🔵 Sell order for State Security Token in jita still has 1 left after 10 days (small: under the dust line). _(open 3 days)_
- 🔵 Sell order for Low-grade Crystal Epsilon in amarr still has 1 left after 38 days (repriced 7 d ago: step-down working). _(open 31 days)_
- 🔵 Sell order for 'Cartel' Power Diagnostic System I in amarr still has 7 left after 38 days (repriced 1 d ago: step-down working). _(open 31 days)_
- 🔵 Sell order for Void XL in amarr still has 2,257 left after 31 days (repriced 1 d ago: step-down working). _(open 24 days)_
- 🔵 Sell order for Limited Expanded 'Archiver' Cargo in amarr still has 1 left after 27 days (repriced 1 d ago: step-down working). _(open 20 days)_
- 🔵 Sell order for Caldari Drone Specialization in amarr still has 5 left after 27 days (small: under the dust line). _(open 20 days)_
- 🔵 Sell order for Legion Mjolnir Auto-Targeting Light Missile in amarr still has 128 left after 27 days (repriced 7 d ago: step-down working). _(open 20 days)_
- 🔵 Sell order for Low-grade Nomad Gamma in jita still has 1 left after 10 days (repriced 1 d ago: step-down working). _(open 3 days)_
- 🔵 1 × Cartesian Temporal Coordinator unsold in the jita hangar for 15 days. _(open 7 days)_
- 🔵 41 × Compressed Mercoxit II-Grade unsold in the jita hangar for 21 days. _(open 14 days)_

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

- **Net worth:** 5.13B (+2.64% in 46.8 days) · liquidation 3.28B
- **Where the ISK is:** cash 263.38M · locked in buy orders 564.17M · stock 1.95B · on a courier 2.35B
- **Profit so far (realized):** 131.94M. That's completed sales minus every fee paid. Fees: broker 236.99M, relist 110.38M, sales tax 93.63M, courier 414.00M
- **Location:** jita · import hub amarr · shipments on the way 2
- **What's limiting profit** (near 100% = the bottleneck): order slots 37/113 · ISK in use 95% · your time last plan 23 of 25 min

## 3. Results by strategy
_station = buy and sell in the same hub · import = buy in Jita, ship, sell elsewhere · spec = bets ahead of patches. Realized stays at 0 until items actually sell._

| Strategy | Spent buying | Sold for | Fees | Realized profit |
|---|---|---|---|---|
| import | 4.42B | 1.90B | 629.19M | 191.30M |
| station | 1.67B | 872.15M | 132.18M | -59.37M |

## 4. Strategy experiments
_Separate pretend portfolios trading the same market with the same logins but different settings. Whichever wins for about 2 weeks gets adopted by the main one._

| Experiment | Kind | Net worth | Change | Liquidation | Realized profit | What it tests |
|---|---|---|---|---|---|---|
| main | main | 5.13B | +2.64% | 64% | 131.94M | current settings (drives INSTRUCTIONS.md) |
| control_fresh | regular | 5.17B | +3.32% | 89% | 166.10M | fresh 5B on current settings from 12-03: fair baseline for the fresh probes (main carries the 10-31 legacy lot) |
| start_1b | regular | 1.09B | +8.90% | 86% | 89.04M | 1B starting capital, normal sessions: the likely live start |
| imports_only | bold | 5.07B | +1.42% | 83% | 71.23M | BOLD (clock restarts 12-04: 0 trades to 12-03, see journal): no Jita station bids at all, so cash stays free for full import contracts (main: station -52M, import +173M) |
| start_1b_defer | regular | 1.00B | +0.16% | 99% | 1.55M | flex probe (12-10): 1B start + maint_defer_rate 5M/min: upkeep under 5 M/min waits until after new buys (start_1b spends 27-34% of capped sessions on it) |
| stale_step_20 | regular | 4.99B | -0.25% | 91% | -12.73M | risk probe: stale_step 0.20 (vs 0.10): faster step-down of stale sells frees capital sooner; judged on liq, unsold, realized |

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
| Low-grade Crystal Epsilon (amarr) | 0 | 1 | 12.38M | -36.43M |
| Dread Guristas Rocket Launcher (amarr) | 0 | 0 | 25.40M | -25.40M |
| 'Cartel' Power Diagnostic System I (amarr) | 0 | 0 | 24.27M | -24.27M |
| Typhoon Fleet Issue Capsuleer Elite XX SKIN (amarr) | 0 | 0 | 23.82M | -23.82M |
| Standup M-Set Basic Small Ship Manufacturing Material Efficiency I (amarr) | 0 | 0 | 20.35M | -20.35M |

## 7. Which hub is best
_Market size = ISK spent per day buying from sell orders in that station. Items = how many pass our filters. Profit/day = expected daily profit from the best 30. Station = trading inside that hub; Import = buying in Jita and selling there._

| Hub | Market size/day | Station items | Station profit/day | Import items | Import profit/day |
|---|---|---|---|---|---|
| jita | 5.64T | 801 | 369.31M | - | - |
| amarr | 625.82B | 121 | 126.37M | 102 | 460.48M |
| dodixie | 190.88B | 12 | 22.39M | 97 | 287.60M |
| rens | 31.73B | 0 | - | 21 | 187.25M |
| hek | 79.55B | 1 | 2.12M | 45 | 190.25M |

## 8. Best items to trade inside Jita
_Buy at the highest buy price + 1 tick, sell at the lowest sell price − 1 tick. Margin is after all fees. On top = how much of the time between your logins our order would stay the best price before a rival undercuts it (sell side / buy side). Limited by = which resource it eats most: order slots, ISK, or your time._

| Item | Buy → sell price | Margin | Sold per day | On top (sell/buy) | Profit/day | Limited by |
|---|---|---|---|---|---|---|
| Imperial Navy Mega Pulse Laser | 92.66M → 172.40M | 75.5% | 0.3 | 37% / 35% | 18.30M | time |
| Arabellata SW-900-I | 4.44M → 6.35M | 34.6% | 14.5 | 33% / 31% | 21.78M | ISK |
| Centum C-Type Thermal Energized Membrane | 19.86M → 34.36M | 63.1% | 1.1 | 32% / 32% | 13.27M | time |
| Entosis Link II | 121.20M → 157.00M | 21.7% | 0.5 | 39% / 59% | 11.67M | time |
| Wightstorm Sunyata Booster IV | 21.13M → 33.28M | 48.3% | 1.4 | 32% / 31% | 14.46M | ISK |
| 'Full Duplex' Ballistic Control System | 45.43M → 59.75M | 23.6% | 1.2 | 34% / 34% | 12.45M | time |
| Shadow Serpentis 10MN Afterburner | 17.94M → 37.03M | 94.8% | 0.7 | 35% / 33% | 12.39M | time |
| Compressed Eifyrium | 1.81k → 3.17k | 64.9% | 10499.9 | 34% / 35% | 12.21M | time |
| Medium Republic Fleet Synchronizer | 168.30M → 273.10M | 52.9% | 0.1 | 36% / 46% | 11.69M | time |
| Small Low Friction Nozzle Joints II | 3.50M → 4.98M | 33.9% | 10.5 | 31% / 32% | 12.14M | time |
| XL Cruise Missile Launcher II | 193.60M → 249.50M | 21.1% | 0.3 | 31% / 33% | 11.92M | time |
| Shadow Serpentis Heavy Neutron Blaster | 25.02M → 35.08M | 31.9% | 1.4 | 38% / 47% | 10.99M | time |

## 9. Best items to import Jita → Amarr
_Buy from Jita sellers, ship by courier, sell just under the cheapest seller there. Margin is after shipping and fees. m³ = cargo volume per unit._

| Item | Jita price → sell price | m³ | Margin | Sold per day | On top | Profit/day | Limited by |
|---|---|---|---|---|---|---|---|
| Ice Mining Laser II | 1.69M → 2.39M | 5.0 | 29.8% | 40.2 | 32% | 20.08M | ISK |
| Limited Expanded 'Archiver' Cargo | 24.74M → 48.13M | 5.0 | 80.5% | 0.8 | 41% | 15.38M | time |
| Republic Fleet Gyrostabilizer | 69.42M → 96.09M | 5.0 | 27.1% | 2.2 | 33% | 40.90M | ISK |
| Large Vorton Projector II | 646.90M → 893.10M | 50.0 | 26.7% | 0.5 | 71% | 88.45M | ISK |
| Crystalline Carbonide Armor Plate | 7.37k → 11.98k | 1.0 | 39.6% | 5215.4 | 36% | 15.12M | time |
| Republic Fleet Mining Survey Chipset | 49.93M → 68.61M | 5.0 | 26.1% | 0.9 | 33% | 12.13M | time |
| Large Industrial Core II | 62.90M → 85.98M | 3,500.0 | 23.9% | 0.7 | 35% | 9.95M | time |
| Improved Cloaking Device II | 3.10M → 3.97M | 100.0 | 17.3% | 24.2 | 33% | 12.81M | ISK |
| Drake Navy Issue | 137.50M → 186.30M | 15,000.0 | 16.8% | 1.3 | 34% | 30.18M | ISK |
| Medium Warhead Rigor Catalyst II | 16.98M → 22.72M | 10.0 | 22.7% | 2.5 | 34% | 9.37M | time |
| 'Interruptive' Warp Disruptor | 28.90M → 44.62M | 5.0 | 42.3% | 0.7 | 71% | 8.29M | time |
| Inherent Implants 'Yeti' Ice Harvesting IH-1005 | 144.00M → 180.40M | 1.0 | 14.6% | 0.8 | 33% | 15.61M | ISK |

## 10. Cornering watchlist (read-only, nothing is traded)
_Items where buying out the cheapest few sell orders and relisting higher would pay on paper. We only watch them, to learn whether such prices hold or get undercut._

| Hub | Item | Cheapest now | Buy out | Cost | Relist at | Paper profit | Return | Days to sell | Rival updates/day |
|---|---|---|---|---|---|---|---|---|---|
| jita | Zainou 'Gypsy' Long Range Targeting LT-803 | 18.37M | 3 orders / 22 units | 404.15M | 27.51M | 171.57M | 42% | 3.8 | 0.9 |
| jita | Inherent Implants 'Squire' Capacitor Systems Operation EO-602 | 6.47M | 5 orders / 58 units | 375.19M | 9.70M | 160.15M | 43% | 7.3 | 2.4 |
| jita | Medium Drone Durability Enhancer II | 11.30M | 5 orders / 35 units | 401.06M | 16.82M | 158.94M | 40% | 6.3 | 1.8 |
| jita | Dual Heavy Pulse Laser II | 3.50M | 4 orders / 102 units | 366.34M | 5.37M | 154.69M | 42% | 3.8 | 2.6 |
| jita | Crucifier Navy Issue | 9.99M | 4 orders / 37 units | 369.88M | 14.67M | 146.45M | 40% | 9.0 | 2.7 |
| jita | Abyssal Ore Processing | 24.75M | 1 orders / 15 units | 371.25M | 36.13M | 144.28M | 39% | 1.6 | 1.5 |
| jita | Advanced Armor Layering | 15.82M | 4 orders / 19 units | 320.18M | 24.14M | 116.12M | 36% | 4.1 | 2.4 |
| jita | Medium Egress Port Maximizer II | 4.42M | 11 orders / 59 units | 267.41M | 6.64M | 105.20M | 39% | 7.2 | 2.0 |
| jita | Large Energy Burst Aerator II | 6.90M | 7 orders / 38 units | 264.45M | 10.14M | 102.09M | 39% | 3.2 | 0.3 |
| jita | Capital Artillery Specialization | 36.00M | 2 orders / 9 units | 325.99M | 49.98M | 101.90M | 31% | 8.5 | 0.6 |

## 11. Data health
_Is the market data flowing? Orders = orders seen in the station · Hours today = hours of data collected since 00:00 UTC · Trades seen = trades inferred since the last snapshot. Any note means something went wrong._

| Hub | Orders | Hours today | Trades seen | Note |
|---|---|---|---|---|
| jita | 382,395 | 14.3 | 989 |  |
| amarr | 131,113 | 14.3 | 151 |  |
| dodixie | 71,899 | 14.3 | 66 |  |
| rens | 33,762 | 14.3 | 19 |  |
| hek | 42,944 | 14.3 | 38 |  |

_This run took 59 s (market data 28 s, stats and character 9 s, experiments 21 s, main portfolio 1 s, cornering scan 0 s, ESI back-off 0 s; 1,453 ESI calls). A slow run usually means ESI rate limits (back-off) or a first-time lookup of many item types._
