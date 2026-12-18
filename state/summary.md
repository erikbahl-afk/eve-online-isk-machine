# Summary · Fri 18 Dec 02:00 PST

Updated every ~2 hours. **Your real character** is the first section; everything after it is the **practice trader** (pretend ISK, real market data). Each section starts with a line on how to read it.

## ⚠ Alerts
_Automatic red flags from this run. The daily analysis must deal with each one: fix it, or explain why it's fine._


- 🟠 Liquidation value is 62% of net worth (3.13B of 5.08B): much of the stock couldn't be sold quickly without a big loss. _(open 43 days)_
- 🟠 Golem Exoplanets Hunter SKIN is 8.1% of net worth (409.06M). _(open 4 days)_
- 🟠 Black Market 'Valdimar' Drone Navigation DN-701 is 8.0% of net worth (408.16M). _(open 3 days)_
- 🟠 Typhoon Fleet Issue Capsuleer Elite XX SKIN is 8.7% of net worth (440.10M). _(open 43 days)_
- 🟠 Sell order for Shrapnel Bomb in amarr still has 22 left after 31 days. _(open 24 days)_
- 🔵 10,000 unallocated SP on the trading character. _(open 16 days)_
- 🔵 Sell order for State Security Token in jita still has 1 left after 14 days (small: under the dust line). _(open 7 days)_
- 🔵 Sell order for 'Cartel' Power Diagnostic System I in amarr still has 7 left after 42 days (repriced 1 d ago: step-down working). _(open 34 days)_
- 🔵 Sell order for Limited Expanded 'Archiver' Cargo in amarr still has 1 left after 31 days (repriced 1 d ago: step-down working). _(open 24 days)_
- 🔵 Sell order for Caldari Drone Specialization in amarr still has 5 left after 31 days (repriced 3 d ago: step-down working). _(open 24 days)_
- 🔵 Sell order for Legion Mjolnir Auto-Targeting Light Missile in amarr still has 128 left after 31 days (small: under the dust line). _(open 24 days)_
- 🔵 1 × Cartesian Temporal Coordinator unsold in the jita hangar for 19 days. _(open 10 days)_
- 🔵 629 × Compressed Brimful Bitumens unsold in the jita hangar for 9 days. _(open 2 days)_
- 🔵 5 × Compressed Veldspar IV-Grade unsold in the jita hangar for 10 days. _(open 3 days)_
- 🔵 41 × Compressed Mercoxit II-Grade unsold in the jita hangar for 25 days. _(open 18 days)_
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

- **Net worth:** 5.08B (+1.51% in 50.7 days) · liquidation 3.13B
- **Where the ISK is:** cash 529.44M · locked in buy orders 496.30M · stock 3.54B · on a courier 505.60M
- **Profit so far (realized):** 75.69M. That's completed sales minus every fee paid. Fees: broker 274.12M, relist 119.77M, sales tax 135.72M, courier 483.00M
- **Location:** jita · import hub amarr · shipments on the way 1
- **What's limiting profit** (near 100% = the bottleneck): order slots 43/113 · ISK in use 90% · your time last plan 24 of 25 min

## 3. Results by strategy
_station = buy and sell in the same hub · import = buy in Jita, ship, sell elsewhere · spec = bets ahead of patches. Realized stays at 0 until items actually sell._

| Strategy | Spent buying | Sold for | Fees | Realized profit |
|---|---|---|---|---|
| import | 4.86B | 2.51B | 720.36M | 156.04M |
| station | 2.13B | 1.51B | 156.54M | -80.34M |

## 4. Strategy experiments
_Separate pretend portfolios trading the same market with the same logins but different settings. Whichever wins for about 2 weeks gets adopted by the main one._

