import numpy as np
import pandas as pd

from trader import market
from trader.common import load_config
from trader.fees import Fees, tick_down, tick_up, valid_down, valid_up
from trader.sim import Sim, new_portfolio

CFG = load_config()


def test_ticks():
    assert tick_down(12_340_000) == 12_330_000
    assert tick_down(10_000_000) == 9_999_000
    assert tick_up(9_999_000) == 10_000_000
    assert tick_up(12_340_000) == 12_350_000
    assert tick_down(5.55) == 5.54
    assert valid_down(12_345_678) == 12_340_000
    assert valid_up(12_345_678) == 12_350_000


def test_fees():
    f = Fees(CFG)
    assert abs(f.broker - 0.015) < 1e-12
    assert abs(f.tax - 0.03375) < 1e-12
    # price drop: only the relist part, 20% of broker on new value
    assert abs(f.relist_fee(100, 90, 1000) - 0.2 * 0.015 * 90_000) < 1e-6


def book(rows):
    return pd.DataFrame(rows, columns=["order_id", "type_id", "is_buy", "price", "vol", "issued", "duration"])


def test_diff_prints():
    t0, t1 = 1_000_000, 1_007_200
    prev = book([
        (1, 7, False, 100.0, 10, t0 - 999, 90),   # partially bought
        (2, 7, False, 105.0, 5, t0 - 999, 90),    # vanished at top after 1 is... deeper -> cancel
        (3, 7, True, 90.0, 20, t0 - 999, 90),     # vanished top bid -> sold into
        (4, 7, True, 80.0, 20, t0 - 999, 90),     # vanished deep bid, better bid remains -> cancel
        (5, 7, True, 85.0, 20, t0 - 999, 90),     # stays
    ])
    cur = book([
        (1, 7, False, 100.0, 4, t0 - 999, 90),
        (5, 7, True, 85.0, 20, t0 - 999, 90),
        (6, 7, False, 99.0, 3, t0 + 100, 90),     # new undercut
    ])
    pr = market.diff_prints(prev, cur, market.tops(prev), market.tops(cur), t1, 0.8)
    asks = pr[pr.side == "ask"]
    bids = pr[pr.side == "bid"]
    assert asks.qty.sum() == 6 and asks.price.tolist() == [100.0]
    assert bids.qty.sum() == 16 and bids.price.tolist() == [90.0]
    upd = market.update_counts(cur, market.tops(cur), t0)
    assert upd.loc[7, "ask_upd"] == 1
    upd = market.update_counts(cur, market.tops(cur), t0, market.tops(prev))
    assert upd.loc[7, "ask_beat"] == 1 and upd.loc[7, "bid_beat"] == 0  # 99 < prev best 100
    late = book([(6, 7, False, 101.0, 3, t0 + 100, 90)])   # new but behind the old best: near-top, not a beat
    u2 = market.update_counts(late, market.tops(late), t0, market.tops(prev))
    assert u2.loc[7, "ask_upd"] == 1 and u2.loc[7, "ask_beat"] == 0
    assert set(market.UPD_COLS) <= set(market.SUM_COLS)


def test_day_and_stats():
    top = pd.DataFrame({"best_ask": [100.0], "best_bid": [90.0]}, index=pd.Index([7], name="type_id"))
    pr = pd.DataFrame({"type_id": [7, 7], "side": ["ask", "bid"], "price": [100.0, 90.0], "qty": [6.0, 4.0]})
    upd = pd.DataFrame({"ask_upd": [2.0], "bid_upd": [0.0]}, index=pd.Index([7], name="type_id"))
    d = market.Day("2026-01-01")
    t0 = 1_800_000_000 - 1_800_000_000 % 86400  # 00:00 UTC
    d.add("jita", market.aggregate(pr, upd, top), t0, t0 + 7200)
    d.add("jita", market.aggregate(pr, upd, top), t0 + 7200, t0 + 14400)
    f = d.frame()
    assert f.ask_units.iloc[0] == 12 and f.hours.iloc[0] == 4 and f.hours0.iloc[0] == 4
    st = market.build_stats("jita", [], f)
    assert abs(st.loc[7, "A"] - 72) < 1e-9 and abs(st.loc[7, "lam_a"] - 1.0) < 1e-9
    assert market.block_hours(t0 + 5 * 3600, t0 + 7 * 3600) == [1.0, 1.0, 0.0, 0.0]
    empty = market.aggregate(pr.iloc[:0], upd, top)
    assert empty.loc[7, "ask_units"] == 0
    # a Day cached before ask_beat/bid_beat existed must still flush (11-25 outage: KeyError on rollover)
    d.rows["jita"] = d.rows["jita"].drop(columns=["ask_beat", "bid_beat"])
    f2 = d.frame()
    assert list(f2.columns) == market.DAILY_COLS and f2.ask_beat.iloc[0] == 0
    # held types are stored even below the daily value floor, so rival activity on them is visible (12-23)
    assert len(d.frame(min_isk=1e12)) == 0
    d.keep = {7}
    assert list(d.frame(min_isk=1e12).type_id) == [7]
    from trader.run import held_types
    assert held_types({"inventory": {"jita": {"5": {}}}, "orders": [{"type_id": 9}]}) == {5, 9}


def test_fill_and_session():
    pf = new_portfolio(CFG, 0)
    ledger = []
    sim = Sim(CFG, pf, Fees(CFG), np.random.default_rng(1), ledger)
    o = sim.place_buy("jita", 7, 10, 90_000.0, 0)
    assert o and pf["cash"] < 5e9 - 900_000
    stats = pd.DataFrame({f"lam_{s}{b}": [0.0] for s in "ab" for b in range(4)}, index=[7])
    pr = pd.DataFrame({"type_id": [7], "side": ["bid"], "price": [89_000.0], "qty": [100.0]})
    sim.apply_fills("jita", pr, stats, 0, 7200)
    assert pf["inventory"]["jita"]["7"]["qty"] == 10 and not pf["orders"]
    top = pd.DataFrame({"best_ask": [100_000.0], "best_bid": [91_000.0]}, index=[7])
    plan = {"steps": [{"kind": "new_sell", "hub": "jita", "type_id": 7, "qty": 10, "floor": 95_000.0,
                       "fallback": 120_000.0, "secs": 45, "group": 2}]}
    done, _ = sim.execute(plan, {"jita": top}, {}, {}, 8000, 1800)
    assert done == 1 and pf["orders"][0]["price"] == 99_990
    pr = pd.DataFrame({"type_id": [7], "side": ["ask"], "price": [100_000.0], "qty": [50.0]})
    sim.apply_fills("jita", pr, stats, 8000, 15200)
    assert not pf["orders"] and pf["pnl"]["realized"] > 0


