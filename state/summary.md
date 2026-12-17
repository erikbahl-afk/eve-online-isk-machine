# Summary · Wed 16 Dec 18:00 PST

Updated every ~2 hours. **Your real character** is the first section; everything after it is the **practice trader** (pretend ISK, real market data). Each section starts with a line on how to read it.

## ⚠ Alerts
_Automatic red flags from this run. The daily analysis must deal with each one: fix it, or explain why it's fine._


- 🟠 Liquidation value is 64% of net worth (3.27B of 5.07B): much of the stock couldn't be sold quickly without a big loss. _(open 41 days)_
- 🟠 Golem Exoplanets Hunter SKIN is 8.1% of net worth (409.06M). _(open 2 days)_
- 🟠 Black Market 'Valdimar' Drone Navigation DN-701 is 8.1% of net worth (408.16M). _(open 1 days)_
- 🟠 Typhoon Fleet Issue Capsuleer Elite XX SKIN is 8.7% of net worth (440.10M). _(open 41 days)_
- 🟠 Sell order for Shrapnel Bomb in amarr still has 24 left after 29 days. _(open 22 days)_
- 🔵 10,000 unallocated SP on the trading character. _(open 14 days)_
- 🔵 Sell order for State Security Token in jita still has 1 left after 12 days (small: under the dust line). _(open 5 days)_
- 🔵 Sell order for 'Cartel' Power Diagnostic System I in amarr still has 7 left after 41 days (repriced 1 d ago: step-down working). _(open 33 days)_
- 🔵 Sell order for Limited Expanded 'Archiver' Cargo in amarr still has 1 left after 29 days (repriced 1 d ago: step-down working). _(open 22 days)_
- 🔵 Sell order for Caldari Drone Specialization in amarr still has 5 left after 29 days (repriced 1 d ago: step-down working). _(open 22 days)_
- 🔵 Sell order for Legion Mjolnir Auto-Targeting Light Missile in amarr still has 128 left after 29 days (small: under the dust line). _(open 22 days)_
- 🔵 1 × Cartesian Temporal Coordinator unsold in the jita hangar for 18 days. _(open 9 days)_
- 🔵 629 × Compressed Brimful Bitumens unsold in the jita hangar for 7 days.
- 🔵 5 × Compressed Veldspar IV-Grade unsold in the jita hangar for 9 days. _(open 2 days)_
- 🔵 41 × Compressed Mercoxit II-Grade unsold in the jita hangar for 23 days. _(open 16 days)_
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

- **Net worth:** 5.07B (+1.31% in 49.3 days) · liquidation 3.27B
- **Where the ISK is:** cash 532.79M · locked in buy orders 264.85M · stock 2.36B · on a courier 1.91B
- **Profit so far (realized):** 65.67M. That's completed sales minus every fee paid. Fees: broker 262.77M, relist 114.73M, sales tax 124.83M, courier 483.00M
- **Location:** amarr · import hub amarr · shipments on the way 2
- **What's limiting profit** (near 100% = the bottleneck): order slots 38/113 · ISK in use 89% · your time last plan 25 of 25 min

## 3. Results by strategy
_station = buy and sell in the same hub · import = buy in Jita, ship, sell elsewhere · spec = bets ahead of patches. Realized stays at 0 until items actually sell._

| Strategy | Spent buying | Sold for | Fees | Realized profit |
|---|---|---|---|---|
| import | 4.86B | 2.51B | 717.30M | 159.17M |
| station | 2.06B | 1.19B | 143.21M | -93.50M |

## 4. Strategy experiments
_Separate pretend portfolios trading the same market with the same logins but different settings. Whichever wins for about 2 weeks gets adopted by the main one._

