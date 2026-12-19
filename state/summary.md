# Summary · Sat 19 Dec 02:00 PST

Updated every ~2 hours. **Your real character** is the first section; everything after it is the **practice trader** (pretend ISK, real market data). Each section starts with a line on how to read it.

## ⚠ Alerts
_Automatic red flags from this run. The daily analysis must deal with each one: fix it, or explain why it's fine._


- 🟠 Liquidation value is 63% of net worth (3.20B of 5.10B): much of the stock couldn't be sold quickly without a big loss. _(open 44 days)_
- 🟠 Golem Exoplanets Hunter SKIN is 8.0% of net worth (409.06M). _(open 5 days)_
- 🟠 Typhoon Fleet Issue Capsuleer Elite XX SKIN is 8.6% of net worth (440.10M). _(open 44 days)_
- 🟠 Sell order for Shrapnel Bomb in amarr still has 22 left after 32 days. _(open 25 days)_
- 🔵 10,000 unallocated SP on the trading character. _(open 17 days)_
- 🔵 Sell order for State Security Token in jita still has 1 left after 15 days (small: under the dust line). _(open 8 days)_
- 🔵 Sell order for Dual Heavy Pulse Laser II in amarr still has 12 left after 8 days (repriced 2 d ago: step-down working).
- 🔵 Sell order for Exigent Medium Drone Firepower Mutaplasmid in amarr still has 5 left after 8 days (repriced 2 d ago: step-down working).
- 🔵 Sell order for 'Cartel' Power Diagnostic System I in amarr still has 7 left after 43 days (repriced 2 d ago: step-down working). _(open 35 days)_
- 🔵 Sell order for Limited Expanded 'Archiver' Cargo in amarr still has 1 left after 32 days (repriced 2 d ago: step-down working). _(open 25 days)_
- 🔵 Sell order for Caldari Drone Specialization in amarr still has 3 left after 32 days (repriced 4 d ago: step-down working). _(open 25 days)_
- 🔵 Sell order for Legion Mjolnir Auto-Targeting Light Missile in amarr still has 128 left after 32 days (small: under the dust line). _(open 25 days)_
- 🔵 13 × Quantum Microprocessor unsold in the amarr hangar for 8 days.
- 🔵 2 × Photonic Metamaterials unsold in the amarr hangar for 8 days.
- 🔵 1 × Compressed Raspite X-Grade unsold in the amarr hangar for 8 days.
- 🔵 1 × Cartesian Temporal Coordinator unsold in the jita hangar for 20 days. _(open 11 days)_
- 🔵 629 × Compressed Brimful Bitumens unsold in the jita hangar for 10 days. _(open 3 days)_
- 🔵 5 × Compressed Veldspar IV-Grade unsold in the jita hangar for 11 days. _(open 4 days)_
- 🔵 41 × Compressed Mercoxit II-Grade unsold in the jita hangar for 26 days. _(open 19 days)_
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

- **Net worth:** 5.10B (+2.06% in 51.7 days) · liquidation 3.20B
- **Where the ISK is:** cash 703.33M · locked in buy orders 496.30M · stock 3.40B · on a courier 505.60M
- **Profit so far (realized):** 103.11M. That's completed sales minus every fee paid. Fees: broker 274.12M, relist 119.77M, sales tax 141.79M, courier 483.00M
- **Location:** jita · import hub amarr · shipments on the way 1
- **What's limiting profit** (near 100% = the bottleneck): order slots 42/113 · ISK in use 86% · your time last plan 23 of 25 min

## 3. Results by strategy
_station = buy and sell in the same hub · import = buy in Jita, ship, sell elsewhere · spec = bets ahead of patches. Realized stays at 0 until items actually sell._

| Strategy | Spent buying | Sold for | Fees | Realized profit |
|---|---|---|---|---|
| import | 4.86B | 2.51B | 720.36M | 157.15M |
| station | 2.13B | 1.69B | 156.54M | -54.04M |

## 4. Strategy experiments
_Separate pretend portfolios trading the same market with the same logins but different settings. Whichever wins for about 2 weeks gets adopted by the main one._

