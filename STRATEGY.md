# Strategy

## Constraints we optimise for
- Character: Trade, Retail, Accounting, Broker Relations, Advanced Broker Relations, Marketing
  and Daytrading at V; Wholesale III–IV (113–129 order slots). 5–10B ISK.
- Sessions: 1–2 on weekdays (06:15–07:30 or 18:00–22:00 PT, usually evening) plus 1–2 at
  random weekend times. 30 minutes maximum each, sometimes cut short. Short moves are allowed
  within a session; long relocations at most once every two weeks.
- **Your time is the scarcest resource.** Each repricing click costs about 25 s, so an item has
  to earn enough per session to justify the clicks it costs.

## Strategies (v2)
Every order and every unit of stock carries a tag, so `state/summary.md` can show results per strategy.

**station**: buy and sell orders on the same item at one hub, repriced only at sessions.
- Score per item = net margin after tax, broker and relist fees × the units/day we'd capture.
- Units/day = observed volume × `alpha` × the average chance we're still top of the book until
  the next session.
- That chance comes from how often rivals update their orders in each 6-hour UTC block,
  weighted by when your sessions start (mostly 18–22 PT). Items whose rivals are European and
  asleep during your evening get credit for that. Items crowded by bots score close to zero.
- Filters: at least 6% net margin, at least 2M ISK/day, a sane spread, recent trade prices close to ours.

**import**: buy from Jita sellers, courier the goods to the import hub, sell there.
- The import hub is chosen automatically, once (the best expected profit of the four); reviews can change it.
- Requires at least 10% margin after shipping. A shipment goes out only when the courier's minimum
  fee is at most 3% of the cargo value. At most 12 items per session.
- Courier prices are **estimates** (see `config.toml` `[routes.*]`) until checked against real quotes.

**spec**: positions the reviewer opens in `state/spec.json` ahead of patches or events (capped at 10% of net worth).
```json
[{"hub": "jita", "type_id": 12345, "qty": 100, "max_buy": 1500000, "sell_after": "2026-12-01",
  "min_sell": 1800000, "note": "why", "active": true}]
```
The planner keeps a buy order up to `max_buy` until `qty` is held, holds the stock until
`sell_after`, then sells it no lower than `min_sell`.

## Choosing what to stock (shelf-space logic)
Think of it as a shop that can only restock when you log in. New items compete for three shelves:
order slots, ISK, and your seconds per session. Each candidate's score is profit/day divided by the
largest share of any of those it would use, so the scarcest resource drives the choice: a $1 × 10/day
item beats a $5 × 1/day item when slots or time are tight, but not when ISK is. Stock is sized to
last two session gaps, since shelves only get restocked at logins.

## How a session is laid out
- Start at whichever hub the character is in, do that hub's work, then jump-clone to the other hub
  (19 h cooldown assumed) and do its work there. Imports are bought and shipped at Jita.
- Time goes by tier: (1) fix undercut sells and list stock, (2) fix or cancel buys, imports and spec,
  (3) new station buys by expected profit. The plan uses 25 of the 30 minutes.
- Each hub's steps come in priority blocks (user's request): Block 1 must do (~45% of the time),
  Block 2 should do (~35%), Block 3 if there's time. Blocks are ranked by estimated ISK gained over the
  next gap per second of your time. Within a block, steps follow the in-game windows, sorted by item name,
  with an exact "type this" price plus the rule to use if the market has moved. Imports (market buys plus
  courier) stay together. If the second hub's Block 1 is worth more per minute, the checklist says to
  skip ahead to the jump.

## Guards against bad fills
- **Pumped prices:** we never plan around a sell price above recent real trade prices + 5%. Someone
  buying out the cheap sell orders can't bait us into raising our buy caps.
- **Falling prices:** no new buys of items whose trade price dropped >10% over the last ~2 days
  compared with the days before.
- **A way out (imports):** only import an item if the destination's best buy order would still return
  ≥60% of what we paid including shipping. Thin, high-markup items can't trap the bankroll.
- **No cosmetics:** SKINs and clothing (categories 91 and 30) are excluded everywhere: thin, irregular buyers.
- **Take the bid:** if selling straight into a buy order nets at least 97% of what listing would,
  sell immediately. It saves a slot, a repricing cycle and the risk of being undercut.

## Experiments run in parallel
`[[variants]]` in config.toml are extra paper portfolios that trade the same market data with the
same sessions but different settings (at most 6: 1 bold slot, 1 flex, the rest regular). Current:
`no_imports`, `start_1b`, `start_1b_more_time`, `exports`, `seeding`, `rotation` (bold). Retired
2026-11-05: `loose` (no difference from main) and `bold_dodixie_imports` (replaced by `rotation`).

## Bootstrap phase (live start may be ~1B, with longer sessions at first)
- The session times in Constraints are a floor. Early on the user may log in more and for longer.
- Below `import_min_nw` (4B), imports pause: a contract worth shipping (≥60% of 1.5B collateral) would be
  most of the bankroll in transit. Station trading compounds the capital first, then imports switch on.
- The `start_1b` and `start_1b_more_time` experiments measure the likely live start and what extra early
  time is worth. Use them to set expectations and the session plan for the first live weeks.

## Sizing and risk
- At most 8% of net worth in one item, 10% in speculation, and a 2% cash reserve. Slots are capped at 113.
- Sell floors start at break-even + 0.5%, and break-even includes the shipping cost. After 10 days
  we accept up to a 3% loss to free capital.
- Stock in transit is the courier's risk: reputable services repay the collateral.

