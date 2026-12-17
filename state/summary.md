# Summary · Thu 17 Dec 00:00 PST

Updated every ~2 hours. **Your real character** is the first section; everything after it is the **practice trader** (pretend ISK, real market data). Each section starts with a line on how to read it.

## ⚠ Alerts
_Automatic red flags from this run. The daily analysis must deal with each one: fix it, or explain why it's fine._


- 🟠 Liquidation value is 64% of net worth (3.25B of 5.07B): much of the stock couldn't be sold quickly without a big loss. _(open 41 days)_
- 🟠 Golem Exoplanets Hunter SKIN is 8.1% of net worth (409.06M). _(open 3 days)_
- 🟠 Black Market 'Valdimar' Drone Navigation DN-701 is 8.1% of net worth (408.16M). _(open 2 days)_
- 🟠 Typhoon Fleet Issue Capsuleer Elite XX SKIN is 8.7% of net worth (440.10M). _(open 41 days)_
- 🟠 Sell order for Shrapnel Bomb in amarr still has 24 left after 30 days. _(open 23 days)_
- 🔵 10,000 unallocated SP on the trading character. _(open 14 days)_
- 🔵 Sell order for State Security Token in jita still has 1 left after 13 days (small: under the dust line). _(open 6 days)_
- 🔵 Sell order for 'Cartel' Power Diagnostic System I in amarr still has 7 left after 41 days (repriced 0 d ago: step-down working). _(open 33 days)_
- 🔵 Sell order for Limited Expanded 'Archiver' Cargo in amarr still has 1 left after 30 days (repriced 0 d ago: step-down working). _(open 23 days)_
- 🔵 Sell order for Caldari Drone Specialization in amarr still has 5 left after 30 days (repriced 2 d ago: step-down working). _(open 23 days)_
- 🔵 Sell order for Legion Mjolnir Auto-Targeting Light Missile in amarr still has 128 left after 30 days (small: under the dust line). _(open 23 days)_
- 🔵 1 × Cartesian Temporal Coordinator unsold in the jita hangar for 18 days. _(open 9 days)_
- 🔵 629 × Compressed Brimful Bitumens unsold in the jita hangar for 8 days.
- 🔵 5 × Compressed Veldspar IV-Grade unsold in the jita hangar for 9 days. _(open 2 days)_
- 🔵 41 × Compressed Mercoxit II-Grade unsold in the jita hangar for 24 days. _(open 17 days)_
- 🔵 1 × Compressed Mordunium IV-Grade unsold in the jita hangar for 9 days. _(open 2 days)_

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

- **Net worth:** 5.07B (+1.37% in 49.6 days) · liquidation 3.25B
- **Where the ISK is:** cash 480.84M · locked in buy orders 496.30M · stock 2.18B · on a courier 1.91B
- **Profit so far (realized):** 68.62M. That's completed sales minus every fee paid. Fees: broker 274.12M, relist 119.77M, sales tax 134.02M, courier 483.00M
- **Location:** jita · import hub amarr · shipments on the way 2
- **What's limiting profit** (near 100% = the bottleneck): order slots 46/113 · ISK in use 91% · your time last plan 25 of 25 min

## 3. Results by strategy
_station = buy and sell in the same hub · import = buy in Jita, ship, sell elsewhere · spec = bets ahead of patches. Realized stays at 0 until items actually sell._

| Strategy | Spent buying | Sold for | Fees | Realized profit |
|---|---|---|---|---|
| import | 4.86B | 2.51B | 720.36M | 156.11M |
| station | 2.13B | 1.47B | 156.54M | -87.49M |

## 4. Strategy experiments
_Separate pretend portfolios trading the same market with the same logins but different settings. Whichever wins for about 2 weeks gets adopted by the main one._

