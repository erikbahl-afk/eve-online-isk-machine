# Summary · Tue 15 Dec 22:00 PST

Updated every ~2 hours. **Your real character** is the first section; everything after it is the **practice trader** (pretend ISK, real market data). Each section starts with a line on how to read it.

## ⚠ Alerts
_Automatic red flags from this run. The daily analysis must deal with each one: fix it, or explain why it's fine._


- 🟠 Liquidation value is 63% of net worth (3.19B of 5.10B): much of the stock couldn't be sold quickly without a big loss. _(open 40 days)_
- 🟠 Golem Exoplanets Hunter SKIN is 8.0% of net worth (409.06M). _(open 1 days)_
- 🟠 Black Market 'Valdimar' Drone Navigation DN-701 is 8.0% of net worth (408.16M).
- 🟠 Typhoon Fleet Issue Capsuleer Elite XX SKIN is 8.6% of net worth (440.10M). _(open 40 days)_
- 🟠 Sell order for Shrapnel Bomb in amarr still has 28 left after 29 days. _(open 22 days)_
- 🔵 10,000 unallocated SP on the trading character. _(open 13 days)_
- 🔵 Sell order for State Security Token in jita still has 1 left after 12 days (small: under the dust line). _(open 4 days)_
- 🔵 Sell order for 'Cartel' Power Diagnostic System I in amarr still has 7 left after 40 days (repriced 1 d ago: step-down working). _(open 32 days)_
- 🔵 Sell order for Void XL in amarr still has 187 left after 32 days (repriced 2 d ago: step-down working). _(open 25 days)_
- 🔵 Sell order for Limited Expanded 'Archiver' Cargo in amarr still has 1 left after 29 days (repriced 1 d ago: step-down working). _(open 22 days)_
- 🔵 Sell order for Caldari Drone Specialization in amarr still has 5 left after 29 days (repriced 1 d ago: step-down working). _(open 22 days)_
- 🔵 Sell order for Legion Mjolnir Auto-Targeting Light Missile in amarr still has 128 left after 29 days (small: under the dust line). _(open 22 days)_
- 🔵 Sell order for Low-grade Nomad Gamma in jita still has 1 left after 12 days (repriced 2 d ago: step-down working). _(open 4 days)_
- 🔵 1 × Cartesian Temporal Coordinator unsold in the jita hangar for 17 days. _(open 8 days)_
- 🔵 5 × Compressed Veldspar IV-Grade unsold in the jita hangar for 8 days.
- 🔵 41 × Compressed Mercoxit II-Grade unsold in the jita hangar for 23 days. _(open 16 days)_
- 🔵 1 × Compressed Mordunium IV-Grade unsold in the jita hangar for 8 days.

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

- **Net worth:** 5.10B (+1.97% in 48.5 days) · liquidation 3.19B
- **Where the ISK is:** cash 426.76M · locked in buy orders 331.01M · stock 2.43B · on a courier 1.91B
- **Profit so far (realized):** 98.25M. That's completed sales minus every fee paid. Fees: broker 262.77M, relist 114.73M, sales tax 121.12M, courier 483.00M
- **Location:** amarr · import hub amarr · shipments on the way 2
- **What's limiting profit** (near 100% = the bottleneck): order slots 40/113 · ISK in use 92% · your time last plan 21 of 25 min

## 3. Results by strategy
_station = buy and sell in the same hub · import = buy in Jita, ship, sell elsewhere · spec = bets ahead of patches. Realized stays at 0 until items actually sell._

| Strategy | Spent buying | Sold for | Fees | Realized profit |
|---|---|---|---|---|
| import | 4.86B | 2.50B | 717.30M | 159.16M |
| station | 1.99B | 1.09B | 143.21M | -60.91M |

## 4. Strategy experiments
_Separate pretend portfolios trading the same market with the same logins but different settings. Whichever wins for about 2 weeks gets adopted by the main one._

