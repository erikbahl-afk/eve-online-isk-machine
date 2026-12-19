# Summary · Fri 18 Dec 22:59 PST

Updated every ~2 hours. **Your real character** is the first section; everything after it is the **practice trader** (pretend ISK, real market data). Each section starts with a line on how to read it.

## ⚠ Alerts
_Automatic red flags from this run. The daily analysis must deal with each one: fix it, or explain why it's fine._


- 🟠 Liquidation value is 62% of net worth (3.16B of 5.10B): much of the stock couldn't be sold quickly without a big loss. _(open 43 days)_
- 🟠 Golem Exoplanets Hunter SKIN is 8.0% of net worth (409.06M). _(open 5 days)_
- 🟠 Black Market 'Valdimar' Drone Navigation DN-701 is 8.0% of net worth (408.16M). _(open 4 days)_
- 🟠 Typhoon Fleet Issue Capsuleer Elite XX SKIN is 8.6% of net worth (440.10M). _(open 43 days)_
- 🟠 Sell order for Shrapnel Bomb in amarr still has 22 left after 32 days. _(open 25 days)_
- 🔵 10,000 unallocated SP on the trading character. _(open 16 days)_
- 🔵 Sell order for State Security Token in jita still has 1 left after 15 days (small: under the dust line). _(open 8 days)_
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

- **Net worth:** 5.10B (+1.90% in 51.5 days) · liquidation 3.16B
- **Where the ISK is:** cash 675.60M · locked in buy orders 496.30M · stock 3.42B · on a courier 505.60M
- **Profit so far (realized):** 95.09M. That's completed sales minus every fee paid. Fees: broker 274.12M, relist 119.77M, sales tax 140.82M, courier 483.00M
- **Location:** jita · import hub amarr · shipments on the way 1
- **What's limiting profit** (near 100% = the bottleneck): order slots 42/113 · ISK in use 87% · your time last plan 23 of 25 min

## 3. Results by strategy
_station = buy and sell in the same hub · import = buy in Jita, ship, sell elsewhere · spec = bets ahead of patches. Realized stays at 0 until items actually sell._

| Strategy | Spent buying | Sold for | Fees | Realized profit |
|---|---|---|---|---|
| import | 4.86B | 2.51B | 720.36M | 156.59M |
| station | 2.13B | 1.66B | 156.54M | -61.50M |

## 4. Strategy experiments
_Separate pretend portfolios trading the same market with the same logins but different settings. Whichever wins for about 2 weeks gets adopted by the main one._

| Experiment | Kind | Net worth | Change | Liquidation | Realized profit | What it tests |
|---|---|---|---|---|---|---|
| main | main | 5.10B | +1.90% | 62% | 95.09M | current settings (drives INSTRUCTIONS.md) |
| control_fresh | regular | 5.25B | +4.97% | 77% | 248.61M | fresh 5B on current settings from 12-03: fair baseline for the fresh probes (main carries the 10-31 legacy lot) |
| start_1b | regular | 1.13B | +12.63% | 86% | 126.28M | 1B starting capital, normal sessions: the likely live start |
| imports_only | bold | 5.18B | +3.70% | 75% | 184.89M | BOLD (clock restarts 12-04: 0 trades to 12-03, see journal): no Jita station bids at all, so cash stays free for full import contracts (main: station -52M, import +173M) |
| start_1b_defer | regular | 1.03B | +2.88% | 100% | 28.85M | flex probe (12-10): 1B start + maint_defer_rate 5M/min: upkeep under 5 M/min waits until after new buys (start_1b spends 27-34% of capped sessions on it) |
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
| jita | 5.38T | 733 | 309.80M | - | - |
| amarr | 605.69B | 174 | 149.87M | 113 | 399.61M |
| dodixie | 176.67B | 19 | 33.44M | 78 | 436.98M |
| rens | 27.92B | 1 | 864.99k | 20 | 97.42M |
| hek | 64.13B | 4 | 8.00M | 36 | 182.27M |

## 8. Best items to trade inside Jita
_Buy at the highest buy price + 1 tick, sell at the lowest sell price − 1 tick. Margin is after all fees. On top = how much of the time between your logins our order would stay the best price before a rival undercuts it (sell side / buy side). Limited by = which resource it eats most: order slots, ISK, or your time._

| Item | Buy → sell price | Margin | Sold per day | On top (sell/buy) | Profit/day | Limited by |
|---|---|---|---|---|---|---|
| XL Torpedo Launcher II | 146.40M → 197.80M | 27.0% | 0.5 | 24% / 22% | 20.18M | ISK |
| Vigilance Resonance Key | 17.66M → 23.81M | 26.8% | 3.8 | 23% / 23% | 17.57M | ISK |
| Glorified Unstable Entropic Radiation Sink Mutaplasmid | 241.20M → 359.90M | 40.4% | 0.1 | 50% / 47% | 11.40M | time |
| Inherent Implants 'Squire' Capacitor Management EM-804 | 76.60M → 141.20M | 73.8% | 0.2 | 25% / 24% | 13.09M | time |
| Cryostatic Nullifier | 8.21M → 11.90M | 36.3% | 9.9 | 21% / 21% | 28.67M | ISK |
| Large Moon Ore Compressor I | 75.24M → 93.61M | 16.8% | 0.9 | 24% / 47% | 10.70M | ISK |
| Gravid 100MN Afterburner Mutaplasmid | 15.48M → 26.03M | 58.5% | 1.2 | 22% / 22% | 10.90M | time |
| Energy Neutralization Burst Projector | 97.38M → 142.60M | 37.8% | 0.2 | 51% / 77% | 7.85M | time |
| Kerr Sequencer | 401.90 → 726.10 | 70.4% | 36290.4 | 22% / 25% | 10.12M | time |
| Imperial Navy 200mm Steel Plates | 9.42M → 11.98M | 19.5% | 4.8 | 47% / 52% | 8.52M | time |
| Zainou 'Deadeye' Medium Hybrid Turret MH-803 | 12.05M → 19.30M | 50.9% | 1.4 | 48% / 53% | 8.42M | time |
| Skybreaker | 89.69M → 109.30M | 14.4% | 0.6 | 53% / 81% | 7.21M | time |