def test_history_gate_blocks_fills_nobody_traded_at():
    from trader.market import PriceLevels
    hist = pd.DataFrame({"date": ["1970-01-05", "1970-01-06", "1970-01-07", "1970-01-08"],
                         "lowest": [100.0, 100.0, 80.0, 100.0], "highest": [120.0] * 4, "volume": [5, 5, 5, 5]})
    lv = PriceLevels(None, {}, days=14, fetch=lambda hub, ty: hist)
    t = 8 * 86400
    assert lv.reach("jita", 7, "buy", 60.0, t) == 0.0     # bid below every official trade
    assert lv.reach("jita", 7, "buy", 90.0, t) == 0.25    # one day in four traded down to 90
    assert lv.reach("jita", 7, "sell", 130.0, t) == 0.0   # ask above every official trade
    assert lv.reach("jita", 7, "sell", 110.0, t) == 1.0
    assert PriceLevels(None, {}, fetch=lambda h, ty: None).reach("jita", 7, "buy", 1.0, t) == 1.0  # unknown: no change
    short = PriceLevels(None, {}, days=14, reach_days=2, fetch=lambda hub, ty: hist)
    assert short.reach("jita", 7, "buy", 90.0, t) == 0.5  # only the last 2 days (one traded down to 80)
    assert short.reach("jita", 7, "buy", 90.0, 9 * 86400) == 0.0  # the dip to 80 has left the window
    assert short.day_volume("jita", 7, t) == 5.0  # volume still uses the 14-day look-back
    pf = new_portfolio(CFG, 0)
    sim = Sim(CFG, pf, Fees(CFG), np.random.default_rng(1), [])
    sim.place_buy("jita", 7, 10, 60.0, 0)
    stats = pd.DataFrame({f"lam_{s}{b}": [0.0] for s in "ab" for b in range(4)}, index=[7])
    pr = pd.DataFrame({"type_id": [7], "side": ["bid"], "price": [59.0], "qty": [100.0]})
    sim.apply_fills("jita", pr, stats, t - 7200, t, lv)
    assert pf["orders"][0]["remain"] == 10                 # phantom fill blocked
    sim.apply_fills("jita", pr, stats, t - 7200, t)
    assert not pf["orders"] or pf["orders"][0]["remain"] < 10  # without the gate it would have filled


def test_survival_by_time_of_day():
    from trader.sim import hazard, surv_avg
    w = np.zeros(24)
    w[3] = 1.0  # sessions at 03:00 UTC
    eu_rivals = np.array([[0.0, 0.0, 0.0, 2.0]])  # rivals only active 18-24 UTC
    all_day = np.array([[0.5, 0.5, 0.5, 0.5]])  # same daily total, spread out
    assert surv_avg(eu_rivals, 48, w)[0] > surv_avg(all_day, 48, w)[0]
    assert hazard([0, 0, 0, 2.0], 0, 86400) == 12.0


def test_import_courier_flow():
    pf = new_portfolio(CFG, 0)
    sim = Sim(CFG, pf, Fees(CFG), np.random.default_rng(1), [])
    book = pd.DataFrame({"type_id": [7, 7], "is_buy": [False, False], "price": [1e6, 1.1e6], "vol": [5, 5]})
    assert sim.instant_buy("jita", 7, 8, 1.05e6, book, 0) == 5  # second order above max price
    c = sim.courier("jita", "amarr", [7], {7: 10.0}, 0)
    assert c and c["fee"] == CFG["routes"]["amarr"]["contract_fee"] and not pf["inventory"]["jita"]
    sim.arrivals(c["arrive"] + 1)
    it = pf["inventory"]["amarr"]["7"]
    assert it["qty"] == 5 and it["cost"] > 1e6 and it["tag"] == "import"
    assert sim.jump("amarr", 0) and not sim.jump("jita", 3600) and pf["location"] == "amarr"


def test_instant_sell():
    pf = new_portfolio(CFG, 0)
    sim = Sim(CFG, pf, Fees(CFG), np.random.default_rng(1), [])
    sim._inv_add("jita", 7, 10, 1e6, 0, "station")
    book = pd.DataFrame({"type_id": [7, 7], "is_buy": [True, True], "price": [1.2e6, 0.9e6], "vol": [6, 50]})
    assert sim.instant_sell("jita", 7, 10, 1.0e6, book, 0) == 6  # the 0.9M bid is below the minimum
    assert pf["inventory"]["jita"]["7"]["qty"] == 4 and pf["pnl"]["realized"] > 0


def test_corner_scan():
    from trader import corners
    book = pd.DataFrame({"order_id": range(4), "type_id": [7] * 4, "is_buy": [False] * 4,
                         "price": [100e6, 101e6, 102e6, 150e6], "vol": [1, 1, 1, 5],
                         "issued": [0] * 4, "duration": [90] * 4})
    stats = pd.DataFrame({"A": [1.0], "vwap_a": [110e6], "lam_a": [0.01]}, index=[7])
    out = corners.scan(CFG, Fees(CFG), "jita", book, stats, pd.DataFrame(columns=["best_ask"]), 5e9)
    r = out.iloc[0]
    assert r.orders == 3 and r.cost == 303e6 and r.relist == tick_down(150e6) and r.roi > 0.3


def test_import_exit_check():
    from trader.strategy import import_candidates
    stats = pd.DataFrame({"A": [5.0], "vwap_a": [2e6], "hours": [100.0], "trend_a": [1.0],
                          **{f"lam_a{b}": [0.0] for b in range(4)}}, index=[7])
    src = pd.DataFrame({"best_ask": [1e6], "best_bid": [0.9e6]}, index=[7])
    w = np.ones(24) / 24
    route = CFG["routes"]["dodixie"]

    def run(dst_bid):
        dst = pd.DataFrame({"best_ask": [2e6], "best_bid": [dst_bid]}, index=[7])
        return import_candidates(CFG, Fees(CFG), src, stats, dst, {7: 1.0}, route, w)

    assert len(run(0.9e6)) == 1      # a fair buy order at the destination: OK to import
    assert len(run(0.05e6)) == 0     # no real buyers if it doesn't sell (the SKIN case): skip



def test_alerts():
    from trader import alerts
    pf = new_portfolio(CFG, 0)
    pf["inventory"] = {"amarr": {"7": {"qty": 3, "cost": 200e6, "since": 0, "tag": "import"}}}
    val = {"nw_book": 5e9, "nw_liquid": 2e9, "cash": 4.4e9}
    out = alerts.compute(CFG, pf, val, {"est_secs": 2000}, {"jita": {"note": "fetch failed: x"}},
                         {"queue_empty": True, "unallocated_sp": 0}, 10 * 86400, {7: "Thing"})
    keys = {a["key"] for a in out}
    assert {"liquidation", "position:7", "stale_stock:amarr:7", "plan_time", "data:jita", "char_queue"} <= keys
    assert out[0]["severity"] == "high"


def test_stale_sell_alert_info_when_recently_repriced():
    from trader import alerts
    pf = new_portfolio(CFG, 0)
    o = {"oid": 1, "side": "sell", "type_id": 7, "hub": "amarr", "qty": 1, "remain": 1, "price": 1e8,
         "unit_cost": 1e8, "created": 0, "updated": 0}
    pf["orders"] = [o, {**o, "oid": 2, "updated": 9 * 86400}, {**o, "oid": 3, "price": 1e6, "unit_cost": 1e6}]
    pf["inventory"] = {"jita": {"8": {"qty": 10, "cost": 1e5, "since": 0}}}
    val = {"nw_book": 5e9, "nw_liquid": 5e9, "cash": 5e9}
    out = {a["key"]: a for a in alerts.compute(CFG, pf, val, {}, {}, None, 10 * 86400, {7: "Thing"})}
    assert out["stale_sell:1"]["severity"] == "medium"   # never touched: needs a look
    assert out["stale_sell:2"]["severity"] == "info"     # cut 1 day ago: the step-down is handling it
    assert out["stale_sell:3"]["severity"] == "info"     # 1M of 5B net worth: dust (stale_min_frac)
    assert out["stale_stock:jita:8"]["severity"] == "info"



