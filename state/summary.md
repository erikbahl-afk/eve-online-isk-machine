# Summary · Fri 18 Dec 14:00 PST

Updated every ~2 hours. **Your real character** is the first section; everything after it is the **practice trader** (pretend ISK, real market data). Each section starts with a line on how to read it.

## ⚠ Alerts
_Automatic red flags from this run. The daily analysis must deal with each one: fix it, or explain why it's fine._


- 🟠 Liquidation value is 62% of net worth (3.15B of 5.09B): much of the stock couldn't be sold quickly without a big loss. _(open 43 days)_
- 🟠 Golem Exoplanets Hunter SKIN is 8.0% of net worth (409.06M). _(open 4 days)_
- 🟠 Black Market 'Valdimar' Drone Navigation DN-701 is 8.0% of net worth (408.16M). _(open 3 days)_
- 🟠 Typhoon Fleet Issue Capsuleer Elite XX SKIN is 8.6% of net worth (440.10M). _(open 43 days)_
- 🟠 Sell order for Shrapnel Bomb in amarr still has 22 left after 31 days. _(open 24 days)_
- 🔵 10,000 unallocated SP on the trading character. _(open 16 days)_
- 🔵 Sell order for State Security Token in jita still has 1 left after 14 days (small: under the dust line). _(open 7 days)_
- 🔵 Sell order for Dual Heavy Pulse Laser II in amarr still has 12 left after 7 days (repriced 2 d ago: step-down working).
- 🔵 Sell order for Exigent Medium Drone Firepower Mutaplasmid in amarr still has 5 left after 7 days (repriced 2 d ago: step-down working).
- 🔵 Sell order for 'Cartel' Power Diagnostic System I in amarr still has 7 left after 43 days (repriced 2 d ago: step-down working). _(open 35 days)_
- 🔵 Sell order for Limited Expanded 'Archiver' Cargo in amarr still has 1 left after 31 days (repriced 2 d ago: step-down working). _(open 24 days)_
- 🔵 Sell order for Caldari Drone Specialization in amarr still has 5 left after 31 days (repriced 3 d ago: step-down working). _(open 24 days)_
- 🔵 Sell order for Legion Mjolnir Auto-Targeting Light Missile in amarr still has 128 left after 31 days (small: under the dust line). _(open 24 days)_
- 🔵 13 × Quantum Microprocessor unsold in the amarr hangar for 7 days.
- 🔵 2 × Photonic Metamaterials unsold in the amarr hangar for 7 days.
- 🔵 1 × Compressed Raspite X-Grade unsold in the amarr hangar for 7 days.
- 🔵 1 × Cartesian Temporal Coordinator unsold in the jita hangar for 20 days. _(open 11 days)_
- 🔵 629 × Compressed Brimful Bitumens unsold in the jita hangar for 9 days. _(open 2 days)_
- 🔵 5 × Compressed Veldspar IV-Grade unsold in the jita hangar for 11 days. _(open 4 days)_
- 🔵 41 × Compressed Mercoxit II-Grade unsold in the jita hangar for 25 days. _(open 18 days)_
- 🔵 1 × Compressed Mordunium IV-Grade unsold in the jita hangar for 11 days. _(open 4 days)_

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

- **Net worth:** 5.09B (+1.88% in 51.2 days) · liquidation 3.15B
- **Where the ISK is:** cash 595.83M · locked in buy orders 496.30M · stock 3.50B · on a courier 505.60M
- **Profit so far (realized):** 94.14M. That's completed sales minus every fee paid. Fees: broker 274.12M, relist 119.77M, sales tax 138.04M, courier 483.00M
- **Location:** jita · import hub amarr · shipments on the way 1
- **What's limiting profit** (near 100% = the bottleneck): order slots 43/113 · ISK in use 88% · your time last plan 23 of 25 min

## 3. Results by strategy
_station = buy and sell in the same hub · import = buy in Jita, ship, sell elsewhere · spec = bets ahead of patches. Realized stays at 0 until items actually sell._

| Strategy | Spent buying | Sold for | Fees | Realized profit |
|---|---|---|---|---|
| import | 4.86B | 2.51B | 720.36M | 156.04M |
| station | 2.13B | 1.58B | 156.54M | -61.90M |

## 4. Strategy experiments
_Separate pretend portfolios trading the same market with the same logins but different settings. Whichever wins for about 2 weeks gets adopted by the main one._

