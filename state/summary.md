# Summary · Thu 17 Dec 08:04 PST

Updated every ~2 hours. **Your real character** is the first section; everything after it is the **practice trader** (pretend ISK, real market data). Each section starts with a line on how to read it.

## ⚠ Alerts
_Automatic red flags from this run. The daily analysis must deal with each one: fix it, or explain why it's fine._


- 🟠 Liquidation value is 63% of net worth (3.19B of 5.08B): much of the stock couldn't be sold quickly without a big loss. _(open 42 days)_
- 🟠 Golem Exoplanets Hunter SKIN is 8.1% of net worth (409.06M). _(open 3 days)_
- 🟠 Black Market 'Valdimar' Drone Navigation DN-701 is 8.0% of net worth (408.16M). _(open 2 days)_
- 🟠 Typhoon Fleet Issue Capsuleer Elite XX SKIN is 8.7% of net worth (440.10M). _(open 42 days)_
- 🟠 Sell order for Shrapnel Bomb in amarr still has 24 left after 30 days. _(open 23 days)_
- 🔵 10,000 unallocated SP on the trading character. _(open 15 days)_
- 🔵 Sell order for State Security Token in jita still has 1 left after 13 days (small: under the dust line). _(open 6 days)_
- 🔵 Sell order for 'Cartel' Power Diagnostic System I in amarr still has 7 left after 42 days (repriced 1 d ago: step-down working). _(open 34 days)_
- 🔵 Sell order for Limited Expanded 'Archiver' Cargo in amarr still has 1 left after 30 days (repriced 1 d ago: step-down working). _(open 23 days)_
- 🔵 Sell order for Caldari Drone Specialization in amarr still has 5 left after 30 days (repriced 2 d ago: step-down working). _(open 23 days)_
- 🔵 Sell order for Legion Mjolnir Auto-Targeting Light Missile in amarr still has 128 left after 30 days (small: under the dust line). _(open 23 days)_
- 🔵 1 × Cartesian Temporal Coordinator unsold in the jita hangar for 18 days. _(open 10 days)_
- 🔵 629 × Compressed Brimful Bitumens unsold in the jita hangar for 8 days. _(open 1 days)_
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

- **Net worth:** 5.08B (+1.50% in 49.9 days) · liquidation 3.19B
- **Where the ISK is:** cash 509.56M · locked in buy orders 496.30M · stock 3.56B · on a courier 505.60M
- **Profit so far (realized):** 75.10M. That's completed sales minus every fee paid. Fees: broker 274.12M, relist 119.77M, sales tax 135.02M, courier 483.00M
- **Location:** jita · import hub amarr · shipments on the way 1
- **What's limiting profit** (near 100% = the bottleneck): order slots 44/113 · ISK in use 90% · your time last plan 25 of 25 min

## 3. Results by strategy
_station = buy and sell in the same hub · import = buy in Jita, ship, sell elsewhere · spec = bets ahead of patches. Realized stays at 0 until items actually sell._

| Strategy | Spent buying | Sold for | Fees | Realized profit |
|---|---|---|---|---|
| import | 4.86B | 2.51B | 720.36M | 156.11M |
| station | 2.13B | 1.50B | 156.54M | -81.01M |

## 4. Strategy experiments
_Separate pretend portfolios trading the same market with the same logins but different settings. Whichever wins for about 2 weeks gets adopted by the main one._

| Experiment | Kind | Net worth | Change | Liquidation | Realized profit | What it tests |
|---|---|---|---|---|---|---|
| main | main | 5.08B | +1.50% | 63% | 75.10M | current settings (drives INSTRUCTIONS.md) |
| control_fresh | regular | 5.23B | +4.54% | 85% | 226.80M | fresh 5B on current settings from 12-03: fair baseline for the fresh probes (main carries the 10-31 legacy lot) |
| start_1b | regular | 1.11B | +11.00% | 86% | 110.01M | 1B starting capital, normal sessions: the likely live start |
| imports_only | bold | 5.15B | +3.03% | 80% | 151.28M | BOLD (clock restarts 12-04: 0 trades to 12-03, see journal): no Jita station bids at all, so cash stays free for full import contracts (main: station -52M, import +173M) |
| start_1b_defer | regular | 1.02B | +1.85% | 100% | 18.51M | flex probe (12-10): 1B start + maint_defer_rate 5M/min: upkeep under 5 M/min waits until after new buys (start_1b spends 27-34% of capped sessions on it) |
| stale_step_20 | regular | 5.19B | +3.82% | 87% | 191.04M | risk probe: stale_step 0.20 (vs 0.10): faster step-down of stale sells frees capital sooner; judged on liq, unsold, realized |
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
| jita | 5.36T | 731 | 268.70M | - | - |
| amarr | 620.11B | 149 | 140.83M | 96 | 384.51M |
| dodixie | 183.71B | 10 | 18.09M | 98 | 473.15M |
| rens | 30.61B | 1 | 1.25M | 26 | 118.85M |
| hek | 70.65B | 3 | 5.20M | 37 | 165.75M |