def test_skip_run_keeps_summary(tmp_path, monkeypatch):
    import trader.run as run
    monkeypatch.setattr(run, "STATE", tmp_path)
    (tmp_path / "summary.md").write_text("# Summary\nold content\n")
    run.skip_run(1_800_000_000, "ESI down")
    run.skip_run(1_800_007_200, "ESI down")
    text = (tmp_path / "summary.md").read_text()
    assert "old content" in text and text.count("Skipped run") == 1
    al = __import__("json").loads((tmp_path / "alerts.json").read_text())
    assert al[0]["key"] == "esi_down" and al[0]["since"] == 1_800_000_000



def test_seed_candidates_and_fills():
    from trader.strategy import seed_candidates
    stats = pd.DataFrame({"A": [10.0], "vwap_a": [3e6], "hours": [100.0]}, index=[7])
    src = pd.DataFrame({"best_ask": [1.5e6], "best_bid": [1.4e6]}, index=[7])
    dst = pd.DataFrame({"best_ask": [np.nan], "best_bid": [np.nan]}, index=[7])  # sold out at the destination
    w = np.ones(24) / 24
    cand = seed_candidates(CFG, Fees(CFG), src, stats, dst, {7: 1.0}, CFG["routes"]["dodixie"], w)
    assert len(cand) == 1 and cand.iloc[0].tag == "seed" and cand.iloc[0].sell <= 3e6
    pf = new_portfolio(CFG, 0)
    sim = Sim(CFG, pf, Fees(CFG), np.random.default_rng(1), [])
    sim._inv_add("dodixie", 7, 10, 1.6e6, 0, "seed")
    o = sim.place_sell("dodixie", 7, 10, 2.9e6, 0)
    pf["seed_rates"] = {"dodixie:7": [2.0, 3e6]}
    sim.seed_fills("dodixie", dst, 0, 2 * 86400)  # no rival seller: fills at the assumed rate (2/day)
    assert o["remain"] == 6
    rival = pd.DataFrame({"best_ask": [2.5e6], "best_bid": [np.nan]}, index=[7])
    sim.seed_fills("dodixie", rival, 0, 2 * 86400)  # someone else now sells it: no assumed fills
    assert o["remain"] == 6


def test_courier_respects_destination():
    pf = new_portfolio(CFG, 0)
    sim = Sim(CFG, pf, Fees(CFG), np.random.default_rng(1), [])
    book = pd.DataFrame({"type_id": [7, 8], "is_buy": [False, False], "price": [1e6, 2e6], "vol": [5, 5]})
    sim.instant_buy("jita", 7, 5, 1e6, book, 0, "import", dest="amarr")
    sim.instant_buy("jita", 8, 5, 2e6, book, 0, "seed", dest="dodixie")
    c = sim.courier("jita", "amarr", [7, 8], {7: 1.0, 8: 1.0}, 0)
    assert [i["type_id"] for i in c["items"]] == [7] and pf["inventory"]["jita"]["8"]["qty"] == 5
    c2 = sim.courier("jita", "dodixie", [8], {8: 1.0}, 0)
    sim.arrivals(c2["arrive"] + 1)
    assert pf["inventory"]["dodixie"]["8"]["tag"] == "seed"


def test_courier_return_trip_uses_source_route():
    pf = new_portfolio(CFG, 0)
    sim = Sim(CFG, pf, Fees(CFG), np.random.default_rng(1), [])
    book = pd.DataFrame({"type_id": [7], "is_buy": [False], "price": [1e6], "vol": [5]})
    sim.instant_buy("amarr", 7, 5, 1e6, book, 0, "export", dest="jita")
    c = sim.courier("amarr", "jita", [7], {7: 1.0}, 0)
    assert c["fee"] == CFG["routes"]["amarr"]["contract_fee"] and c["to"] == "jita"
    sim.arrivals(c["arrive"] + 1)
    assert pf["inventory"]["jita"]["7"]["qty"] == 5


def test_scoreboard(tmp_path):
    import json

    from trader import scoreboard
    pf = new_portfolio(CFG, 1000.0)
    pf["pnl"].update(broker=10.0, buys=100.0, realized=-10.0)
    pf["per_type"] = {f"jita:{i}": {"realized": float(r)} for i, r in enumerate([-5, 1, 2, 9])}
    (tmp_path / "portfolio.json").write_text(json.dumps(pf))
    (tmp_path / "metrics.csv").write_text("t,cash,escrow,stock_cost,transit,nw_book,nw_liquid,realized,orders,esi_calls\n"
                                          "1000,100,0,0,0,100,100,0,0,0\n2000,50,0,60,0,110,55,-10,1,0\n")
    (tmp_path / "ledger.csv").write_text("t,event,hub,type_id,qty,price,cash_delta,note\n"
                                         "1500,buy_fill,jita,1,1,1,-1,o1\n1500,broker,jita,1,0,0,-1,bid\n")
    s = scoreboard.score("x", tmp_path, 1000.0)
    assert abs(s["ret"] - 10.0) < 1e-9 and abs(s["liq"] - 0.5) < 1e-9 and s["trades"] == 1
    assert s["worst"] == (-5.0, "jita:0") and s["trimmed"] == 3.0 and abs(s["fees"] - 0.1) < 1e-9


def test_liquidation_no_bid_is_zero():
    pf = new_portfolio(CFG, 0.0)
    sim = Sim(CFG, pf, Fees(CFG), np.random.default_rng(1), [])
    top = pd.DataFrame({"best_bid": [50.0, np.nan], "best_ask": [120.0, 130.0]}, index=[1, 2])
    assert sim._liq({"jita": top}, "jita", 1, 100.0) == 50.0 * (1 - sim.fees.tax)
    assert sim._liq({"jita": top}, "jita", 2, 100.0) == 0.0   # no bid at all
    assert sim._liq({"jita": top}, "jita", 3, 100.0) == 0.0   # no orders at all
    assert sim._liq({}, "jita", 1, 100.0) == 50.0              # hub missing this run: fallback guess


def test_apply_reach_drops_and_scales_picks():
    from trader.market import PriceLevels
    from trader.strategy import apply_reach
    hist = pd.DataFrame({"date": ["1970-01-05", "1970-01-06", "1970-01-07", "1970-01-08"],
                         "lowest": [100.0] * 4, "highest": [120.0, 120.0, 150.0, 150.0], "volume": [5] * 4})
    lv = PriceLevels(None, {}, days=14, fetch=lambda hub, ty: hist)
    df = pd.DataFrame({"ask_t": [140.0, 200.0, 115.0], "bid_t": [100.0, 100.0, 100.0],
                       "q": [1.0, 1.0, 1.0], "profit_day": [10.0, 20.0, 6.0]}, index=[1, 2, 3])
    out = apply_reach(df, lv, "jita", 8 * 86400, 0.25, buy_col="bid_t")
    assert list(out.index) == [3, 1]                 # 2: ask never traded -> dropped; 1 halved below 3
    assert out.loc[1, "profit_day"] == 5.0 and out.loc[3, "reach"] == 1.0
    assert apply_reach(df, None, "jita", 0, 0.25) is df  # no history source: unchanged