| Experiment | Kind | Net worth | Change | Liquidation | Realized profit | What it tests |
|---|---|---|---|---|---|---|
| main | main | 5.08B | +1.51% | 62% | 75.69M | current settings (drives INSTRUCTIONS.md) |
| control_fresh | regular | 5.23B | +4.62% | 84% | 231.20M | fresh 5B on current settings from 12-03: fair baseline for the fresh probes (main carries the 10-31 legacy lot) |
| start_1b | regular | 1.11B | +11.33% | 86% | 113.27M | 1B starting capital, normal sessions: the likely live start |
| imports_only | bold | 5.16B | +3.13% | 79% | 156.75M | BOLD (clock restarts 12-04: 0 trades to 12-03, see journal): no Jita station bids at all, so cash stays free for full import contracts (main: station -52M, import +173M) |
| start_1b_defer | regular | 1.02B | +2.23% | 100% | 22.34M | flex probe (12-10): 1B start + maint_defer_rate 5M/min: upkeep under 5 M/min waits until after new buys (start_1b spends 27-34% of capped sessions on it) |
| start_1b_imports | regular | 1.00B | +0.00% | 100% | 0.00 | probe (12-17): 1B start with imports allowed (import_min_nw 0.5B, hub dodixie): do imports pay at the likely live capital, and settle Q1 there? judged vs start_1b on return, liq, worst position |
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
| jita | 5.34T | 736 | 306.21M | - | - |
| amarr | 612.10B | 190 | 159.96M | 101 | 402.20M |
| dodixie | 182.49B | 19 | 27.91M | 91 | 458.15M |
| rens | 28.54B | 0 | - | 28 | 124.36M |
| hek | 65.43B | 8 | 10.86M | 38 | 169.04M |

## 8. Best items to trade inside Jita
_Buy at the highest buy price + 1 tick, sell at the lowest sell price − 1 tick. Margin is after all fees. On top = how much of the time between your logins our order would stay the best price before a rival undercuts it (sell side / buy side). Limited by = which resource it eats most: order slots, ISK, or your time._

| Item | Buy → sell price | Margin | Sold per day | On top (sell/buy) | Profit/day | Limited by |
|---|---|---|---|---|---|---|
| Megaera's Modified Medium Energy Nosferatu | 284.50M → 484.10M | 60.4% | 0.1 | 60% / 54% | 20.52M | ISK |
| Inherent Implants 'Squire' Capacitor Management EM-804 | 76.47M → 139.80M | 72.4% | 0.2 | 25% / 24% | 13.38M | time |
| True Sanshas Xray L | 5.00M → 10.55M | 99.1% | 1.8 | 63% / 57% | 9.05M | time |
| Cryostorm Mapper | 5.81M → 8.20M | 32.7% | 8.8 | 21% / 23% | 16.22M | ISK |
| Large Moon Ore Compressor I | 75.23M → 93.66M | 16.9% | 0.8 | 23% / 47% | 10.36M | time |
| Kerr Sequencer | 401.90 → 647.40 | 51.7% | 54425.9 | 22% / 24% | 11.12M | time |
| Low-grade Virtue Beta | 31.28M → 65.97M | 99.1% | 0.3 | 47% / 48% | 9.37M | time |
| Corpum C-Type Medium Energy Neutralizer | 85.72M → 121.90M | 33.8% | 0.4 | 21% / 21% | 10.98M | time |
| Navy Scan Rangefinding Array | 62.17M → 88.86M | 34.5% | 0.5 | 23% / 23% | 10.82M | time |
| Mid-grade Rapture Gamma | 121.90M → 149.80M | 15.4% | 0.5 | 48% / 77% | 8.53M | ISK |
| Standup Dragonfly I | 7.04M → 9.83M | 31.4% | 4.1 | 46% / 54% | 8.86M | time |
| XL Torpedo Launcher II | 143.00M → 198.40M | 30.5% | 0.3 | 24% / 22% | 14.59M | ISK |

## 9. Best items to import Jita → Amarr
_Buy from Jita sellers, ship by courier, sell just under the cheapest seller there. Margin is after shipping and fees. m³ = cargo volume per unit._

