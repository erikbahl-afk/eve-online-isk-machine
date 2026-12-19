# Summary · Fri 18 Dec 16:54 PST

Updated every ~2 hours. **Your real character** is the first section; everything after it is the **practice trader** (pretend ISK, real market data). Each section starts with a line on how to read it.

## ⚠ Alerts
_Automatic red flags from this run. The daily analysis must deal with each one: fix it, or explain why it's fine._


- 🟠 Liquidation value is 62% of net worth (3.16B of 5.09B): much of the stock couldn't be sold quickly without a big loss. _(open 43 days)_
- 🟠 Golem Exoplanets Hunter SKIN is 8.0% of net worth (409.06M). _(open 4 days)_
- 🟠 Black Market 'Valdimar' Drone Navigation DN-701 is 8.0% of net worth (408.16M). _(open 3 days)_
- 🟠 Typhoon Fleet Issue Capsuleer Elite XX SKIN is 8.6% of net worth (440.10M). _(open 43 days)_
- 🟠 Sell order for Shrapnel Bomb in amarr still has 22 left after 31 days. _(open 24 days)_
- 🔵 10,000 unallocated SP on the trading character. _(open 16 days)_
- 🔵 Sell order for State Security Token in jita still has 1 left after 14 days (small: under the dust line). _(open 7 days)_
- 🔵 Sell order for Dual Heavy Pulse Laser II in amarr still has 12 left after 7 days (repriced 2 d ago: step-down working).
- 🔵 Sell order for Exigent Medium Drone Firepower Mutaplasmid in amarr still has 5 left after 7 days (repriced 2 d ago: step-down working).
- 🔵 Sell order for 'Cartel' Power Diagnostic System I in amarr still has 7 left after 43 days (repriced 2 d ago: step-down working). _(open 35 days)_
- 🔵 Sell order for Limited Expanded 'Archiver' Cargo in amarr still has 1 left after 31 days (repriced 2 d ago: step-down working). _(open 24 days)_
- 🔵 Sell order for Caldari Drone Specialization in amarr still has 4 left after 31 days (repriced 3 d ago: step-down working). _(open 24 days)_
- 🔵 Sell order for Legion Mjolnir Auto-Targeting Light Missile in amarr still has 128 left after 31 days (small: under the dust line). _(open 24 days)_
- 🔵 13 × Quantum Microprocessor unsold in the amarr hangar for 7 days.
- 🔵 2 × Photonic Metamaterials unsold in the amarr hangar for 7 days.
- 🔵 1 × Compressed Raspite X-Grade unsold in the amarr hangar for 7 days.
- 🔵 1 × Cartesian Temporal Coordinator unsold in the jita hangar for 20 days. _(open 11 days)_
- 🔵 629 × Compressed Brimful Bitumens unsold in the jita hangar for 9 days. _(open 2 days)_
- 🔵 5 × Compressed Veldspar IV-Grade unsold in the jita hangar for 11 days. _(open 4 days)_
- 🔵 41 × Compressed Mercoxit II-Grade unsold in the jita hangar for 25 days. _(open 18 days)_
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

- **Net worth:** 5.09B (+1.89% in 51.3 days) · liquidation 3.16B
- **Where the ISK is:** cash 598.57M · locked in buy orders 496.30M · stock 3.49B · on a courier 505.60M
- **Profit so far (realized):** 94.70M. That's completed sales minus every fee paid. Fees: broker 274.12M, relist 119.77M, sales tax 138.13M, courier 483.00M
- **Location:** jita · import hub amarr · shipments on the way 1
- **What's limiting profit** (near 100% = the bottleneck): order slots 43/113 · ISK in use 88% · your time last plan 24 of 25 min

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
| start_1b | regular | 1.13B | +12.55% | 86% | 125.52M | 1B starting capital, normal sessions: the likely live start |
| imports_only | bold | 5.18B | +3.70% | 77% | 184.89M | BOLD (clock restarts 12-04: 0 trades to 12-03, see journal): no Jita station bids at all, so cash stays free for full import contracts (main: station -52M, import +173M) |
| start_1b_defer | regular | 1.03B | +2.81% | 100% | 28.09M | flex probe (12-10): 1B start + maint_defer_rate 5M/min: upkeep under 5 M/min waits until after new buys (start_1b spends 27-34% of capped sessions on it) |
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
| jita | 5.34T | 699 | 326.42M | - | - |
| amarr | 598.49B | 160 | 155.90M | 104 | 423.25M |
| dodixie | 175.99B | 19 | 32.03M | 82 | 339.16M |
| rens | 27.47B | 1 | 884.00k | 20 | 109.65M |
| hek | 63.91B | 5 | 9.48M | 34 | 191.19M |

