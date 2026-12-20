# Summary · Sat 19 Dec 22:00 PST

Updated every ~2 hours. **Your real character** is the first section; everything after it is the **practice trader** (pretend ISK, real market data). Each section starts with a line on how to read it.

## ⚠ Alerts
_Automatic red flags from this run. The daily analysis must deal with each one: fix it, or explain why it's fine._


- 🟠 Liquidation value is 63% of net worth (3.22B of 5.11B): much of the stock couldn't be sold quickly without a big loss. _(open 44 days)_
- 🟠 Golem Exoplanets Hunter SKIN is 8.0% of net worth (409.06M). _(open 6 days)_
- 🟠 Typhoon Fleet Issue Capsuleer Elite XX SKIN is 8.6% of net worth (440.10M). _(open 44 days)_
- 🔵 10,000 unallocated SP on the trading character. _(open 17 days)_
- 🔵 Sell order for State Security Token in jita still has 1 left after 16 days (small: under the dust line). _(open 9 days)_
- 🔵 Sell order for Dual Heavy Pulse Laser II in amarr still has 12 left after 9 days (repriced 3 d ago: step-down working). _(open 2 days)_
- 🔵 Sell order for Exigent Medium Drone Firepower Mutaplasmid in amarr still has 5 left after 9 days (repriced 3 d ago: step-down working). _(open 2 days)_
- 🔵 Sell order for 'Cartel' Power Diagnostic System I in amarr still has 7 left after 44 days (repriced 3 d ago: step-down working). _(open 36 days)_
- 🔵 Sell order for Limited Expanded 'Archiver' Cargo in amarr still has 1 left after 33 days (repriced 3 d ago: step-down working). _(open 26 days)_
- 🔵 Sell order for Caldari Drone Specialization in amarr still has 2 left after 33 days (repriced 5 d ago: step-down working). _(open 26 days)_
- 🔵 Sell order for Legion Mjolnir Auto-Targeting Light Missile in amarr still has 128 left after 33 days (small: under the dust line). _(open 26 days)_
- 🔵 Sell order for Shrapnel Bomb in amarr still has 20 left after 33 days (small: under the dust line). _(open 26 days)_
- 🔵 13 × Quantum Microprocessor unsold in the amarr hangar for 9 days. _(open 2 days)_
- 🔵 2 × Photonic Metamaterials unsold in the amarr hangar for 9 days. _(open 2 days)_
- 🔵 1 × Compressed Raspite X-Grade unsold in the amarr hangar for 9 days. _(open 2 days)_
- 🔵 1 × Cartesian Temporal Coordinator unsold in the jita hangar for 21 days. _(open 12 days)_
- 🔵 629 × Compressed Brimful Bitumens unsold in the jita hangar for 11 days. _(open 4 days)_
- 🔵 5 × Compressed Veldspar IV-Grade unsold in the jita hangar for 12 days. _(open 5 days)_
- 🔵 41 × Compressed Mercoxit II-Grade unsold in the jita hangar for 27 days. _(open 20 days)_
- 🔵 1 × Compressed Mordunium IV-Grade unsold in the jita hangar for 12 days. _(open 5 days)_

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

- **Net worth:** 5.11B (+2.13% in 52.5 days) · liquidation 3.22B
- **Where the ISK is:** cash 718.89M · locked in buy orders 496.30M · stock 3.89B · on a courier 0.00
- **Profit so far (realized):** 106.60M. That's completed sales minus every fee paid. Fees: broker 274.12M, relist 119.77M, sales tax 142.33M, courier 483.00M
- **Location:** jita · import hub amarr · shipments on the way 0
- **What's limiting profit** (near 100% = the bottleneck): order slots 41/113 · ISK in use 86% · your time last plan 24 of 25 min

## 3. Results by strategy
_station = buy and sell in the same hub · import = buy in Jita, ship, sell elsewhere · spec = bets ahead of patches. Realized stays at 0 until items actually sell._

| Strategy | Spent buying | Sold for | Fees | Realized profit |
|---|---|---|---|---|
| import | 4.86B | 2.52B | 720.36M | 157.63M |
| station | 2.13B | 1.70B | 156.54M | -51.03M |

## 4. Strategy experiments
_Separate pretend portfolios trading the same market with the same logins but different settings. Whichever wins for about 2 weeks gets adopted by the main one._