| Experiment | Kind | Net worth | Change | Liquidation | Realized profit | What it tests |
|---|---|---|---|---|---|---|
| main | main | 5.10B | +2.06% | 63% | 103.11M | current settings (drives INSTRUCTIONS.md) |
| control_fresh | regular | 5.26B | +5.12% | 82% | 256.08M | fresh 5B on current settings from 12-03: fair baseline for the fresh probes (main carries the 10-31 legacy lot) |
| start_1b | regular | 1.13B | +12.63% | 86% | 126.28M | 1B starting capital, normal sessions: the likely live start |
| imports_only | bold | 5.18B | +3.70% | 79% | 184.89M | BOLD (clock restarts 12-04: 0 trades to 12-03, see journal): no Jita station bids at all, so cash stays free for full import contracts (main: station -52M, import +173M) |
| start_1b_defer | regular | 1.03B | +2.94% | 100% | 29.44M | flex probe (12-10): 1B start + maint_defer_rate 5M/min: upkeep under 5 M/min waits until after new buys (start_1b spends 27-34% of capped sessions on it) |
| start_1b_imports | regular | 1.00B | +0.00% | 100% | 0.00 | probe (12-17): 1B start with imports allowed (import_min_nw 0.5B, hub dodixie): do imports pay at the likely live capital, and settle Q1 there? judged vs start_1b on return, liq, worst position |
| min_history_30 | regular | 4.98B | -0.47% | 87% | -23.37M | audit probe (12-14): pick_min_history_days 30: no new buys in items with <30 d of official history (main holds 0.96B = 19% NW in 6-day-old Wightstorm/Cryo items); judged vs control_fresh on realized, liq, worst position |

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
| Cryograph Resolver (jita) | 24 | 17 | 6.74M | 37.03M |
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
| jita | 5.39T | 732 | 282.20M | - | - |
| amarr | 606.26B | 173 | 150.90M | 110 | 397.61M |
| dodixie | 177.08B | 16 | 30.10M | 81 | 431.43M |
| rens | 27.87B | 1 | 850.44k | 21 | 99.30M |
| hek | 65.20B | 5 | 9.33M | 40 | 190.93M |

## 8. Best items to trade inside Jita
_Buy at the highest buy price + 1 tick, sell at the lowest sell price − 1 tick. Margin is after all fees. On top = how much of the time between your logins our order would stay the best price before a rival undercuts it (sell side / buy side). Limited by = which resource it eats most: order slots, ISK, or your time._

| Item | Buy → sell price | Margin | Sold per day | On top (sell/buy) | Profit/day | Limited by |
|---|---|---|---|---|---|---|
| XL Torpedo Launcher II | 147.10M → 197.60M | 26.3% | 0.5 | 24% / 22% | 19.36M | ISK |
| Glorified Unstable Entropic Radiation Sink Mutaplasmid | 241.20M → 359.80M | 40.4% | 0.1 | 49% / 47% | 11.23M | time |
| Inherent Implants 'Squire' Capacitor Management EM-804 | 76.62M → 140.60M | 73.1% | 0.2 | 25% / 23% | 12.94M | time |
| Vigilance Resonance Key | 18.10M → 23.96M | 24.4% | 3.8 | 23% / 23% | 16.17M | ISK |
| Large Moon Ore Compressor I | 75.24M → 93.59M | 16.8% | 0.9 | 24% / 47% | 10.66M | ISK |
| Mid-grade Talisman Omega | 242.40M → 306.20M | 18.7% | 0.2 | 67% / 59% | 8.46M | time |
| Gravid 100MN Afterburner Mutaplasmid | 15.52M → 26.03M | 58.0% | 1.2 | 22% / 22% | 10.66M | time |
| Heavy Metals | 2.22 → 4.05 | 72.0% | 5584712.3 | 48% / 51% | 8.85M | time |
| Energy Neutralization Burst Projector | 97.38M → 142.60M | 37.8% | 0.2 | 51% / 77% | 7.72M | time |
| Imperial Navy 200mm Steel Plates | 9.42M → 11.98M | 19.5% | 4.7 | 47% / 51% | 8.44M | time |
| Caldari Navy Antimatter Charge L | 6.61k → 8.62k | 22.6% | 6850.5 | 22% / 21% | 9.86M | time |
| Mid-grade Rapture Gamma | 121.90M → 153.80M | 18.5% | 0.4 | 49% / 77% | 8.82M | ISK |

## 9. Best items to import Jita → Amarr
_Buy from Jita sellers, ship by courier, sell just under the cheapest seller there. Margin is after shipping and fees. m³ = cargo volume per unit._