def test_apply_reach_keeps_checking_when_the_top_is_unreachable():
    from trader.market import PriceLevels
    from trader.strategy import apply_reach
    hist = pd.DataFrame({"date": ["1970-01-07", "1970-01-08"], "lowest": [100.0] * 2, "highest": [150.0] * 2,
                         "volume": [5] * 2})
    lv = PriceLevels(None, {}, days=14, fetch=lambda hub, ty: hist)
    asks = [200.0, 200.0, 140.0, 140.0, 200.0, 140.0, 140.0]  # 1, 2, 5 never traded that high
    df = pd.DataFrame({"sell": asks, "q": [1.0] * 7, "profit_day": [9.0, 8, 7, 6, 5, 4, 3]}, index=range(1, 8))
    out = apply_reach(df, lv, "amarr", 8 * 86400, 0.25, top_n=2, sell_col="sell")
    assert list(out.index) == [3, 4, 5, 6, 7]    # [1,2] fail, [3,4] pass -> 2 survivors, stop; 5-7 unchecked tail
    out = apply_reach(df, lv, "amarr", 8 * 86400, 0.25, top_n=2, sell_col="sell", max_check=2)
    assert list(out.index) == [3, 4, 5, 6, 7]    # capped at the first chunk: nothing survives, the rest is tail


def test_apply_reach_drops_picks_with_short_history():
    from trader.market import PriceLevels
    from trader.strategy import apply_reach
    old = pd.DataFrame({"date": ["1970-01-01", "1970-01-08"], "lowest": [100.0] * 2, "highest": [150.0] * 2,
                        "volume": [5] * 2})
    new = old.iloc[1:]
    lv = PriceLevels(None, {}, days=14, fetch=lambda hub, ty: old if ty == 1 else new)
    assert lv.age_days("jita", 1, 9 * 86400) == 9.0 and lv.age_days("jita", 2, 9 * 86400) == 2.0
    df = pd.DataFrame({"ask_t": [140.0, 140.0], "q": [1.0, 1.0], "profit_day": [5.0, 9.0]}, index=[1, 2])
    assert list(apply_reach(df, lv, "jita", 9 * 86400, 0.25).index) == [2, 1]
    assert list(apply_reach(df, lv, "jita", 9 * 86400, 0.25, min_age_days=5).index) == [1]   # 2 days old: dropped


def test_aged_stock_is_listed_even_if_low_value():
    from trader.strategy import Planner
    pl = Planner.__new__(Planner)
    pl.s, pl.t = {"list_after_days": 3}, 10 * 86400
    pl.pf = {"inventory": {"amarr": {"7": {"qty": 5, "cost": 1.0, "since": 0}, "8": {"qty": 5, "cost": 1.0,
                                                                                    "since": 9 * 86400}}}}
    assert pl.aged({"kind": "new_sell", "hub": "amarr", "type_id": 7})
    assert not pl.aged({"kind": "new_sell", "hub": "amarr", "type_id": 8})
    assert not pl.aged({"kind": "new_buy", "hub": "amarr", "type_id": 7})


def test_aged_dust_is_not_forced():
    from trader.strategy import Planner
    pl = Planner.__new__(Planner)
    pl.s, pl.t, pl.nw = {"list_after_days": 3, "aged_min_frac": 0.0002}, 10 * 86400, 5e9
    pl.pf = {"inventory": {"jita": {"7": {"qty": 8, "cost": 650.0, "since": 0},        # 5.2k ISK: dust
                                    "8": {"qty": 156, "cost": 300_000.0, "since": 0}}}}  # 46.8M
    assert not pl.aged({"kind": "new_sell", "hub": "jita", "type_id": 7})
    assert pl.aged({"kind": "new_sell", "hub": "jita", "type_id": 8})


def test_override_steps_skip_the_low_value_filter():
    from trader.strategy import Planner
    pl = Planner.__new__(Planner)
    pl.exits, pl.avoid = {34575: "fast"}, {99}
    assert pl.forced({"kind": "modify_sell", "hub": "jita", "type_id": 34575})
    assert pl.forced({"kind": "cancel", "hub": "jita", "type_id": 34575})
    assert pl.forced({"kind": "cancel", "hub": "jita", "type_id": 99})
    assert not pl.forced({"kind": "new_buy", "hub": "jita", "type_id": 34575})
    assert not pl.forced({"kind": "modify_sell", "hub": "jita", "type_id": 1})


def test_top_check_flags_undercut_and_predicts_survival():
    import pandas as pd
    from trader.sim import top_check
    tops = {"jita": pd.DataFrame({"best_ask": [100.0, 90.0], "best_bid": [80.0, 85.0]}, index=[1, 2])}
    stats = {"jita": pd.DataFrame({f"lam_{s}{b}": [0.0, 1.0] for s in "ab" for b in range(4)}, index=[1, 2])}
    now = 1_000_000.0
    orders = [
        {"hub": "jita", "type_id": 1, "side": "sell", "price": 100.0, "qty": 5, "updated": now - 7200},
        {"hub": "jita", "type_id": 2, "side": "sell", "price": 95.0, "qty": 5, "updated": now - 7200},
        {"hub": "jita", "type_id": 2, "side": "buy", "price": 85.0, "qty": 5, "updated": now - 3600},
        {"hub": "amarr", "type_id": 1, "side": "buy", "price": 1.0, "qty": 5, "updated": now},  # no fresh book
    ]
    rows = top_check(orders, tops, stats, now)
    assert len(rows) == 3
    assert rows[0][4] == 1.0 and rows[0][5] == 1      # quiet item, still on top
    assert rows[1][5] == 0 and abs(rows[1][4] - 0.1353) < 1e-3   # undercut; 2 rival updates expected
    assert rows[2][5] == 1 and abs(rows[2][4] - 0.3679) < 1e-3   # tie with best bid counts as top


def test_rotation_goes_where_stock_waits():
    from trader.strategy import Planner
    pl = Planner.__new__(Planner)
    pl.import_hubs = ["dodixie", "amarr"]
    pl.pf = {"visits": {}, "in_transit": [], "inventory": {"amarr": {"7": {"qty": 2, "cost": 100.0, "since": 0}}}}
    assert pl.next_import_hub() == "amarr"  # stock waits in amarr, even though dodixie was never visited
    pl.pf = {"visits": {"amarr": 5}, "inventory": {}, "in_transit": [{"to": "dodixie", "value": 9.0}]}
    assert pl.next_import_hub() == "dodixie"
    pl.pf = {"visits": {"amarr": 5, "dodixie": 3}, "inventory": {}, "in_transit": []}
    assert pl.next_import_hub() == "dodixie"  # nothing waiting: least recently visited
    pl.import_hubs = []
    assert pl.next_import_hub() is None


def test_stale_sell_steps_down_and_transit_valued_at_bids():
    from trader.strategy import Planner
    pl = Planner.__new__(Planner)
    pl.cfg, pl.t = {"strategy": {"stale_step": 0.1, "stale_days": 10}}, 12 * 86400
    o = {"since": 0, "qty": 3, "remain": 3, "updated": 0}
    assert pl.stale_sell(o)
    assert not pl.stale_sell({**o, "remain": 2, "updated": 5 * 86400})  # sold since the last reprice: price works
    assert not pl.stale_sell({**o, "since": 5 * 86400})            # not stale yet
    assert not pl.stale_sell({**o, "updated": 11.5 * 86400})       # repriced within a day
    pl.cfg["strategy"]["stale_step"] = 0.0
    assert not pl.stale_sell(o)                                    # off by default when unset/0
    pf = new_portfolio(CFG, 0.0)
    pf["in_transit"] = [{"from": "jita", "to": "amarr", "items": [{"type_id": 1, "qty": 2, "cost": 100.0}]}]
    sim = Sim(CFG, pf, Fees(CFG), np.random.default_rng(1), [])
    top = pd.DataFrame({"best_bid": [60.0], "best_ask": [120.0]}, index=[1])
    v = sim.valuation({"amarr": top})
    assert v["transit"] == 200.0 and abs(v["nw_liquid"] - v["cash"] - 120.0 * (1 - sim.fees.tax)) < 1e-6