## Fee model (base rates, ticks and relist verified in game 2026-11-04)
- Sales tax 7.5% × (1 − 0.11 × Accounting) = 3.375%.
- Broker fee at an NPC station: 3% − 0.3% × Broker Relations − 0.03% × faction standing −
  0.02% × corp standing = 1.5% with no standings.
- Relist fee: (1 − (0.5 + 0.06 × ABR)) × broker × new value + broker × any increase in value.
- Prices are limited to 4 significant figures (tick).

## Open questions and experiments (update as results come in)
1. ~~**Which import hub?**~~: closed 2026-12-16, keep Amarr. Rule: move the second clone only if another hub beats
   the current one for two weeks running. On 13 days of post-top_floor `state/hubs.csv` rows (12-02..12-16) Amarr led
   7 days and Dodixie 6 (by run 95 vs 104 of 199), never more than 2 days in a row; Hek and Rens trail at 40-60%.
   The fresh 5B variants that auto-picked Dodixie made +3.3-3.9% from 12-03 (main is skewed by the legacy lot), and
   start_1b in Amarr made +7.6%, so there's no evidence either way. `import_hub = "auto"` stays for go-live. Reopen if
   one hub leads the summary comparison for 14 days in a row.
2. ~~**Standings**~~: closed 2026-11-11, not worth it before ~15B. Each Caldari State point saves 0.03 pp of broker
   (2% of the fee at 1.5%), each Caldari Navy point 0.02 pp (1.3%); a realistic corp 5 / faction 2 saves 0.16 pp = 11%
   of Jita broker fees, max 10/10 saves 0.5 pp (floor 1%). Paper Jita broker fees run 1.0B/yr (start_1b) to 2.6B/yr
   (no_imports, 5B), about half that after the fill gate: so ~55–140M/yr for corp 5 / faction 2. Getting there means
   tens of hours of Caldari Navy missions on a 420k-SP character with no combat skills, delaying the trade plan.
   Caldari standings also don't touch Amarr fees (90% of main's broker fees are Amarr import listings).
   Revisit when real Jita broker fees pass ~1B/yr, or if the user wants to run missions anyway.
3. ~~**Player structures**~~: closed 2026-11-18 (3 days of `state/structure.json`, 16 reads). The Perimeter
   Tranquility Trading Tower's sell side is thin (~373 sell orders), its median ask is 1.06x Jita 4-4 and only 26%
   of shared types are cheaper: not a better place to buy or sell. Its buy side is the real thing: ~6,100 bids on
   ~3,850 types, 99% with a range of 1+ jumps, so they fill from Jita 4-4 sellers. ESI's public region feed already
   carries them, so the bot now adds them to the Jita book (`[reach]`; see 9). Structure broker fee: live-only (CHECKS.md).
4. **Wholesale IV/V**: only if slots become the limit (orders near 113 while good candidates go unused). Checked
   2026-11-18: main uses 41/113 slots, ISK in use 97%: capital is the limit, not slots. Parked.
5. **Later, when capital allows**: manufacturing (long jobs suit infrequent logins) and a
   second trading character (a third hub, more slots). Revisit at about 15B net worth.
6. **Calibration**: when live, compare real fills against what the simulation predicted and
   adjust `alpha` and `gone_weight`.
   Check first (2026-12-27): **thin 1-unit asks.** On thin days (≤ 3 units traded in the region, all at or above our ask)
   paper asks that were on top 91% of checks filled on 30% of the days, 0.20 units per inferred hub sale. The model
   discounts each eligible print by `alpha` (0.6) × predicted survival (raw 0.32 here), but a print at or above our ask already
   means no real rival was cheaper at that moment. So thin markets may sell 2–3x faster for real than on paper.
   Liquid items aren't affected (eligible volume ≫ remain). Unconditionally, the ask floors still fit (1–3 trades/day:
   observed top 0.41–0.50 vs model ~0.57–0.64). Not changed on paper: rivals reacting to a real order can't be measured
   without one. Compare real single-unit fills on thin books with the paper prediction in the first live weeks.
7. **Exports**: experiment `exports` running since 2026-11-05. The reverse trip. Buy cheap at the import hub (loot and mission
   drops get dumped there) and courier it to Jita on the same trip. That uses the session we're
   already in and the second clone.
8. **Seeding**: experiment `seeding` running since 2026-11-05 (demand assumed: 50% of the recent sales rate).
   Items with steady demand at the import hub but no sellers there. The current import
   scoring needs an existing sell side, so it misses these; estimate demand from ESI history.
9. **Structure orders**, answered 2026-11-18: yes, rivals already do this at scale. On 18 Nov 11 of main's 15 Jita
   bids (541M) had Perimeter bids with range 1-5 above our price, and on 2 types a Perimeter bid beat Jita 4-4's best,
   all invisible to the fill model, which only read Jita 4-4. Fixed: `[reach] jita` adds region bids whose range
   covers 4-4 to the Jita book. Still open for go-live: placing our own bids in Perimeter (lower fee?) needs the
   structure's real broker fee and a jump each time we reprice.
10. **Two import hubs in rotation**: bold experiment `rotation` running since 2026-11-05 (Dodixie and Amarr). (needs Infomorph Psychology II, 1,415 SP): the cooldown allows one
    jump per session, so each import hub would be visited every other session. That could suit thin, slow
    hubs (Rens, Hek). Infomorph Synchronizing III is enough: over 200 simulated weeks only 1.5% of
    session gaps fall in the 19–21 h window that level V would unlock, and 15% are under 19 h anyway.
11. ~~Sales tax uncertainty~~: settled in game, 7.5% base.
