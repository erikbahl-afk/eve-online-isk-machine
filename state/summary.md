# Summary · Mon 14 Dec 00:00 PST

Updated every ~2 hours. **Your real character** is the first section; everything after it is the **practice trader** (pretend ISK, real market data). Each section starts with a line on how to read it.

## ⚠ Alerts
_Automatic red flags from this run. The daily analysis must deal with each one: fix it, or explain why it's fine._


- 🟠 Liquidation value is 64% of net worth (3.28B of 5.13B): much of the stock couldn't be sold quickly without a big loss. _(open 38 days)_
- 🟠 Typhoon Fleet Issue Capsuleer Elite XX SKIN is 8.6% of net worth (440.10M). _(open 38 days)_
- 🟠 Sell order for Shrapnel Bomb in amarr still has 28 left after 27 days. _(open 20 days)_
- 🔵 10,000 unallocated SP on the trading character. _(open 11 days)_
- 🔵 Buy order for Compressed Gneiss III-Grade in jita hasn't filled at all in 38 days (2.33k tied up). _(open 33 days)_
- 🔵 Buy order for Compressed Dark Glitter in jita hasn't filled at all in 35 days (2.25M tied up). _(open 30 days)_
- 🔵 Buy order for Compressed Fullerite-C540 in jita hasn't filled at all in 27 days (11.22M tied up). _(open 22 days)_
- 🔵 Buy order for Compressed Glistening Zeolites in jita hasn't filled at all in 21 days (4.24M tied up). _(open 16 days)_
- 🔵 Buy order for Compressed Ytirium IV-Grade in jita hasn't filled at all in 21 days (1.50k tied up). _(open 16 days)_
- 🔵 Buy order for Neurotoxin Control in jita hasn't filled at all in 20 days (8.90M tied up). _(open 15 days)_
- 🔵 Sell order for State Security Token in jita still has 1 left after 10 days (small: under the dust line). _(open 3 days)_
- 🔵 Sell order for Low-grade Crystal Epsilon in amarr still has 1 left after 38 days (repriced 6 d ago: step-down working). _(open 30 days)_
- 🔵 Sell order for 'Cartel' Power Diagnostic System I in amarr still has 7 left after 38 days (repriced 0 d ago: step-down working). _(open 30 days)_
- 🔵 Sell order for Void XL in amarr still has 2,257 left after 30 days (repriced 0 d ago: step-down working). _(open 23 days)_
- 🔵 Sell order for Limited Expanded 'Archiver' Cargo in amarr still has 1 left after 27 days (repriced 0 d ago: step-down working). _(open 20 days)_
- 🔵 Sell order for Caldari Drone Specialization in amarr still has 5 left after 27 days (small: under the dust line). _(open 20 days)_
- 🔵 Sell order for Legion Mjolnir Auto-Targeting Light Missile in amarr still has 128 left after 27 days (repriced 6 d ago: step-down working). _(open 20 days)_
- 🔵 Sell order for Low-grade Nomad Gamma in jita still has 1 left after 10 days (repriced 0 d ago: step-down working). _(open 3 days)_
- 🔵 1 × Cartesian Temporal Coordinator unsold in the jita hangar for 15 days. _(open 6 days)_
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

- **Net worth:** 5.13B (+2.64% in 46.6 days) · liquidation 3.28B
- **Where the ISK is:** cash 263.38M · locked in buy orders 648.99M · stock 1.87B · on a courier 2.35B
- **Profit so far (realized):** 131.94M. That's completed sales minus every fee paid. Fees: broker 236.99M, relist 110.38M, sales tax 93.63M, courier 414.00M
- **Location:** jita · import hub amarr · shipments on the way 2
- **What's limiting profit** (near 100% = the bottleneck): order slots 39/113 · ISK in use 95% · your time last plan 23 of 25 min

## 3. Results by strategy
_station = buy and sell in the same hub · import = buy in Jita, ship, sell elsewhere · spec = bets ahead of patches. Realized stays at 0 until items actually sell._

| Strategy | Spent buying | Sold for | Fees | Realized profit |
|---|---|---|---|---|
| import | 4.42B | 1.90B | 629.19M | 191.30M |
| station | 1.59B | 872.15M | 132.18M | -59.37M |

## 4. Strategy experiments
_Separate pretend portfolios trading the same market with the same logins but different settings. Whichever wins for about 2 weeks gets adopted by the main one._