def test_history_404_means_never_traded_and_calibrate_skips_partial_days():
    from types import SimpleNamespace
    from trader.market import PriceLevels
    from trader.calibrate import full_days
    esi = SimpleNamespace(request=lambda *a, **k: SimpleNamespace(status_code=404))
    lv = PriceLevels(esi, {"jita": 10000002}, days=14)
    assert lv.reach("jita", 96583, "sell", 3.0e6, 8 * 86400) == 0.0  # 404 "Type not found": block, not pass
    esi5 = SimpleNamespace(request=lambda *a, **k: SimpleNamespace(status_code=503))
    assert PriceLevels(esi5, {"jita": 10000002}).reach("jita", 1, "buy", 1.0, 8 * 86400) == 1.0  # outage: no change
    def day(k, isk):
        return pd.DataFrame({"day": [k], "hub": ["jita"], "ask_isk": [isk], "bid_isk": [0.0]})
    frames = [day(0, 100.0), day(1, 95.0), day(2, 20.0), day(3, 105.0)]
    assert [f.day.iloc[0] for f in full_days(frames, "jita")] == [0, 1, 3]


def test_only_seller_stale_order_gets_step_down_not_a_noop_refresh():
    from trader.strategy import Planner
    pl = Planner.__new__(Planner)
    pl.cfg = {**CFG, "strategy": {**CFG["strategy"], "stale_step": 0.1, "stale_days": 10}}
    pl.t, pl.specs, pl.exits, pl.fees, pl.home, pl.s = 12 * 86400, {}, {}, Fees(CFG), "jita", pl.cfg["strategy"]
    pl.station = {}
    pl.pf = {"orders": [{"oid": 1, "hub": "amarr", "side": "sell", "type_id": 7, "price": 800.0, "qty": 1, "remain": 1,
                         "since": 0, "updated": 0, "unit_cost": 400.0}], "inventory": {}, "in_transit": []}
    pl.best = lambda hub, ty, col: float("nan")   # nobody else selling, no bids
    pl.lam = lambda hub, ty, side: 1.0            # expected-fill clock says "stale"
    pl.step = lambda kind, hub, value, **kw: {"kind": kind, **kw}
    out = pl.maintenance("amarr")
    steps = [s for tier in (out if isinstance(out, tuple) else (out,)) for s in tier if isinstance(s, dict)]
    mod = [s for s in steps if s.get("oid") == 1]
    assert mod and mod[0]["target"] == 720.0 and mod[0].get("step")


def test_stale_step_down_stops_at_floor_instead_of_freezing():
    from trader.sim import floor_price
    from trader.strategy import Planner
    pl = Planner.__new__(Planner)
    pl.cfg = {**CFG, "strategy": {**CFG["strategy"], "stale_step": 0.1, "stale_days": 10}}
    pl.t, pl.specs, pl.exits, pl.fees, pl.home, pl.s = 12 * 86400, {}, {}, Fees(CFG), "jita", pl.cfg["strategy"]
    pl.station = {}
    fl = floor_price(pl.fees, pl.cfg, 400.0, 0, pl.t)
    price = round(fl * 1.04, 2)                   # 0.9x would be under the floor
    pl.pf = {"orders": [{"oid": 1, "hub": "amarr", "side": "sell", "type_id": 7, "price": price, "qty": 1, "remain": 1,
                         "since": 0, "updated": 0, "unit_cost": 400.0}], "inventory": {}, "in_transit": []}
    pl.best = lambda hub, ty, col: float("nan")
    pl.lam = lambda hub, ty, side: 1.0
    pl.step = lambda kind, hub, value, **kw: {"kind": kind, **kw}
    out = pl.maintenance("amarr")
    steps = [s for tier in (out if isinstance(out, tuple) else (out,)) for s in tier if isinstance(s, dict)]
    mod = [s for s in steps if s.get("oid") == 1]
    assert mod and mod[0]["target"] == fl and mod[0].get("step")
    pl.pf["orders"][0]["price"] = fl              # already at the floor: no further step
    out = pl.maintenance("amarr")
    steps = [s for tier in (out if isinstance(out, tuple) else (out,)) for s in tier if isinstance(s, dict)]
    assert not [s for s in steps if s.get("oid") == 1 and s.get("step")]


def test_surv_floor_and_scale():
    import numpy as np
    from trader.sim import surv, surv_avg
    assert abs(float(surv(2.0)) - np.exp(-2.0)) < 1e-12  # default: plain model unchanged
    sc = {"top_floor": 0.3, "hazard_scale": 2.0}
    assert abs(float(surv(1.0, sc)) - (0.3 + 0.7 * np.exp(-2.0))) < 1e-12
    assert abs(float(surv(1e6, sc)) - 0.3) < 1e-9  # heavily contested orders still keep the floor
    w = np.ones(24)
    lam = [[1.0, 1.0, 1.0, 1.0]]
    assert surv_avg(lam, 24, w, sc)[0] > surv_avg(lam, 24, w)[0] >= 0


def test_stale_sell_partial_fill_long_ago_still_steps_down():
    from trader.strategy import Planner
    pl = Planner.__new__(Planner)
    pl.cfg = {**CFG, "strategy": {**CFG["strategy"], "stale_step": 0.1, "stale_days": 10}}
    pl.t = 12 * 86400
    o = {"since": 0, "updated": 0, "qty": 3, "remain": 2}
    assert pl.stale_sell(o)                       # 1 of 3 sold, untouched for 12 days
    assert not pl.stale_sell({**o, "updated": 5 * 86400})  # repriced 7 days ago: not yet
    assert pl.stale_sell({**o, "remain": 3, "updated": 5 * 86400})  # never filled: the 1-day rule applies


def test_station_book_includes_reaching_bids():
    J, PER = 60003760, 1042508032148
    df = pd.DataFrame([
        # order_id, type, buy, price, vol, issued, duration, location, system, range
        [1, 7, True, 100.0, 5, "2026-11-18T00:00:00Z", 90, J, 30000142, "station"],
        [2, 7, True, 101.0, 5, "2026-11-18T00:00:00Z", 90, PER, 30000144, "1"],        # reaches Jita
        [3, 7, True, 102.0, 5, "2026-11-18T00:00:00Z", 90, PER, 30000144, "station"],  # Perimeter only
        [4, 7, True, 103.0, 5, "2026-11-18T00:00:00Z", 90, 1, 30000145, "region"],     # system not listed
        [5, 7, False, 99.0, 5, "2026-11-18T00:00:00Z", 90, PER, 30000144, "region"],   # sells never reach
        [6, 7, True, 100.5, 5, "2026-11-18T00:00:00Z", 90, 2, 30000142, "solarsystem"],  # same system
    ], columns=["order_id", "type_id", "is_buy_order", "price", "volume_remain", "issued", "duration",
                "location_id", "system_id", "range"])
    assert set(market.station_book(df, J).order_id) == {1}
    b = market.station_book(df, J, {"30000142": 0, "30000144": 1})
    assert set(b.order_id) == {1, 2, 6}
    assert market.tops(b).at[7, "best_bid"] == 101.0


