# Summary · Mon 14 Dec 08:23 PST

Updated every ~2 hours. **Your real character** is the first section; everything after it is the **practice trader** (pretend ISK, real market data). Each section starts with a line on how to read it.

## ⚠ Alerts
_Automatic red flags from this run. The daily analysis must deal with each one: fix it, or explain why it's fine._


- 🟠 Liquidation value is 64% of net worth (3.27B of 5.13B): much of the stock couldn't be sold quickly without a big loss. _(open 39 days)_
- 🟠 Typhoon Fleet Issue Capsuleer Elite XX SKIN is 8.6% of net worth (440.10M). _(open 39 days)_
- 🟠 Sell order for Shrapnel Bomb in amarr still has 28 left after 27 days. _(open 20 days)_
- 🔵 10,000 unallocated SP on the trading character. _(open 12 days)_
- 🔵 Buy order for Compressed Gneiss III-Grade in jita hasn't filled at all in 39 days (2.33k tied up). _(open 33 days)_
- 🔵 Buy order for Compressed Dark Glitter in jita hasn't filled at all in 36 days (2.25M tied up). _(open 31 days)_
- 🔵 Buy order for Compressed Fullerite-C540 in jita hasn't filled at all in 27 days (11.22M tied up). _(open 22 days)_
- 🔵 Buy order for Compressed Glistening Zeolites in jita hasn't filled at all in 21 days (4.24M tied up). _(open 16 days)_
- 🔵 Buy order for Compressed Ytirium IV-Grade in jita hasn't filled at all in 21 days (1.50k tied up). _(open 16 days)_
- 🔵 Buy order for Neurotoxin Control in jita hasn't filled at all in 20 days (8.90M tied up). _(open 15 days)_
- 🔵 Sell order for State Security Token in jita still has 1 left after 10 days (small: under the dust line). _(open 3 days)_
- 🔵 Sell order for Low-grade Crystal Epsilon in amarr still has 1 left after 39 days (repriced 7 d ago: step-down working). _(open 31 days)_
- 🔵 Sell order for 'Cartel' Power Diagnostic System I in amarr still has 7 left after 39 days (repriced 1 d ago: step-down working). _(open 31 days)_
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

- **Net worth:** 5.13B (+2.64% in 46.9 days) · liquidation 3.27B
- **Where the ISK is:** cash 263.38M · locked in buy orders 546.16M · stock 1.97B · on a courier 2.35B
- **Profit so far (realized):** 131.94M. That's completed sales minus every fee paid. Fees: broker 236.99M, relist 110.38M, sales tax 93.63M, courier 414.00M
- **Location:** jita · import hub amarr · shipments on the way 2
- **What's limiting profit** (near 100% = the bottleneck): order slots 37/113 · ISK in use 95% · your time last plan 22 of 25 min

## 3. Results by strategy
_station = buy and sell in the same hub · import = buy in Jita, ship, sell elsewhere · spec = bets ahead of patches. Realized stays at 0 until items actually sell._

| Strategy | Spent buying | Sold for | Fees | Realized profit |
|---|---|---|---|---|
| import | 4.42B | 1.90B | 629.19M | 191.30M |
| station | 1.69B | 872.15M | 132.18M | -59.37M |

## 4. Strategy experiments
_Separate pretend portfolios trading the same market with the same logins but different settings. Whichever wins for about 2 weeks gets adopted by the main one._

