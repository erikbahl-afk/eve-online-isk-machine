# Summary · Sun 20 Dec 10:00 PST

Updated every ~2 hours. **Your real character** is the first section; everything after it is the **practice trader** (pretend ISK, real market data). Each section starts with a line on how to read it.

## ⚠ Alerts
_Automatic red flags from this run. The daily analysis must deal with each one: fix it, or explain why it's fine._


- 🟠 Liquidation value is 63% of net worth (3.24B of 5.11B): much of the stock couldn't be sold quickly without a big loss. _(open 45 days)_
- 🟠 Golem Exoplanets Hunter SKIN is 8.0% of net worth (409.06M). _(open 6 days)_
- 🟠 Typhoon Fleet Issue Capsuleer Elite XX SKIN is 8.6% of net worth (440.10M). _(open 45 days)_
- 🔵 10,000 unallocated SP on the trading character. _(open 18 days)_
- 🔵 Sell order for State Security Token in jita still has 1 left after 16 days (small: under the dust line). _(open 9 days)_
- 🔵 Sell order for Dual Heavy Pulse Laser II in amarr still has 12 left after 9 days (repriced 4 d ago: step-down working). _(open 2 days)_
- 🔵 Sell order for Exigent Medium Drone Firepower Mutaplasmid in amarr still has 5 left after 9 days (repriced 4 d ago: step-down working). _(open 2 days)_
- 🔵 Sell order for 'Cartel' Power Diagnostic System I in amarr still has 7 left after 45 days (repriced 4 d ago: step-down working). _(open 37 days)_
- 🔵 Sell order for Limited Expanded 'Archiver' Cargo in amarr still has 1 left after 33 days (repriced 4 d ago: step-down working). _(open 26 days)_
- 🔵 Sell order for Caldari Drone Specialization in amarr still has 2 left after 33 days (repriced 5 d ago: step-down working). _(open 26 days)_
- 🔵 Sell order for Legion Mjolnir Auto-Targeting Light Missile in amarr still has 128 left after 33 days (small: under the dust line). _(open 26 days)_
- 🔵 Sell order for Shrapnel Bomb in amarr still has 20 left after 33 days (small: under the dust line). _(open 26 days)_
- 🔵 13 × Quantum Microprocessor unsold in the amarr hangar for 9 days. _(open 2 days)_
- 🔵 2 × Photonic Metamaterials unsold in the amarr hangar for 9 days. _(open 2 days)_
- 🔵 1 × Compressed Raspite X-Grade unsold in the amarr hangar for 9 days. _(open 2 days)_
- 🔵 1 × Cartesian Temporal Coordinator unsold in the jita hangar for 22 days. _(open 13 days)_
- 🔵 629 × Compressed Brimful Bitumens unsold in the jita hangar for 11 days. _(open 4 days)_
- 🔵 5 × Compressed Veldspar IV-Grade unsold in the jita hangar for 13 days. _(open 6 days)_
- 🔵 41 × Compressed Mercoxit II-Grade unsold in the jita hangar for 27 days. _(open 20 days)_
- 🔵 1 × Compressed Mordunium IV-Grade unsold in the jita hangar for 13 days. _(open 6 days)_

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

- **Net worth:** 5.11B (+2.18% in 53.0 days) · liquidation 3.24B
- **Where the ISK is:** cash 727.59M · locked in buy orders 496.30M · stock 3.89B · on a courier 0.00
- **Profit so far (realized):** 109.09M. That's completed sales minus every fee paid. Fees: broker 274.12M, relist 119.77M, sales tax 142.64M, courier 483.00M
- **Location:** jita · import hub amarr · shipments on the way 0
- **What's limiting profit** (near 100% = the bottleneck): order slots 41/113 · ISK in use 86% · your time last plan 24 of 25 min

## 3. Results by strategy
_station = buy and sell in the same hub · import = buy in Jita, ship, sell elsewhere · spec = bets ahead of patches. Realized stays at 0 until items actually sell._

| Strategy | Spent buying | Sold for | Fees | Realized profit |
|---|---|---|---|---|
| import | 4.86B | 2.52B | 720.36M | 157.63M |
| station | 2.13B | 1.71B | 156.54M | -48.55M |

## 4. Strategy experiments
_Separate pretend portfolios trading the same market with the same logins but different settings. Whichever wins for about 2 weeks gets adopted by the main one._