def test_unfilled_bid_behind_top_is_cancelled_after_buy_stale_days():
    from trader.strategy import Planner
    pl = Planner.__new__(Planner)
    pl.cfg = {**CFG, "strategy": {**CFG["strategy"], "buy_stale_days": 5}}
    pl.t, pl.specs, pl.exits, pl.avoid, pl.fees, pl.home, pl.s = 7 * 86400, {}, {}, set(), Fees(CFG), "jita", pl.cfg["strategy"]
    pl.pf = {"orders": [{"oid": o, "hub": "jita", "side": "buy", "type_id": o, "price": 100.0, "qty": 2, "remain": r,
                         "created": c, "updated": 6 * 86400} for o, r, c in ((1, 2, 0), (2, 1, 0), (3, 2, 5 * 86400))],
             "inventory": {}, "in_transit": []}
    pl.station = {"jita": __import__("pandas").DataFrame(index=[1, 2, 3])}  # all still "selected"
    pl.best = lambda hub, ty, col: 120.0 if col == "best_bid" else 200.0
    pl.anchored_ask = lambda hub, ty: 200.0
    pl.lam = lambda hub, ty, side: 0.0
    pl.step = lambda kind, hub, value, **kw: {"kind": kind, **kw}
    import trader.strategy as S
    orig, S.buy_cap = S.buy_cap, lambda fees, cfg, ask: 105.0  # margin allows at most 105, rival at 120
    try:
        _, tier2 = pl.maintenance("jita")
    finally:
        S.buy_cap = orig
    kinds = {s["oid"]: s["kind"] for s in tier2}
    assert kinds[1] == "cancel"          # never filled, 7 d old, can't reach the top
    assert kinds.get(2) != "cancel"      # partly filled: keep
    assert kinds.get(3) != "cancel"      # only 2 d old: keep
    S.buy_cap = lambda fees, cfg, ask: 150.0  # cap could re-top us, but 7 d unfilled behind a rival: still cancel
    try:
        _, tier2 = pl.maintenance("jita")
    finally:
        S.buy_cap = orig
    assert {s["oid"]: s["kind"] for s in tier2}[1] == "cancel"


def test_unfilled_bid_on_top_is_cancelled_after_buy_idle_days():
    from trader.strategy import Planner
    pl = Planner.__new__(Planner)
    pl.cfg = {**CFG, "strategy": {**CFG["strategy"], "buy_stale_days": 4, "buy_idle_days": 14}}
    pl.t, pl.specs, pl.exits, pl.avoid, pl.fees, pl.home, pl.s = 20 * 86400, {}, {}, set(), Fees(CFG), "jita", pl.cfg["strategy"]
    pl.pf = {"orders": [{"oid": o, "hub": "jita", "side": "buy", "type_id": o, "price": 100.0, "qty": 2, "remain": r,
                         "created": c, "updated": 19 * 86400} for o, r, c in ((1, 2, 0), (2, 1, 0), (3, 2, 10 * 86400))],
             "inventory": {}, "in_transit": []}
    pl.station = {"jita": __import__("pandas").DataFrame(index=[1, 2, 3])}
    pl.best = lambda hub, ty, col: 99.0 if col == "best_bid" else 200.0  # we are above every other bid
    pl.anchored_ask = lambda hub, ty: 200.0
    pl.lam = lambda hub, ty, side: 0.0
    pl.step = lambda kind, hub, value, **kw: {"kind": kind, **kw}
    import trader.strategy as S
    orig, S.buy_cap = S.buy_cap, lambda fees, cfg, ask: 150.0
    try:
        _, tier2 = pl.maintenance("jita")
    finally:
        S.buy_cap = orig
    kinds = {s["oid"]: s["kind"] for s in tier2}
    assert kinds[1] == "cancel"          # on top but 20 d without a fill
    assert kinds.get(2) != "cancel"      # partly filled: keep
    assert kinds.get(3) != "cancel"      # 10 d: keep


def test_fill_capped_at_share_of_official_day_volume():
    import random
    from trader.market import PriceLevels
    from trader.sim import Sim
    hist = pd.DataFrame({"date": ["1970-01-06", "1970-01-07", "1970-01-08"], "lowest": [1.0] * 3,
                         "highest": [2.0] * 3, "volume": [1000, 1000, 50000]})
    lv = PriceLevels(None, {}, days=14, fetch=lambda hub, ty: hist)
    cfg = {**CFG, "sim": {**CFG["sim"], "alpha": 1.0, "top_floor": 1.0, "max_day_share": 0.3}}
    pf = {"orders": [{"oid": 1, "hub": "jita", "side": "buy", "type_id": 7, "price": 1.5, "qty": 5000,
                      "remain": 5000, "updated": 8 * 86400, "created": 8 * 86400, "tag": "station"}],
          "inventory": {}, "in_transit": [], "pnl": {}, "per_type": {}, "per_strategy": {}, "cash": 0.0}
    sim = Sim(cfg, pf, Fees(CFG), random.Random(0), None)
    filled = []
    sim._fill = lambda o, q, t: filled.append(q)
    prints = pd.DataFrame({"type_id": [7], "side": ["bid"], "price": [1.4], "qty": [4000.0]})
    sim.apply_fills("jita", prints, {}, 8 * 86400, 8 * 86400 + 3600, levels=lv)
    assert filled == [300]                            # 30% of the 1000-unit median day, not 4000


def test_hub_rows_log_top30_profit_per_hub():
    from trader.run import hub_rows
    st = {"jita": pd.DataFrame({"profit_day": [5.0, 3.0]}), "amarr": pd.DataFrame()}
    im = {"amarr": pd.DataFrame({"profit_day": [1.0] * 40})}
    rows = hub_rows(100, st, im)
    assert rows == [(100, "amarr", 0, 0, 40, 30), (100, "jita", 2, 8, 0, 0)]


def test_station_disabled_places_no_station_bids():
    from trader.strategy import Planner
    p = object.__new__(Planner)
    p.specs, p.pf, p.c, p.fees, p.cfg = {}, {"orders": []}, {"logon_gap_hours": 48}, Fees(CFG), CFG
    p.station = {"jita": pd.DataFrame({"q": [5.0], "ask_ref": [2e6], "profit_day": [3e6], "density": [1.0]}, index=[7])}
    p.s = dict(CFG["strategy"])
    assert [c[0] for c in p.new_buys("jita", set())] == ["station"]
    p.s["station_enabled"] = False
    assert p.new_buys("jita", set()) == []


def test_import_bundle_trims_to_fewer_contracts():
    """A load just over one contract (1.65B vs 1.5B max) would need 2 contracts at 55% fill: trim, don't drop."""
    from trader.strategy import Planner
    pl = Planner.__new__(Planner)
    pf = new_portfolio(CFG, 0)
    pl.cfg, pl.s, pl.c, pl.pf, pl.nw, pl.home = CFG, dict(CFG["strategy"]), CFG["sim"], pf, 50e9, "jita"
    pl.s.update(max_type_frac=1.0, max_import_types=12, max_contracts=2, min_contract_fill=0.6)
    pl.tops = {"jita": pd.DataFrame(), "dodixie": pd.DataFrame()}
    prices = {1: 600e6, 2: 500e6, 3: 300e6, 4: 250e6}  # 1.65B in all
    pl.books = {"jita": pd.DataFrame({"type_id": list(prices), "is_buy": [False] * 4,
                                      "price": list(prices.values()), "vol": [1] * 4})}
    cands = pd.DataFrame({"q": [1.0] * 4, "src_ask": list(prices.values()), "vol_m3": [10.0] * 4,
                          "max_price": [p * 1.01 for p in prices.values()], "profit_day": [5e6] * 4},
                         index=list(prices))
    cands["q"] = 24 / (CFG["sim"]["logon_gap_hours"] + CFG["routes"]["dodixie"]["days"] * 24) / 1.2  # want 1
    b = pl.ship_bundle("jita", "dodixie", cands, "import")
    assert b is not None
    buys = [s for s in b["steps"] if s["kind"] == "instant_buy"]
    assert [s["type_id"] for s in buys] == [1, 2, 3] and b["steps"][-1]["contracts"] == 1


