# Summary · Fri 18 Dec 21:13 PST

Updated every ~2 hours. **Your real character** is the first section; everything after it is the **practice trader** (pretend ISK, real market data). Each section starts with a line on how to read it.

## ⚠ Alerts
_Automatic red flags from this run. The daily analysis must deal with each one: fix it, or explain why it's fine._


- 🟠 Liquidation value is 62% of net worth (3.15B of 5.09B): much of the stock couldn't be sold quickly without a big loss. _(open 43 days)_
- 🟠 Golem Exoplanets Hunter SKIN is 8.0% of net worth (409.06M). _(open 4 days)_
- 🟠 Black Market 'Valdimar' Drone Navigation DN-701 is 8.0% of net worth (408.16M). _(open 4 days)_
- 🟠 Typhoon Fleet Issue Capsuleer Elite XX SKIN is 8.6% of net worth (440.10M). _(open 43 days)_
- 🟠 Sell order for Shrapnel Bomb in amarr still has 22 left after 32 days. _(open 25 days)_
- 🔵 10,000 unallocated SP on the trading character. _(open 16 days)_
- 🔵 Sell order for State Security Token in jita still has 1 left after 15 days (small: under the dust line). _(open 7 days)_
- 🔵 Sell order for Dual Heavy Pulse Laser II in amarr still has 12 left after 8 days (repriced 2 d ago: step-down working).
- 🔵 Sell order for Exigent Medium Drone Firepower Mutaplasmid in amarr still has 5 left after 8 days (repriced 2 d ago: step-down working).
- 🔵 Sell order for 'Cartel' Power Diagnostic System I in amarr still has 7 left after 43 days (repriced 2 d ago: step-down working). _(open 35 days)_
- 🔵 Sell order for Limited Expanded 'Archiver' Cargo in amarr still has 1 left after 32 days (repriced 2 d ago: step-down working). _(open 25 days)_
- 🔵 Sell order for Caldari Drone Specialization in amarr still has 4 left after 32 days (repriced 4 d ago: step-down working). _(open 25 days)_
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

- **Net worth:** 5.09B (+1.89% in 51.5 days) · liquidation 3.15B
- **Where the ISK is:** cash 598.57M · locked in buy orders 496.30M · stock 3.49B · on a courier 505.60M
- **Profit so far (realized):** 94.70M. That's completed sales minus every fee paid. Fees: broker 274.12M, relist 119.77M, sales tax 138.13M, courier 483.00M
- **Location:** jita · import hub amarr · shipments on the way 1
- **What's limiting profit** (near 100% = the bottleneck): order slots 43/113 · ISK in use 88% · your time last plan 23 of 25 min

## 3. Results by strategy
_station = buy and sell in the same hub · import = buy in Jita, ship, sell elsewhere · spec = bets ahead of patches. Realized stays at 0 until items actually sell._

| Strategy | Spent buying | Sold for | Fees | Realized profit |
|---|---|---|---|---|
| import | 4.86B | 2.51B | 720.36M | 156.59M |
| station | 2.13B | 1.58B | 156.54M | -61.89M |

## 4. Strategy experiments
_Separate pretend portfolios trading the same market with the same logins but different settings. Whichever wins for about 2 weeks gets adopted by the main one._

| Experiment | Kind | Net worth | Change | Liquidation | Realized profit | What it tests |
|---|---|---|---|---|---|---|
| main | main | 5.09B | +1.89% | 62% | 94.70M | current settings (drives INSTRUCTIONS.md) |
| control_fresh | regular | 5.25B | +4.97% | 79% | 248.61M | fresh 5B on current settings from 12-03: fair baseline for the fresh probes (main carries the 10-31 legacy lot) |
| start_1b | regular | 1.13B | +12.59% | 86% | 125.90M | 1B starting capital, normal sessions: the likely live start |
| imports_only | bold | 5.18B | +3.70% | 77% | 184.89M | BOLD (clock restarts 12-04: 0 trades to 12-03, see journal): no Jita station bids at all, so cash stays free for full import contracts (main: station -52M, import +173M) |
| start_1b_defer | regular | 1.03B | +2.85% | 100% | 28.47M | flex probe (12-10): 1B start + maint_defer_rate 5M/min: upkeep under 5 M/min waits until after new buys (start_1b spends 27-34% of capped sessions on it) |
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
| jita | 5.35T | 734 | 334.20M | - | - |
| amarr | 604.75B | 169 | 152.12M | 105 | 383.32M |
| dodixie | 176.98B | 19 | 33.64M | 83 | 436.87M |
| rens | 27.62B | 1 | 872.01k | 20 | 101.64M |
| hek | 64.28B | 5 | 9.73M | 36 | 186.81M |

