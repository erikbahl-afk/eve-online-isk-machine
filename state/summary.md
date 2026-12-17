# Summary · Thu 17 Dec 15:38 PST

Updated every ~2 hours. **Your real character** is the first section; everything after it is the **practice trader** (pretend ISK, real market data). Each section starts with a line on how to read it.

## ⚠ Alerts
_Automatic red flags from this run. The daily analysis must deal with each one: fix it, or explain why it's fine._


- 🟠 Liquidation value is 61% of net worth (3.12B of 5.08B): much of the stock couldn't be sold quickly without a big loss. _(open 42 days)_
- 🟠 Golem Exoplanets Hunter SKIN is 8.1% of net worth (409.06M). _(open 3 days)_
- 🟠 Black Market 'Valdimar' Drone Navigation DN-701 is 8.0% of net worth (408.16M). _(open 2 days)_
- 🟠 Typhoon Fleet Issue Capsuleer Elite XX SKIN is 8.7% of net worth (440.10M). _(open 42 days)_
- 🟠 Sell order for Shrapnel Bomb in amarr still has 22 left after 30 days. _(open 23 days)_
- 🔵 10,000 unallocated SP on the trading character. _(open 15 days)_
- 🔵 Sell order for State Security Token in jita still has 1 left after 13 days (small: under the dust line). _(open 6 days)_
- 🔵 Sell order for 'Cartel' Power Diagnostic System I in amarr still has 7 left after 42 days (repriced 1 d ago: step-down working). _(open 34 days)_
- 🔵 Sell order for Limited Expanded 'Archiver' Cargo in amarr still has 1 left after 30 days (repriced 1 d ago: step-down working). _(open 23 days)_
- 🔵 Sell order for Caldari Drone Specialization in amarr still has 5 left after 30 days (repriced 2 d ago: step-down working). _(open 23 days)_
- 🔵 Sell order for Legion Mjolnir Auto-Targeting Light Missile in amarr still has 128 left after 30 days (small: under the dust line). _(open 23 days)_
- 🔵 1 × Cartesian Temporal Coordinator unsold in the jita hangar for 19 days. _(open 10 days)_
- 🔵 629 × Compressed Brimful Bitumens unsold in the jita hangar for 8 days. _(open 1 days)_
- 🔵 5 × Compressed Veldspar IV-Grade unsold in the jita hangar for 10 days. _(open 3 days)_
- 🔵 41 × Compressed Mercoxit II-Grade unsold in the jita hangar for 24 days. _(open 17 days)_
- 🔵 1 × Compressed Mordunium IV-Grade unsold in the jita hangar for 10 days. _(open 3 days)_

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

- **Net worth:** 5.08B (+1.51% in 50.2 days) · liquidation 3.12B
- **Where the ISK is:** cash 524.66M · locked in buy orders 496.30M · stock 3.55B · on a courier 505.60M
- **Profit so far (realized):** 75.67M. That's completed sales minus every fee paid. Fees: broker 274.12M, relist 119.77M, sales tax 135.55M, courier 483.00M
- **Location:** jita · import hub amarr · shipments on the way 1
- **What's limiting profit** (near 100% = the bottleneck): order slots 43/113 · ISK in use 90% · your time last plan 24 of 25 min

## 3. Results by strategy
_station = buy and sell in the same hub · import = buy in Jita, ship, sell elsewhere · spec = bets ahead of patches. Realized stays at 0 until items actually sell._

| Strategy | Spent buying | Sold for | Fees | Realized profit |
|---|---|---|---|---|
| import | 4.86B | 2.51B | 720.36M | 156.04M |
| station | 2.13B | 1.51B | 156.54M | -80.37M |

## 4. Strategy experiments
_Separate pretend portfolios trading the same market with the same logins but different settings. Whichever wins for about 2 weeks gets adopted by the main one._