def test_import_bundle_sized_to_free_cash():
    """With 1.0B free the load is cut to what the cash covers (one contract), not dropped as unaffordable."""
    from trader.strategy import Planner
    pl = Planner.__new__(Planner)
    pf = new_portfolio(CFG, 0)
    pl.cfg, pl.s, pl.c, pl.pf, pl.nw, pl.home = CFG, dict(CFG["strategy"]), CFG["sim"], pf, 50e9, "jita"
    pl.s.update(max_type_frac=1.0, max_import_types=12, max_contracts=2, min_contract_fill=0.6)
    pl.tops = {"jita": pd.DataFrame(), "dodixie": pd.DataFrame()}
    prices = {1: 600e6, 2: 500e6, 3: 300e6, 4: 250e6, 5: 900e6}
    pl.books = {"jita": pd.DataFrame({"type_id": list(prices), "is_buy": [False] * 5,
                                      "price": list(prices.values()), "vol": [1] * 5})}
    cands = pd.DataFrame({"q": [1.0] * 5, "src_ask": list(prices.values()), "vol_m3": [10.0] * 5,
                          "max_price": [p * 1.01 for p in prices.values()], "profit_day": [5e6] * 5},
                         index=list(prices))
    cands["q"] = 24 / (CFG["sim"]["logon_gap_hours"] + CFG["routes"]["dodixie"]["days"] * 24) / 1.2
    assert pl.ship_bundle("jita", "dodixie", cands, "import") is not None  # no cap: big load
    b = pl.ship_bundle("jita", "dodixie", cands, "import", cash=1.0e9)
    assert b is not None and b["cash"] <= 1.0e9
    assert b["steps"][-1]["contracts"] == 1


def test_move_override_cancels_sell_and_ships_it_back():
    from trader.strategy import Planner
    pl = Planner.__new__(Planner)
    pl.cfg = {**CFG, "strategy": {**CFG["strategy"], "stale_step": 0.1, "stale_days": 10}}
    pl.t, pl.specs, pl.exits, pl.fees, pl.home, pl.s = 12 * 86400, {}, {}, Fees(CFG), "jita", pl.cfg["strategy"]
    pl.c, pl.station, pl.moves, pl.nw = CFG["sim"], {}, {7: "jita"}, 5e9
    pl.pf = {"orders": [{"oid": 1, "hub": "amarr", "side": "sell", "type_id": 7, "price": 130.0e6, "qty": 3,
                         "remain": 3, "since": 0, "updated": 0, "unit_cost": 126.0e6, "tag": "import"}],
             "inventory": {"amarr": {}}, "in_transit": []}
    pl.best = lambda hub, ty, col: float("nan")
    pl.lam = lambda hub, ty, side: 1.0
    out = pl.maintenance("amarr")
    steps = [s for tier in (out if isinstance(out, tuple) else (out,)) for s in tier if isinstance(s, dict)]
    assert [s["kind"] for s in steps if s.get("oid") == 1] == ["cancel"] and pl.forced(steps[0])
    pl.books, pl.tops = {"amarr": pd.DataFrame()}, {"jita": pd.DataFrame()}
    b = pl.ship_bundle("amarr", "jita", None, "export")
    cour = b["steps"][-1]
    assert cour["kind"] == "courier" and cour["type_ids"] == [7] and cour["est_value"] == 3 * 126.0e6
    assert pl.forced(cour)  # worth 0 ISK by the benefit estimate, but the analysis ordered it
    # once it lands in jita (home, import tag, no dest) it is sold, not left waiting for a courier
    pl.pf = {"orders": [], "in_transit": [],
             "inventory": {"jita": {"7": {"qty": 3, "cost": 150.0e6, "since": 11 * 86400, "tag": "import"}}}}
    pl.best = lambda hub, ty, col: 160.0e6 if col == "best_ask" else 60.0e6
    out = pl.maintenance("jita")
    steps = [s for tier in (out if isinstance(out, tuple) else (out,)) for s in tier if isinstance(s, dict)]
    assert any(s["kind"] == "new_sell" and s["type_id"] == 7 for s in steps)


def test_render_sell_cancel_step_from_move_override():
    # 12-07: the move override's sell-order cancel had no 'mine' and crashed render (bot down 12-05 22:00 -> 12-07)
    from trader.render import _hub_section
    st = {"kind": "cancel", "hub": "amarr", "group": 5, "n": 1, "type_id": 7, "oid": 1, "secs": 20, "value": 1.0,
          "ref": float("nan"), "mine": 130.0e6, "side": "sell", "move_to": "jita"}
    out = "\n".join(_hub_section(CFG, [st], {7: "Thing"}, "amarr"))
    assert "130" in out and "sell order: ships to" in out
    st.pop("mine")
    assert "Thing" in "\n".join(_hub_section(CFG, [st], {7: "Thing"}, "amarr"))


def test_low_rate_maintenance_is_deferred_after_buys():
    from trader.strategy import Planner
    pl = Planner.__new__(Planner)
    pl.s, pl.exits, pl.avoid = {"maint_defer_rate": 5e6}, {34575: "fast"}, set()
    pl.aged = lambda st: False
    t1 = [{"kind": "modify_sell", "hub": "jita", "type_id": 1, "secs": 25, "value": 9e6, "benefit": 1e6},   # 2.4 M/min
          {"kind": "modify_sell", "hub": "jita", "type_id": 2, "secs": 25, "value": 1e6, "benefit": 5e6},   # 12 M/min
          {"kind": "modify_sell", "hub": "jita", "type_id": 34575, "secs": 25, "value": 1e6, "benefit": 0}]  # exit
    now, later = pl.split_maintenance(t1, [])
    assert [s["type_id"] for s in now] == [2, 34575] and [s["type_id"] for s in later] == [1]
    pl.s = {}
    now, later = pl.split_maintenance(t1, [])
    assert len(now) == 3 and not later


def test_surv_busy_floor():
    import numpy as np
    from trader.sim import surv, surv_avg
    sc = {"top_floor": 0.4, "top_floor_busy": 0.2, "top_floor_busy_rate": 0.25}
    assert abs(float(surv(1e6, sc)) - 0.4) < 1e-9  # no rate given: the plain floor
    assert abs(float(surv(1e6, sc, 0.1)) - 0.4) < 1e-9
    assert abs(float(surv(1e6, sc, 0.5)) - 0.2) < 1e-9  # busy book: lower floor
    w = np.ones(24)
    quiet, busy = surv_avg([[0.2] * 4, [0.3] * 4], 48, w, sc)
    assert quiet > busy + 0.15  # the step at the busy rate shows in planning too
    assert abs(float(surv(1e6, {"top_floor": 0.3}, 5.0)) - 0.3) < 1e-9  # busy floor unset: unchanged


