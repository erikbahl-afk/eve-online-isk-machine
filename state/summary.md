# Summary · Wed 16 Dec 08:00 PST

Updated every ~2 hours. **Your real character** is the first section; everything after it is the **practice trader** (pretend ISK, real market data). Each section starts with a line on how to read it.

## ⚠ Alerts
_Automatic red flags from this run. The daily analysis must deal with each one: fix it, or explain why it's fine._


- 🟠 Liquidation value is 63% of net worth (3.21B of 5.10B): much of the stock couldn't be sold quickly without a big loss. _(open 41 days)_
- 🟠 Golem Exoplanets Hunter SKIN is 8.0% of net worth (409.06M). _(open 2 days)_
- 🟠 Black Market 'Valdimar' Drone Navigation DN-701 is 8.0% of net worth (408.16M). _(open 1 days)_
- 🟠 Typhoon Fleet Issue Capsuleer Elite XX SKIN is 8.6% of net worth (440.10M). _(open 41 days)_
- 🟠 Sell order for Shrapnel Bomb in amarr still has 24 left after 29 days. _(open 22 days)_
- 🔵 10,000 unallocated SP on the trading character. _(open 14 days)_
- 🔵 Sell order for State Security Token in jita still has 1 left after 12 days (small: under the dust line). _(open 5 days)_
- 🔵 Sell order for 'Cartel' Power Diagnostic System I in amarr still has 7 left after 41 days (repriced 1 d ago: step-down working). _(open 33 days)_
- 🔵 Sell order for Limited Expanded 'Archiver' Cargo in amarr still has 1 left after 29 days (repriced 1 d ago: step-down working). _(open 22 days)_
- 🔵 Sell order for Caldari Drone Specialization in amarr still has 5 left after 29 days (repriced 1 d ago: step-down working). _(open 22 days)_
- 🔵 Sell order for Legion Mjolnir Auto-Targeting Light Missile in amarr still has 128 left after 29 days (small: under the dust line). _(open 22 days)_
- 🔵 Sell order for Low-grade Nomad Gamma in jita still has 1 left after 12 days (repriced 3 d ago: step-down working). _(open 5 days)_
- 🔵 1 × Cartesian Temporal Coordinator unsold in the jita hangar for 17 days. _(open 9 days)_
- 🔵 629 × Compressed Brimful Bitumens unsold in the jita hangar for 7 days.
- 🔵 5 × Compressed Veldspar IV-Grade unsold in the jita hangar for 8 days. _(open 1 days)_
- 🔵 41 × Compressed Mercoxit II-Grade unsold in the jita hangar for 23 days. _(open 16 days)_
- 🔵 1 × Compressed Mordunium IV-Grade unsold in the jita hangar for 8 days. _(open 1 days)_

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

- **Net worth:** 5.10B (+2.00% in 48.9 days) · liquidation 3.21B
- **Where the ISK is:** cash 466.60M · locked in buy orders 295.41M · stock 2.43B · on a courier 1.91B
- **Profit so far (realized):** 100.12M. That's completed sales minus every fee paid. Fees: broker 262.77M, relist 114.73M, sales tax 122.51M, courier 483.00M
- **Location:** amarr · import hub amarr · shipments on the way 2
- **What's limiting profit** (near 100% = the bottleneck): order slots 39/113 · ISK in use 91% · your time last plan 22 of 25 min

## 3. Results by strategy
_station = buy and sell in the same hub · import = buy in Jita, ship, sell elsewhere · spec = bets ahead of patches. Realized stays at 0 until items actually sell._

| Strategy | Spent buying | Sold for | Fees | Realized profit |
|---|---|---|---|---|
| import | 4.86B | 2.51B | 717.30M | 159.17M |
| station | 2.03B | 1.13B | 143.21M | -59.05M |

## 4. Strategy experiments
_Separate pretend portfolios trading the same market with the same logins but different settings. Whichever wins for about 2 weeks gets adopted by the main one._