| Experiment | Kind | Net worth | Change | Liquidation | Realized profit | What it tests |
|---|---|---|---|---|---|---|
| main | main | 5.08B | +1.51% | 61% | 75.67M | current settings (drives INSTRUCTIONS.md) |
| control_fresh | regular | 5.23B | +4.62% | 84% | 231.20M | fresh 5B on current settings from 12-03: fair baseline for the fresh probes (main carries the 10-31 legacy lot) |
| start_1b | regular | 1.11B | +11.19% | 86% | 111.89M | 1B starting capital, normal sessions: the likely live start |
| imports_only | bold | 5.15B | +3.10% | 79% | 154.97M | BOLD (clock restarts 12-04: 0 trades to 12-03, see journal): no Jita station bids at all, so cash stays free for full import contracts (main: station -52M, import +173M) |
| start_1b_defer | regular | 1.02B | +2.10% | 100% | 20.96M | flex probe (12-10): 1B start + maint_defer_rate 5M/min: upkeep under 5 M/min waits until after new buys (start_1b spends 27-34% of capped sessions on it) |
| stale_step_20 | regular | 5.19B | +3.85% | 85% | 192.51M | risk probe: stale_step 0.20 (vs 0.10): faster step-down of stale sells frees capital sooner; judged on liq, unsold, realized |
| min_history_30 | regular | 4.98B | -0.47% | 89% | -23.37M | audit probe (12-14): pick_min_history_days 30: no new buys in items with <30 d of official history (main holds 0.96B = 19% NW in 6-day-old Wightstorm/Cryo items); judged vs control_fresh on realized, liq, worst position |

## 5. Recent simulated logins
_When the practice 'you' logged in, which hubs it visited, and how much of the checklist it got through. Partial = the session was cut short on purpose, to test that._

| When (PT) | Hubs | Steps done / planned | Minutes | Cut short |
|---|---|---|---|---|
| Fri 04 Dec 07:08 | jita → amarr | 40 / 40 | 25 |  |
| Sun 06 Dec 22:06 | amarr → jita | 38 / 38 | 25 |  |
| Mon 07 Dec 19:05 | jita | 23 / 23 | 14 | yes |
| Fri 11 Dec 06:24 | jita → amarr | 30 / 30 | 24 |  |
| Sun 13 Dec 11:11 | amarr → jita | 32 / 32 | 24 |  |
| Sun 13 Dec 15:56 | jita | 25 / 25 | 18 |  |
| Tue 15 Dec 06:35 | jita → amarr | 33 / 33 | 24 |  |
| Wed 16 Dec 19:17 | amarr → jita | 36 / 36 | 25 |  |

## 6. Best and worst items
_Per item: units bought and sold, fees paid, and realized profit. Items bought but not sold yet show 0 profit and only their fees._

| Item (hub) | Bought | Sold | Fees | Realized profit |
|---|---|---|---|---|
| Capital I-a Enduring Armor Repairer (amarr) | 0 | 3 | 11.87M | 263.04M |
| Limited Expanded 'Archiver' Cargo (amarr) | 0 | 2 | 4.73M | 39.87M |
| Improved 'Guise' Cloaking Device II (amarr) | 0 | 2 | 1.79M | 31.97M |
| Low-grade Virtue Epsilon (jita) | 1 | 1 | 6.92M | 23.25M |
| Legion Mjolnir Auto-Targeting Light Missile (amarr) | 0 | 14,123 | 720.03k | 15.35M |
| Polarized Light Neutron Blaster (amarr) | 0 | 8 | 1.19M | 12.23M |
| Cryograph Resolver (jita) | 24 | 7 | 6.74M | 12.15M |
| Cryostatic Suppressor (jita) | 31 | 31 | 6.79M | 11.56M |
| Low-grade Crystal Epsilon (amarr) | 0 | 2 | 12.38M | -60.47M |
| Low-grade Nomad Gamma (jita) | 1 | 1 | 3.56M | -38.06M |
| 'Cartel' Power Diagnostic System I (amarr) | 0 | 0 | 27.10M | -27.10M |
| Dread Guristas Rocket Launcher (amarr) | 0 | 0 | 25.40M | -25.40M |
| Typhoon Fleet Issue Capsuleer Elite XX SKIN (amarr) | 0 | 0 | 23.82M | -23.82M |