| Experiment | Kind | Net worth | Change | Liquidation | Realized profit | What it tests |
|---|---|---|---|---|---|---|
| main | main | 5.13B | +2.64% | 64% | 131.94M | current settings (drives INSTRUCTIONS.md) |
| control_fresh | regular | 5.17B | +3.36% | 89% | 167.89M | fresh 5B on current settings from 12-03: fair baseline for the fresh probes (main carries the 10-31 legacy lot) |
| start_1b | regular | 1.09B | +9.13% | 86% | 91.35M | 1B starting capital, normal sessions: the likely live start |
| imports_only | bold | 5.07B | +1.43% | 82% | 71.28M | BOLD (clock restarts 12-04: 0 trades to 12-03, see journal): no Jita station bids at all, so cash stays free for full import contracts (main: station -52M, import +173M) |
| start_1b_defer | regular | 1.01B | +0.56% | 99% | 5.57M | flex probe (12-10): 1B start + maint_defer_rate 5M/min: upkeep under 5 M/min waits until after new buys (start_1b spends 27-34% of capped sessions on it) |
| stale_step_20 | regular | 4.99B | -0.22% | 90% | -10.94M | risk probe: stale_step 0.20 (vs 0.10): faster step-down of stale sells frees capital sooner; judged on liq, unsold, realized |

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
| jita | 5.66T | 810 | 376.30M | - | - |
| amarr | 628.71B | 125 | 125.16M | 92 | 380.66M |
| dodixie | 191.07B | 12 | 24.07M | 101 | 284.47M |
| rens | 31.77B | 1 | 1.38M | 21 | 180.46M |
| hek | 79.80B | 1 | 2.09M | 47 | 240.02M |

## 8. Best items to trade inside Jita
_Buy at the highest buy price + 1 tick, sell at the lowest sell price − 1 tick. Margin is after all fees. On top = how much of the time between your logins our order would stay the best price before a rival undercuts it (sell side / buy side). Limited by = which resource it eats most: order slots, ISK, or your time._

| Item | Buy → sell price | Margin | Sold per day | On top (sell/buy) | Profit/day | Limited by |
|---|---|---|---|---|---|---|
| Imperial Navy Mega Pulse Laser | 92.69M → 172.40M | 75.4% | 0.3 | 37% / 35% | 18.30M | time |
| Arabellata SW-900-I | 4.54M → 6.35M | 31.7% | 14.3 | 33% / 31% | 20.08M | ISK |
| Centum C-Type Thermal Energized Membrane | 19.87M → 34.92M | 65.7% | 1.1 | 32% / 32% | 13.81M | time |
| Dragonfly II | 7.81M → 11.66M | 40.6% | 4.1 | 36% / 33% | 12.71M | time |
| Republic Mobility Booster III | 36.07M → 46.91M | 22.2% | 1.6 | 33% / 35% | 12.68M | time |
| Compressed Kernite IV-Grade | 191.40 → 275.40 | 35.4% | 190114.1 | 34% / 35% | 12.61M | time |
| Caldari Navy Commodore Insignia II | 60.16k → 87.99k | 37.6% | 563.8 | 32% / 32% | 12.51M | time |
| Wightstorm Rapture Booster IV | 21.50M → 27.41M | 19.8% | 3.1 | 31% / 31% | 12.53M | time |
| 'Full Duplex' Ballistic Control System | 45.45M → 59.75M | 23.6% | 1.2 | 34% / 34% | 12.25M | time |
| Shadow Serpentis Heavy Neutron Blaster | 25.01M → 35.08M | 31.9% | 1.5 | 38% / 47% | 11.46M | time |
| Wightstorm Sunyata Booster IV | 21.13M → 32.77M | 46.0% | 1.4 | 32% / 31% | 13.67M | ISK |
| Medium Republic Fleet Synchronizer | 168.40M → 272.90M | 52.7% | 0.1 | 36% / 45% | 11.33M | time |

## 9. Best items to import Jita → Amarr
_Buy from Jita sellers, ship by courier, sell just under the cheapest seller there. Margin is after shipping and fees. m³ = cargo volume per unit._

