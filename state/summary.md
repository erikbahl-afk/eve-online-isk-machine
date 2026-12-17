# Summary · Thu 17 Dec 02:00 PST

Updated every ~2 hours. **Your real character** is the first section; everything after it is the **practice trader** (pretend ISK, real market data). Each section starts with a line on how to read it.

## ⚠ Alerts
_Automatic red flags from this run. The daily analysis must deal with each one: fix it, or explain why it's fine._


- 🟠 Liquidation value is 64% of net worth (3.25B of 5.07B): much of the stock couldn't be sold quickly without a big loss. _(open 42 days)_
- 🟠 Golem Exoplanets Hunter SKIN is 8.1% of net worth (409.06M). _(open 3 days)_
- 🟠 Black Market 'Valdimar' Drone Navigation DN-701 is 8.0% of net worth (408.16M). _(open 2 days)_
- 🟠 Typhoon Fleet Issue Capsuleer Elite XX SKIN is 8.7% of net worth (440.10M). _(open 42 days)_
- 🟠 Sell order for Shrapnel Bomb in amarr still has 24 left after 30 days. _(open 23 days)_
- 🔵 10,000 unallocated SP on the trading character. _(open 15 days)_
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

- **Net worth:** 5.07B (+1.42% in 49.7 days) · liquidation 3.25B
- **Where the ISK is:** cash 489.54M · locked in buy orders 496.30M · stock 3.58B · on a courier 505.60M
- **Profit so far (realized):** 71.11M. That's completed sales minus every fee paid. Fees: broker 274.12M, relist 119.77M, sales tax 134.32M, courier 483.00M
- **Location:** jita · import hub amarr · shipments on the way 1
- **What's limiting profit** (near 100% = the bottleneck): order slots 46/113 · ISK in use 90% · your time last plan 25 of 25 min

## 3. Results by strategy
_station = buy and sell in the same hub · import = buy in Jita, ship, sell elsewhere · spec = bets ahead of patches. Realized stays at 0 until items actually sell._

| Strategy | Spent buying | Sold for | Fees | Realized profit |
|---|---|---|---|---|
| import | 4.86B | 2.51B | 720.36M | 156.11M |
| station | 2.13B | 1.47B | 156.54M | -85.00M |

## 4. Strategy experiments
_Separate pretend portfolios trading the same market with the same logins but different settings. Whichever wins for about 2 weeks gets adopted by the main one._

| Experiment | Kind | Net worth | Change | Liquidation | Realized profit | What it tests |
|---|---|---|---|---|---|---|
| main | main | 5.07B | +1.42% | 64% | 71.11M | current settings (drives INSTRUCTIONS.md) |
| control_fresh | regular | 5.22B | +4.50% | 87% | 224.85M | fresh 5B on current settings from 12-03: fair baseline for the fresh probes (main carries the 10-31 legacy lot) |
| start_1b | regular | 1.10B | +10.40% | 88% | 104.01M | 1B starting capital, normal sessions: the likely live start |
| imports_only | bold | 5.15B | +2.97% | 80% | 148.36M | BOLD (clock restarts 12-04: 0 trades to 12-03, see journal): no Jita station bids at all, so cash stays free for full import contracts (main: station -52M, import +173M) |
| start_1b_defer | regular | 1.01B | +1.41% | 100% | 14.08M | flex probe (12-10): 1B start + maint_defer_rate 5M/min: upkeep under 5 M/min waits until after new buys (start_1b spends 27-34% of capped sessions on it) |
| stale_step_20 | regular | 5.19B | +3.76% | 89% | 187.94M | risk probe: stale_step 0.20 (vs 0.10): faster step-down of stale sells frees capital sooner; judged on liq, unsold, realized |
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
| Cryograph Resolver (jita) | 24 | 7 | 6.74M | 12.15M |
| Gravid Vorton Tuning System Mutaplasmid (amarr) | 0 | 2 | 10.59M | 11.53M |
| Low-grade Crystal Epsilon (amarr) | 0 | 2 | 12.38M | -60.47M |
| Low-grade Nomad Gamma (jita) | 1 | 1 | 3.56M | -38.06M |
| 'Cartel' Power Diagnostic System I (amarr) | 0 | 0 | 27.10M | -27.10M |
| Dread Guristas Rocket Launcher (amarr) | 0 | 0 | 25.40M | -25.40M |
| Typhoon Fleet Issue Capsuleer Elite XX SKIN (amarr) | 0 | 0 | 23.82M | -23.82M |