## 8. Best items to trade inside Jita
_Buy at the highest buy price + 1 tick, sell at the lowest sell price − 1 tick. Margin is after all fees. On top = how much of the time between your logins our order would stay the best price before a rival undercuts it (sell side / buy side). Limited by = which resource it eats most: order slots, ISK, or your time._

| Item | Buy → sell price | Margin | Sold per day | On top (sell/buy) | Profit/day | Limited by |
|---|---|---|---|---|---|---|
| XL Torpedo Launcher II | 146.30M → 198.00M | 27.2% | 0.5 | 24% / 22% | 20.56M | ISK |
| Vigilance Resonance Key | 17.62M → 23.81M | 27.0% | 3.9 | 23% / 23% | 17.84M | ISK |
| Glorified Unstable Entropic Radiation Sink Mutaplasmid | 241.20M → 359.90M | 40.4% | 0.1 | 50% / 47% | 11.50M | time |
| Inherent Implants 'Squire' Capacitor Management EM-804 | 76.60M → 141.30M | 74.0% | 0.2 | 25% / 23% | 13.09M | time |
| Cryostatic Nullifier | 8.11M → 11.86M | 37.6% | 10.0 | 21% / 21% | 29.73M | ISK |
| Mid-grade Talisman Omega | 241.80M → 306.30M | 19.0% | 0.2 | 70% / 60% | 9.03M | time |
| Large Moon Ore Compressor I | 75.24M → 93.63M | 16.9% | 0.9 | 24% / 47% | 10.86M | ISK |
| Gravid 100MN Afterburner Mutaplasmid | 15.44M → 26.04M | 58.9% | 1.2 | 22% / 22% | 11.08M | time |
| Heavy Metals | 2.22 → 4.05 | 72.0% | 5612691.2 | 47% / 51% | 8.90M | time |
| Energy Neutralization Burst Projector | 97.38M → 142.60M | 37.8% | 0.2 | 51% / 77% | 7.93M | time |
| Kerr Sequencer | 401.90 → 726.10 | 70.4% | 36628.1 | 22% / 25% | 10.21M | time |
| Zainou 'Deadeye' Medium Hybrid Turret MH-803 | 12.05M → 19.30M | 50.9% | 1.4 | 48% / 53% | 8.49M | time |

## 9. Best items to import Jita → Amarr
_Buy from Jita sellers, ship by courier, sell just under the cheapest seller there. Margin is after shipping and fees. m³ = cargo volume per unit._

| Item | Jita price → sell price | m³ | Margin | Sold per day | On top | Profit/day | Limited by |
|---|---|---|---|---|---|---|---|
| Medium Auxiliary Nano Pump II | 14.08M → 21.44M | 10.0 | 40.2% | 3.6 | 21% | 20.23M | time |
| Loki Defensive - Adaptive Defense Node | 41.86M → 83.85M | 40.0 | 85.9% | 0.6 | 24% | 19.69M | time |
| Legion Mjolnir Auto-Targeting Heavy Missile | 1.79k → 3.99k | 0.0 | 107.6% | 8406.7 | 51% | 16.13M | time |
| Tornado Fleet Issue | 147.00M → 212.60M | 15,000.0 | 26.3% | 0.6 | 64% | 23.95M | ISK |
| Pilgrim | 117.80M → 160.90M | 10,000.0 | 20.6% | 0.5 | 47% | 11.21M | time |
| Large Disintegrator Specialization | 101.00M → 138.90M | 0.0 | 26.2% | 0.7 | 52% | 19.08M | ISK |
| Heavy Pulse Laser II | 2.03M → 2.95M | 10.0 | 33.5% | 15.9 | 24% | 10.72M | time |
| Gistum A-Type Multispectrum Shield Hardener | 999.00M → 1.28B | 5.0 | 17.8% | 0.2 | 48% | 37.97M | ISK |
| Core Temperature Regulator | 3.37M → 4.36M | 180.0 | 17.4% | 23.0 | 46% | 13.33M | ISK |
| Federation Navy 5MN Microwarpdrive | 29.98M → 43.96M | 10.0 | 34.9% | 0.8 | 93% | 8.36M | time |
| Dread Guristas Rapid Heavy Missile Launcher | 35.02M → 48.23M | 20.0 | 26.4% | 1.0 | 54% | 9.12M | time |
| Sisters Combat Scanner Probe | 482.90k → 613.40k | 1.0 | 16.2% | 154.3 | 22% | 11.87M | ISK |