| Experiment | Kind | Net worth | Change | Liquidation | Realized profit | What it tests |
|---|---|---|---|---|---|---|
| main | main | 5.10B | +1.97% | 63% | 98.25M | current settings (drives INSTRUCTIONS.md) |
| control_fresh | regular | 5.18B | +3.53% | 85% | 176.37M | fresh 5B on current settings from 12-03: fair baseline for the fresh probes (main carries the 10-31 legacy lot) |
| start_1b | regular | 1.10B | +10.32% | 88% | 103.19M | 1B starting capital, normal sessions: the likely live start |
| imports_only | bold | 5.13B | +2.59% | 82% | 129.32M | BOLD (clock restarts 12-04: 0 trades to 12-03, see journal): no Jita station bids at all, so cash stays free for full import contracts (main: station -52M, import +173M) |
| start_1b_defer | regular | 1.01B | +0.98% | 99% | 9.78M | flex probe (12-10): 1B start + maint_defer_rate 5M/min: upkeep under 5 M/min waits until after new buys (start_1b spends 27-34% of capped sessions on it) |
| stale_step_20 | regular | 5.16B | +3.24% | 87% | 162.01M | risk probe: stale_step 0.20 (vs 0.10): faster step-down of stale sells frees capital sooner; judged on liq, unsold, realized |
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
| jita | 5.47T | 772 | 299.33M | - | - |
| amarr | 612.33B | 141 | 130.09M | 109 | 362.23M |
| dodixie | 184.98B | 20 | 34.12M | 101 | 250.35M |
| rens | 32.49B | 3 | 6.18M | 23 | 86.40M |
| hek | 76.29B | 7 | 8.55M | 38 | 157.03M |

## 8. Best items to trade inside Jita
_Buy at the highest buy price + 1 tick, sell at the lowest sell price − 1 tick. Margin is after all fees. On top = how much of the time between your logins our order would stay the best price before a rival undercuts it (sell side / buy side). Limited by = which resource it eats most: order slots, ISK, or your time._

| Item | Buy → sell price | Margin | Sold per day | On top (sell/buy) | Profit/day | Limited by |
|---|---|---|---|---|---|---|
| Shadow Serpentis Neutron Blaster Cannon | 29.71M → 53.64M | 70.2% | 0.5 | 51% / 56% | 10.44M | time |
| Corpus C-Type Large Armor Repairer | 222.30M → 287.40M | 21.5% | 0.2 | 54% / 49% | 10.35M | time |
| Arabellata SW-900-I | 5.13M → 7.66M | 40.4% | 6.1 | 23% / 21% | 12.46M | time |
| Inherent Implants 'Squire' Capacitor Management EM-804 | 76.01M → 128.00M | 58.7% | 0.3 | 47% / 23% | 11.10M | time |
| Standup Manufacturing Plant I | 147.70M → 184.60M | 17.4% | 0.5 | 26% / 47% | 11.13M | ISK |
| Syndicate 800mm Steel Plates | 72.51M → 95.99M | 24.4% | 0.6 | 46% / 53% | 9.92M | time |
| Historic Yoiul Festival SKIN Crate | 7.02M → 9.69M | 29.8% | 5.5 | 23% / 30% | 11.11M | time |
| Dread Guristas Heavy Missile Launcher | 95.34M → 118.00M | 16.2% | 0.7 | 46% / 48% | 9.98M | ISK |
| Kerr Sequencer | 401.60 → 674.50 | 58.3% | 48153.8 | 22% / 23% | 11.09M | time |
| Cryonic Stasis Webifier | 12.66M → 23.00M | 71.3% | 1.2 | 22% / 26% | 10.81M | time |
| Corpum C-Type Medium Energy Neutralizer | 79.01M → 120.00M | 43.0% | 0.3 | 22% / 21% | 10.72M | time |
| Low-grade Rapture Delta | 99.93M → 136.30M | 28.2% | 0.3 | 28% / 57% | 9.36M | time |

## 9. Best items to import Jita → Amarr
_Buy from Jita sellers, ship by courier, sell just under the cheapest seller there. Margin is after shipping and fees. m³ = cargo volume per unit._