| Experiment | Kind | Net worth | Change | Liquidation | Realized profit | What it tests |
|---|---|---|---|---|---|---|
| main | main | 5.09B | +1.88% | 62% | 94.14M | current settings (drives INSTRUCTIONS.md) |
| control_fresh | regular | 5.25B | +4.97% | 83% | 248.61M | fresh 5B on current settings from 12-03: fair baseline for the fresh probes (main carries the 10-31 legacy lot) |
| start_1b | regular | 1.13B | +12.55% | 86% | 125.52M | 1B starting capital, normal sessions: the likely live start |
| imports_only | bold | 5.17B | +3.43% | 80% | 171.39M | BOLD (clock restarts 12-04: 0 trades to 12-03, see journal): no Jita station bids at all, so cash stays free for full import contracts (main: station -52M, import +173M) |
| start_1b_defer | regular | 1.03B | +2.81% | 99% | 28.09M | flex probe (12-10): 1B start + maint_defer_rate 5M/min: upkeep under 5 M/min waits until after new buys (start_1b spends 27-34% of capped sessions on it) |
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
| Cryograph Resolver (jita) | 24 | 14 | 6.74M | 29.57M |
| Low-grade Virtue Epsilon (jita) | 1 | 1 | 6.92M | 23.25M |
| Legion Mjolnir Auto-Targeting Light Missile (amarr) | 0 | 14,123 | 720.03k | 15.35M |
| Polarized Light Neutron Blaster (amarr) | 0 | 8 | 1.19M | 12.23M |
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
| jita | 5.41T | 738 | 298.10M | - | - |
| amarr | 615.98B | 156 | 141.50M | 100 | 395.34M |
| dodixie | 186.84B | 14 | 28.26M | 88 | 355.22M |
| rens | 29.32B | 0 | - | 23 | 117.87M |
| hek | 69.17B | 7 | 14.40M | 33 | 179.25M |

## 8. Best items to trade inside Jita
_Buy at the highest buy price + 1 tick, sell at the lowest sell price − 1 tick. Margin is after all fees. On top = how much of the time between your logins our order would stay the best price before a rival undercuts it (sell side / buy side). Limited by = which resource it eats most: order slots, ISK, or your time._

| Item | Buy → sell price | Margin | Sold per day | On top (sell/buy) | Profit/day | Limited by |
|---|---|---|---|---|---|---|
| Megaera's Modified Medium Energy Nosferatu | 285.90M → 484.10M | 59.6% | 0.2 | 55% / 52% | 26.18M | ISK |
| Kerr Sequencer | 401.90 → 734.30 | 72.3% | 43318.4 | 22% / 24% | 12.42M | time |
| Large Moon Ore Compressor I | 75.24M → 93.65M | 16.9% | 0.9 | 24% / 47% | 10.78M | ISK |
| Inherent Implants 'Squire' Capacitor Management EM-804 | 76.57M → 140.50M | 73.0% | 0.2 | 25% / 24% | 11.27M | time |
| XL Torpedo Launcher II | 146.30M → 198.10M | 27.3% | 0.4 | 24% / 22% | 14.96M | ISK |
| Reinforced Carbon Fiber Reaction Formula | 18.06M → 24.03M | 25.1% | 1.9 | 63% / 61% | 8.48M | time |
| Cryostorm Mapper | 5.94M → 7.98M | 26.3% | 11.5 | 21% / 23% | 17.47M | ISK |
| Low-grade Rapture Beta | 55.01M → 74.79M | 27.8% | 0.5 | 47% / 83% | 8.03M | time |
| Corpum C-Type Medium Energy Neutralizer | 88.26M → 121.80M | 29.8% | 0.4 | 21% / 21% | 10.77M | time |
| Heavy Metals | 2.17 → 4.00 | 73.8% | 5597604.5 | 48% / 52% | 8.89M | time |
| Vigilance Resonance Key | 17.56M → 23.46M | 25.6% | 3.0 | 23% / 23% | 12.86M | ISK |
| Kirin | 12.02M → 17.28M | 35.3% | 1.8 | 56% / 75% | 7.69M | time |

## 9. Best items to import Jita → Amarr
_Buy from Jita sellers, ship by courier, sell just under the cheapest seller there. Margin is after shipping and fees. m³ = cargo volume per unit._