| Experiment | Kind | Net worth | Change | Liquidation | Realized profit | What it tests |
|---|---|---|---|---|---|---|
| main | main | 5.11B | +2.18% | 63% | 109.09M | current settings (drives INSTRUCTIONS.md) |
| control_fresh | regular | 5.29B | +5.76% | 84% | 287.88M | fresh 5B on current settings from 12-03: fair baseline for the fresh probes (main carries the 10-31 legacy lot) |
| start_1b | regular | 1.13B | +12.63% | 86% | 126.33M | 1B starting capital, normal sessions: the likely live start |
| imports_only | bold | 5.19B | +3.83% | 80% | 191.55M | BOLD (clock restarts 12-04: 0 trades to 12-03, see journal): no Jita station bids at all, so cash stays free for full import contracts (main: station -52M, import +173M) |
| start_1b_defer | regular | 1.03B | +2.94% | 99% | 29.44M | flex probe (12-10): 1B start + maint_defer_rate 5M/min: upkeep under 5 M/min waits until after new buys (start_1b spends 27-34% of capped sessions on it) |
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
| Cryograph Resolver (jita) | 24 | 19 | 6.74M | 42.01M |
| Limited Expanded 'Archiver' Cargo (amarr) | 0 | 2 | 4.73M | 39.87M |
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
| jita | 5.54T | 834 | 305.53M | - | - |
| amarr | 610.00B | 141 | 136.15M | 73 | 314.84M |
| dodixie | 182.50B | 10 | 20.48M | 72 | 307.64M |
| rens | 30.74B | 1 | 2.46M | 17 | 84.69M |
| hek | 65.80B | 4 | 11.74M | 42 | 148.99M |

## 8. Best items to trade inside Jita
_Buy at the highest buy price + 1 tick, sell at the lowest sell price − 1 tick. Margin is after all fees. On top = how much of the time between your logins our order would stay the best price before a rival undercuts it (sell side / buy side). Limited by = which resource it eats most: order slots, ISK, or your time._

| Item | Buy → sell price | Margin | Sold per day | On top (sell/buy) | Profit/day | Limited by |
|---|---|---|---|---|---|---|
| Vigilance Resonance Key | 18.42M → 24.34M | 24.2% | 3.2 | 23% / 23% | 13.66M | ISK |
| Corelum A-Type Medium Remote Armor Repairer | 160.20M → 288.70M | 69.9% | 0.1 | 52% / 51% | 9.96M | time |
| Dark Blood Medium Energy Neutralizer | 98.81M → 124.80M | 18.6% | 0.6 | 28% / 68% | 10.20M | time |
| XL Torpedo Launcher II | 152.70M → 196.90M | 21.2% | 0.5 | 24% / 22% | 16.51M | ISK |
| 'Bailey' 1600mm Steel Plates | 46.13M → 61.53M | 25.4% | 0.9 | 26% / 46% | 10.39M | time |
| Moreau YC128 Campaign Bus | 145.60M → 180.10M | 16.2% | 0.4 | 52% / 45% | 9.71M | ISK |
| Entosis Link II | 124.00M → 168.30M | 27.6% | 0.3 | 26% / 52% | 9.84M | time |
| 50000MN Microwarpdrive I | 53.63M → 74.75M | 31.1% | 0.5 | 51% / 71% | 8.17M | time |
| 62588 | 20.00k → 25.37k | 19.2% | 2233.7 | 62% / 53% | 8.37M | time |
| Angel Dynamic Calibrator | 6.61M → 10.36M | 47.6% | 2.8 | 46% / 53% | 8.79M | time |
| Corelum C-Type Multispectrum Energized Membrane | 56.01M → 73.08M | 22.6% | 0.9 | 25% / 22% | 10.41M | time |
| Inherent Implants 'Noble' Hull Upgrades HG-1006 | 580.10M → 729.90M | 18.2% | 0.1 | 24% / 21% | 10.32M | time |

## 9. Best items to import Jita → Amarr
_Buy from Jita sellers, ship by courier, sell just under the cheapest seller there. Margin is after shipping and fees. m³ = cargo volume per unit._

