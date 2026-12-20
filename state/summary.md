# Summary · Sun 20 Dec 08:00 PST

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
- 🔵 1 × Cartesian Temporal Coordinator unsold in the jita hangar for 21 days. _(open 13 days)_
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

- **Net worth:** 5.11B (+2.18% in 52.9 days) · liquidation 3.24B
- **Where the ISK is:** cash 727.59M · locked in buy orders 496.30M · stock 3.89B · on a courier 0.00
- **Profit so far (realized):** 109.09M. That's completed sales minus every fee paid. Fees: broker 274.12M, relist 119.77M, sales tax 142.64M, courier 483.00M
- **Location:** jita · import hub amarr · shipments on the way 0
- **What's limiting profit** (near 100% = the bottleneck): order slots 41/113 · ISK in use 86% · your time last plan 25 of 25 min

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
| control_fresh | regular | 5.26B | +5.23% | 83% | 261.67M | fresh 5B on current settings from 12-03: fair baseline for the fresh probes (main carries the 10-31 legacy lot) |
| start_1b | regular | 1.13B | +12.63% | 86% | 126.33M | 1B starting capital, normal sessions: the likely live start |
| imports_only | bold | 5.19B | +3.83% | 80% | 191.55M | BOLD (clock restarts 12-04: 0 trades to 12-03, see journal): no Jita station bids at all, so cash stays free for full import contracts (main: station -52M, import +173M) |
| start_1b_defer | regular | 1.03B | +2.94% | 99% | 29.44M | flex probe (12-10): 1B start + maint_defer_rate 5M/min: upkeep under 5 M/min waits until after new buys (start_1b spends 27-34% of capped sessions on it) |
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
| jita | 5.54T | 839 | 286.12M | - | - |
| amarr | 607.95B | 141 | 134.05M | 75 | 302.42M |
| dodixie | 178.76B | 9 | 22.26M | 71 | 301.58M |
| rens | 30.40B | 1 | 2.49M | 17 | 83.91M |
| hek | 65.69B | 4 | 12.14M | 36 | 143.25M |

## 8. Best items to trade inside Jita
_Buy at the highest buy price + 1 tick, sell at the lowest sell price − 1 tick. Margin is after all fees. On top = how much of the time between your logins our order would stay the best price before a rival undercuts it (sell side / buy side). Limited by = which resource it eats most: order slots, ISK, or your time._

| Item | Buy → sell price | Margin | Sold per day | On top (sell/buy) | Profit/day | Limited by |
|---|---|---|---|---|---|---|
| Vigilance Resonance Key | 18.42M → 24.34M | 24.2% | 3.2 | 23% / 23% | 13.70M | ISK |
| XL Torpedo Launcher II | 152.10M → 196.90M | 21.6% | 0.5 | 24% / 22% | 17.02M | ISK |
| 'Bailey' 1600mm Steel Plates | 46.13M → 61.53M | 25.4% | 0.9 | 26% / 46% | 10.49M | time |
| Entosis Link II | 123.50M → 168.30M | 28.1% | 0.3 | 26% / 53% | 10.22M | time |
| Mysterious GalNet Crate II | 28.02M → 35.67M | 19.6% | 2.0 | 22% / 22% | 10.75M | time |
| 50000MN Microwarpdrive I | 53.63M → 74.75M | 31.1% | 0.5 | 51% / 70% | 8.25M | time |
| Corelum C-Type Multispectrum Energized Membrane | 55.97M → 72.93M | 22.4% | 0.9 | 25% / 22% | 10.44M | time |
| Mid-grade Talisman Omega | 244.10M → 306.10M | 17.8% | 0.2 | 68% / 60% | 7.85M | time |
| 93839 | 22.64M → 33.69M | 40.1% | 0.9 | 54% / 57% | 8.33M | time |
| Inherent Implants 'Noble' Hull Upgrades HG-1006 | 580.10M → 729.90M | 18.2% | 0.1 | 24% / 21% | 10.32M | time |
| Fierce Exotic Filament | 2.27M → 2.79M | 15.3% | 30.9 | 22% / 25% | 10.22M | time |
| Angel Dynamic Calibrator | 6.61M → 10.38M | 47.9% | 2.8 | 46% / 52% | 8.63M | time |

## 9. Best items to import Jita → Amarr
_Buy from Jita sellers, ship by courier, sell just under the cheapest seller there. Margin is after shipping and fees. m³ = cargo volume per unit._