| Experiment | Kind | Net worth | Change | Liquidation | Realized profit | What it tests |
|---|---|---|---|---|---|---|
| main | main | 5.10B | +2.00% | 63% | 100.12M | current settings (drives INSTRUCTIONS.md) |
| control_fresh | regular | 5.19B | +3.88% | 86% | 194.00M | fresh 5B on current settings from 12-03: fair baseline for the fresh probes (main carries the 10-31 legacy lot) |
| start_1b | regular | 1.10B | +10.42% | 88% | 104.21M | 1B starting capital, normal sessions: the likely live start |
| imports_only | bold | 5.14B | +2.87% | 82% | 143.51M | BOLD (clock restarts 12-04: 0 trades to 12-03, see journal): no Jita station bids at all, so cash stays free for full import contracts (main: station -52M, import +173M) |
| start_1b_defer | regular | 1.01B | +1.03% | 100% | 10.31M | flex probe (12-10): 1B start + maint_defer_rate 5M/min: upkeep under 5 M/min waits until after new buys (start_1b spends 27-34% of capped sessions on it) |
| stale_step_20 | regular | 5.17B | +3.33% | 88% | 166.31M | risk probe: stale_step 0.20 (vs 0.10): faster step-down of stale sells frees capital sooner; judged on liq, unsold, realized |
| min_history_30 | regular | 4.98B | -0.47% | 85% | -23.60M | audit probe (12-14): pick_min_history_days 30: no new buys in items with <30 d of official history (main holds 0.96B = 19% NW in 6-day-old Wightstorm/Cryo items); judged vs control_fresh on realized, liq, worst position |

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
| 'Cartel' Power Diagnostic System I (amarr) | 0 | 0 | 25.69M | -25.69M |
| Dread Guristas Rocket Launcher (amarr) | 0 | 0 | 25.40M | -25.40M |
| Typhoon Fleet Issue Capsuleer Elite XX SKIN (amarr) | 0 | 0 | 23.82M | -23.82M |
| Standup M-Set Basic Small Ship Manufacturing Material Efficiency I (amarr) | 0 | 0 | 20.35M | -20.35M |

## 7. Which hub is best
_Market size = ISK spent per day buying from sell orders in that station. Items = how many pass our filters. Profit/day = expected daily profit from the best 30. Station = trading inside that hub; Import = buying in Jita and selling there._

| Hub | Market size/day | Station items | Station profit/day | Import items | Import profit/day |
|---|---|---|---|---|---|
| jita | 5.48T | 770 | 279.86M | - | - |
| amarr | 615.53B | 148 | 148.68M | 104 | 361.74M |
| dodixie | 186.17B | 17 | 33.44M | 101 | 265.83M |
| rens | 31.75B | 3 | 6.26M | 18 | 74.07M |
| hek | 76.43B | 3 | 5.73M | 36 | 158.37M |

## 8. Best items to trade inside Jita
_Buy at the highest buy price + 1 tick, sell at the lowest sell price − 1 tick. Margin is after all fees. On top = how much of the time between your logins our order would stay the best price before a rival undercuts it (sell side / buy side). Limited by = which resource it eats most: order slots, ISK, or your time._

| Item | Buy → sell price | Margin | Sold per day | On top (sell/buy) | Profit/day | Limited by |
|---|---|---|---|---|---|---|
| Cryostorm Mapper | 5.76M → 8.00M | 30.7% | 8.8 | 22% / 23% | 15.10M | ISK |
| Corpum C-Type Medium Energy Neutralizer | 79.63M → 120.40M | 42.3% | 0.4 | 22% / 21% | 12.40M | time |
| Kerr Sequencer | 401.60 → 671.70 | 57.6% | 53182.9 | 22% / 23% | 12.10M | time |
| Wightstorm Nirvana Booster IV | 18.65M → 27.38M | 38.2% | 1.7 | 21% / 21% | 12.02M | time |
| Compact Compounds | 205.50k → 311.70k | 42.8% | 135.2 | 22% / 21% | 11.64M | time |
| Shadow Serpentis Neutron Blaster Cannon | 29.79M → 53.64M | 69.8% | 0.5 | 51% / 51% | 9.51M | time |
| Centum C-Type Medium Armor Repairer | 90.37M → 122.70M | 27.7% | 0.5 | 23% / 21% | 11.84M | ISK |
| 50000MN Quad LiF Restrained Microwarpdrive | 70.29M → 95.55M | 27.8% | 0.5 | 46% / 58% | 9.41M | time |
| Syndicate 800mm Steel Plates | 72.57M → 95.98M | 24.3% | 0.5 | 46% / 52% | 9.14M | time |
| Dread Guristas Heavy Missile Launcher | 95.34M → 117.70M | 15.9% | 0.6 | 46% / 49% | 9.18M | time |
| 57493 | 16.02M → 21.88M | 28.4% | 1.8 | 63% / 59% | 8.11M | time |
| Shadow Serpentis Heavy Neutron Blaster | 25.01M → 35.22M | 32.5% | 1.1 | 47% / 63% | 8.41M | time |

## 9. Best items to import Jita → Amarr
_Buy from Jita sellers, ship by courier, sell just under the cheapest seller there. Margin is after shipping and fees. m³ = cargo volume per unit._