| Item | Jita price → sell price | m³ | Margin | Sold per day | On top | Profit/day | Limited by |
|---|---|---|---|---|---|---|---|
| Templar II | 11.49M → 23.56M | 1,000.0 | 85.4% | 1.7 | 26% | 17.08M | time |
| Medium Auxiliary Nano Pump II | 14.14M → 21.77M | 10.0 | 41.9% | 2.9 | 21% | 17.04M | time |
| Loki Defensive - Adaptive Defense Node | 41.85M → 85.08M | 40.0 | 88.8% | 0.5 | 24% | 16.89M | time |
| Legion Mjolnir Auto-Targeting Heavy Missile | 1.78k → 3.99k | 0.0 | 108.8% | 8127.8 | 51% | 15.69M | time |
| Mid-grade Virtue Alpha | 77.76M → 115.10M | 1.0 | 36.2% | 0.6 | 46% | 15.60M | time |
| Pithum B-Type Medium Shield Booster | 159.90M → 212.60M | 10.0 | 21.9% | 0.4 | 25% | 14.90M | ISK |
| Pilgrim | 117.90M → 161.30M | 10,000.0 | 20.8% | 0.5 | 48% | 11.46M | ISK |
| Large Asteroid Ore Compressor I | 13.76M → 23.32M | 1,000.0 | 53.2% | 1.4 | 47% | 9.97M | time |
| Tornado Fleet Issue | 146.00M → 205.20M | 15,000.0 | 22.4% | 0.5 | 66% | 17.09M | ISK |
| Core Temperature Regulator | 3.36M → 4.36M | 180.0 | 17.6% | 22.1 | 47% | 12.90M | ISK |
| 'Augmented' Acolyte | 18.49M → 27.14M | 5.0 | 35.0% | 1.6 | 26% | 10.14M | time |
| Sleipnir | 298.50M → 382.80M | 15,000.0 | 16.4% | 1.0 | 26% | 50.57M | ISK |

## 10. Cornering watchlist (read-only, nothing is traded)
_Items where buying out the cheapest few sell orders and relisting higher would pay on paper. We only watch them, to learn whether such prices hold or get undercut._

| Hub | Item | Cheapest now | Buy out | Cost | Relist at | Paper profit | Return | Days to sell | Rival updates/day |
|---|---|---|---|---|---|---|---|---|---|
| jita | Federation Navy Thorium Charge L | 992.00 | 4 orders / 377,052 units | 388.15M | 1.50k | 149.50M | 39% | 9.0 | 1.3 |
| jita | Inherent Implants 'Squire' Capacitor Systems Operation EO-602 | 6.48M | 2 orders / 52 units | 336.91M | 9.70M | 142.90M | 42% | 6.0 | 0.9 |
| jita | Abyssal Ore Processing | 24.40M | 2 orders / 14 units | 342.60M | 36.35M | 141.49M | 41% | 1.8 | 1.6 |
| jita | Dark Blood Heavy Pulse Laser | 48.39M | 3 orders / 7 units | 339.28M | 70.42M | 129.63M | 38% | 3.1 | 1.3 |
| jita | Eifyr and Co. 'Gunslinger' Motion Prediction MR-702 | 7.49M | 6 orders / 37 units | 361.93M | 13.96M | 129.41M | 36% | 4.2 | 2.0 |
| jita | Vorton Projector Operation | 21.60M | 3 orders / 11 units | 256.60M | 34.97M | 109.32M | 43% | 2.7 | 1.1 |
| jita | Capital Pulse Laser Specialization | 37.50M | 3 orders / 10 units | 375.10M | 49.99M | 100.43M | 27% | 5.4 | 0.6 |
| jita | Capital Energy Turret | 18.60M | 4 orders / 16 units | 311.69M | 26.78M | 95.90M | 31% | 9.4 | 0.8 |
| jita | Large Graviton Smartbomb I | 849.50k | 4 orders / 267 units | 226.88M | 1.27M | 95.42M | 42% | 7.8 | 1.0 |
| jita | Cerberus State Regulator SKIN | 41.97M | 7 orders / 7 units | 327.76M | 62.88M | 90.94M | 28% | 6.7 | 1.8 |

## 11. Data health
_Is the market data flowing? Orders = orders seen in the station · Hours today = hours of data collected since 00:00 UTC · Trades seen = trades inferred since the last snapshot. Any note means something went wrong._

| Hub | Orders | Hours today | Trades seen | Note |
|---|---|---|---|---|
| jita | 380,925 | 22.3 | 8,598 |  |
| amarr | 133,477 | 22.3 | 2,429 |  |
| dodixie | 73,711 | 22.3 | 1,242 |  |
| rens | 34,708 | 22.4 | 405 |  |
| hek | 43,697 | 22.3 | 685 |  |

_This run took 56 s (market data 21 s, stats and character 8 s, experiments 25 s, main portfolio 2 s, cornering scan 0 s, ESI back-off 0 s; 1,478 ESI calls). A slow run usually means ESI rate limits (back-off) or a first-time lookup of many item types._