| Experiment | Kind | Net worth | Change | Liquidation | Realized profit | What it tests |
|---|---|---|---|---|---|---|
| main | main | 5.07B | +1.37% | 64% | 68.62M | current settings (drives INSTRUCTIONS.md) |
| control_fresh | regular | 5.21B | +4.15% | 87% | 207.44M | fresh 5B on current settings from 12-03: fair baseline for the fresh probes (main carries the 10-31 legacy lot) |
| start_1b | regular | 1.10B | +10.40% | 88% | 104.01M | 1B starting capital, normal sessions: the likely live start |
| imports_only | bold | 5.15B | +2.97% | 80% | 148.36M | BOLD (clock restarts 12-04: 0 trades to 12-03, see journal): no Jita station bids at all, so cash stays free for full import contracts (main: station -52M, import +173M) |
| start_1b_defer | regular | 1.01B | +1.41% | 100% | 14.08M | flex probe (12-10): 1B start + maint_defer_rate 5M/min: upkeep under 5 M/min waits until after new buys (start_1b spends 27-34% of capped sessions on it) |
| stale_step_20 | regular | 5.17B | +3.41% | 88% | 170.54M | risk probe: stale_step 0.20 (vs 0.10): faster step-down of stale sells frees capital sooner; judged on liq, unsold, realized |
| min_history_30 | regular | 4.98B | -0.47% | 91% | -23.37M | audit probe (12-14): pick_min_history_days 30: no new buys in items with <30 d of official history (main holds 0.96B = 19% NW in 6-day-old Wightstorm/Cryo items); judged vs control_fresh on realized, liq, worst position |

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
| Gravid Vorton Tuning System Mutaplasmid (amarr) | 0 | 2 | 10.59M | 11.53M |
| Cryostatic Suppressor (jita) | 31 | 28 | 6.79M | 10.60M |
| Low-grade Crystal Epsilon (amarr) | 0 | 2 | 12.38M | -60.47M |
| Low-grade Nomad Gamma (jita) | 1 | 1 | 3.56M | -38.06M |
| 'Cartel' Power Diagnostic System I (amarr) | 0 | 0 | 27.10M | -27.10M |
| Dread Guristas Rocket Launcher (amarr) | 0 | 0 | 25.40M | -25.40M |
| Typhoon Fleet Issue Capsuleer Elite XX SKIN (amarr) | 0 | 0 | 23.82M | -23.82M |

## 7. Which hub is best
_Market size = ISK spent per day buying from sell orders in that station. Items = how many pass our filters. Profit/day = expected daily profit from the best 30. Station = trading inside that hub; Import = buying in Jita and selling there._

| Hub | Market size/day | Station items | Station profit/day | Import items | Import profit/day |
|---|---|---|---|---|---|
| jita | 5.39T | 747 | 266.33M | - | - |
| amarr | 618.23B | 155 | 146.09M | 99 | 396.03M |
| dodixie | 185.60B | 16 | 23.84M | 104 | 478.47M |
| rens | 30.86B | 2 | 3.45M | 25 | 120.99M |
| hek | 69.41B | 6 | 8.04M | 39 | 159.73M |

## 8. Best items to trade inside Jita
_Buy at the highest buy price + 1 tick, sell at the lowest sell price − 1 tick. Margin is after all fees. On top = how much of the time between your logins our order would stay the best price before a rival undercuts it (sell side / buy side). Limited by = which resource it eats most: order slots, ISK, or your time._

| Item | Buy → sell price | Margin | Sold per day | On top (sell/buy) | Profit/day | Limited by |
|---|---|---|---|---|---|---|
| ORE Green Salvage Package | 2.57M → 3.80M | 39.2% | 24.5 | 22% / 23% | 24.17M | ISK |
| Unstable Heat Sink Mutaplasmid | 46.62M → 67.91M | 37.1% | 1.0 | 21% / 21% | 17.31M | ISK |
| Corpum C-Type Medium Energy Neutralizer | 80.66M → 136.70M | 59.7% | 0.3 | 22% / 21% | 12.87M | time |
| Arabellata SW-900-I | 5.51M → 7.64M | 30.5% | 7.1 | 23% / 21% | 11.66M | time |
| Pith A-Type EM Shield Hardener | 94.96M → 117.20M | 15.9% | 0.5 | 49% / 86% | 7.41M | time |
| Inherent Implants 'Squire' Capacitor Management EM-804 | 76.25M → 134.90M | 66.8% | 0.2 | 26% / 24% | 9.38M | time |
| Mid-grade Rapture Gamma | 122.10M → 153.70M | 18.2% | 0.3 | 48% / 77% | 7.27M | ISK |
| Capital I-a Enduring Armor Repairer | 80.02M → 97.39M | 14.3% | 0.7 | 22% / 66% | 8.14M | time |
| 50000MN Quad LiF Restrained Microwarpdrive | 70.34M → 95.31M | 27.4% | 0.4 | 27% / 54% | 8.30M | time |
| 22137 | 241.70M → 296.90M | 15.3% | 0.2 | 74% / 57% | 6.75M | time |
| Imperial Navy 200mm Steel Plates | 9.37M → 12.11M | 21.4% | 3.8 | 48% / 54% | 7.49M | time |
| Navy Scan Rangefinding Array | 62.07M → 88.97M | 34.9% | 0.4 | 23% / 23% | 8.76M | time |

## 9. Best items to import Jita → Amarr
_Buy from Jita sellers, ship by courier, sell just under the cheapest seller there. Margin is after shipping and fees. m³ = cargo volume per unit._