| Item | Jita price → sell price | m³ | Margin | Sold per day | On top | Profit/day | Limited by |
|---|---|---|---|---|---|---|---|
| Loki Defensive - Adaptive Defense Node | 42.44M → 80.62M | 40.0 | 76.1% | 0.8 | 45% | 26.13M | ISK |
| Triplot Scan Acquisition Array | 279.20M → 397.90M | 5.0 | 31.0% | 0.2 | 68% | 18.14M | ISK |
| Limited Expanded 'Archiver' Cargo | 21.87M → 48.09M | 5.0 | 104.6% | 0.6 | 51% | 13.58M | time |
| True Sansha Reactor Control Unit | 9.09M → 20.88M | 5.0 | 114.0% | 1.3 | 47% | 13.28M | time |
| Hound | 13.30M → 22.47M | 2,500.0 | 40.0% | 2.2 | 45% | 11.60M | time |
| Mid-grade Virtue Epsilon | 399.30M → 524.90M | 1.0 | 20.4% | 0.3 | 48% | 27.53M | ISK |
| Crystalline Carbonide Armor Plate | 7.36k → 11.77k | 1.0 | 37.1% | 3755.1 | 27% | 10.16M | time |
| Imperial Navy Infiltrator | 1.95M → 2.54M | 10.0 | 19.8% | 53.2 | 46% | 20.25M | ISK |
| Heavy Assault Missile Launcher II | 1.14M → 1.54M | 10.0 | 24.2% | 32.2 | 27% | 8.73M | time |
| 'Interruptive' Warp Disruptor | 28.77M → 44.61M | 5.0 | 42.9% | 0.6 | 70% | 7.75M | time |
| Sisters Combat Scanner Probe | 478.00k → 616.70k | 1.0 | 18.1% | 167.0 | 23% | 14.24M | ISK |
| Eifyr and Co. 'Gunslinger' Surgical Strike SS-903 | 17.30M → 26.45M | 1.0 | 40.8% | 1.1 | 49% | 7.46M | time |

## 10. Cornering watchlist (read-only, nothing is traded)
_Items where buying out the cheapest few sell orders and relisting higher would pay on paper. We only watch them, to learn whether such prices hold or get undercut._

| Hub | Item | Cheapest now | Buy out | Cost | Relist at | Paper profit | Return | Days to sell | Rival updates/day |
|---|---|---|---|---|---|---|---|---|---|
| jita | Zainou 'Deadeye' Target Navigation Prediction TN-902 | 6.80M | 5 orders / 53 units | 391.70M | 11.33M | 179.51M | 46% | 7.0 | 1.5 |
| jita | Eifyr and Co. 'Gunslinger' Motion Prediction MR-702 | 7.49M | 5 orders / 45 units | 356.83M | 12.49M | 177.82M | 50% | 4.8 | 1.9 |
| jita | Abyssal Ore Processing | 24.60M | 3 orders / 15 units | 370.35M | 36.30M | 147.61M | 40% | 1.9 | 1.4 |
| jita | Advanced Armor Layering | 15.82M | 3 orders / 24 units | 399.25M | 23.80M | 144.10M | 36% | 4.7 | 2.1 |
| jita | Felsic Magma | 6.47 | 5 orders / 61,051,976 units | 397.77M | 9.23 | 138.27M | 35% | 7.1 | 3.0 |
| jita | Zainou 'Snapshot' Light Missiles LM-902 | 6.46M | 4 orders / 49 units | 316.80M | 9.25M | 114.35M | 36% | 9.9 | 0.6 |
| jita | Blood Multifrequency M | 1.73M | 4 orders / 132 units | 250.73M | 2.87M | 109.77M | 44% | 9.5 | 2.3 |
| jita | Medium Auxiliary Thrusters I | 1.14M | 8 orders / 259 units | 297.62M | 1.65M | 108.16M | 36% | 9.7 | 2.7 |
| jita | Vindicator Penumbral Shadows SKIN | 50.00M | 6 orders / 6 units | 375.88M | 84.55M | 106.69M | 28% | 8.1 | 1.5 |
| amarr | Domination Large Shield Booster | 16.79M | 1 orders / 22 units | 369.38M | 22.62M | 104.00M | 28% | 7.4 | 0.4 |

## 11. Data health
_Is the market data flowing? Orders = orders seen in the station · Hours today = hours of data collected since 00:00 UTC · Trades seen = trades inferred since the last snapshot. Any note means something went wrong._

| Hub | Orders | Hours today | Trades seen | Note |
|---|---|---|---|---|
| jita | 380,701 | 18.0 | 9,553 |  |
| amarr | 132,346 | 18.0 | 2,327 |  |
| dodixie | 72,633 | 18.0 | 1,191 |  |
| rens | 34,427 | 18.0 | 294 |  |
| hek | 43,603 | 18.0 | 665 |  |

_This run took 53 s (market data 17 s, stats and character 15 s, experiments 19 s, main portfolio 2 s, cornering scan 0 s, ESI back-off 1 s; 1,480 ESI calls). A slow run usually means ESI rate limits (back-off) or a first-time lookup of many item types._