## 7. Which hub is best
_Market size = ISK spent per day buying from sell orders in that station. Items = how many pass our filters. Profit/day = expected daily profit from the best 30. Station = trading inside that hub; Import = buying in Jita and selling there._

| Hub | Market size/day | Station items | Station profit/day | Import items | Import profit/day |
|---|---|---|---|---|---|
| jita | 5.36T | 742 | 267.46M | - | - |
| amarr | 617.42B | 160 | 143.40M | 99 | 375.63M |
| dodixie | 184.83B | 14 | 20.06M | 99 | 461.42M |
| rens | 30.65B | 2 | 3.43M | 24 | 118.99M |
| hek | 69.07B | 7 | 8.59M | 41 | 156.18M |

## 8. Best items to trade inside Jita
_Buy at the highest buy price + 1 tick, sell at the lowest sell price − 1 tick. Margin is after all fees. On top = how much of the time between your logins our order would stay the best price before a rival undercuts it (sell side / buy side). Limited by = which resource it eats most: order slots, ISK, or your time._

| Item | Buy → sell price | Margin | Sold per day | On top (sell/buy) | Profit/day | Limited by |
|---|---|---|---|---|---|---|
| Unstable Heat Sink Mutaplasmid | 46.65M → 67.91M | 37.0% | 1.0 | 21% / 21% | 17.08M | ISK |
| Corpum C-Type Medium Energy Neutralizer | 80.79M → 136.70M | 59.5% | 0.3 | 22% / 21% | 12.69M | time |
| Arabellata SW-900-I | 5.51M → 7.64M | 30.3% | 7.1 | 23% / 21% | 11.60M | time |
| True Sanshas Xray L | 5.00M → 10.55M | 99.1% | 1.7 | 67% / 57% | 8.60M | time |
| Large Core Defense Field Purger I | 2.56M → 4.54M | 67.5% | 4.9 | 53% / 65% | 8.45M | time |
| Cryograph Exactor | 2.71M → 3.76M | 30.4% | 15.2 | 22% / 23% | 12.15M | ISK |
| Syndicate 800mm Steel Plates | 72.63M → 97.20M | 25.8% | 0.5 | 48% / 50% | 8.65M | time |
| Pith A-Type EM Shield Hardener | 94.96M → 117.20M | 15.9% | 0.5 | 49% / 86% | 7.35M | time |
| Unstable Heavy Energy Neutralizer Mutaplasmid | 27.63M → 35.31M | 20.1% | 1.8 | 21% / 25% | 9.69M | time |
| Inherent Implants 'Squire' Capacitor Management EM-804 | 76.27M → 134.90M | 66.7% | 0.2 | 26% / 24% | 9.36M | time |
| Mid-grade Rapture Gamma | 122.10M → 153.70M | 18.2% | 0.3 | 48% / 77% | 7.20M | time |
| Large Moon Ore Compressor I | 75.23M → 93.82M | 17.1% | 0.7 | 24% / 47% | 8.66M | time |

## 9. Best items to import Jita → Amarr
_Buy from Jita sellers, ship by courier, sell just under the cheapest seller there. Margin is after shipping and fees. m³ = cargo volume per unit._