| Experiment | Kind | Net worth | Change | Liquidation | Realized profit | What it tests |
|---|---|---|---|---|---|---|
| main | main | 5.07B | +1.31% | 64% | 65.67M | current settings (drives INSTRUCTIONS.md) |
| control_fresh | regular | 5.20B | +3.94% | 87% | 196.78M | fresh 5B on current settings from 12-03: fair baseline for the fresh probes (main carries the 10-31 legacy lot) |
| start_1b | regular | 1.10B | +10.47% | 88% | 104.71M | 1B starting capital, normal sessions: the likely live start |
| imports_only | bold | 5.16B | +3.28% | 83% | 164.10M | BOLD (clock restarts 12-04: 0 trades to 12-03, see journal): no Jita station bids at all, so cash stays free for full import contracts (main: station -52M, import +173M) |
| start_1b_defer | regular | 1.01B | +1.08% | 100% | 10.81M | flex probe (12-10): 1B start + maint_defer_rate 5M/min: upkeep under 5 M/min waits until after new buys (start_1b spends 27-34% of capped sessions on it) |
| stale_step_20 | regular | 5.17B | +3.40% | 90% | 170.07M | risk probe: stale_step 0.20 (vs 0.10): faster step-down of stale sells frees capital sooner; judged on liq, unsold, realized |
| min_history_30 | regular | 4.98B | -0.47% | 91% | -23.60M | audit probe (12-14): pick_min_history_days 30: no new buys in items with <30 d of official history (main holds 0.96B = 19% NW in 6-day-old Wightstorm/Cryo items); judged vs control_fresh on realized, liq, worst position |

## 5. Recent simulated logins
_When the practice 'you' logged in, which hubs it visited, and how much of the checklist it got through. Partial = the session was cut short on purpose, to test that._

| When (PT) | Hubs | Steps done / planned | Minutes | Cut short |
|---|---|---|---|---|
| Sat 28 Nov 19:48 | amarr → jita | 35 / 39 | 21 | yes |
| Fri 04 Dec 07:08 | jita → amarr | 40 / 40 | 25 |  |
| Sun 06 Dec 22:06 | amarr → jita | 38 / 38 | 25 |  |
| Mon 07 Dec 19:05 | jita | 23 / 23 | 14 | yes |
| Fri 11 Dec 06:24 | jita → amarr | 30 / 30 | 24 |  |
| Sun 13 Dec 11:11 | amarr → jita | 32 / 32 | 24 |  |
| Sun 13 Dec 15:56 | jita | 25 / 25 | 18 |  |
| Tue 15 Dec 06:35 | jita → amarr | 33 / 33 | 24 |  |

## 6. Best and worst items
_Per item: units bought and sold, fees paid, and realized profit. Items bought but not sold yet show 0 profit and only their fees._

| Item (hub) | Bought | Sold | Fees | Realized profit |
|---|---|---|---|---|
| Capital I-a Enduring Armor Repairer (amarr) | 0 | 3 | 11.87M | 263.04M |
| Limited Expanded 'Archiver' Cargo (amarr) | 0 | 2 | 4.59M | 40.02M |
| Improved 'Guise' Cloaking Device II (amarr) | 0 | 2 | 1.79M | 31.97M |
| Low-grade Virtue Epsilon (jita) | 1 | 1 | 6.92M | 23.25M |
| Legion Mjolnir Auto-Targeting Light Missile (amarr) | 0 | 14,123 | 720.03k | 15.35M |
| Polarized Light Neutron Blaster (amarr) | 0 | 8 | 1.19M | 12.23M |
| Gravid Vorton Tuning System Mutaplasmid (amarr) | 0 | 2 | 10.59M | 11.53M |
| Compressed Hezorime III-Grade (jita) | 61,352 | 61,352 | 1.74M | 9.43M |
| Low-grade Crystal Epsilon (amarr) | 0 | 2 | 12.38M | -60.47M |
| Low-grade Nomad Gamma (jita) | 1 | 1 | 3.56M | -38.06M |
| 'Cartel' Power Diagnostic System I (amarr) | 0 | 0 | 25.69M | -25.69M |
| Dread Guristas Rocket Launcher (amarr) | 0 | 0 | 25.40M | -25.40M |
| Typhoon Fleet Issue Capsuleer Elite XX SKIN (amarr) | 0 | 0 | 23.82M | -23.82M |

## 7. Which hub is best
_Market size = ISK spent per day buying from sell orders in that station. Items = how many pass our filters. Profit/day = expected daily profit from the best 30. Station = trading inside that hub; Import = buying in Jita and selling there._