## 8. Best items to trade inside Jita
_Buy at the highest buy price + 1 tick, sell at the lowest sell price − 1 tick. Margin is after all fees. On top = how much of the time between your logins our order would stay the best price before a rival undercuts it (sell side / buy side). Limited by = which resource it eats most: order slots, ISK, or your time._

| Item | Buy → sell price | Margin | Sold per day | On top (sell/buy) | Profit/day | Limited by |
|---|---|---|---|---|---|---|
| Corpum C-Type Medium Energy Neutralizer | 81.09M → 136.80M | 59.0% | 0.3 | 22% / 21% | 15.12M | time |
| Megaera's Modified Medium Energy Nosferatu | 284.20M → 484.10M | 60.5% | 0.1 | 65% / 57% | 15.62M | ISK |
| Low-grade Rapture Beta | 55.01M → 78.79M | 34.7% | 0.5 | 48% / 82% | 8.69M | time |
| Inherent Implants 'Squire' Capacitor Management EM-804 | 76.33M → 136.10M | 68.1% | 0.2 | 26% / 24% | 11.49M | time |
| Energy Neutralization Burst Projector | 97.38M → 142.70M | 37.9% | 0.2 | 52% / 83% | 8.39M | time |
| Syndicate 800mm Steel Plates | 72.52M → 96.99M | 25.7% | 0.5 | 47% / 50% | 8.82M | time |
| Low-grade Virtue Beta | 31.16M → 64.97M | 96.8% | 0.3 | 46% / 49% | 8.80M | time |
| Mid-grade Rapture Gamma | 122.00M → 149.90M | 15.4% | 0.4 | 48% / 78% | 7.80M | time |
| Unstable Heat Sink Mutaplasmid | 46.72M → 68.00M | 37.0% | 0.8 | 21% / 21% | 13.56M | ISK |
| Moreau YC128 Campaign Bus | 145.00M → 177.90M | 15.2% | 0.4 | 48% / 52% | 8.43M | time |
| Low-grade Virtue Delta | 81.45M → 128.70M | 48.8% | 0.2 | 46% / 47% | 8.54M | time |
| Standup Dragonfly I | 7.03M → 9.83M | 31.4% | 4.0 | 27% / 57% | 8.74M | time |

## 9. Best items to import Jita → Amarr
_Buy from Jita sellers, ship by courier, sell just under the cheapest seller there. Margin is after shipping and fees. m³ = cargo volume per unit._