| Item | Jita price → sell price | m³ | Margin | Sold per day | On top | Profit/day | Limited by |
|---|---|---|---|---|---|---|---|
| Templar II | 11.00M → 23.88M | 1,000.0 | 96.5% | 3.1 | 46% | 32.82M | time |
| Triplot Scan Acquisition Array | 280.80M → 399.20M | 5.0 | 30.6% | 0.2 | 68% | 19.69M | ISK |
| Limited Expanded 'Archiver' Cargo | 20.96M → 48.00M | 5.0 | 113.2% | 0.6 | 51% | 13.66M | time |
| Loki Defensive - Adaptive Defense Node | 41.09M → 86.88M | 40.0 | 96.5% | 0.3 | 26% | 12.06M | time |
| Mid-grade Virtue Alpha | 77.94M → 110.80M | 1.0 | 30.6% | 0.5 | 53% | 12.04M | ISK |
| Mid-grade Virtue Epsilon | 399.10M → 523.00M | 1.0 | 20.1% | 0.3 | 49% | 21.39M | ISK |
| Dread Guristas Rapid Heavy Missile Launcher | 36.00M → 46.58M | 20.0 | 18.5% | 1.4 | 62% | 9.26M | time |
| Eifyr and Co. 'Gunslinger' Surgical Strike SS-903 | 17.26M → 28.46M | 1.0 | 52.3% | 1.1 | 46% | 9.63M | time |
| True Sansha Reactor Control Unit | 8.98M → 17.98M | 5.0 | 85.8% | 1.2 | 47% | 9.30M | time |
| 'Augmented' Acolyte | 16.48M → 23.85M | 5.0 | 33.1% | 3.1 | 46% | 16.58M | ISK |
| Medium Auxiliary Nano Pump II | 14.39M → 20.78M | 10.0 | 32.8% | 2.2 | 22% | 10.07M | ISK |
| Large Asteroid Ore Compressor I | 13.80M → 22.30M | 1,000.0 | 45.7% | 1.4 | 50% | 8.91M | time |

## 10. Cornering watchlist (read-only, nothing is traded)
_Items where buying out the cheapest few sell orders and relisting higher would pay on paper. We only watch them, to learn whether such prices hold or get undercut._

| Hub | Item | Cheapest now | Buy out | Cost | Relist at | Paper profit | Return | Days to sell | Rival updates/day |
|---|---|---|---|---|---|---|---|---|---|
| amarr | Legion Mjolnir Auto-Targeting Heavy Missile | 4.00k | 2 orders / 72,554 units | 306.64M | 19.99k | 1.07B | 350% | 4.3 | 2.6 |
| jita | Vorton Arc Guidance | 32.70M | 5 orders / 10 units | 337.87M | 51.00M | 147.27M | 44% | 2.2 | 2.2 |
| jita | Eifyr and Co. 'Gunslinger' Motion Prediction MR-702 | 7.49M | 5 orders / 38 units | 304.38M | 12.49M | 147.11M | 48% | 3.9 | 2.2 |
| jita | Crucifier Navy Issue | 10.00M | 3 orders / 33 units | 329.93M | 14.92M | 138.43M | 42% | 10.0 | 2.7 |
| jita | Heavy Compact Entropic Disintegrator | 19.72M | 11 orders / 19 units | 376.87M | 28.49M | 138.05M | 37% | 9.9 | 2.2 |
| jita | Advanced Armor Layering | 15.80M | 3 orders / 21 units | 351.53M | 23.68M | 121.51M | 35% | 4.1 | 2.0 |
| jita | Glorified Gravid Ballistic Control System Mutaplasmid | 47.00M | 8 orders / 8 units | 387.87M | 66.31M | 116.75M | 30% | 5.7 | 1.8 |
| jita | LAD Foundry Background | 103.00M | 3 orders / 3 units | 310.70M | 148.40M | 112.80M | 36% | 2.9 | 2.4 |
| jita | Capital Blaster Specialization | 36.00M | 2 orders / 9 units | 325.99M | 50.00M | 102.07M | 31% | 7.7 | 0.4 |
| jita | Standup M-Set Energy Neutralizer Economy I | 113.50M | 3 orders / 3 units | 377.10M | 166.80M | 98.91M | 26% | 2.8 | 0.8 |

## 11. Data health
_Is the market data flowing? Orders = orders seen in the station · Hours today = hours of data collected since 00:00 UTC · Trades seen = trades inferred since the last snapshot. Any note means something went wrong._

| Hub | Orders | Hours today | Trades seen | Note |
|---|---|---|---|---|
| jita | 382,787 | 10.0 | 1,431 |  |
| amarr | 132,653 | 10.0 | 320 |  |
| dodixie | 72,300 | 10.0 | 128 |  |
| rens | 34,524 | 10.0 | 58 |  |
| hek | 43,550 | 10.0 | 89 |  |

_This run took 59 s (market data 28 s, stats and character 6 s, experiments 23 s, main portfolio 2 s, cornering scan 0 s, ESI back-off 0 s; 1,477 ESI calls). A slow run usually means ESI rate limits (back-off) or a first-time lookup of many item types._