## 10. Cornering watchlist (read-only, nothing is traded)
_Items where buying out the cheapest few sell orders and relisting higher would pay on paper. We only watch them, to learn whether such prices hold or get undercut._

| Hub | Item | Cheapest now | Buy out | Cost | Relist at | Paper profit | Return | Days to sell | Rival updates/day |
|---|---|---|---|---|---|---|---|---|---|
| jita | Vorton Arc Guidance | 32.90M | 4 orders / 12 units | 403.18M | 51.00M | 178.99M | 44% | 3.0 | 1.9 |
| jita | Federation Navy Thorium Charge L | 992.00 | 4 orders / 377,052 units | 388.15M | 1.50k | 150.93M | 39% | 8.3 | 0.8 |
| jita | Eifyr and Co. 'Gunslinger' Motion Prediction MR-702 | 7.49M | 6 orders / 37 units | 361.93M | 14.28M | 140.68M | 39% | 4.1 | 2.2 |
| jita | Inherent Implants 'Squire' Capacitor Systems Operation EO-602 | 6.48M | 2 orders / 50 units | 323.95M | 9.70M | 137.45M | 42% | 5.6 | 0.6 |
| jita | Dark Blood Heavy Pulse Laser | 48.39M | 3 orders / 7 units | 339.28M | 70.58M | 130.69M | 39% | 3.6 | 1.2 |
| jita | Advanced Armor Layering | 15.78M | 3 orders / 22 units | 367.07M | 23.66M | 128.07M | 35% | 4.0 | 1.4 |
| jita | Glorified Gravid Ballistic Control System Mutaplasmid | 47.00M | 8 orders / 8 units | 387.87M | 66.86M | 120.93M | 31% | 2.0 | 2.2 |
| jita | Non-CS Crystals | 4.98 | 5 orders / 55,896,778 units | 279.53M | 7.48 | 118.19M | 42% | 2.6 | 1.7 |
| jita | Coreli C-Type Multispectrum Coating | 67.00M | 3 orders / 5 units | 385.27M | 104.20M | 110.33M | 29% | 1.5 | 1.9 |
| jita | Nyx Aurora Universalis SKIN | 56.00M | 5 orders / 5 units | 325.89M | 89.99M | 102.12M | 31% | 9.4 | 2.1 |

## 11. Data health
_Is the market data flowing? Orders = orders seen in the station · Hours today = hours of data collected since 00:00 UTC · Trades seen = trades inferred since the last snapshot. Any note means something went wrong._

| Hub | Orders | Hours today | Trades seen | Note |
|---|---|---|---|---|
| jita | 379,507 | 5.5 | 5,283 |  |
| amarr | 133,199 | 5.5 | 1,504 |  |
| dodixie | 73,648 | 5.5 | 754 |  |
| rens | 34,749 | 5.5 | 218 |  |
| hek | 43,537 | 5.5 | 214 |  |

_This run took 66 s (market data 24 s, stats and character 7 s, experiments 32 s, main portfolio 3 s, cornering scan 0 s, ESI back-off 0 s; 1,427 ESI calls). A slow run usually means ESI rate limits (back-off) or a first-time lookup of many item types._