| Item | Jita price → sell price | m³ | Margin | Sold per day | On top | Profit/day | Limited by |
|---|---|---|---|---|---|---|---|
| Low-grade Amulet Omega | 166.60M → 319.50M | 1.0 | 77.8% | 0.2 | 82% | 29.48M | time |
| Outrider | 59.00M → 101.40M | 5,000.0 | 54.1% | 1.0 | 24% | 30.83M | ISK |
| Tornado Fleet Issue | 147.00M → 216.90M | 15,000.0 | 29.1% | 0.6 | 65% | 25.18M | ISK |
| Large Disintegrator Specialization | 109.00M → 139.30M | 0.0 | 17.0% | 1.0 | 47% | 18.74M | ISK |
| Jackdaw | 67.00M → 88.08M | 5,000.0 | 16.8% | 1.0 | 22% | 10.84M | ISK |
| Zainou 'Deadeye' Missile Projection MP-705 | 122.70M → 167.00M | 1.0 | 24.9% | 0.7 | 57% | 20.97M | ISK |
| Legion Defensive - Covert Reconfiguration | 39.44M → 58.25M | 40.0 | 35.9% | 0.7 | 23% | 9.28M | time |
| Core Temperature Regulator | 3.36M → 4.34M | 180.0 | 17.0% | 14.7 | 28% | 8.23M | time |
| Federation Navy 5MN Microwarpdrive | 27.80M → 43.87M | 10.0 | 45.5% | 0.6 | 66% | 7.32M | time |
| Inherent Implants 'Noble' Repair Systems RS-605 | 120.90M → 154.40M | 1.0 | 16.9% | 0.3 | 87% | 6.60M | time |
| Legion Defensive - Nanobot Injector | 45.86M → 59.70M | 40.0 | 19.2% | 0.8 | 47% | 6.88M | ISK |
| Zainou 'Deadeye' Target Navigation Prediction TN-905 | 119.20M → 145.60M | 1.0 | 11.6% | 0.6 | 50% | 8.08M | ISK |

## 10. Cornering watchlist (read-only, nothing is traded)
_Items where buying out the cheapest few sell orders and relisting higher would pay on paper. We only watch them, to learn whether such prices hold or get undercut._

| Hub | Item | Cheapest now | Buy out | Cost | Relist at | Paper profit | Return | Days to sell | Rival updates/day |
|---|---|---|---|---|---|---|---|---|---|
| jita | Gistii C-Type 5MN Microwarpdrive | 51.01M | 5 orders / 7 units | 365.35M | 73.68M | 125.27M | 34% | 8.7 | 2.1 |
| jita | Hexfold Terror - Unlimited | 97.50M | 2 orders / 2 units | 217.50M | 179.90M | 124.76M | 57% | 6.5 | 0.3 |
| jita | Jump Drive Operation | 10.70M | 4 orders / 26 units | 293.44M | 16.78M | 121.57M | 41% | 5.3 | 2.2 |
| jita | Large Graviton Smartbomb I | 849.20k | 5 orders / 301 units | 255.73M | 1.27M | 108.19M | 42% | 9.9 | 0.9 |
| jita | Abyssal Ore Processing | 24.30M | 2 orders / 10 units | 243.30M | 36.62M | 105.05M | 43% | 1.8 | 1.2 |
| jita | Non-CS Crystals | 4.89 | 7 orders / 48,246,587 units | 241.35M | 7.47 | 101.48M | 42% | 2.5 | 2.2 |
| jita | Crucifier Navy Issue | 10.00M | 2 orders / 23 units | 229.97M | 14.98M | 97.78M | 43% | 4.0 | 2.3 |
| jita | Federation Navy Thorium Charge L | 993.00 | 4 orders / 263,208 units | 282.78M | 1.52k | 97.55M | 34% | 5.8 | 0.9 |
| jita | Vindicator Penumbral Shadows SKIN | 59.00M | 6 orders / 6 units | 375.01M | 81.72M | 91.41M | 24% | 9.7 | 1.4 |
| jita | Inherent Implants 'Squire' Capacitor Systems Operation EO-602 | 6.48M | 2 orders / 33 units | 213.81M | 9.70M | 90.81M | 42% | 3.5 | 0.6 |

## 11. Data health
_Is the market data flowing? Orders = orders seen in the station · Hours today = hours of data collected since 00:00 UTC · Trades seen = trades inferred since the last snapshot. Any note means something went wrong._

| Hub | Orders | Hours today | Trades seen | Note |
|---|---|---|---|---|
| jita | 380,808 | 17.5 | 5,361 |  |
| amarr | 135,083 | 17.5 | 1,268 |  |
| dodixie | 74,660 | 17.5 | 547 |  |
| rens | 34,738 | 17.5 | 121 |  |
| hek | 43,513 | 17.5 | 319 |  |

_This run took 113 s (market data 62 s, stats and character 16 s, experiments 32 s, main portfolio 3 s, cornering scan 0 s, ESI back-off 2 s; 1,465 ESI calls). A slow run usually means ESI rate limits (back-off) or a first-time lookup of many item types._
