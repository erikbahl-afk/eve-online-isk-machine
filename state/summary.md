# Summary · Fri 18 Dec 08:00 PST

Updated every ~2 hours. **Your real character** is the first section; everything after it is the **practice trader** (pretend ISK, real market data). Each section starts with a line on how to read it.

## ⚠ Alerts
_Automatic red flags from this run. The daily analysis must deal with each one: fix it, or explain why it's fine._


- 🟠 Liquidation value is 62% of net worth (3.17B of 5.09B): much of the stock couldn't be sold quickly without a big loss. _(open 43 days)_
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
- 🔵 1 × Cartesian Temporal Coordinator unsold in the jita hangar for 19 days. _(open 11 days)_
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

- **Net worth:** 5.09B (+1.87% in 50.9 days) · liquidation 3.17B
- **Where the ISK is:** cash 593.07M · locked in buy orders 496.30M · stock 3.50B · on a courier 505.60M
- **Profit so far (realized):** 93.63M. That's completed sales minus every fee paid. Fees: broker 274.12M, relist 119.77M, sales tax 137.94M, courier 483.00M
- **Location:** jita · import hub amarr · shipments on the way 1
- **What's limiting profit** (near 100% = the bottleneck): order slots 43/113 · ISK in use 88% · your time last plan 24 of 25 min

## 3. Results by strategy
_station = buy and sell in the same hub · import = buy in Jita, ship, sell elsewhere · spec = bets ahead of patches. Realized stays at 0 until items actually sell._

| Strategy | Spent buying | Sold for | Fees | Realized profit |
|---|---|---|---|---|
| import | 4.86B | 2.51B | 720.36M | 156.04M |
| station | 2.13B | 1.58B | 156.54M | -62.41M |

## 4. Strategy experiments
_Separate pretend portfolios trading the same market with the same logins but different settings. Whichever wins for about 2 weeks gets adopted by the main one._

| Experiment | Kind | Net worth | Change | Liquidation | Realized profit | What it tests |
|---|---|---|---|---|---|---|
| main | main | 5.09B | +1.87% | 62% | 93.63M | current settings (drives INSTRUCTIONS.md) |
| control_fresh | regular | 5.25B | +4.97% | 83% | 248.61M | fresh 5B on current settings from 12-03: fair baseline for the fresh probes (main carries the 10-31 legacy lot) |
| start_1b | regular | 1.12B | +11.92% | 86% | 119.17M | 1B starting capital, normal sessions: the likely live start |
| imports_only | bold | 5.17B | +3.43% | 79% | 171.39M | BOLD (clock restarts 12-04: 0 trades to 12-03, see journal): no Jita station bids at all, so cash stays free for full import contracts (main: station -52M, import +173M) |
| start_1b_defer | regular | 1.02B | +2.38% | 99% | 23.84M | flex probe (12-10): 1B start + maint_defer_rate 5M/min: upkeep under 5 M/min waits until after new buys (start_1b spends 27-34% of capped sessions on it) |
| start_1b_imports | regular | 1.00B | +0.00% | 100% | 0.00 | probe (12-17): 1B start with imports allowed (import_min_nw 0.5B, hub dodixie): do imports pay at the likely live capital, and settle Q1 there? judged vs start_1b on return, liq, worst position |
| min_history_30 | regular | 4.98B | -0.47% | 90% | -23.37M | audit probe (12-14): pick_min_history_days 30: no new buys in items with <30 d of official history (main holds 0.96B = 19% NW in 6-day-old Wightstorm/Cryo items); judged vs control_fresh on realized, liq, worst position |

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
| jita | 5.37T | 738 | 317.44M | - | - |
| amarr | 610.24B | 166 | 154.50M | 106 | 419.47M |
| dodixie | 186.11B | 12 | 24.34M | 84 | 356.28M |
| rens | 28.62B | 0 | - | 26 | 117.17M |
| hek | 69.11B | 7 | 13.80M | 37 | 172.48M |

## 8. Best items to trade inside Jita
_Buy at the highest buy price + 1 tick, sell at the lowest sell price − 1 tick. Margin is after all fees. On top = how much of the time between your logins our order would stay the best price before a rival undercuts it (sell side / buy side). Limited by = which resource it eats most: order slots, ISK, or your time._

| Item | Buy → sell price | Margin | Sold per day | On top (sell/buy) | Profit/day | Limited by |
|---|---|---|---|---|---|---|
| Megaera's Modified Medium Energy Nosferatu | 285.60M → 484.10M | 59.7% | 0.2 | 59% / 53% | 27.02M | ISK |
| Inherent Implants 'Squire' Capacitor Management EM-804 | 76.49M → 139.80M | 72.4% | 0.2 | 25% / 24% | 13.14M | time |
| Corpum C-Type Medium Energy Neutralizer | 85.87M → 122.20M | 33.9% | 0.4 | 21% / 21% | 12.34M | time |
| Kerr Sequencer | 401.90 → 719.90 | 68.9% | 44477.6 | 22% / 24% | 12.14M | time |
| XL Torpedo Launcher II | 145.20M → 198.30M | 28.4% | 0.4 | 24% / 22% | 15.98M | ISK |
| Cryostatic Nullifier | 7.53M → 11.28M | 41.1% | 7.5 | 21% / 22% | 22.71M | ISK |
| Reinforced Carbon Fiber Reaction Formula | 18.06M → 24.03M | 25.1% | 1.9 | 65% / 60% | 8.69M | time |
| Cryostorm Mapper | 5.92M → 7.98M | 26.7% | 11.5 | 21% / 23% | 17.69M | ISK |
| Large Moon Ore Compressor I | 75.24M → 93.65M | 16.9% | 0.8 | 23% / 47% | 10.04M | time |
| Mid-grade Rapture Gamma | 121.90M → 153.70M | 18.4% | 0.4 | 48% / 78% | 9.03M | ISK |
| Energy Neutralization Burst Projector | 97.38M → 142.60M | 37.8% | 0.2 | 51% / 78% | 7.50M | time |
| Standup Dragonfly I | 7.04M → 9.89M | 32.1% | 3.7 | 47% / 53% | 8.34M | time |