## 7. Which hub is best
_Market size = ISK spent per day buying from sell orders in that station. Items = how many pass our filters. Profit/day = expected daily profit from the best 30. Station = trading inside that hub; Import = buying in Jita and selling there._

| Hub | Market size/day | Station items | Station profit/day | Import items | Import profit/day |
|---|---|---|---|---|---|
| jita | 5.41T | 739 | 289.00M | - | - |
| amarr | 629.72B | 147 | 156.41M | 86 | 341.09M |
| dodixie | 186.99B | 10 | 16.42M | 102 | 533.89M |
| rens | 31.11B | 2 | 3.73M | 29 | 135.02M |
| hek | 70.68B | 4 | 6.99M | 38 | 163.69M |

## 8. Best items to trade inside Jita
_Buy at the highest buy price + 1 tick, sell at the lowest sell price − 1 tick. Margin is after all fees. On top = how much of the time between your logins our order would stay the best price before a rival undercuts it (sell side / buy side). Limited by = which resource it eats most: order slots, ISK, or your time._

| Item | Buy → sell price | Margin | Sold per day | On top (sell/buy) | Profit/day | Limited by |
|---|---|---|---|---|---|---|
| Corpum C-Type Medium Energy Neutralizer | 85.51M → 136.90M | 50.8% | 0.3 | 22% / 21% | 14.35M | time |
| Megaera's Modified Medium Energy Nosferatu | 284.30M → 484.10M | 60.5% | 0.1 | 65% / 56% | 14.41M | ISK |
| ORE Green Salvage Package | 3.00M → 4.60M | 44.4% | 22.1 | 22% / 23% | 28.82M | ISK |
| 47835 | 10.43M → 15.29M | 37.9% | 2.0 | 71% / 82% | 7.89M | time |
| Low-grade Rapture Beta | 55.01M → 78.59M | 34.4% | 0.5 | 47% / 83% | 8.52M | time |
| Inherent Implants 'Squire' Capacitor Management EM-804 | 76.39M → 136.10M | 68.0% | 0.2 | 26% / 24% | 11.01M | time |
| Large Core Defense Field Purger I | 3.00M → 5.06M | 58.9% | 4.7 | 53% / 63% | 8.32M | time |
| Energy Neutralization Burst Projector | 97.39M → 142.60M | 37.8% | 0.2 | 51% / 80% | 7.75M | time |
| Low-grade Virtue Beta | 31.19M → 65.43M | 98.1% | 0.3 | 46% / 48% | 8.50M | time |
| Unstable Heat Sink Mutaplasmid | 47.10M → 68.07M | 36.0% | 0.8 | 21% / 21% | 13.09M | ISK |
| Mid-grade Rapture Gamma | 122.00M → 149.70M | 15.2% | 0.4 | 48% / 79% | 7.42M | time |
| Moreau YC128 Campaign Bus | 145.10M → 177.90M | 15.1% | 0.4 | 49% / 52% | 8.12M | time |

## 9. Best items to import Jita → Amarr
_Buy from Jita sellers, ship by courier, sell just under the cheapest seller there. Margin is after shipping and fees. m³ = cargo volume per unit._