| Experiment | Kind | Net worth | Change | Liquidation | Realized profit | What it tests |
|---|---|---|---|---|---|---|
| main | main | 5.11B | +2.13% | 63% | 106.60M | current settings (drives INSTRUCTIONS.md) |
| control_fresh | regular | 5.26B | +5.18% | 83% | 259.17M | fresh 5B on current settings from 12-03: fair baseline for the fresh probes (main carries the 10-31 legacy lot) |
| start_1b | regular | 1.13B | +12.63% | 86% | 126.33M | 1B starting capital, normal sessions: the likely live start |
| imports_only | bold | 5.19B | +3.83% | 80% | 191.54M | BOLD (clock restarts 12-04: 0 trades to 12-03, see journal): no Jita station bids at all, so cash stays free for full import contracts (main: station -52M, import +173M) |
| start_1b_defer | regular | 1.03B | +2.94% | 99% | 29.44M | flex probe (12-10): 1B start + maint_defer_rate 5M/min: upkeep under 5 M/min waits until after new buys (start_1b spends 27-34% of capped sessions on it) |
| start_1b_imports | regular | 1.00B | +0.00% | 100% | 0.00 | probe (12-17): 1B start with imports allowed (import_min_nw 0.5B, hub dodixie): do imports pay at the likely live capital, and settle Q1 there? judged vs start_1b on return, liq, worst position |
| min_history_30 | regular | 4.98B | -0.47% | 88% | -23.37M | audit probe (12-14): pick_min_history_days 30: no new buys in items with <30 d of official history (main holds 0.96B = 19% NW in 6-day-old Wightstorm/Cryo items); judged vs control_fresh on realized, liq, worst position |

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
| Cryograph Resolver (jita) | 24 | 18 | 6.74M | 39.52M |
| Improved 'Guise' Cloaking Device II (amarr) | 0 | 2 | 1.79M | 31.97M |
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
| jita | 5.47T | 818 | 280.85M | - | - |
| amarr | 595.81B | 156 | 142.91M | 85 | 304.25M |
| dodixie | 174.18B | 13 | 21.71M | 76 | 380.62M |
| rens | 29.30B | 0 | - | 18 | 92.90M |
| hek | 62.39B | 6 | 15.87M | 43 | 155.24M |

## 8. Best items to trade inside Jita
_Buy at the highest buy price + 1 tick, sell at the lowest sell price − 1 tick. Margin is after all fees. On top = how much of the time between your logins our order would stay the best price before a rival undercuts it (sell side / buy side). Limited by = which resource it eats most: order slots, ISK, or your time._

| Item | Buy → sell price | Margin | Sold per day | On top (sell/buy) | Profit/day | Limited by |
|---|---|---|---|---|---|---|
| Vigilance Resonance Key | 18.05M → 24.32M | 26.7% | 3.1 | 23% / 23% | 14.58M | ISK |
| Cryostatic Estimator | 2.12M → 2.99M | 32.5% | 20.6 | 21% / 21% | 13.80M | time |
| Gravid 100MN Afterburner Mutaplasmid | 15.82M → 25.67M | 52.9% | 1.5 | 22% / 22% | 12.71M | time |
| XL Torpedo Launcher II | 150.60M → 196.10M | 22.4% | 0.5 | 24% / 22% | 17.27M | ISK |
| Angel Dynamic Calibrator | 6.61M → 10.49M | 49.5% | 2.9 | 46% / 52% | 9.43M | time |
| Energy Neutralization Burst Projector | 97.37M → 142.60M | 37.8% | 0.2 | 64% / 78% | 7.88M | time |
| 'Aura' Warp Core Stabilizer I | 91.04M → 126.90M | 31.1% | 0.3 | 56% / 65% | 8.12M | time |
| Standup Layered Armor Plating II | 152.70M → 202.80M | 24.8% | 0.2 | 46% / 50% | 8.88M | time |
| Mid-grade Rapture Gamma | 121.90M → 153.60M | 18.4% | 0.3 | 50% / 82% | 7.62M | time |
| Large Moon Ore Compressor I | 75.44M → 93.00M | 15.8% | 0.8 | 24% / 47% | 9.37M | time |
| Low-grade Nomad Epsilon | 85.57M → 141.70M | 56.0% | 0.2 | 53% / 25% | 9.08M | time |
| Entosis Link II | 123.40M → 168.30M | 28.2% | 0.3 | 26% / 55% | 8.90M | time |

## 9. Best items to import Jita → Amarr
_Buy from Jita sellers, ship by courier, sell just under the cheapest seller there. Margin is after shipping and fees. m³ = cargo volume per unit._

