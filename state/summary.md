# Summary · Sat 19 Dec 06:00 PST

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
- 🔵 Sell order for 'Cartel' Power Diagnostic System I in amarr still has 7 left after 43 days (repriced 2 d ago: step-down working). _(open 36 days)_
- 🔵 Sell order for Limited Expanded 'Archiver' Cargo in amarr still has 1 left after 32 days (repriced 2 d ago: step-down working). _(open 25 days)_
- 🔵 Sell order for Caldari Drone Specialization in amarr still has 3 left after 32 days (repriced 4 d ago: step-down working). _(open 25 days)_
- 🔵 Sell order for Legion Mjolnir Auto-Targeting Light Missile in amarr still has 128 left after 32 days (small: under the dust line). _(open 25 days)_
- 🔵 13 × Quantum Microprocessor unsold in the amarr hangar for 8 days.
- 🔵 2 × Photonic Metamaterials unsold in the amarr hangar for 8 days.
- 🔵 1 × Compressed Raspite X-Grade unsold in the amarr hangar for 8 days.
- 🔵 1 × Cartesian Temporal Coordinator unsold in the jita hangar for 20 days. _(open 12 days)_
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

- **Net worth:** 5.10B (+2.06% in 51.8 days) · liquidation 3.20B
- **Where the ISK is:** cash 703.33M · locked in buy orders 496.30M · stock 3.90B · on a courier 0.00
- **Profit so far (realized):** 103.11M. That's completed sales minus every fee paid. Fees: broker 274.12M, relist 119.77M, sales tax 141.79M, courier 483.00M
- **Location:** jita · import hub amarr · shipments on the way 0
- **What's limiting profit** (near 100% = the bottleneck): order slots 42/113 · ISK in use 86% · your time last plan 24 of 25 min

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
| start_1b | regular | 1.13B | +12.63% | 86% | 126.32M | 1B starting capital, normal sessions: the likely live start |
| imports_only | bold | 5.18B | +3.70% | 80% | 184.89M | BOLD (clock restarts 12-04: 0 trades to 12-03, see journal): no Jita station bids at all, so cash stays free for full import contracts (main: station -52M, import +173M) |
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
| jita | 5.39T | 735 | 301.99M | - | - |
| amarr | 610.71B | 150 | 142.40M | 106 | 381.65M |
| dodixie | 176.65B | 13 | 28.16M | 92 | 358.39M |
| rens | 28.24B | 0 | - | 19 | 88.84M |
| hek | 65.55B | 3 | 6.42M | 37 | 176.19M |

## 8. Best items to trade inside Jita
_Buy at the highest buy price + 1 tick, sell at the lowest sell price − 1 tick. Margin is after all fees. On top = how much of the time between your logins our order would stay the best price before a rival undercuts it (sell side / buy side). Limited by = which resource it eats most: order slots, ISK, or your time._

| Item | Buy → sell price | Margin | Sold per day | On top (sell/buy) | Profit/day | Limited by |
|---|---|---|---|---|---|---|
| Glorified Unstable Entropic Radiation Sink Mutaplasmid | 241.50M → 359.30M | 40.0% | 0.1 | 48% / 47% | 12.15M | time |
| XL Torpedo Launcher II | 148.50M → 197.20M | 24.8% | 0.5 | 24% / 22% | 19.20M | ISK |
| Suspended Plasma | 2.69 → 4.98 | 74.6% | 4734721.1 | 51% / 53% | 9.42M | time |
| Large Moon Ore Compressor I | 75.24M → 93.23M | 16.4% | 0.9 | 24% / 48% | 10.15M | time |
| Mid-grade Talisman Omega | 242.40M → 306.20M | 18.7% | 0.2 | 67% / 59% | 8.32M | time |
| Gravid 100MN Afterburner Mutaplasmid | 15.55M → 26.03M | 57.7% | 1.2 | 22% / 22% | 10.76M | time |
| Standard Blue Pill Booster | 1.15M → 1.60M | 31.1% | 28.0 | 46% / 24% | 9.76M | time |
| Inherent Implants 'Squire' Capacitor Management EM-804 | 76.67M → 141.20M | 73.7% | 0.2 | 25% / 23% | 10.42M | time |
| Unstable Heat Sink Mutaplasmid | 48.67M → 70.68M | 36.6% | 0.9 | 21% / 21% | 15.08M | ISK |
| Blood Silver Tag | 1.51M → 3.00M | 87.2% | 6.6 | 48% / 49% | 8.59M | time |
| Compressed Ytirium IV-Grade | 408.30 → 512.90 | 18.0% | 116577.4 | 56% / 49% | 8.34M | time |
| Heavy Metals | 2.24 → 4.07 | 71.3% | 5382490.9 | 48% / 51% | 8.52M | time |

## 9. Best items to import Jita → Amarr
_Buy from Jita sellers, ship by courier, sell just under the cheapest seller there. Margin is after shipping and fees. m³ = cargo volume per unit._