| Item | Jita price → sell price | m³ | Margin | Sold per day | On top | Profit/day | Limited by |
|---|---|---|---|---|---|---|---|
| Ice Mining Laser II | 1.70M → 2.39M | 5.0 | 29.2% | 39.7 | 32% | 19.45M | ISK |
| Republic Fleet Gyrostabilizer | 69.39M → 95.91M | 5.0 | 26.9% | 2.2 | 32% | 39.94M | ISK |
| Limited Expanded 'Archiver' Cargo | 24.73M → 48.12M | 5.0 | 80.5% | 0.8 | 41% | 15.07M | time |
| Crystalline Carbonide Armor Plate | 7.37k → 11.97k | 1.0 | 39.5% | 5137.1 | 36% | 14.85M | time |
| Large Industrial Core II | 60.40M → 84.89M | 3,500.0 | 27.3% | 0.7 | 35% | 10.78M | time |
| Improved Cloaking Device II | 3.10M → 3.97M | 100.0 | 17.5% | 24.2 | 33% | 12.91M | ISK |
| Drake Navy Issue | 137.70M → 186.30M | 15,000.0 | 16.7% | 1.3 | 34% | 29.50M | ISK |
| Medium Warhead Rigor Catalyst II | 16.98M → 22.71M | 10.0 | 22.6% | 2.4 | 34% | 9.22M | time |
| Republic Fleet Mining Survey Chipset | 49.73M → 64.89M | 5.0 | 19.5% | 0.9 | 33% | 8.87M | time |
| Caldari Navy Mjolnir Heavy Missile | 1.30k → 1.69k | 0.0 | 18.7% | 51257.6 | 37% | 12.29M | ISK |
| 'Interruptive' Warp Disruptor | 28.89M → 44.61M | 5.0 | 42.3% | 0.6 | 67% | 7.72M | time |
| Inherent Implants 'Yeti' Ice Harvesting IH-1005 | 143.50M → 180.00M | 1.0 | 14.7% | 0.8 | 33% | 15.71M | ISK |

## 10. Cornering watchlist (read-only, nothing is traded)
_Items where buying out the cheapest few sell orders and relisting higher would pay on paper. We only watch them, to learn whether such prices hold or get undercut._

| Hub | Item | Cheapest now | Buy out | Cost | Relist at | Paper profit | Return | Days to sell | Rival updates/day |
|---|---|---|---|---|---|---|---|---|---|
| jita | Cryo-Convergence - Unlimited | 120.00M | 1 orders / 2 units | 240.00M | 262.60M | 259.60M | 108% | 4.1 | 0.7 |
| jita | Zainou 'Gypsy' Long Range Targeting LT-803 | 18.37M | 3 orders / 22 units | 404.15M | 27.51M | 171.57M | 42% | 3.8 | 0.9 |
| jita | Inherent Implants 'Squire' Capacitor Systems Operation EO-602 | 6.47M | 5 orders / 58 units | 375.19M | 9.70M | 160.15M | 43% | 7.4 | 2.4 |
| jita | Medium Drone Durability Enhancer II | 11.30M | 5 orders / 35 units | 401.06M | 16.82M | 158.94M | 40% | 6.4 | 1.8 |
| jita | Abyssal Ore Processing | 24.75M | 1 orders / 15 units | 371.25M | 36.13M | 144.28M | 39% | 1.7 | 1.5 |
| dodixie | Mjolnir Auto-Targeting Heavy Missile I | 172.00 | 3 orders / 190,500 units | 37.80M | 980.00 | 139.79M | 370% | 1.8 | 2.2 |
| jita | Large Energy Burst Aerator II | 6.90M | 8 orders / 41 units | 285.12M | 10.14M | 110.35M | 39% | 3.5 | 0.6 |
| jita | Advanced Armor Layering | 15.82M | 4 orders / 18 units | 304.36M | 24.13M | 108.81M | 36% | 3.8 | 2.4 |
| jita | Capital Artillery Specialization | 36.00M | 2 orders / 9 units | 325.99M | 49.98M | 101.90M | 31% | 8.6 | 0.6 |
| jita | Nyx Aurora Universalis SKIN | 75.00M | 2 orders / 2 units | 185.00M | 149.90M | 100.18M | 54% | 7.0 | 2.4 |

## 11. Data health
_Is the market data flowing? Orders = orders seen in the station · Hours today = hours of data collected since 00:00 UTC · Trades seen = trades inferred since the last snapshot. Any note means something went wrong._

| Hub | Orders | Hours today | Trades seen | Note |
|---|---|---|---|---|
| jita | 382,873 | 16.6 | 2,774 |  |
| amarr | 131,608 | 16.6 | 729 |  |
| dodixie | 72,241 | 16.6 | 262 |  |
| rens | 33,797 | 16.6 | 88 |  |
| hek | 43,033 | 16.6 | 179 |  |

_This run took 46 s (market data 16 s, stats and character 6 s, experiments 22 s, main portfolio 3 s, cornering scan 0 s, ESI back-off 0 s; 1,462 ESI calls). A slow run usually means ESI rate limits (back-off) or a first-time lookup of many item types._