## 8. Best items to trade inside Jita
_Buy at the highest buy price + 1 tick, sell at the lowest sell price − 1 tick. Margin is after all fees. On top = how much of the time between your logins our order would stay the best price before a rival undercuts it (sell side / buy side). Limited by = which resource it eats most: order slots, ISK, or your time._

| Item | Buy → sell price | Margin | Sold per day | On top (sell/buy) | Profit/day | Limited by |
|---|---|---|---|---|---|---|
| XL Torpedo Launcher II | 146.20M → 198.10M | 27.4% | 0.5 | 24% / 22% | 21.14M | ISK |
| Vigilance Resonance Key | 17.60M → 23.79M | 27.1% | 3.9 | 23% / 23% | 18.16M | ISK |
| Cryostatic Nullifier | 8.04M → 11.85M | 38.8% | 10.2 | 21% / 22% | 31.08M | ISK |
| Inherent Implants 'Squire' Capacitor Management EM-804 | 76.60M → 141.30M | 74.0% | 0.2 | 25% / 23% | 13.01M | time |
| Large Moon Ore Compressor I | 75.24M → 93.65M | 16.9% | 0.9 | 24% / 47% | 10.91M | ISK |
| Gravid 100MN Afterburner Mutaplasmid | 15.43M → 26.04M | 59.0% | 1.2 | 22% / 22% | 11.17M | time |
| Energy Neutralization Burst Projector | 97.38M → 142.60M | 37.8% | 0.2 | 51% / 77% | 8.13M | time |
| ORE Green Salvage Package | 3.16M → 4.40M | 31.0% | 32.1 | 22% / 23% | 30.58M | ISK |
| Kerr Sequencer | 402.00 → 725.90 | 70.3% | 37387.5 | 22% / 25% | 10.42M | time |
| Entosis Link II | 122.50M → 168.10M | 29.0% | 0.2 | 47% / 57% | 8.49M | time |
| Standup Dragonfly I | 7.05M → 10.53M | 40.6% | 3.0 | 48% / 51% | 8.54M | time |
| Imperial Navy 200mm Steel Plates | 9.42M → 11.95M | 19.2% | 4.8 | 47% / 52% | 8.35M | time |

## 9. Best items to import Jita → Amarr
_Buy from Jita sellers, ship by courier, sell just under the cheapest seller there. Margin is after shipping and fees. m³ = cargo volume per unit._

| Item | Jita price → sell price | m³ | Margin | Sold per day | On top | Profit/day | Limited by |
|---|---|---|---|---|---|---|---|
| Medium Auxiliary Nano Pump II | 14.14M → 21.67M | 10.0 | 41.2% | 3.7 | 21% | 21.22M | time |
| Loki Defensive - Adaptive Defense Node | 41.85M → 83.85M | 40.0 | 86.0% | 0.6 | 24% | 20.42M | time |
| Legion Mjolnir Auto-Targeting Heavy Missile | 1.79k → 3.99k | 0.0 | 107.8% | 8673.6 | 52% | 16.67M | time |
| Mid-grade Virtue Alpha | 77.75M → 116.50M | 1.0 | 37.9% | 0.5 | 46% | 15.48M | time |
| Tornado Fleet Issue | 146.00M → 212.60M | 15,000.0 | 27.2% | 0.6 | 63% | 25.11M | ISK |
| Large Asteroid Ore Compressor I | 13.77M → 24.07M | 1,000.0 | 58.3% | 1.5 | 46% | 11.97M | time |
| Federation Navy 5MN Microwarpdrive | 29.00M → 43.97M | 10.0 | 39.6% | 0.9 | 100% | 10.16M | time |
| Pilgrim | 117.90M → 161.20M | 10,000.0 | 20.7% | 0.5 | 47% | 11.33M | time |
| Large Disintegrator Specialization | 100.50M → 138.90M | 0.0 | 26.9% | 0.8 | 52% | 20.17M | ISK |
| Gistum A-Type Multispectrum Shield Hardener | 979.80M → 1.28B | 5.0 | 20.2% | 0.2 | 49% | 42.51M | ISK |
| Heavy Pulse Laser II | 2.03M → 2.95M | 10.0 | 33.5% | 16.0 | 24% | 10.74M | time |
| Pithum B-Type Medium Shield Booster | 164.80M → 211.90M | 10.0 | 17.7% | 0.4 | 24% | 10.92M | ISK |