| Experiment | Kind | Net worth | Change | Liquidation | Realized profit | What it tests |
|---|---|---|---|---|---|---|
| main | main | 5.13B | +2.64% | 64% | 131.94M | current settings (drives INSTRUCTIONS.md) |
| control_fresh | regular | 5.17B | +3.31% | 91% | 165.25M | fresh 5B on current settings from 12-03: fair baseline for the fresh probes (main carries the 10-31 legacy lot) |
| start_1b | regular | 1.09B | +8.82% | 85% | 88.21M | 1B starting capital, normal sessions: the likely live start |
| imports_only | bold | 5.07B | +1.42% | 82% | 71.19M | BOLD (clock restarts 12-04: 0 trades to 12-03, see journal): no Jita station bids at all, so cash stays free for full import contracts (main: station -52M, import +173M) |
| start_1b_defer | regular | 986.17M | -1.38% | 99% | -13.83M | flex probe (12-10): 1B start + maint_defer_rate 5M/min: upkeep under 5 M/min waits until after new buys (start_1b spends 27-34% of capped sessions on it) |
| stale_step_20 | regular | 4.99B | -0.27% | 92% | -13.58M | risk probe: stale_step 0.20 (vs 0.10): faster step-down of stale sells frees capital sooner; judged on liq, unsold, realized |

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
| jita | 5.66T | 817 | 379.77M | - | - |
| amarr | 626.73B | 120 | 121.93M | 98 | 451.97M |
| dodixie | 190.25B | 14 | 20.88M | 96 | 232.51M |
| rens | 32.06B | 1 | 1.12M | 22 | 135.54M |
| hek | 78.97B | 3 | 6.28M | 44 | 238.28M |

## 8. Best items to trade inside Jita
_Buy at the highest buy price + 1 tick, sell at the lowest sell price − 1 tick. Margin is after all fees. On top = how much of the time between your logins our order would stay the best price before a rival undercuts it (sell side / buy side). Limited by = which resource it eats most: order slots, ISK, or your time._

| Item | Buy → sell price | Margin | Sold per day | On top (sell/buy) | Profit/day | Limited by |
|---|---|---|---|---|---|---|
| Wightstorm Rapture Booster IV | 21.22M → 31.98M | 41.9% | 2.3 | 31% / 31% | 20.12M | time |
| Wightstorm Sunyata Booster IV | 21.00M → 35.39M | 58.8% | 1.8 | 32% / 31% | 22.50M | ISK |
| Imperial Navy Mega Pulse Laser | 92.63M → 172.40M | 75.5% | 0.3 | 37% / 35% | 18.33M | time |
| Arabellata SW-900-I | 4.42M → 6.34M | 34.7% | 9.4 | 33% / 31% | 14.16M | time |
| Dragonfly II | 7.78M → 11.67M | 41.1% | 4.4 | 36% / 33% | 13.71M | time |
| 'Full Duplex' Ballistic Control System | 45.38M → 59.77M | 23.8% | 1.2 | 34% / 34% | 13.07M | time |
| Medium Republic Fleet Synchronizer | 168.30M → 273.40M | 53.0% | 0.1 | 36% / 45% | 12.09M | time |
| Entosis Link II | 121.10M → 157.20M | 22.0% | 0.4 | 39% / 62% | 11.27M | time |
| Shadow Serpentis 10MN Afterburner | 17.78M → 37.15M | 97.3% | 0.7 | 35% / 33% | 12.61M | time |
| Navy Scan Rangefinding Array | 60.04M → 94.05M | 47.5% | 0.5 | 33% / 32% | 12.63M | time |
| Core A-Type Large Armor Repairer | 230.10M → 297.00M | 21.3% | 0.3 | 34% / 37% | 12.22M | time |
| Scorch M | 65.90k → 125.40k | 79.5% | 231.1 | 37% / 31% | 11.98M | time |

## 9. Best items to import Jita → Amarr
_Buy from Jita sellers, ship by courier, sell just under the cheapest seller there. Margin is after shipping and fees. m³ = cargo volume per unit._