| Item | Jita price → sell price | m³ | Margin | Sold per day | On top | Profit/day | Limited by |
|---|---|---|---|---|---|---|---|
| Loki Defensive - Adaptive Defense Node | 41.76M → 83.85M | 40.0 | 86.4% | 0.5 | 23% | 19.18M | time |
| Medium Auxiliary Nano Pump II | 14.09M → 21.16M | 10.0 | 38.3% | 3.6 | 21% | 19.08M | time |
| Legion Mjolnir Auto-Targeting Heavy Missile | 1.79k → 3.99k | 0.0 | 107.7% | 8099.4 | 51% | 15.54M | time |
| Tornado Fleet Issue | 147.00M → 212.60M | 15,000.0 | 26.3% | 0.6 | 64% | 23.32M | ISK |
| Outrider | 63.00M → 91.95M | 5,000.0 | 30.1% | 0.9 | 24% | 15.94M | ISK |
| Pilgrim | 117.60M → 161.10M | 10,000.0 | 20.9% | 0.5 | 47% | 12.78M | ISK |
| Mid-grade Virtue Alpha | 77.75M → 116.60M | 1.0 | 38.1% | 0.4 | 27% | 11.92M | time |
| Large Disintegrator Specialization | 101.80M → 139.60M | 0.0 | 25.8% | 0.7 | 51% | 18.90M | ISK |
| Gistum A-Type Multispectrum Shield Hardener | 987.00M → 1.28B | 5.0 | 19.1% | 0.2 | 48% | 39.76M | ISK |
| Heavy Pulse Laser II | 2.03M → 2.95M | 10.0 | 33.7% | 15.8 | 24% | 10.72M | time |
| Federation Navy 5MN Microwarpdrive | 28.00M → 43.95M | 10.0 | 44.7% | 0.7 | 86% | 9.05M | time |
| Core Temperature Regulator | 3.37M → 4.36M | 180.0 | 17.4% | 22.4 | 46% | 12.92M | ISK |

## 10. Cornering watchlist (read-only, nothing is traded)
_Items where buying out the cheapest few sell orders and relisting higher would pay on paper. We only watch them, to learn whether such prices hold or get undercut._

| Hub | Item | Cheapest now | Buy out | Cost | Relist at | Paper profit | Return | Days to sell | Rival updates/day |
|---|---|---|---|---|---|---|---|---|---|
| rens | Scourge Rage Heavy Assault Missile | 118.80 | 4 orders / 591,676 units | 77.06M | 9.12k | 5.06B | 6561% | 8.2 | 0.3 |
| jita | Vorton Arc Guidance | 32.90M | 4 orders / 11 units | 370.28M | 51.00M | 163.37M | 44% | 2.8 | 1.9 |
| jita | Federation Navy Thorium Charge L | 993.00 | 4 orders / 379,552 units | 398.31M | 1.51k | 145.80M | 37% | 8.4 | 0.8 |
| jita | Inherent Implants 'Squire' Capacitor Systems Operation EO-602 | 6.48M | 2 orders / 47 units | 304.52M | 9.70M | 129.20M | 42% | 5.2 | 0.5 |
| jita | Glorified Gravid Ballistic Control System Mutaplasmid | 47.00M | 8 orders / 8 units | 387.87M | 66.86M | 120.93M | 31% | 2.3 | 2.2 |
| jita | Non-CS Crystals | 4.98 | 5 orders / 55,896,778 units | 279.53M | 7.48 | 118.19M | 42% | 2.6 | 1.6 |
| jita | Coreli C-Type Multispectrum Coating | 67.00M | 3 orders / 5 units | 385.27M | 104.20M | 110.33M | 29% | 1.6 | 1.9 |
| dodixie | Hyperspherical Housing | 65.00k | 2 orders / 4,674 units | 304.89M | 92.66k | 107.09M | 35% | 5.7 | 1.6 |
| jita | Dread Guristas Nova Light Missile | 48.21k | 3 orders / 6,321 units | 321.06M | 71.05k | 106.16M | 33% | 9.5 | 0.5 |
| jita | Takmahl Fractal Sheet | 3.12M | 12 orders / 105 units | 341.65M | 4.45M | 102.82M | 30% | 6.6 | 1.6 |

## 11. Data health
_Is the market data flowing? Orders = orders seen in the station · Hours today = hours of data collected since 00:00 UTC · Trades seen = trades inferred since the last snapshot. Any note means something went wrong._

| Hub | Orders | Hours today | Trades seen | Note |
|---|---|---|---|---|
| jita | 379,146 | 10.3 | 7,737 |  |
| amarr | 133,622 | 10.3 | 2,312 |  |
| dodixie | 73,734 | 10.3 | 947 |  |
| rens | 34,803 | 10.3 | 333 |  |
| hek | 43,442 | 10.3 | 673 |  |

_This run took 43 s (market data 20 s, stats and character 5 s, experiments 16 s, main portfolio 1 s, cornering scan 0 s, ESI back-off 0 s; 1,435 ESI calls). A slow run usually means ESI rate limits (back-off) or a first-time lookup of many item types._