| Item | Jita price → sell price | m³ | Margin | Sold per day | On top | Profit/day | Limited by |
|---|---|---|---|---|---|---|---|
| Low-grade Amulet Omega | 165.80M → 319.50M | 1.0 | 78.7% | 0.2 | 82% | 29.42M | time |
| Outrider | 59.00M → 101.70M | 5,000.0 | 54.6% | 1.0 | 24% | 31.57M | ISK |
| Tornado Fleet Issue | 146.00M → 216.90M | 15,000.0 | 30.0% | 0.6 | 65% | 25.67M | ISK |
| Large Disintegrator Specialization | 109.00M → 139.90M | 0.0 | 17.5% | 1.1 | 47% | 19.79M | ISK |
| Core Temperature Regulator | 3.36M → 4.35M | 180.0 | 17.3% | 24.5 | 46% | 14.05M | ISK |
| Zainou 'Deadeye' Missile Projection MP-705 | 122.60M → 167.00M | 1.0 | 25.0% | 0.7 | 57% | 20.83M | ISK |
| Legion Defensive - Covert Reconfiguration | 39.41M → 58.21M | 40.0 | 35.9% | 0.7 | 23% | 9.16M | time |
| Jackdaw | 67.95M → 88.00M | 5,000.0 | 15.1% | 1.0 | 22% | 9.71M | ISK |
| Inherent Implants 'Squire' Power Grid Management EG-605 | 119.80M → 153.80M | 1.0 | 17.5% | 0.4 | 49% | 8.98M | ISK |
| Federation Navy 5MN Microwarpdrive | 27.80M → 43.87M | 10.0 | 45.5% | 0.6 | 66% | 7.26M | time |
| Inherent Implants 'Noble' Repair Systems RS-605 | 120.90M → 154.40M | 1.0 | 16.9% | 0.3 | 88% | 6.55M | time |
| Zainou 'Deadeye' Target Navigation Prediction TN-905 | 119.10M → 145.60M | 1.0 | 11.7% | 0.6 | 51% | 8.07M | ISK |

## 10. Cornering watchlist (read-only, nothing is traded)
_Items where buying out the cheapest few sell orders and relisting higher would pay on paper. We only watch them, to learn whether such prices hold or get undercut._

| Hub | Item | Cheapest now | Buy out | Cost | Relist at | Paper profit | Return | Days to sell | Rival updates/day |
|---|---|---|---|---|---|---|---|---|---|
| jita | Gistii C-Type 5MN Microwarpdrive | 51.01M | 5 orders / 7 units | 365.35M | 73.68M | 125.27M | 34% | 8.8 | 2.0 |
| jita | Hexfold Terror - Unlimited | 97.50M | 2 orders / 2 units | 217.50M | 179.90M | 124.76M | 57% | 6.5 | 0.3 |
| amarr | Rapid Deployment Charge | 639.70 | 10 orders / 347,357 units | 234.35M | 1.08k | 123.83M | 53% | 9.1 | 2.2 |
| jita | Jump Drive Operation | 10.70M | 4 orders / 26 units | 293.44M | 16.78M | 121.57M | 41% | 5.4 | 2.2 |
| jita | Large Graviton Smartbomb I | 849.20k | 5 orders / 301 units | 255.73M | 1.27M | 108.19M | 42% | 10.0 | 0.9 |
| jita | Abyssal Ore Processing | 24.30M | 2 orders / 10 units | 243.30M | 36.62M | 105.05M | 43% | 1.8 | 1.1 |
| jita | Non-CS Crystals | 4.89 | 7 orders / 48,246,587 units | 241.35M | 7.47 | 101.48M | 42% | 2.5 | 2.2 |
| jita | Large Artillery Specialization | 9.40M | 5 orders / 37 units | 363.05M | 13.13M | 99.08M | 27% | 9.9 | 2.6 |
| jita | Federation Navy Thorium Charge L | 993.00 | 4 orders / 263,208 units | 282.78M | 1.52k | 97.55M | 34% | 5.8 | 0.9 |
| jita | Inherent Implants 'Squire' Capacitor Systems Operation EO-602 | 6.48M | 2 orders / 33 units | 213.81M | 9.70M | 90.81M | 42% | 3.5 | 0.6 |

## 11. Data health
_Is the market data flowing? Orders = orders seen in the station · Hours today = hours of data collected since 00:00 UTC · Trades seen = trades inferred since the last snapshot. Any note means something went wrong._

| Hub | Orders | Hours today | Trades seen | Note |
|---|---|---|---|---|
| jita | 381,584 | 19.5 | 10,142 |  |
| amarr | 135,169 | 19.5 | 2,881 |  |
| dodixie | 74,510 | 19.5 | 1,759 |  |
| rens | 34,869 | 19.5 | 634 |  |
| hek | 43,536 | 19.5 | 828 |  |

_This run took 94 s (market data 38 s, stats and character 19 s, experiments 35 s, main portfolio 2 s, cornering scan 0 s, ESI back-off 1 s; 1,480 ESI calls). A slow run usually means ESI rate limits (back-off) or a first-time lookup of many item types._