| Item | Jita price → sell price | m³ | Margin | Sold per day | On top | Profit/day | Limited by |
|---|---|---|---|---|---|---|---|
| Loki Defensive - Adaptive Defense Node | 42.48M → 80.62M | 40.0 | 75.9% | 0.7 | 46% | 23.23M | ISK |
| Limited Expanded 'Archiver' Cargo | 21.90M → 48.12M | 5.0 | 104.4% | 0.6 | 52% | 14.57M | time |
| Triplot Scan Acquisition Array | 293.20M → 397.90M | 5.0 | 24.5% | 0.2 | 71% | 16.52M | ISK |
| Mid-grade Virtue Epsilon | 401.00M → 525.20M | 1.0 | 20.0% | 0.4 | 49% | 29.14M | ISK |
| Hound | 13.33M → 22.47M | 2,500.0 | 39.6% | 2.1 | 45% | 10.81M | time |
| True Sansha Reactor Control Unit | 9.09M → 19.15M | 5.0 | 95.9% | 1.1 | 48% | 9.95M | time |
| Crystalline Carbonide Armor Plate | 7.36k → 11.77k | 1.0 | 37.2% | 3853.6 | 27% | 10.44M | time |
| Imperial Navy Infiltrator | 1.91M → 2.53M | 10.0 | 21.7% | 52.0 | 46% | 21.30M | ISK |
| 'Interruptive' Warp Disruptor | 28.87M → 44.62M | 5.0 | 42.4% | 0.7 | 72% | 8.37M | time |
| Core Temperature Regulator | 3.10M → 4.37M | 180.0 | 27.7% | 12.8 | 46% | 10.89M | ISK |
| Heavy Assault Missile Launcher II | 1.15M → 1.54M | 10.0 | 22.6% | 31.1 | 27% | 7.96M | time |
| Sisters Combat Scanner Probe | 476.40k → 615.60k | 1.0 | 18.3% | 162.0 | 23% | 13.91M | ISK |

## 10. Cornering watchlist (read-only, nothing is traded)
_Items where buying out the cheapest few sell orders and relisting higher would pay on paper. We only watch them, to learn whether such prices hold or get undercut._

| Hub | Item | Cheapest now | Buy out | Cost | Relist at | Paper profit | Return | Days to sell | Rival updates/day |
|---|---|---|---|---|---|---|---|---|---|
| jita | Eifyr and Co. 'Gunslinger' Motion Prediction MR-702 | 7.49M | 5 orders / 51 units | 401.84M | 12.49M | 204.09M | 51% | 5.5 | 1.9 |
| jita | Vorton Projector Operation | 22.30M | 2 orders / 15 units | 349.90M | 34.97M | 149.08M | 43% | 3.3 | 1.9 |
| jita | Low-grade Wedge Gamma | 94.67M | 3 orders / 4 units | 397.47M | 141.00M | 139.03M | 35% | 9.8 | 0.1 |
| jita | Zainou 'Gypsy' Long Range Targeting LT-803 | 18.30M | 3 orders / 17 units | 311.25M | 27.52M | 133.78M | 43% | 2.9 | 1.1 |
| jita | Felsic Magma | 6.49 | 3 orders / 58,148,308 units | 378.97M | 9.23 | 131.58M | 35% | 5.2 | 2.9 |
| jita | Zainou 'Snapshot' Light Missiles LM-902 | 6.46M | 4 orders / 49 units | 316.80M | 9.25M | 114.35M | 36% | 8.0 | 0.7 |
| jita | Cryo-Convergence - Unlimited | 105.00M | 1 orders / 1 units | 105.00M | 230.40M | 114.17M | 109% | 1.5 | 1.1 |
| jita | Mobile Medium Warp Disruptor I | 5.90M | 4 orders / 60 units | 358.65M | 8.25M | 112.39M | 31% | 5.3 | 2.7 |
| jita | Capital Computer System | 13.00M | 1 orders / 23 units | 299.00M | 18.79M | 112.10M | 37% | 1.0 | 2.3 |
| jita | Medium Auxiliary Thrusters I | 1.14M | 9 orders / 267 units | 306.73M | 1.65M | 111.33M | 36% | 9.7 | 2.9 |

## 11. Data health
_Is the market data flowing? Orders = orders seen in the station · Hours today = hours of data collected since 00:00 UTC · Trades seen = trades inferred since the last snapshot. Any note means something went wrong._

| Hub | Orders | Hours today | Trades seen | Note |
|---|---|---|---|---|
| jita | 383,484 | 8.0 | 618 |  |
| amarr | 131,885 | 8.0 | 0 | no new data since last run |
| dodixie | 72,554 | 8.0 | 0 | no new data since last run |
| rens | 34,250 | 8.0 | 0 | no new data since last run |
| hek | 43,445 | 8.0 | 0 | no new data since last run |

_This run took 41 s (market data 16 s, stats and character 3 s, experiments 18 s, main portfolio 2 s, cornering scan 0 s, ESI back-off 0 s; 1,426 ESI calls). A slow run usually means ESI rate limits (back-off) or a first-time lookup of many item types._