| Item | Jita price → sell price | m³ | Margin | Sold per day | On top | Profit/day | Limited by |
|---|---|---|---|---|---|---|---|
| Ice Mining Laser II | 1.68M → 2.40M | 5.0 | 31.2% | 41.0 | 32% | 21.27M | ISK |
| Republic Fleet Gyrostabilizer | 69.60M → 98.59M | 5.0 | 30.1% | 2.3 | 33% | 47.68M | ISK |
| Limited Expanded 'Archiver' Cargo | 24.75M → 48.13M | 5.0 | 80.4% | 0.8 | 41% | 15.81M | time |
| Large Vorton Projector II | 647.80M → 893.10M | 50.0 | 26.5% | 0.6 | 75% | 97.57M | ISK |
| Crystalline Carbonide Armor Plate | 7.37k → 11.91k | 1.0 | 38.7% | 5085.7 | 36% | 14.39M | time |
| Republic Fleet Mining Survey Chipset | 50.00M → 68.64M | 5.0 | 26.0% | 1.0 | 33% | 12.57M | time |
| Medium Warhead Rigor Catalyst II | 16.96M → 22.73M | 10.0 | 22.9% | 2.5 | 34% | 9.69M | time |
| Drake Navy Issue | 137.50M → 186.30M | 15,000.0 | 16.8% | 1.4 | 34% | 31.28M | ISK |
| 'Interruptive' Warp Disruptor | 28.90M → 44.62M | 5.0 | 42.3% | 0.7 | 70% | 8.52M | time |
| Inherent Implants 'Yeti' Ice Harvesting IH-1005 | 144.60M → 180.70M | 1.0 | 14.3% | 0.8 | 33% | 15.35M | ISK |
| Medium Low Friction Nozzle Joints II | 12.50M → 15.60M | 10.0 | 14.1% | 6.8 | 31% | 11.78M | ISK |
| Endurance | 16.76M → 22.84M | 2,500.0 | 13.2% | 16.8 | 31% | 36.35M | ISK |

## 10. Cornering watchlist (read-only, nothing is traded)
_Items where buying out the cheapest few sell orders and relisting higher would pay on paper. We only watch them, to learn whether such prices hold or get undercut._

| Hub | Item | Cheapest now | Buy out | Cost | Relist at | Paper profit | Return | Days to sell | Rival updates/day |
|---|---|---|---|---|---|---|---|---|---|
| jita | Scythe Fleet Issue Arkombine Arisen SKIN | 35.00M | 7 orders / 9 units | 399.53M | 68.43M | 186.32M | 47% | 9.7 | 2.8 |
| jita | Inherent Implants 'Squire' Capacitor Systems Operation EO-602 | 6.47M | 5 orders / 60 units | 388.12M | 9.70M | 165.68M | 43% | 7.4 | 2.5 |
| jita | Medium Drone Durability Enhancer II | 11.30M | 5 orders / 35 units | 401.06M | 16.82M | 158.94M | 40% | 6.1 | 1.9 |
| dodixie | Mjolnir Auto-Targeting Heavy Missile I | 172.00 | 3 orders / 192,500 units | 38.15M | 1.05k | 155.04M | 406% | 1.8 | 2.4 |
| jita | Abyssal Ore Processing | 24.75M | 1 orders / 16 units | 396.00M | 36.12M | 153.75M | 39% | 1.7 | 1.6 |
| jita | Advanced Armor Layering | 15.82M | 4 orders / 24 units | 399.28M | 24.18M | 152.75M | 38% | 5.5 | 2.5 |
| jita | Dual Heavy Pulse Laser II | 3.59M | 4 orders / 100 units | 359.44M | 5.37M | 151.39M | 42% | 3.6 | 2.5 |
| amarr | Copasetic Compact Shield Boost Amplifier | 984.70k | 4 orders / 269 units | 265.24M | 1.56M | 134.46M | 51% | 8.7 | 1.3 |
| jita | Medium Particle Dispersion Projector II | 11.93M | 7 orders / 31 units | 408.49M | 17.91M | 119.65M | 29% | 2.2 | 1.7 |
| jita | Arch Angel Fusion XL | 2.50k | 9 orders / 104,853 units | 312.54M | 4.32k | 118.44M | 38% | 8.6 | 1.3 |

## 11. Data health
_Is the market data flowing? Orders = orders seen in the station · Hours today = hours of data collected since 00:00 UTC · Trades seen = trades inferred since the last snapshot. Any note means something went wrong._

| Hub | Orders | Hours today | Trades seen | Note |
|---|---|---|---|---|
| jita | 380,900 | 8.3 | 6,927 |  |
| amarr | 131,003 | 8.3 | 1,778 |  |
| dodixie | 71,897 | 8.3 | 842 |  |
| rens | 33,745 | 8.3 | 290 |  |
| hek | 42,950 | 8.3 | 418 |  |

_This run took 85 s (market data 47 s, stats and character 7 s, experiments 27 s, main portfolio 3 s, cornering scan 0 s, ESI back-off 2 s; 1,506 ESI calls). A slow run usually means ESI rate limits (back-off) or a first-time lookup of many item types._