| Item | Jita price → sell price | m³ | Margin | Sold per day | On top | Profit/day | Limited by |
|---|---|---|---|---|---|---|---|
| Low-grade Amulet Omega | 167.50M → 319.50M | 1.0 | 76.8% | 0.2 | 81% | 30.51M | time |
| Outrider | 64.88M → 101.20M | 5,000.0 | 39.9% | 1.0 | 24% | 24.39M | ISK |
| Tornado Fleet Issue | 147.00M → 216.90M | 15,000.0 | 29.1% | 0.6 | 64% | 26.21M | ISK |
| Medium Core Defense Field Purger II | 18.82M → 26.09M | 10.0 | 27.3% | 4.4 | 23% | 22.56M | ISK |
| Medium Semiconductor Memory Cell II | 24.81M → 33.82M | 10.0 | 25.1% | 1.7 | 22% | 10.59M | time |
| Jackdaw | 67.98M → 88.79M | 5,000.0 | 16.1% | 1.0 | 22% | 11.20M | ISK |
| Federation Navy 5MN Microwarpdrive | 27.90M → 43.90M | 10.0 | 45.1% | 0.7 | 70% | 8.21M | time |
| Legion Defensive - Covert Reconfiguration | 39.78M → 58.31M | 40.0 | 34.8% | 0.7 | 23% | 9.09M | time |
| Caldari Navy Mjolnir Heavy Missile | 1.20k → 1.54k | 0.0 | 17.4% | 43865.0 | 25% | 9.01M | time |
| Mobile Cynosural Beacon | 31.98M → 40.83M | 400.0 | 16.8% | 3.7 | 47% | 19.59M | ISK |
| Corelum B-Type Medium Armor Repairer | 127.50M → 155.90M | 10.0 | 11.7% | 0.8 | 51% | 11.88M | ISK |
| Mamba | 115.00M → 140.30M | 5,000.0 | 11.3% | 0.5 | 65% | 6.51M | ISK |

## 10. Cornering watchlist (read-only, nothing is traded)
_Items where buying out the cheapest few sell orders and relisting higher would pay on paper. We only watch them, to learn whether such prices hold or get undercut._

| Hub | Item | Cheapest now | Buy out | Cost | Relist at | Paper profit | Return | Days to sell | Rival updates/day |
|---|---|---|---|---|---|---|---|---|---|
| jita | True Chaos - Unlimited | 100.00M | 1 orders / 4 units | 400.00M | 160.10M | 209.18M | 52% | 2.5 | 2.9 |
| jita | Vorton Arc Guidance | 32.90M | 4 orders / 11 units | 370.28M | 50.99M | 163.27M | 44% | 3.2 | 1.9 |
| jita | Abyssal Ore Processing | 24.30M | 2 orders / 13 units | 316.20M | 36.63M | 136.78M | 43% | 2.3 | 1.2 |
| jita | Gistii C-Type 5MN Microwarpdrive | 51.01M | 5 orders / 7 units | 365.35M | 73.68M | 125.27M | 34% | 8.2 | 2.2 |
| jita | Glorified Gravid Ballistic Control System Mutaplasmid | 45.00M | 8 orders / 8 units | 385.87M | 66.99M | 123.92M | 32% | 2.4 | 1.8 |
| jita | Federation Navy Thorium Charge L | 993.00 | 4 orders / 313,740 units | 332.95M | 1.52k | 121.28M | 36% | 7.1 | 0.8 |
| jita | Non-CS Crystals | 4.78 | 8 orders / 55,923,780 units | 278.05M | 7.48 | 119.86M | 43% | 2.9 | 2.2 |
| jita | Inherent Implants 'Squire' Capacitor Systems Operation EO-602 | 6.48M | 3 orders / 42 units | 272.12M | 9.70M | 115.54M | 42% | 4.5 | 0.7 |
| jita | Zainou 'Snapshot' Auto-Targeting Explosion Radius FR-1003 | 19.60M | 1 orders / 12 units | 235.20M | 30.55M | 113.53M | 48% | 3.0 | 0.8 |
| jita | Large Graviton Smartbomb I | 849.30k | 5 orders / 313 units | 265.93M | 1.27M | 112.20M | 42% | 10.0 | 0.8 |

## 11. Data health
_Is the market data flowing? Orders = orders seen in the station · Hours today = hours of data collected since 00:00 UTC · Trades seen = trades inferred since the last snapshot. Any note means something went wrong._

| Hub | Orders | Hours today | Trades seen | Note |
|---|---|---|---|---|
| jita | 378,857 | 7.5 | 7,686 |  |
| amarr | 134,560 | 7.5 | 2,112 |  |
| dodixie | 74,055 | 7.5 | 934 |  |
| rens | 34,720 | 7.5 | 364 |  |
| hek | 43,420 | 7.5 | 708 |  |

_This run took 72 s (market data 30 s, stats and character 7 s, experiments 31 s, main portfolio 3 s, cornering scan 0 s, ESI back-off 0 s; 1,466 ESI calls). A slow run usually means ESI rate limits (back-off) or a first-time lookup of many item types._