| Item | Jita price → sell price | m³ | Margin | Sold per day | On top | Profit/day | Limited by |
|---|---|---|---|---|---|---|---|
| Templar II | 11.34M → 23.82M | 1,000.0 | 90.1% | 1.8 | 27% | 18.73M | time |
| Triplot Scan Acquisition Array | 285.00M → 399.50M | 5.0 | 28.7% | 0.3 | 66% | 23.16M | ISK |
| Loki Defensive - Adaptive Defense Node | 42.46M → 88.69M | 40.0 | 94.1% | 0.3 | 25% | 13.35M | time |
| Limited Expanded 'Archiver' Cargo | 21.40M → 47.99M | 5.0 | 108.7% | 0.5 | 51% | 12.39M | time |
| Medium Auxiliary Nano Pump II | 14.28M → 20.96M | 10.0 | 35.0% | 2.5 | 22% | 12.27M | ISK |
| Mid-grade Virtue Alpha | 77.85M → 111.70M | 1.0 | 31.9% | 0.5 | 50% | 11.42M | time |
| Mid-grade Virtue Epsilon | 398.40M → 521.40M | 1.0 | 19.9% | 0.2 | 47% | 18.83M | ISK |
| Large Asteroid Ore Compressor I | 13.77M → 22.63M | 1,000.0 | 48.3% | 1.5 | 49% | 9.86M | time |
| 'Augmented' Acolyte | 16.98M → 23.85M | 5.0 | 29.0% | 1.9 | 26% | 9.33M | time |
| Hound | 13.27M → 22.32M | 2,500.0 | 39.2% | 1.6 | 26% | 8.21M | time |
| Dread Guristas Rapid Heavy Missile Launcher | 36.19M → 46.58M | 20.0 | 17.8% | 1.2 | 57% | 7.56M | time |
| True Sansha Reactor Control Unit | 8.90M → 17.14M | 5.0 | 78.6% | 1.1 | 46% | 7.77M | time |

## 10. Cornering watchlist (read-only, nothing is traded)
_Items where buying out the cheapest few sell orders and relisting higher would pay on paper. We only watch them, to learn whether such prices hold or get undercut._

| Hub | Item | Cheapest now | Buy out | Cost | Relist at | Paper profit | Return | Days to sell | Rival updates/day |
|---|---|---|---|---|---|---|---|---|---|
| jita | Vorton Projector Operation | 21.60M | 3 orders / 17 units | 386.20M | 34.97M | 179.31M | 46% | 4.2 | 1.6 |
| jita | Eifyr and Co. 'Gunslinger' Motion Prediction MR-702 | 7.49M | 5 orders / 34 units | 274.40M | 12.49M | 129.55M | 47% | 3.7 | 2.0 |
| amarr | Poteque 'Prospector' Hacking HC-905 | 34.97M | 3 orders / 8 units | 279.88M | 53.68M | 128.62M | 46% | 4.2 | 0.7 |
| jita | ORE Red Salvage Package | 20.00M | 1 orders / 18 units | 360.00M | 28.48M | 127.65M | 35% | 1.6 | 2.5 |
| jita | Retriever Frostline HazOps SKIN | 105.10M | 1 orders / 1 units | 105.10M | 243.10M | 126.15M | 120% | 4.2 | 3.0 |
| jita | Women's 'Hover' Tights (opaque black) | 79.61M | 4 orders / 4 units | 354.50M | 125.90M | 124.55M | 35% | 8.9 | 2.0 |
| jita | LAD Foundry Background | 102.00M | 3 orders / 3 units | 309.50M | 148.40M | 114.00M | 37% | 3.0 | 2.5 |
| jita | Dark Blood Heavy Pulse Laser | 48.50M | 2 orders / 6 units | 291.10M | 70.42M | 110.82M | 38% | 2.7 | 0.9 |
| jita | Crucifier Navy Issue | 10.00M | 2 orders / 26 units | 259.95M | 14.93M | 109.31M | 42% | 7.2 | 2.6 |
| jita | Advanced Armor Layering | 15.80M | 3 orders / 19 units | 319.93M | 23.68M | 108.06M | 34% | 3.9 | 1.9 |

## 11. Data health
_Is the market data flowing? Orders = orders seen in the station · Hours today = hours of data collected since 00:00 UTC · Trades seen = trades inferred since the last snapshot. Any note means something went wrong._

| Hub | Orders | Hours today | Trades seen | Note |
|---|---|---|---|---|
| jita | 382,506 | 25.6 | 7,508 |  |
| amarr | 132,832 | 25.7 | 2,382 |  |
| dodixie | 73,066 | 25.7 | 1,263 |  |
| rens | 34,470 | 25.6 | 373 |  |
| hek | 43,647 | 25.7 | 542 |  |

_This run took 64 s (market data 24 s, stats and character 5 s, experiments 32 s, main portfolio 3 s, cornering scan 1 s, ESI back-off 0 s; 1,485 ESI calls). A slow run usually means ESI rate limits (back-off) or a first-time lookup of many item types._