| Item | Jita price → sell price | m³ | Margin | Sold per day | On top | Profit/day | Limited by |
|---|---|---|---|---|---|---|---|
| Mid-grade Virtue Alpha | 77.83M → 115.10M | 1.0 | 36.1% | 0.7 | 48% | 19.10M | time |
| Templar II | 11.50M → 23.69M | 1,000.0 | 86.4% | 1.8 | 26% | 17.49M | time |
| 'Augmented' Acolyte | 17.94M → 27.14M | 5.0 | 39.3% | 2.8 | 46% | 19.34M | ISK |
| Medium Auxiliary Nano Pump II | 14.27M → 21.74M | 10.0 | 40.3% | 2.8 | 22% | 16.04M | time |
| Loki Defensive - Adaptive Defense Node | 42.45M → 86.01M | 40.0 | 88.1% | 0.4 | 24% | 15.58M | time |
| Pithum B-Type Medium Shield Booster | 159.80M → 217.50M | 10.0 | 24.9% | 0.5 | 26% | 17.96M | ISK |
| Pilgrim | 118.00M → 161.70M | 10,000.0 | 21.0% | 0.5 | 49% | 12.52M | ISK |
| Large Asteroid Ore Compressor I | 13.78M → 23.15M | 1,000.0 | 51.8% | 1.4 | 48% | 9.80M | time |
| Core Temperature Regulator | 3.36M → 4.37M | 180.0 | 17.7% | 23.4 | 47% | 13.74M | ISK |
| Tornado Fleet Issue | 146.00M → 205.20M | 15,000.0 | 22.4% | 0.5 | 64% | 16.64M | ISK |
| Sleipnir | 298.80M → 383.30M | 15,000.0 | 16.5% | 1.0 | 26% | 50.65M | ISK |
| 'Interruptive' Warp Disruptor | 28.26M → 44.59M | 5.0 | 45.5% | 0.6 | 69% | 8.26M | time |

## 10. Cornering watchlist (read-only, nothing is traded)
_Items where buying out the cheapest few sell orders and relisting higher would pay on paper. We only watch them, to learn whether such prices hold or get undercut._

| Hub | Item | Cheapest now | Buy out | Cost | Relist at | Paper profit | Return | Days to sell | Rival updates/day |
|---|---|---|---|---|---|---|---|---|---|
| jita | Small Ancillary Remote Shield Booster | 868.90k | 6 orders / 61 units | 53.06M | 4.27M | 194.72M | 367% | 5.0 | 2.8 |
| jita | Abyssal Ore Processing | 24.40M | 2 orders / 16 units | 391.40M | 36.35M | 161.85M | 41% | 1.9 | 1.7 |
| jita | Vorton Projector Operation | 21.60M | 3 orders / 15 units | 343.00M | 34.97M | 155.98M | 45% | 3.7 | 1.2 |
| jita | Federation Navy Thorium Charge L | 993.00 | 3 orders / 377,052 units | 388.16M | 1.50k | 149.49M | 39% | 8.6 | 1.2 |
| jita | Inherent Implants 'Squire' Capacitor Systems Operation EO-602 | 6.48M | 2 orders / 52 units | 336.91M | 9.70M | 142.90M | 42% | 5.6 | 0.9 |
| jita | Nyx Aurora Universalis SKIN | 60.00M | 5 orders / 5 units | 379.89M | 108.80M | 137.59M | 36% | 9.8 | 2.4 |
| jita | Hurricane Fleet Issue Versus Blueforce SKIN | 24.00M | 2 orders / 4 units | 97.00M | 59.99M | 131.26M | 135% | 9.6 | 0.8 |
| jita | Dark Blood Heavy Pulse Laser | 48.40M | 3 orders / 7 units | 339.50M | 70.42M | 129.41M | 38% | 2.9 | 1.1 |
| jita | Eifyr and Co. 'Gunslinger' Motion Prediction MR-702 | 7.49M | 5 orders / 31 units | 251.87M | 12.49M | 116.45M | 46% | 3.5 | 2.1 |
| jita | Crucifier Navy Issue | 10.00M | 2 orders / 25 units | 249.95M | 14.93M | 105.10M | 42% | 6.5 | 2.4 |

## 11. Data health
_Is the market data flowing? Orders = orders seen in the station · Hours today = hours of data collected since 00:00 UTC · Trades seen = trades inferred since the last snapshot. Any note means something went wrong._

| Hub | Orders | Hours today | Trades seen | Note |
|---|---|---|---|---|
| jita | 381,447 | 10.3 | 7,642 |  |
| amarr | 132,337 | 10.3 | 2,065 |  |
| dodixie | 72,993 | 10.3 | 996 |  |
| rens | 34,496 | 10.4 | 308 |  |
| hek | 43,467 | 10.3 | 546 |  |

_This run took 60 s (market data 27 s, stats and character 6 s, experiments 26 s, main portfolio 2 s, cornering scan 0 s, ESI back-off 0 s; 1,446 ESI calls). A slow run usually means ESI rate limits (back-off) or a first-time lookup of many item types._