## 9. Best items to import Jita → Amarr
_Buy from Jita sellers, ship by courier, sell just under the cheapest seller there. Margin is after shipping and fees. m³ = cargo volume per unit._

| Item | Jita price → sell price | m³ | Margin | Sold per day | On top | Profit/day | Limited by |
|---|---|---|---|---|---|---|---|
| Mid-grade Virtue Alpha | 77.84M → 115.10M | 1.0 | 36.1% | 0.6 | 47% | 17.90M | time |
| Templar II | 11.51M → 23.63M | 1,000.0 | 85.7% | 1.8 | 26% | 17.28M | time |
| Legion Mjolnir Auto-Targeting Heavy Missile | 1.79k → 3.99k | 0.0 | 107.9% | 8403.9 | 51% | 16.16M | time |
| Medium Auxiliary Nano Pump II | 14.24M → 21.80M | 10.0 | 41.0% | 3.0 | 22% | 17.27M | time |
| Loki Defensive - Adaptive Defense Node | 41.99M → 85.18M | 40.0 | 88.4% | 0.5 | 24% | 16.93M | time |
| Pithum B-Type Medium Shield Booster | 159.90M → 216.60M | 10.0 | 24.3% | 0.5 | 26% | 17.38M | ISK |
| 'Augmented' Acolyte | 18.99M → 27.14M | 5.0 | 31.4% | 2.7 | 45% | 15.93M | ISK |
| Pilgrim | 117.80M → 161.60M | 10,000.0 | 21.1% | 0.5 | 49% | 12.16M | ISK |
| Tornado Fleet Issue | 146.00M → 205.20M | 15,000.0 | 22.4% | 0.5 | 65% | 17.43M | ISK |
| Federation Navy 5MN Microwarpdrive | 28.88M → 44.07M | 10.0 | 40.6% | 0.7 | 93% | 8.72M | time |
| Core Temperature Regulator | 3.36M → 4.37M | 180.0 | 17.7% | 22.6 | 47% | 13.28M | ISK |
| Frostline 'Clavicula' Integrated Analyzer | 410.00M → 525.80M | 5.0 | 17.4% | 0.2 | 60% | 15.77M | ISK |

## 10. Cornering watchlist (read-only, nothing is traded)
_Items where buying out the cheapest few sell orders and relisting higher would pay on paper. We only watch them, to learn whether such prices hold or get undercut._

| Hub | Item | Cheapest now | Buy out | Cost | Relist at | Paper profit | Return | Days to sell | Rival updates/day |
|---|---|---|---|---|---|---|---|---|---|
| jita | Eifyr and Co. 'Gunslinger' Motion Prediction MR-702 | 7.49M | 6 orders / 43 units | 406.88M | 14.11M | 170.27M | 42% | 5.0 | 2.1 |
| jita | Abyssal Ore Processing | 24.40M | 2 orders / 16 units | 391.40M | 36.35M | 161.85M | 41% | 2.0 | 1.7 |
| jita | Federation Navy Thorium Charge L | 993.00 | 3 orders / 367,052 units | 378.23M | 1.50k | 145.16M | 38% | 8.5 | 1.2 |
| jita | Inherent Implants 'Squire' Capacitor Systems Operation EO-602 | 6.48M | 2 orders / 52 units | 336.91M | 9.70M | 142.90M | 42% | 5.8 | 0.9 |
| jita | Hurricane Fleet Issue Versus Blueforce SKIN | 24.00M | 2 orders / 4 units | 97.00M | 59.99M | 131.26M | 135% | 9.9 | 0.8 |
| jita | Dark Blood Heavy Pulse Laser | 48.39M | 3 orders / 7 units | 339.29M | 70.42M | 129.62M | 38% | 3.0 | 1.2 |
| jita | Vorton Projector Operation | 21.60M | 3 orders / 12 units | 278.20M | 34.97M | 120.98M | 43% | 2.9 | 1.2 |
| jita | Strong Veilguard Booster | 75.00M | 1 orders / 5 units | 375.00M | 99.99M | 100.58M | 27% | 1.5 | 2.3 |
| jita | Capital Pulse Laser Specialization | 37.50M | 3 orders / 10 units | 375.10M | 49.99M | 100.43M | 27% | 5.3 | 0.6 |
| jita | Gist B-Type EM Shield Hardener | 74.65M | 4 orders / 5 units | 374.24M | 99.79M | 100.39M | 27% | 5.8 | 1.3 |

## 11. Data health
_Is the market data flowing? Orders = orders seen in the station · Hours today = hours of data collected since 00:00 UTC · Trades seen = trades inferred since the last snapshot. Any note means something went wrong._

| Hub | Orders | Hours today | Trades seen | Note |
|---|---|---|---|---|
| jita | 381,001 | 16.3 | 8,652 |  |
| amarr | 133,280 | 16.3 | 2,235 |  |
| dodixie | 73,338 | 16.3 | 1,314 |  |
| rens | 34,434 | 16.4 | 388 |  |
| hek | 43,529 | 16.3 | 860 |  |

_This run took 61 s (market data 16 s, stats and character 17 s, experiments 26 s, main portfolio 3 s, cornering scan 1 s, ESI back-off 1 s; 1,470 ESI calls). A slow run usually means ESI rate limits (back-off) or a first-time lookup of many item types._