| Item | Jita price → sell price | m³ | Margin | Sold per day | On top | Profit/day | Limited by |
|---|---|---|---|---|---|---|---|
| Outrider | 63.00M → 100.50M | 5,000.0 | 43.0% | 1.0 | 24% | 25.58M | ISK |
| Medium Auxiliary Nano Pump II | 13.95M → 21.00M | 10.0 | 38.6% | 3.6 | 21% | 18.98M | time |
| Loki Defensive - Adaptive Defense Node | 41.67M → 83.85M | 40.0 | 86.8% | 0.5 | 23% | 18.74M | time |
| Legion Mjolnir Auto-Targeting Heavy Missile | 1.79k → 3.99k | 0.0 | 107.6% | 7897.4 | 51% | 15.14M | time |
| Tornado Fleet Issue | 146.80M → 212.60M | 15,000.0 | 26.5% | 0.6 | 64% | 23.10M | ISK |
| Heavy Pulse Laser II | 1.90M → 2.94M | 10.0 | 42.7% | 15.7 | 24% | 12.59M | time |
| Large Disintegrator Specialization | 101.10M → 139.60M | 0.0 | 26.7% | 0.7 | 50% | 19.76M | ISK |
| Mid-grade Virtue Alpha | 77.75M → 116.10M | 1.0 | 37.4% | 0.4 | 27% | 11.42M | time |
| Core Temperature Regulator | 3.33M → 4.36M | 180.0 | 18.7% | 21.9 | 46% | 13.50M | ISK |
| Federation Navy 5MN Microwarpdrive | 28.00M → 43.95M | 10.0 | 44.7% | 0.7 | 87% | 8.88M | time |
| Legion Defensive - Nanobot Injector | 45.97M → 58.46M | 40.0 | 16.4% | 1.5 | 48% | 11.43M | ISK |
| Corelum C-Type Medium Armor Repairer | 76.49M → 105.90M | 10.0 | 27.1% | 0.4 | 25% | 8.95M | time |

## 10. Cornering watchlist (read-only, nothing is traded)
_Items where buying out the cheapest few sell orders and relisting higher would pay on paper. We only watch them, to learn whether such prices hold or get undercut._

| Hub | Item | Cheapest now | Buy out | Cost | Relist at | Paper profit | Return | Days to sell | Rival updates/day |
|---|---|---|---|---|---|---|---|---|---|
| jita | Vorton Arc Guidance | 32.90M | 4 orders / 11 units | 370.28M | 51.00M | 163.37M | 44% | 2.9 | 1.8 |
| jita | Federation Navy Thorium Charge L | 993.00 | 4 orders / 377,212 units | 395.98M | 1.51k | 144.76M | 37% | 8.5 | 0.8 |
| jita | Glorified Gravid Ballistic Control System Mutaplasmid | 47.00M | 8 orders / 8 units | 387.87M | 66.86M | 120.93M | 31% | 2.5 | 2.1 |
| jita | Heavy Interdiction Cruisers | 37.00M | 3 orders / 10 units | 403.50M | 55.00M | 119.69M | 30% | 4.5 | 1.2 |
| jita | Inherent Implants 'Squire' Capacitor Systems Operation EO-602 | 6.48M | 2 orders / 42 units | 272.12M | 9.70M | 115.50M | 42% | 4.6 | 0.5 |
| jita | Vedmak Unbridled Glory SKIN | 16.99M | 7 orders / 10 units | 219.04M | 34.99M | 113.80M | 52% | 9.3 | 1.8 |
| jita | Crucifier Navy Issue | 10.00M | 2 orders / 23 units | 229.97M | 14.97M | 97.56M | 42% | 3.6 | 2.6 |
| jita | Large Graviton Smartbomb I | 849.40k | 4 orders / 267 units | 226.86M | 1.27M | 95.70M | 42% | 8.9 | 0.7 |
| amarr | 'Executive' Remote Sensor Dampener | 93.92M | 3 orders / 3 units | 281.79M | 131.50M | 93.48M | 33% | 3.7 | 1.2 |
| jita | Standup M-Set Energy Neutralizer Economy I | 111.00M | 2 orders / 3 units | 336.20M | 149.90M | 91.58M | 27% | 3.1 | 1.4 |

## 11. Data health
_Is the market data flowing? Orders = orders seen in the station · Hours today = hours of data collected since 00:00 UTC · Trades seen = trades inferred since the last snapshot. Any note means something went wrong._

| Hub | Orders | Hours today | Trades seen | Note |
|---|---|---|---|---|
| jita | 379,755 | 14.3 | 4,197 |  |
| amarr | 133,963 | 14.3 | 893 |  |
| dodixie | 73,735 | 14.3 | 480 |  |
| rens | 34,849 | 14.3 | 164 |  |
| hek | 43,364 | 14.3 | 217 |  |

_This run took 73 s (market data 35 s, stats and character 7 s, experiments 28 s, main portfolio 2 s, cornering scan 0 s, ESI back-off 0 s; 1,455 ESI calls). A slow run usually means ESI rate limits (back-off) or a first-time lookup of many item types._