| Hub | Market size/day | Station items | Station profit/day | Import items | Import profit/day |
|---|---|---|---|---|---|
| jita | 5.41T | 748 | 276.11M | - | - |
| amarr | 616.74B | 151 | 143.49M | 100 | 366.90M |
| dodixie | 179.91B | 15 | 24.50M | 106 | 306.71M |
| rens | 30.07B | 0 | - | 19 | 100.55M |
| hek | 68.95B | 7 | 9.71M | 39 | 152.31M |

## 8. Best items to trade inside Jita
_Buy at the highest buy price + 1 tick, sell at the lowest sell price − 1 tick. Margin is after all fees. On top = how much of the time between your logins our order would stay the best price before a rival undercuts it (sell side / buy side). Limited by = which resource it eats most: order slots, ISK, or your time._

| Item | Buy → sell price | Margin | Sold per day | On top (sell/buy) | Profit/day | Limited by |
|---|---|---|---|---|---|---|
| Arabellata SW-900-I | 5.18M → 7.64M | 38.8% | 7.4 | 23% / 21% | 14.49M | time |
| Corpum C-Type Medium Energy Neutralizer | 80.46M → 136.70M | 60.1% | 0.3 | 22% / 21% | 13.37M | time |
| Unstable Heat Sink Mutaplasmid | 46.55M → 67.91M | 37.3% | 1.1 | 21% / 21% | 17.98M | ISK |
| ORE Green Salvage Package | 3.02M → 4.39M | 36.7% | 25.4 | 22% / 23% | 27.48M | ISK |
| Pith A-Type EM Shield Hardener | 94.96M → 117.40M | 16.1% | 0.6 | 50% / 93% | 8.41M | ISK |
| Navy Scan Rangefinding Array | 62.04M → 92.25M | 39.9% | 0.4 | 23% / 22% | 10.04M | time |
| Syndicate 800mm Steel Plates | 72.58M → 96.76M | 25.3% | 0.5 | 48% / 51% | 8.22M | time |
| Capital I-a Enduring Armor Repairer | 80.02M → 97.41M | 14.3% | 0.8 | 22% / 69% | 8.42M | ISK |
| Mid-grade Rapture Gamma | 122.10M → 153.80M | 18.3% | 0.3 | 48% / 76% | 7.59M | ISK |
| Inherent Implants 'Squire' Capacitor Management EM-804 | 76.23M → 134.90M | 66.8% | 0.2 | 26% / 24% | 9.37M | time |
| 50000MN Quad LiF Restrained Microwarpdrive | 70.34M → 95.31M | 27.4% | 0.5 | 27% / 53% | 8.49M | time |
| Compact Compounds | 207.10k → 297.80k | 35.3% | 129.5 | 22% / 21% | 9.23M | time |

## 9. Best items to import Jita → Amarr
_Buy from Jita sellers, ship by courier, sell just under the cheapest seller there. Margin is after shipping and fees. m³ = cargo volume per unit._

| Item | Jita price → sell price | m³ | Margin | Sold per day | On top | Profit/day | Limited by |
|---|---|---|---|---|---|---|---|
| Limited Expanded 'Archiver' Cargo | 21.65M → 48.08M | 5.0 | 106.7% | 0.6 | 54% | 14.60M | time |
| Loki Defensive - Adaptive Defense Node | 42.46M → 86.88M | 40.0 | 90.0% | 0.3 | 26% | 12.14M | time |
| Mid-grade Virtue Alpha | 77.96M → 110.80M | 1.0 | 30.6% | 0.6 | 56% | 13.13M | ISK |
| Federation Navy 5MN Microwarpdrive | 28.48M → 43.98M | 10.0 | 42.3% | 0.8 | 93% | 9.89M | time |
| Mid-grade Virtue Epsilon | 399.30M → 523.40M | 1.0 | 20.1% | 0.3 | 50% | 22.83M | ISK |
| Eifyr and Co. 'Gunslinger' Surgical Strike SS-903 | 17.27M → 28.46M | 1.0 | 52.2% | 1.1 | 47% | 10.05M | time |
| Crystalline Carbonide Armor Plate | 7.36k → 11.73k | 1.0 | 36.6% | 3761.9 | 26% | 10.03M | time |
| True Sansha Reactor Control Unit | 8.99M → 17.99M | 5.0 | 85.8% | 1.2 | 47% | 9.32M | time |
| Dread Guristas Rapid Heavy Missile Launcher | 36.20M → 46.39M | 20.0 | 17.3% | 1.4 | 63% | 8.91M | time |
| 'Augmented' Acolyte | 16.48M → 23.85M | 5.0 | 33.1% | 3.2 | 46% | 17.27M | ISK |
| Large Asteroid Ore Compressor I | 13.85M → 22.20M | 1,000.0 | 44.5% | 1.5 | 50% | 8.90M | time |
| Medium Auxiliary Nano Pump II | 14.39M → 20.76M | 10.0 | 32.6% | 2.2 | 23% | 10.40M | ISK |