## 9. Best items to import Jita → Amarr
_Buy from Jita sellers, ship by courier, sell just under the cheapest seller there. Margin is after shipping and fees. m³ = cargo volume per unit._

| Item | Jita price → sell price | m³ | Margin | Sold per day | On top | Profit/day | Limited by |
|---|---|---|---|---|---|---|---|
| Medium Auxiliary Nano Pump II | 14.09M → 21.40M | 10.0 | 39.9% | 3.6 | 21% | 19.96M | time |
| Loki Defensive - Adaptive Defense Node | 41.85M → 83.85M | 40.0 | 86.0% | 0.5 | 24% | 19.54M | time |
| Legion Mjolnir Auto-Targeting Heavy Missile | 1.79k → 3.99k | 0.0 | 107.6% | 8335.4 | 51% | 15.99M | time |
| Tornado Fleet Issue | 147.00M → 212.60M | 15,000.0 | 26.3% | 0.6 | 64% | 23.72M | ISK |
| Large Disintegrator Specialization | 99.00M → 139.60M | 0.0 | 29.5% | 0.7 | 52% | 21.63M | ISK |
| Mid-grade Virtue Alpha | 77.74M → 116.70M | 1.0 | 38.2% | 0.4 | 27% | 12.19M | time |
| Pilgrim | 117.60M → 161.20M | 10,000.0 | 21.0% | 0.5 | 47% | 13.07M | ISK |
| Federation Navy 5MN Microwarpdrive | 28.00M → 43.96M | 10.0 | 44.7% | 0.8 | 93% | 9.93M | time |
| Gistum A-Type Multispectrum Shield Hardener | 987.10M → 1.28B | 5.0 | 19.2% | 0.2 | 48% | 40.41M | ISK |
| Heavy Pulse Laser II | 2.03M → 2.95M | 10.0 | 33.6% | 16.0 | 24% | 10.78M | time |
| Core Temperature Regulator | 3.37M → 4.36M | 180.0 | 17.4% | 22.8 | 46% | 13.15M | ISK |
| Dread Guristas Rapid Heavy Missile Launcher | 34.99M → 48.23M | 20.0 | 26.5% | 1.0 | 53% | 8.94M | time |

## 10. Cornering watchlist (read-only, nothing is traded)
_Items where buying out the cheapest few sell orders and relisting higher would pay on paper. We only watch them, to learn whether such prices hold or get undercut._

| Hub | Item | Cheapest now | Buy out | Cost | Relist at | Paper profit | Return | Days to sell | Rival updates/day |
|---|---|---|---|---|---|---|---|---|---|
| rens | Scourge Rage Heavy Assault Missile | 118.80 | 4 orders / 591,676 units | 77.06M | 9.12k | 5.06B | 6561% | 8.1 | 0.3 |
| jita | Vorton Arc Guidance | 32.90M | 4 orders / 11 units | 370.28M | 51.00M | 163.37M | 44% | 2.8 | 1.9 |
| jita | Federation Navy Thorium Charge L | 993.00 | 4 orders / 379,552 units | 398.31M | 1.51k | 145.80M | 37% | 8.3 | 0.8 |
| jita | Inherent Implants 'Squire' Capacitor Systems Operation EO-602 | 6.48M | 2 orders / 49 units | 317.48M | 9.70M | 134.70M | 42% | 5.5 | 0.5 |
| jita | Crucifier Navy Issue | 10.00M | 2 orders / 31 units | 309.95M | 14.97M | 131.49M | 42% | 5.2 | 2.7 |
| jita | Advanced Armor Layering | 15.78M | 3 orders / 22 units | 367.07M | 23.66M | 128.07M | 35% | 4.0 | 1.4 |
| jita | Glorified Gravid Ballistic Control System Mutaplasmid | 47.00M | 8 orders / 8 units | 387.87M | 66.86M | 120.93M | 31% | 2.0 | 2.2 |
| jita | Non-CS Crystals | 4.98 | 5 orders / 55,896,778 units | 279.53M | 7.48 | 118.19M | 42% | 2.6 | 1.6 |
| jita | Coreli C-Type Multispectrum Coating | 67.00M | 3 orders / 5 units | 385.27M | 104.20M | 110.33M | 29% | 1.5 | 1.9 |
| jita | Nyx Aurora Universalis SKIN | 56.00M | 5 orders / 5 units | 325.89M | 89.99M | 102.12M | 31% | 9.5 | 2.1 |

## 11. Data health
_Is the market data flowing? Orders = orders seen in the station · Hours today = hours of data collected since 00:00 UTC · Trades seen = trades inferred since the last snapshot. Any note means something went wrong._

| Hub | Orders | Hours today | Trades seen | Note |
|---|---|---|---|---|
| jita | 378,825 | 7.3 | 5,164 |  |
| amarr | 133,403 | 7.3 | 1,149 |  |
| dodixie | 73,408 | 7.3 | 791 |  |
| rens | 34,706 | 7.3 | 185 |  |
| hek | 43,377 | 7.3 | 248 |  |

_This run took 43 s (market data 16 s, stats and character 4 s, experiments 20 s, main portfolio 2 s, cornering scan 1 s, ESI back-off 0 s; 1,423 ESI calls). A slow run usually means ESI rate limits (back-off) or a first-time lookup of many item types._