| Item | Jita price → sell price | m³ | Margin | Sold per day | On top | Profit/day | Limited by |
|---|---|---|---|---|---|---|---|
| Templar II | 11.00M → 23.87M | 1,000.0 | 96.4% | 1.9 | 28% | 19.84M | time |
| Triplot Scan Acquisition Array | 280.90M → 398.90M | 5.0 | 30.5% | 0.2 | 65% | 18.60M | ISK |
| Limited Expanded 'Archiver' Cargo | 20.96M → 48.00M | 5.0 | 113.2% | 0.6 | 51% | 13.55M | time |
| Eifyr and Co. 'Gunslinger' Surgical Strike SS-903 | 15.52M → 28.46M | 1.0 | 69.8% | 1.1 | 46% | 11.36M | time |
| Mid-grade Virtue Alpha | 77.94M → 110.80M | 1.0 | 30.6% | 0.5 | 53% | 11.73M | ISK |
| Mid-grade Virtue Epsilon | 399.00M → 522.80M | 1.0 | 20.0% | 0.3 | 48% | 20.80M | ISK |
| Loki Defensive - Adaptive Defense Node | 42.45M → 86.88M | 40.0 | 90.1% | 0.3 | 26% | 11.37M | time |
| Large Asteroid Ore Compressor I | 13.79M → 22.38M | 1,000.0 | 46.4% | 1.4 | 50% | 9.15M | time |
| Medium Auxiliary Nano Pump II | 14.37M → 20.80M | 10.0 | 33.1% | 2.1 | 22% | 10.07M | ISK |
| 'Augmented' Acolyte | 16.49M → 23.85M | 5.0 | 33.0% | 3.0 | 46% | 16.28M | ISK |
| Dread Guristas Rapid Heavy Missile Launcher | 36.19M → 46.58M | 20.0 | 17.8% | 1.4 | 61% | 8.67M | time |
| True Sansha Reactor Control Unit | 8.98M → 17.71M | 5.0 | 83.0% | 1.2 | 46% | 8.80M | time |

## 10. Cornering watchlist (read-only, nothing is traded)
_Items where buying out the cheapest few sell orders and relisting higher would pay on paper. We only watch them, to learn whether such prices hold or get undercut._

| Hub | Item | Cheapest now | Buy out | Cost | Relist at | Paper profit | Return | Days to sell | Rival updates/day |
|---|---|---|---|---|---|---|---|---|---|
| jita | Vorton Arc Guidance | 32.70M | 5 orders / 10 units | 337.87M | 51.00M | 147.27M | 44% | 2.2 | 2.1 |
| jita | Eifyr and Co. 'Gunslinger' Motion Prediction MR-702 | 7.49M | 5 orders / 38 units | 304.38M | 12.49M | 147.11M | 48% | 3.9 | 2.1 |
| jita | Glorified Gravid Ballistic Control System Mutaplasmid | 47.00M | 8 orders / 8 units | 387.87M | 66.31M | 116.75M | 30% | 5.7 | 1.7 |
| jita | Advanced Armor Layering | 15.80M | 3 orders / 20 units | 335.73M | 23.68M | 114.78M | 34% | 3.9 | 2.0 |
| jita | LAD Foundry Background | 103.00M | 3 orders / 3 units | 310.70M | 148.40M | 112.80M | 36% | 3.0 | 2.4 |
| jita | Thanatos Arkombine Arisen SKIN | 70.00M | 5 orders / 5 units | 384.00M | 103.30M | 107.32M | 28% | 5.6 | 2.7 |
| jita | Zainou 'Snapshot' Light Missiles LM-902 | 6.46M | 3 orders / 44 units | 284.49M | 9.25M | 102.67M | 36% | 7.3 | 0.5 |
| jita | Capital Blaster Specialization | 36.00M | 2 orders / 9 units | 325.99M | 50.00M | 102.07M | 31% | 7.8 | 0.4 |
| jita | Standup M-Set Energy Neutralizer Economy I | 113.50M | 3 orders / 3 units | 377.10M | 166.80M | 98.91M | 26% | 2.8 | 0.8 |
| jita | Amarr Drone Specialization | 2.30M | 10 orders / 150 units | 371.65M | 3.30M | 98.79M | 27% | 8.3 | 2.7 |

## 11. Data health
_Is the market data flowing? Orders = orders seen in the station · Hours today = hours of data collected since 00:00 UTC · Trades seen = trades inferred since the last snapshot. Any note means something went wrong._

| Hub | Orders | Hours today | Trades seen | Note |
|---|---|---|---|---|
| jita | 383,557 | 12.0 | 6,978 |  |
| amarr | 132,909 | 12.0 | 1,874 |  |
| dodixie | 72,384 | 12.0 | 836 |  |
| rens | 34,548 | 12.0 | 211 |  |
| hek | 43,558 | 12.0 | 481 |  |

_This run took 71 s (market data 28 s, stats and character 14 s, experiments 27 s, main portfolio 2 s, cornering scan 0 s, ESI back-off 0 s; 1,482 ESI calls). A slow run usually means ESI rate limits (back-off) or a first-time lookup of many item types._