def test_move_then_fast_sells_at_market_with_loss_floor(tmp_path, monkeypatch):
    # 12-18: moved legacy stock landed in Jita and was listed at break-even (Typhoon SKIN 457.8M vs Jita ask 392M),
    # so the move never sold. "then" turns it into an exit at the target hub; "min_frac" caps the loss.
    import json
    from trader import run
    from trader.strategy import Planner
    (tmp_path / "overrides.json").write_text(json.dumps({"exit": [
        {"type_id": 7, "mode": "move", "to": "jita", "then": "fast", "min_frac": 0.75},
        {"type_id": 8, "mode": "move", "to": "jita"}]}))
    monkeypatch.setattr(run, "STATE", tmp_path)
    avoid, exits, moves, floor = run.load_overrides(0)
    assert exits == {7: "fast"} and moves == {7: "jita", 8: "jita"} and floor == {7: 0.75}
    pl = Planner.__new__(Planner)
    pl.cfg = {**CFG, "strategy": {**CFG["strategy"], "stale_step": 0.1, "stale_days": 10}}
    pl.t, pl.specs, pl.exits, pl.fees, pl.home, pl.s = 12 * 86400, {}, exits, Fees(CFG), "jita", pl.cfg["strategy"]
    pl.c, pl.station, pl.moves, pl.exit_floor, pl.nw = CFG["sim"], {}, moves, floor, 5e9
    pl.lam = lambda hub, ty, side: 1.0
    for ask, want in ((120.0e6, tick_down(120.0e6)), (60.0e6, 0.75 * 150.0e6)):
        pl.pf = {"orders": [], "in_transit": [],
                 "inventory": {"jita": {"7": {"qty": 3, "cost": 150.0e6, "since": 11 * 86400, "tag": "import"}}}}
        pl.best = lambda hub, ty, col, a=ask: a if col == "best_ask" else 10.0e6
        out = pl.maintenance("jita")
        steps = [s for tier in (out if isinstance(out, tuple) else (out,)) for s in tier if isinstance(s, dict)]
        sell = [s for s in steps if s["kind"] == "new_sell" and s["type_id"] == 7]
        assert sell and abs(sell[0]["target"] - want) < 1e6, (ask, sell)


def test_surv_buy_floor():
    from trader.sim import surv, surv_avg
    import numpy as np
    sc = {"top_floor": 0.4, "top_floor_busy": 0.2, "top_floor_busy_rate": 0.25,
          "top_floor_buy": 0.25, "top_floor_busy_buy": 0.15}
    assert abs(float(surv(1e6, sc, 0.1, "sell")) - 0.4) < 1e-9
    assert abs(float(surv(1e6, sc, 0.1, "buy")) - 0.25) < 1e-9
    assert abs(float(surv(1e6, sc, 0.5, "b")) - 0.15) < 1e-9
    assert abs(float(surv(1e6, {"top_floor": 0.4}, 0.1, "buy")) - 0.4) < 1e-9  # buy floors unset: unchanged
    w = np.ones(24)
    assert surv_avg([[0.2] * 4], 48, w, sc, "b")[0] < surv_avg([[0.2] * 4], 48, w, sc, "a")[0]


def test_apply_reach_drops_price_spikes():
    from trader.market import PriceLevels
    from trader.strategy import apply_reach
    import datetime as _dt
    days = [(_dt.date(1970, 1, 1) + _dt.timedelta(days=i)).isoformat() for i in range(60)]
    flat = pd.DataFrame({"date": days, "average": [100.0] * 60, "lowest": [90.0] * 60, "highest": [150.0] * 60,
                         "volume": [5] * 60})
    spike = flat.copy()
    spike.loc[53:, "average"] = 250.0                # last 7 days at 2.5x
    lv = PriceLevels(None, {}, days=14, fetch=lambda hub, ty: flat if ty == 1 else spike)
    now = 60 * 86400
    assert abs(lv.spike_ratio("jita", 1, now) - 1.0) < 1e-9 and lv.spike_ratio("jita", 2, now) > 1.6
    assert lv.spike_ratio("jita", 2, now, min_days=90) is None     # too little history: left to the age filter
    df = pd.DataFrame({"ask_t": [140.0, 140.0], "q": [1.0, 1.0], "profit_day": [5.0, 9.0]}, index=[1, 2])
    assert list(apply_reach(df, lv, "jita", now, 0.25).index) == [2, 1]
    assert list(apply_reach(df, lv, "jita", now, 0.25, max_spike=1.6).index) == [1]
    drop = flat.copy()
    drop.loc[53:, "average"] = 60.0                  # last 7 days at 0.6x: falling price
    lv2 = PriceLevels(None, {}, days=14, fetch=lambda hub, ty: flat if ty == 1 else drop)
    assert list(apply_reach(df, lv2, "jita", now, 0.25).index) == [2, 1]
    assert list(apply_reach(df, lv2, "jita", now, 0.25, min_spike=0.7).index) == [1]


def test_no_step_down_when_far_below_next_rival_ask():
    from trader.strategy import Planner
    pl = Planner.__new__(Planner)
    pl.cfg = {**CFG, "strategy": {**CFG["strategy"], "stale_step": 0.1, "stale_days": 10, "stale_step_max_gap": 0.25}}
    pl.t, pl.specs, pl.exits, pl.fees, pl.home, pl.s = 12 * 86400, {}, {}, Fees(CFG), "jita", pl.cfg["strategy"]
    pl.station = {}
    pl.pf = {"orders": [{"oid": 1, "hub": "jita", "side": "sell", "type_id": 7, "price": 800.0, "qty": 1, "remain": 1,
                         "since": 0, "updated": 0, "unit_cost": 400.0}], "inventory": {}, "in_transit": []}
    pl.lam = lambda hub, ty, side: 0.0
    pl.step = lambda kind, hub, value, **kw: {"kind": kind, **kw}
    def steps():
        out = pl.maintenance("jita")
        return [s for tier in (out if isinstance(out, tuple) else (out,)) for s in tier
                if isinstance(s, dict) and s.get("oid") == 1 and s.get("step")]
    pl.best = lambda hub, ty, col: 1300.0 if col == "best_ask" else float("nan")   # next ask 62% above ours
    assert not steps()
    pl.best = lambda hub, ty, col: 900.0 if col == "best_ask" else float("nan")    # only 12% above: step down
    assert steps() and steps()[0]["target"] == 720.0


def test_roll_day_backs_up_and_restores_daily(tmp_path, monkeypatch):
    # 12-25: the rollover run flushed the day, saved the cache, then failed to push: the file was lost
    from trader import run
    monkeypatch.setattr(run, "CACHE", tmp_path / "cache")
    monkeypatch.setattr(run, "DATA", tmp_path / "data")
    monkeypatch.setattr(market, "DATA", tmp_path / "data")
    day = market.Day("2026-12-25")
    agg = pd.DataFrame({c: [1.0] for c in market.SUM_COLS}, index=pd.Index([34], name="type_id"))
    agg["best_ask"], agg["best_bid"] = 10.0, 9.0
    day.add("jita", agg, 0.0, 3600.0)
    new = run.roll_day(day, "2026-12-26", 0.0)
    assert new.date == "2026-12-26"
    lost = tmp_path / "data" / "daily" / "2026-12-25.csv.gz"
    assert lost.exists() and (tmp_path / "cache" / "daily" / lost.name).exists()
    lost.unlink()  # the push failed
    run.roll_day(new, "2026-12-26", 0.0)
    assert lost.exists()


def test_active_queue_ignores_finished_and_paused_entries():
    import datetime as dt
    from trader.character import active_queue
    now = dt.datetime(2027, 1, 1, tzinfo=dt.timezone.utc)
    q = [{"skill": "Trade", "level": 5, "finish": "2026-12-10T13:10:15Z"},   # done, waits for a login
         {"skill": "Retail", "level": 5, "finish": None}]                  # paused queue: no finish date
    assert active_queue(q, now) == []
    q.append({"skill": "Wholesale", "level": 1, "finish": "2027-01-02T00:00:00Z"})
    assert [e["skill"] for e in active_queue(q, now)] == ["Wholesale"]