| Item | Jita price → sell price | m³ | Margin | Sold per day | On top | Profit/day | Limited by |
|---|---|---|---|---|---|---|---|
| Templar II | 11.32M → 23.84M | 1,000.0 | 90.6% | 1.8 | 27% | 18.78M | time |
| Triplot Scan Acquisition Array | 280.00M → 399.20M | 5.0 | 31.0% | 0.3 | 65% | 21.90M | ISK |
| Limited Expanded 'Archiver' Cargo | 20.99M → 48.00M | 5.0 | 112.9% | 0.6 | 52% | 13.20M | time |
| Dread Guristas Rapid Heavy Missile Launcher | 33.03M → 46.58M | 20.0 | 29.5% | 1.3 | 61% | 12.82M | time |
| Loki Defensive - Adaptive Defense Node | 42.47M → 86.88M | 40.0 | 90.0% | 0.3 | 25% | 13.00M | time |
| Mid-grade Virtue Alpha | 77.92M → 111.70M | 1.0 | 31.8% | 0.5 | 52% | 12.39M | ISK |
| Eifyr and Co. 'Gunslinger' Surgical Strike SS-903 | 17.26M → 28.78M | 1.0 | 54.0% | 1.2 | 45% | 11.29M | time |
| Mid-grade Virtue Epsilon | 398.50M → 522.70M | 1.0 | 20.2% | 0.3 | 48% | 20.17M | ISK |
| Medium Auxiliary Nano Pump II | 14.39M → 20.88M | 10.0 | 33.4% | 2.5 | 22% | 12.07M | ISK |
| 'Augmented' Acolyte | 16.49M → 23.85M | 5.0 | 33.0% | 3.5 | 45% | 18.72M | ISK |
| Zainou 'Deadeye' Rapid Launch RL-1005 | 121.40M → 155.00M | 1.0 | 16.9% | 1.3 | 48% | 26.66M | ISK |
| True Sansha Reactor Control Unit | 9.00M → 17.70M | 5.0 | 82.5% | 1.1 | 46% | 8.48M | time |

## 10. Cornering watchlist (read-only, nothing is traded)
_Items where buying out the cheapest few sell orders and relisting higher would pay on paper. We only watch them, to learn whether such prices hold or get undercut._

| Hub | Item | Cheapest now | Buy out | Cost | Relist at | Paper profit | Return | Days to sell | Rival updates/day |
|---|---|---|---|---|---|---|---|---|---|
| jita | Eifyr and Co. 'Gunslinger' Motion Prediction MR-702 | 7.49M | 5 orders / 36 units | 289.39M | 12.49M | 138.33M | 48% | 3.8 | 2.1 |
| jita | Vorton Arc Guidance | 32.70M | 5 orders / 9 units | 305.17M | 51.00M | 131.45M | 43% | 2.0 | 2.1 |
| jita | Hurricane Fleet Issue Versus Blueforce SKIN | 24.00M | 2 orders / 4 units | 97.00M | 59.99M | 131.26M | 135% | 9.9 | 0.8 |
| jita | Crucifier Navy Issue | 10.00M | 2 orders / 28 units | 279.94M | 14.93M | 117.72M | 42% | 7.8 | 2.7 |
| jita | Micro Jump Drive Operation | 6.00M | 4 orders / 42 units | 253.59M | 9.23M | 115.37M | 45% | 9.4 | 3.0 |
| jita | Advanced Armor Layering | 15.80M | 3 orders / 20 units | 335.73M | 23.68M | 114.78M | 34% | 4.0 | 1.9 |
| jita | Large Graviton Smartbomb I | 849.50k | 4 orders / 287 units | 243.87M | 1.27M | 102.58M | 42% | 8.5 | 1.8 |
| jita | Standup M-Set Energy Neutralizer Economy I | 113.50M | 3 orders / 3 units | 377.10M | 166.80M | 98.91M | 26% | 2.9 | 0.8 |
| jita | Zainou 'Snapshot' Light Missiles LM-902 | 6.46M | 3 orders / 42 units | 271.57M | 9.25M | 97.99M | 36% | 7.0 | 0.5 |
| jita | Capital Energy Turret | 18.00M | 4 orders / 16 units | 311.09M | 26.78M | 96.50M | 31% | 8.7 | 0.6 |

## 11. Data health
_Is the market data flowing? Orders = orders seen in the station · Hours today = hours of data collected since 00:00 UTC · Trades seen = trades inferred since the last snapshot. Any note means something went wrong._

| Hub | Orders | Hours today | Trades seen | Note |
|---|---|---|---|---|
| jita | 383,228 | 18.1 | 1,395 |  |
| amarr | 132,903 | 18.1 | 189 |  |
| dodixie | 72,608 | 18.1 | 24 |  |
| rens | 34,528 | 18.1 | 16 |  |
| hek | 43,610 | 18.1 | 28 |  |

_This run took 46 s (market data 22 s, stats and character 5 s, experiments 18 s, main portfolio 1 s, cornering scan 0 s, ESI back-off 0 s; 1,472 ESI calls). A slow run usually means ESI rate limits (back-off) or a first-time lookup of many item types._