## 10. Cornering watchlist (read-only, nothing is traded)
_Items where buying out the cheapest few sell orders and relisting higher would pay on paper. We only watch them, to learn whether such prices hold or get undercut._

| Hub | Item | Cheapest now | Buy out | Cost | Relist at | Paper profit | Return | Days to sell | Rival updates/day |
|---|---|---|---|---|---|---|---|---|---|
| jita | Eifyr and Co. 'Gunslinger' Motion Prediction MR-702 | 6.50M | 6 orders / 42 units | 333.35M | 12.49M | 165.65M | 50% | 4.3 | 2.2 |
| jita | Vorton Arc Guidance | 32.70M | 5 orders / 10 units | 337.87M | 51.00M | 147.27M | 44% | 2.1 | 2.2 |
| jita | Heavy Compact Entropic Disintegrator | 19.75M | 10 orders / 18 units | 357.29M | 28.49M | 130.53M | 37% | 9.4 | 1.8 |
| jita | Advanced Armor Layering | 15.80M | 3 orders / 21 units | 351.53M | 23.68M | 121.51M | 35% | 3.9 | 2.1 |
| jita | Heavy Interdiction Cruisers | 37.40M | 1 orders / 8 units | 299.20M | 55.00M | 119.35M | 40% | 3.6 | 0.6 |
| jita | Advanced Spaceship Command | 52.94M | 4 orders / 7 units | 387.79M | 75.01M | 111.68M | 29% | 1.0 | 2.9 |
| jita | Caldari Navy Signal Distortion Amplifier | 43.00M | 7 orders / 7 units | 321.06M | 64.97M | 111.56M | 35% | 10.0 | 1.0 |
| jita | Zainou 'Snapshot' Light Missiles LM-902 | 6.46M | 4 orders / 47 units | 303.88M | 9.25M | 109.68M | 36% | 7.7 | 0.6 |
| jita | Capital Blaster Specialization | 36.00M | 2 orders / 9 units | 325.99M | 50.00M | 102.07M | 31% | 7.5 | 0.4 |
| jita | Glorified Gravid Ballistic Control System Mutaplasmid | 47.04M | 7 orders / 7 units | 340.87M | 66.31M | 100.67M | 30% | 5.0 | 1.7 |

## 11. Data health
_Is the market data flowing? Orders = orders seen in the station · Hours today = hours of data collected since 00:00 UTC · Trades seen = trades inferred since the last snapshot. Any note means something went wrong._

| Hub | Orders | Hours today | Trades seen | Note |
|---|---|---|---|---|
| jita | 382,079 | 4.0 | 3,994 |  |
| amarr | 132,173 | 4.0 | 1,596 |  |
| dodixie | 72,396 | 4.0 | 765 |  |
| rens | 34,496 | 4.0 | 146 |  |
| hek | 43,632 | 4.0 | 357 |  |

_This run took 61 s (market data 26 s, stats and character 11 s, experiments 23 s, main portfolio 2 s, cornering scan 0 s, ESI back-off 0 s; 1,464 ESI calls). A slow run usually means ESI rate limits (back-off) or a first-time lookup of many item types._