## 10. Cornering watchlist (read-only, nothing is traded)
_Items where buying out the cheapest few sell orders and relisting higher would pay on paper. We only watch them, to learn whether such prices hold or get undercut._

| Hub | Item | Cheapest now | Buy out | Cost | Relist at | Paper profit | Return | Days to sell | Rival updates/day |
|---|---|---|---|---|---|---|---|---|---|
| jita | True Chaos - Unlimited | 100.00M | 1 orders / 4 units | 400.00M | 161.70M | 215.27M | 54% | 2.6 | 2.7 |
| jita | Federation Navy Thorium Charge L | 992.00 | 4 orders / 377,052 units | 388.15M | 1.50k | 150.93M | 39% | 8.1 | 0.9 |
| jita | Eifyr and Co. 'Gunslinger' Motion Prediction MR-702 | 7.49M | 6 orders / 37 units | 361.93M | 14.28M | 140.68M | 39% | 4.0 | 2.3 |
| jita | Inherent Implants 'Squire' Capacitor Systems Operation EO-602 | 6.48M | 2 orders / 51 units | 330.43M | 9.70M | 140.15M | 42% | 5.6 | 0.6 |
| jita | Dark Blood Heavy Pulse Laser | 48.39M | 3 orders / 7 units | 339.28M | 70.58M | 130.69M | 39% | 3.6 | 1.3 |
| jita | Nyx Aurora Universalis SKIN | 59.99M | 5 orders / 5 units | 359.89M | 99.99M | 115.69M | 32% | 9.2 | 2.0 |
| jita | Coreli C-Type Multispectrum Coating | 67.00M | 3 orders / 5 units | 385.27M | 104.20M | 110.33M | 29% | 1.5 | 2.0 |
| jita | Vorton Projector Operation | 21.60M | 3 orders / 11 units | 256.60M | 34.97M | 109.32M | 43% | 3.2 | 0.6 |
| jita | Capital Pulse Laser Specialization | 37.50M | 3 orders / 10 units | 375.10M | 49.99M | 100.43M | 27% | 5.4 | 0.7 |
| jita | Vedmak Unbridled Glory SKIN | 17.00M | 6 orders / 9 units | 202.05M | 34.99M | 97.51M | 48% | 7.8 | 1.8 |

## 11. Data health
_Is the market data flowing? Orders = orders seen in the station · Hours today = hours of data collected since 00:00 UTC · Trades seen = trades inferred since the last snapshot. Any note means something went wrong._

| Hub | Orders | Hours today | Trades seen | Note |
|---|---|---|---|---|
| jita | 380,278 | 1.2 | 4,728 |  |
| amarr | 133,445 | 1.2 | 1,212 |  |
| dodixie | 73,774 | 1.2 | 545 |  |
| rens | 34,682 | 1.2 | 210 |  |
| hek | 43,721 | 1.2 | 351 |  |

_This run took 44 s (market data 17 s, stats and character 6 s, experiments 19 s, main portfolio 2 s, cornering scan 0 s, ESI back-off 0 s; 1,419 ESI calls). A slow run usually means ESI rate limits (back-off) or a first-time lookup of many item types._
