"""Pick what to trade and write the ordered session checklist.

Strategies:
  station  buy and sell orders at the same hub (home hub and import hub)
  import   buy from Jita sellers, courier to the import hub, sell there
  spec     positions the reviewer opens in state/spec.json (e.g. ahead of a patch)

A session starts wherever the character is, does that hub's work, jump-clones to the other
hub (if the cooldown allows) and does that hub's work. Time is spent by tier:
  1 fix undercut sells + list stock, 2 fix/cancel buys + imports + spec, 3 new station buys.
Within each hub the checklist is grouped like the in-game windows and sorted by item name.
"""
import datetime as dt
import math

import numpy as np
import pandas as pd

from .fees import tick_down, tick_up, valid_down, valid_up
from .sim import buy_cap, floor_price, surv_avg

GROUP_ORDER = {"modify_sell": 1, "new_sell": 2, "instant_sell": 3, "modify_buy": 4, "cancel": 5, "new_buy": 6,
               "instant_buy": 7, "courier": 8}
ANCHOR = 1.05  # never value stock above recent trade prices +5% (guards against pumped asks)


def ask_ref(best_ask, vwap_a):
    """Sell price we plan around: the current best ask, capped near recent real trade prices."""
    return np.fmin(best_ask, vwap_a * ANCHOR)


def _lam4(df, side):
    return df[[f"lam_{side}{b}" for b in range(4)]].to_numpy(dtype=float)


def candidates(cfg, fees, stats, top, start_w, exclude=()):
    """Station trading: expected ISK/day per type for a trader who reprices only at sessions."""
    s = cfg["strategy"]
    if len(stats) == 0 or len(top) == 0:
        return pd.DataFrame()
    df = stats.join(top, how="inner")
    df = df[df.best_ask.notna() & df.best_bid.notna() & (df.best_bid > 0)]
    df = df[~df.index.isin(list(s["exclude_types"]) + list(exclude))]
    if len(df) == 0:
        return df
    T = cfg["sim"]["logon_gap_hours"]
    alpha = cfg["sim"]["alpha"]
    df = df.assign(ask_ref=ask_ref(df.best_ask, df.vwap_a))
    df = df.assign(ask_t=df.ask_ref.map(tick_down), bid_t=df.best_bid.map(tick_up))
    df["sa"] = surv_avg(_lam4(df, "a"), T, start_w, cfg["sim"])
    df["sb"] = surv_avg(_lam4(df, "b"), T, start_w, cfg["sim"], "b")
    df["q"] = alpha * np.minimum(df.A * df.sa, df.B * df.sb)  # units/day we can flip
    df["unit_margin"] = df.ask_t * (1 - fees.tax - fees.broker) - df.bid_t * (1 + fees.broker)
    df["margin"] = df.unit_margin / df.bid_t
    stock = df.q * T / 24 * 1.5
    relist_rate = (1 - fees.relist_discount) * fees.broker
    df["relist_day"] = 24 / T * relist_rate * stock * ((1 - df.sa) * df.ask_t + (1 - df.sb) * df.bid_t)
    df["profit_day"] = df.unit_margin * df.q - df.relist_day
    c = cfg["sim"]
    df["capital"] = df.bid_t * df.q * T / 24 * 2  # buy order + stock covering two session gaps
    df["slots"] = 2
    df["secs"] = c["secs_modify"] * ((1 - df.sa) + (1 - df.sb)) + c["secs_new_sell"]  # clicks per session
    band = s["vwap_band"]
    ok = (
        (df.hours >= s["warmup_hours"])
        & (df.margin >= s["min_margin"])
        & (df.profit_day >= s["min_daily_profit"])
        & (df.ask_t / df.bid_t <= s["max_price_ratio"])
        & (df.vwap_a.between(df.ask_t * (1 - band), df.ask_t * (1 + band)))
        & (df.vwap_b.between(df.bid_t * (1 - band), df.bid_t * (1 + band)))
        & ~(df.trend_a < 1 - s["max_trend_drop"])  # don't stock items whose price is sliding
    )
    return df[ok].sort_values("profit_day", ascending=False)


def import_candidates(cfg, fees, src_top, dst_stats, dst_top, vols, route, start_w, exclude=()):
    """Buy at the source hub's best ask, ship, sell 1 tick under the destination's best ask."""
    s = cfg["strategy"]
    if len(dst_stats) == 0 or len(dst_top) == 0 or len(src_top) == 0:
        return pd.DataFrame()
    df = dst_stats.join(dst_top, how="inner").join(src_top.best_ask.rename("src_ask"), how="inner")
    df = df[df.best_ask.notna() & df.src_ask.notna() & df.vwap_a.notna()]
    df = df[~df.index.isin(list(s["exclude_types"]) + list(exclude))]
    if len(df) == 0:
        return df
    T = cfg["sim"]["logon_gap_hours"]
    df = df.assign(ask_ref=ask_ref(df.best_ask, df.vwap_a))
    df = df.assign(sell=df.ask_ref.map(tick_down))
    df["vol_m3"] = [vols.get(int(t), np.nan) for t in df.index]
    v = df.vol_m3.fillna(0.0)
    # each unit pays its share of a full contract, by collateral or by volume, whichever binds
    fee, C, M = route["contract_fee"], route["max_collateral"], route["max_m3"]
    df["ship_unit"] = fee * np.maximum(df.src_ask / C, v / M)
    net = df.sell * (1 - fees.tax - fees.broker)
    df["unit_margin"] = net - df.src_ask - df.ship_unit
    df["margin"] = df.unit_margin / df.src_ask
    m = s["min_import_margin"]
    cap = np.minimum(net / (1 + m + fee / C), (net - fee * v / M) / (1 + m))
    df["max_price"] = cap.map(lambda p: valid_down(p) if p > 0 else 0.0)
    df["sa"] = surv_avg(_lam4(df, "a"), T, start_w, cfg["sim"])
    df["q"] = cfg["sim"]["alpha"] * df.A * df.sa
    relist = 24 / T * (1 - fees.relist_discount) * fees.broker * df.sell * df.q * T / 24 * (1 - df.sa)
    df["profit_day"] = df.unit_margin * df.q - relist
    c = cfg["sim"]
    df["capital"] = df.src_ask * df.q * (T + 24 * route["days"]) / 24 * 1.2  # stock in transit and on sale
    df["slots"] = 1
    df["secs"] = c["secs_instant_buy"] + c["secs_modify"] * (1 - df.sa) + c["secs_new_sell"]
    band = s["vwap_band"]
    ok = (
        (df.hours >= s["warmup_hours"])
        & (df.margin >= s["min_import_margin"])
        & (df.profit_day >= s["min_daily_profit"])
        & (df.sell / df.src_ask <= s["max_price_ratio"])
        & df.vwap_a.between(df.sell * (1 - band), df.sell * (1 + band))
        & ~(df.trend_a < 1 - s["max_trend_drop"])
        # way out if it doesn't sell: the destination's best buy order must return most of the all-in cost
        & (df.best_bid * (1 - fees.tax) >= s["min_exit_frac"] * (df.src_ask + df.ship_unit))
    )
    return df[ok].sort_values("profit_day", ascending=False)


def seed_candidates(cfg, fees, src_top, dst_stats, dst_top, vols, route, start_w, exclude=()):
    """Seeding: items that sold at the destination recently but have no sellers there now.

    Sold-out items have no rivals to undercut, so we list at the recent trade price. Demand is an
    assumption: a share (`seed_capture`) of the recent sales rate comes back once the item is on the shelf.
    The way out if nobody buys: the best buy order at the destination, or Jita's after shipping it back.
    """
    s = cfg["strategy"]
    if len(dst_stats) == 0 or len(src_top) == 0:
        return pd.DataFrame()
    df = dst_stats.join(dst_top, how="left").join(src_top.rename(columns={"best_ask": "src_ask",
                                                                          "best_bid": "src_bid"}), how="inner")
    df = df[df.best_ask.isna() & df.src_ask.notna() & df.vwap_a.notna() & (df.A > 0)]
    df = df[~df.index.isin(list(s["exclude_types"]) + list(exclude))]
    if len(df) == 0:
        return df
    T = cfg["sim"]["logon_gap_hours"]
    df = df.assign(sell=df.vwap_a.map(valid_down))
    df["vol_m3"] = [vols.get(int(t), np.nan) for t in df.index]
    v = df.vol_m3.fillna(0.0)
    fee, C, M = route["contract_fee"], route["max_collateral"], route["max_m3"]
    df["ship_unit"] = fee * np.maximum(df.src_ask / C, v / M)
    net = df.sell * (1 - fees.tax - fees.broker)
    df["unit_margin"] = net - df.src_ask - df.ship_unit
    df["margin"] = df.unit_margin / df.src_ask
    m = s["min_seed_margin"]
    cap = np.minimum(net / (1 + m + fee / C), (net - fee * v / M) / (1 + m))
    df["max_price"] = cap.map(lambda p: valid_down(p) if p > 0 else 0.0)
    df["sa"] = 1.0
    df["q"] = cfg["sim"]["alpha"] * df.A * s["seed_capture"]
    df["profit_day"] = df.unit_margin * df.q
    c = cfg["sim"]
    df["capital"] = df.src_ask * df.q * (T + 24 * route["days"]) / 24 * 1.2
    df["slots"] = 1
    df["secs"] = c["secs_instant_buy"] + c["secs_new_sell"]
    df["tag"] = "seed"
    exit_px = np.fmax(df.best_bid.fillna(0) * (1 - fees.tax),
                      df.src_bid.fillna(0) * (1 - fees.tax) - df.ship_unit)
    ok = (
        (df.hours >= s["warmup_hours"])
        & (df.margin >= m)
        & (df.profit_day >= s["min_daily_profit"])
        & (df.sell / df.src_ask <= s["max_price_ratio"])
        & (exit_px >= s["min_exit_frac"] * (df.src_ask + df.ship_unit))
    )
    return df[ok].sort_values("profit_day", ascending=False)


def apply_reach(df, levels, hub, now, min_reach, top_n=40, buy_col=None, sell_col="ask_t", max_check=None,
                min_age_days=0, max_spike=0.0, min_spike=0.0):
    """Scale the top picks by how often official trades reached our prices (same check the sim applies to fills).

    reach = share of recent trading days whose official high reached our ask (and, for station bids, whose
    low reached our bid). Expected units and profit are scaled by it; picks under `min_reach` are dropped.
    Rows are checked in chunks of `top_n` (one history call each) until `top_n` picks survive or `max_check`
    rows (default 3 x top_n) have been checked, so a list whose top is mostly unreachable doesn't end up led
    by unchecked rows. The unchecked rest keep their place after the checked survivors.
    min_age_days > 0 also drops checked picks with fewer days of official history than that (prices still settling).
    max_spike > 0 also drops checked picks whose 7-day official average is over that multiple of the 90-day one.
    min_spike > 0 also drops checked picks whose 7-day average is under that multiple (a falling price: 12-28 audit,
    Federal Equilibrium Token 0.59x and Extended 'Brainfreeze' 0.67x passed the 14-day reach check on older highs).
    """
    if levels is None or df is None or len(df) == 0:
        return df
    max_check = max_check or 3 * top_n
    kept, n = [], 0
    while n < min(len(df), max_check) and sum(len(k) for k in kept) < top_n:
        head = df.iloc[n:min(n + top_n, max_check)].copy()
        n += len(head)
        if hasattr(levels, "prefetch"):
            levels.prefetch(hub, head.index)
        r = []
        for ty, row in head.iterrows():
            x = levels.reach(hub, ty, "sell", float(row[sell_col]), now)
            if buy_col:
                x = min(x, levels.reach(hub, ty, "buy", float(row[buy_col]), now))
            if min_age_days and hasattr(levels, "age_days"):
                age = levels.age_days(hub, ty, now)
                if age is not None and age < min_age_days:
                    x = 0.0
            if (max_spike or min_spike) and hasattr(levels, "spike_ratio"):
                sp = levels.spike_ratio(hub, ty, now)
                if sp is not None and ((max_spike and sp > max_spike) or (min_spike and sp < min_spike)):
                    x = 0.0
            r.append(x)
        head["reach"] = r
        for c in ("q", "profit_day"):
            head[c] = head[c] * head.reach
        kept.append(head[head.reach >= min_reach])
    head = pd.concat(kept).sort_values("profit_day", ascending=False)
    return pd.concat([head, df.iloc[n:]])


def add_density(df, cfg, nw):
    """Profit/day per share of the scarcest resource the item uses (shelf-space logic).

    Resources: order slots, ISK, and the player's seconds per session. An item that sells many
    cheap units can beat a high-margin slow seller when slots or time are the limit, and lose
    when capital is. Dividing by the largest share ranks by whatever binds for that item.
    """
    if len(df) == 0:
        return df
    shares = pd.DataFrame({"slots": df.slots / cfg["skills"]["order_slots"],
                           "ISK": df.capital / max(nw, 1.0),
                           "time": df.secs / cfg["strategy"]["plan_seconds"]})
    df = df.assign(limited_by=shares.idxmax(axis=1), density=df.profit_day / shares.max(axis=1).clip(lower=1e-9))
    return df.sort_values("density", ascending=False)


def walk_asks(book, ty, qty, max_price):
    """(units available, average price) buying up to qty from sell orders priced <= max_price."""
    a = book[(book.type_id == ty) & ~book.is_buy & (book.price <= max_price)].sort_values("price")
    take, cost = 0, 0.0
    for p, v in zip(a.price, a.vol):
        k = min(int(v), qty - take)
        take += k
        cost += k * p
        if take >= qty:
            break
    return take, (cost / take if take else 0.0)


def active_spec(spec, t):
    today = dt.datetime.fromtimestamp(t, dt.timezone.utc).date().isoformat()
    out = {}
    for e in spec:
        if e.get("active", True):
            out[(e["hub"], int(e["type_id"]))] = {**e, "selling": today >= e["sell_after"]}
    return out


class Planner:
    def __init__(self, ctx):
        self.__dict__.update(ctx)  # cfg, fees, sim, t, nw, names, tops, stats, books, vols, start_w,
        self.s, self.c = self.cfg["strategy"], self.cfg["sim"]  # station, imports, import_hub, spec
        self.pf = self.sim.pf
        self.home = self.s["hub"]
        self.specs = active_spec(self.spec, self.t)
        self.exits = getattr(self, "exits", {}) or {}
        self.avoid = getattr(self, "avoid", set()) or set()
        self.moves = getattr(self, "moves", {}) or {}  # type_id -> hub: pull stock off this market, ship it there
        self.exit_floor = getattr(self, "exit_floor", {}) or {}  # type_id -> min price as a fraction of unit cost
        self.station = {h: add_density(df, self.cfg, self.nw) for h, df in self.station.items()}
        hubs = getattr(self, "import_hubs", None) or ([self.import_hub] if self.import_hub else [])
        self.import_hubs = [h for h in hubs if h in self.tops]
        self.imports = {h: add_density(df, self.cfg, self.nw) for h, df in (self.imports or {}).items()}
        self.exports = {h: add_density(df, self.cfg, self.nw) for h, df in (getattr(self, "exports", None) or {}).items()}

    def best(self, hub, ty, col):
        top = self.tops.get(hub)
        return float(top[col].get(ty, np.nan)) if top is not None and len(top) else np.nan

    def anchored_ask(self, hub, ty):
        ba = self.best(hub, ty, "best_ask")
        st = self.stats.get(hub)
        v = float(st.vwap_a.get(ty, np.nan)) if st is not None and len(st) else np.nan
        return float(ask_ref(ba, v))

    def lam(self, hub, ty, side):
        st = self.stats.get(hub)
        return float(st[f"lam_{side}"].get(ty, 0.1)) if st is not None and len(st) else 0.1

    def step(self, kind, hub, value, **kw):
        return {"kind": kind, "hub": hub, "secs": self.c[{"modify_sell": "secs_modify", "modify_buy": "secs_modify",
                                                       "new_sell": "secs_new_sell", "new_buy": "secs_new_buy",
                                                       "cancel": "secs_cancel", "instant_buy": "secs_instant_buy",
                                                       "instant_sell": "secs_instant_buy",
                                                       "courier": "secs_courier"}[kind]],
                "value": float(value), "group": GROUP_ORDER[kind], **kw}

    def stale_sell(self, o):
        """Sell order listed > stale_days, not repriced for a day, and either never filled or untouched for
        stale_days (a partial fill long ago, e.g. Cap I-a rep 1 of 3 on 11-08): a candidate for a price step-down."""
        s = self.cfg["strategy"]
        since, idle = o.get("since"), self.t - o["updated"]
        return (s.get("stale_step", 0.0) > 0 and since is not None and self.t - since > s["stale_days"] * 86400
                and idle > 86400 and (o["remain"] >= o["qty"] or idle > s["stale_days"] * 86400))

    # ---- per-hub maintenance -------------------------------------------------
    def maintenance(self, hub):
        t, tier1, tier2 = self.t, [], []
        moves = getattr(self, "moves", {}) or {}
        for o in [o for o in self.pf["orders"] if o["hub"] == hub and o["side"] == "sell"]:
            if moves.get(o["type_id"], hub) != hub:
                # move override (12-05: legacy Amarr imports with no Amarr market but a Jita ask above cost):
                # take the order down; the courier step ships the stock to the other hub the same session
                tier1.append(self.step("cancel", hub, o["remain"] * o["unit_cost"], oid=o["oid"],
                                       type_id=o["type_id"], ref=float("nan"), mine=o["price"], side="sell",
                                       move_to=moves[o["type_id"]]))
                continue
            ba = self.best(hub, o["type_id"], "best_ask")
            stale = self.lam(hub, o["type_id"], "a") * (t - o["updated"]) / 3600 > 0.7
            sp = self.specs.get((hub, o["type_id"]), {})
            fl = (o["unit_cost"] * (getattr(self, "exit_floor", {}) or {}).get(o["type_id"], 0.0) or 0.01) \
                if o["type_id"] in self.exits else floor_price(
                self.fees, self.cfg, o["unit_cost"], o.get("since"), t, sp.get("min_sell", 0.0))
            target = max(fl, tick_down(ba)) if not np.isnan(ba) else o["price"]
            # an undercut/refresh that would leave the price unchanged (e.g. we're the only seller) is not a
            # step: let a stale order fall through to the step-down instead
            if ((not np.isnan(ba) and ba <= o["price"]) or stale) and not (target >= o["price"] and self.stale_sell(o)):
                tier1.append(self.step("modify_sell", hub, o["remain"] * o["price"], oid=o["oid"],
                                       type_id=o["type_id"], floor=fl, ref=ba, mine=o["price"], target=target))
            elif self.stale_sell(o) and not (not np.isnan(ba) and ba >= o["price"] * (1 + self.cfg["strategy"].get(
                    "stale_step_max_gap", float("inf")))):
                # on top (or the only seller) for stale_days and nothing sold: the price is the problem, step down.
                # Not when the next rival ask is far above ours (12-26: Standup M-Set stepped 374.7M -> 361.6M under a
                # 599.7M ask while it traded at 600-650M): then demand, not price, is what's missing
                sp = self.specs.get((hub, o["type_id"]), {})
                fl = floor_price(self.fees, self.cfg, o["unit_cost"], o.get("since"), t, sp.get("min_sell", 0.0))
                new = valid_down(o["price"] * (1 - self.cfg["strategy"].get("stale_step", 0.0)))
                # a full step would cross the floor: go to the floor instead of freezing just above it (11-29:
                # Valdimar sat 4% over its floor for 24 days because 0.9x was below it)
                new = max(new, fl)
                if new < o["price"]:
                    tier1.append(self.step("modify_sell", hub, o["remain"] * o["price"], oid=o["oid"],
                                           type_id=o["type_id"], floor=fl, ref=ba, mine=o["price"], target=new, step=True))
        for key, it in self.pf["inventory"].get(hub, {}).items():
            ty = int(key)
            sp = self.specs.get((hub, ty))
            if sp and not sp["selling"]:
                continue  # speculation: hold until sell_after
            if it.get("dest") and it["dest"] != hub:
                continue  # bought here to ship elsewhere: waits for its courier
            if moves.get(ty, hub) != hub:
                continue  # move override: waits for its courier
            if it.get("tag") == "import" and not it.get("dest") and hub == self.home and moves.get(ty) != hub:
                continue  # (older stock without a destination) waiting for the courier step
            fl = floor_price(self.fees, self.cfg, it["cost"], it.get("since"), t, (sp or {}).get("min_sell", 0.0))
            ba, bb = self.best(hub, ty, "best_ask"), self.best(hub, ty, "best_bid")
            if ty in self.exits:  # an analysis session decided to get out of this item
                if self.exits[ty] == "dump" and not np.isnan(bb):
                    tier1.append(self.step("instant_sell", hub, it["qty"] * it["cost"], type_id=ty, qty=it["qty"],
                                           min_price=valid_up(bb * 0.98), ref=bb))
                    continue
                fl = it["cost"] * (getattr(self, "exit_floor", {}) or {}).get(ty, 0.0) or 0.01
            list_net = tick_down(ba) * (1 - self.fees.tax - self.fees.broker) if not np.isnan(ba) else 0.0
            if not np.isnan(bb) and bb >= fl and bb * (1 - self.fees.tax) >= list_net * self.s["instant_sell_ratio"]:
                tier1.append(self.step("instant_sell", hub, it["qty"] * it["cost"], type_id=ty, qty=it["qty"],
                                       min_price=valid_up(max(fl, bb * 0.98)), ref=bb))
                continue
            seed = self.pf.get("seed_rates", {}).get(f"{hub}:{ty}")
            fallback = valid_up(max(fl, seed[1])) if seed else round(fl * 1.3, 2)  # seeded: recent trade price
            tier1.append(self.step("new_sell", hub, it["qty"] * it["cost"], type_id=ty, qty=it["qty"], floor=fl,
                                   ref=ba, target=max(fl, tick_down(ba)) if not np.isnan(ba) else fallback,
                                   fallback=fallback))
        selected = set(self.station.get(hub, pd.DataFrame()).index[:200])
        for o in [o for o in self.pf["orders"] if o["hub"] == hub and o["side"] == "buy"]:
            ty = o["type_id"]
            ba, bb = self.best(hub, ty, "best_ask"), self.best(hub, ty, "best_bid")
            sp = self.specs.get((hub, ty))
            if sp:
                cap, keep = sp["max_buy"], not sp["selling"]
            else:
                cap = buy_cap(self.fees, self.cfg, self.anchored_ask(hub, ty)) if not np.isnan(ba) else 0.0
                keep = ty in selected or (not np.isnan(ba) and cap >= o["price"] * 0.97)
                keep = keep and ty not in self.exits and ty not in self.avoid
            # behind a rival and never filled for buy_stale_days: the bid only ties up escrow
            # (2026-11-20: 15 of 17 Jita bids behind a rival, ~0.84B of 1.08B escrow). First only when capped below
            # the top; 2026-11-22: bids the cap could re-top got a modify step worth ~0 (bid-side rate ~0), which the
            # planner dropped as low-value, so Entosis Link II / Jaguar sat behind 8 days untouched. Cancel those too.
            bsd = self.s.get("buy_stale_days", 0)
            if (keep and bsd and not np.isnan(bb) and bb >= o["price"]
                    and o["remain"] >= o["qty"] and t - o.get("created", t) > bsd * 86400):
                keep = False
            # 2026-12-12 risk: bids ON top with zero fills for weeks (compressed ore, Neurotoxin Control: 19-37 d,
            # ~27M escrow) have no sellers at all; the behind-rival rule above never fires for them.
            bid_days = self.s.get("buy_idle_days", 0)
            if keep and bid_days and o["remain"] >= o["qty"] and t - o.get("created", t) > bid_days * 86400:
                keep = False
            if not keep:
                tier2.append(self.step("cancel", hub, o["remain"] * o["price"], oid=o["oid"], type_id=ty, ref=bb,
                                       mine=o["price"]))
                continue
            stale = self.lam(hub, ty, "b") * (t - o["updated"]) / 3600 > 0.7
            if (not np.isnan(bb) and bb >= o["price"]) or stale or o["price"] > cap:
                tier2.append(self.step("modify_buy", hub, o["remain"] * o["price"], oid=o["oid"], type_id=ty,
                                       cap=cap, ref=bb, mine=o["price"],
                                       target=min(cap, tick_up(bb)) if not np.isnan(bb) else min(cap, o["price"])))
        return tier1, tier2

    # ---- exposure helpers ----------------------------------------------------
    def exposure(self, ty):
        e = sum(o["remain"] * (o.get("unit_cost") or o["price"]) for o in self.pf["orders"] if o["type_id"] == ty)
        e += sum(h[str(ty)]["qty"] * h[str(ty)]["cost"] for h in self.pf["inventory"].values() if str(ty) in h)
        e += sum(i["qty"] * i["cost"] for c in self.pf["in_transit"] for i in c["items"] if i["type_id"] == ty)
        return e

    def held_at(self, hub, ty):
        n = sum(o["remain"] for o in self.pf["orders"] if o["hub"] == hub and o["type_id"] == ty)
        it = self.pf["inventory"].get(hub, {}).get(str(ty))
        n += it["qty"] if it else 0
        n += sum(i["qty"] for c in self.pf["in_transit"] if c["to"] == hub for i in c["items"] if i["type_id"] == ty)
        return n

    # ---- shipments: imports (home -> hub), exports (hub -> home), seeding rides with imports ---------
    def ship_bundle(self, src, dst, cands, tag, cash=None):
        """Market buys at src plus the courier contract(s) to dst, or None if not worth a contract.
        `cash` caps the load at what's free (less contract fees), so a load bigger than the cash is
        sized down instead of dropped (12-04: main's ~3B load never fit its ~1.1B free cash)."""
        far = dst if dst != self.home else src
        if src not in self.books or dst not in self.tops or far not in self.cfg["routes"]:
            return None
        if self.nw < self.s["import_min_nw"]:
            return None  # a worthwhile shipment would tie up too much of a small bankroll
        route, book = self.cfg["routes"][far], self.books[src]
        T = self.c["logon_gap_hours"] + route["days"] * 24
        steps, value, m3, profit = [], 0.0, 0.0, 0.0
        parts = []  # (cost, m3, profit) per buy step, for trimming to fewer contracts
        limit = self.s["max_type_frac"] * self.nw
        max_val, max_m3 = route["max_collateral"] * self.s["max_contracts"], route["max_m3"] * self.s["max_contracts"]
        if cash is not None:
            max_val = min(max_val, cash - route["contract_fee"] * self.s["max_contracts"])
        inv = self.pf["inventory"].get(src, {})
        waiting = [int(k) for k, it in inv.items() if it.get("dest") == dst
                   or (tag == "import" and src == self.home and it.get("tag") == "import" and not it.get("dest"))]
        # move overrides: hangar stock plus sell orders the same plan cancels (they're back in the hangar by then)
        moves = getattr(self, "moves", {}) or {}
        mv_orders = [o for o in self.pf["orders"] if o["side"] == "sell" and o["hub"] == src
                     and moves.get(o["type_id"]) == dst]
        waiting += [int(k) for k in inv if moves.get(int(k)) == dst and int(k) not in waiting]
        waiting += sorted({o["type_id"] for o in mv_orders} - set(waiting))
        for ty, r in (cands.iterrows() if cands is not None and len(cands) else []):
            if len(steps) >= self.s["max_import_types"]:
                break
            ty = int(ty)
            want = math.ceil(r.q * T / 24 * 1.2) - self.held_at(dst, ty) - self.held_at(src, ty)
            want = min(want, int((limit - self.exposure(ty)) / r.src_ask))
            vol = r.vol_m3 if not np.isnan(r.vol_m3) else 0.0
            if vol > 0:
                want = min(want, int((max_m3 - m3) / vol))
            want = min(want, int((max_val - value) / r.src_ask))
            if want < 1:
                continue
            got, avg = walk_asks(book, ty, want, r.max_price)
            if got < 1:
                continue
            row_tag = r.get("tag", tag) if hasattr(r, "get") else tag
            extra = {"seed_rate": float(r.q), "seed_cap": float(r.sell)} if row_tag == "seed" else {}
            steps.append(self.step("instant_buy", src, r.profit_day, type_id=ty, qty=got, max_price=r.max_price,
                                   ref=float(r.src_ask), est_cost=avg * got, tag=row_tag, dest=dst, **extra))
            value += avg * got
            m3 += vol * got
            profit += r.profit_day
            parts.append((avg * got, vol * got, r.profit_day))
        waiting_val = sum(inv[str(t)]["qty"] * inv[str(t)]["cost"] for t in waiting if str(t) in inv) \
            + sum(o["remain"] * o["unit_cost"] for o in mv_orders)
        if not steps and not waiting:
            return None
        n = contracts(route, value + waiting_val, m3)
        fill = max((value + waiting_val) / (n * route["max_collateral"]), m3 / (n * route["max_m3"]))
        if fill < self.s["min_contract_fill"] and not waiting and n > 1:
            # a load just over k full contracts would need k+1 underfull ones: trim it to k instead of
            # shipping nothing (12-03: imports_only planned 0 steps at ~1/4 of runs, value 1.5-1.8B)
            cap_v, cap_m = (n - 1) * route["max_collateral"], (n - 1) * route["max_m3"]
            keep, value, m3, profit = [], 0.0, 0.0, 0.0
            for st, (c, v, pr) in zip(steps, parts):
                if value + c <= cap_v and m3 + v <= cap_m:
                    keep.append(st)
                    value, m3, profit = value + c, m3 + v, profit + pr
            steps = keep
            n = contracts(route, value, m3)
            fill = max(value / (n * route["max_collateral"]), m3 / (n * route["max_m3"]))
        if fill < self.s["min_contract_fill"] and not waiting:
            return None  # too little to fill a contract; the fee would eat the margin
        tys = [s["type_id"] for s in steps] + [t for t in waiting if t not in {s["type_id"] for s in steps}]
        steps.append(self.step("courier", src, 0.0, to=dst, type_ids=tys, est_value=value + waiting_val,
                               est_m3=m3, contracts=n, est_fee=n * route["contract_fee"],
                               service=route.get("service", "the courier service")))
        steps[-1]["secs"] *= n
        for st in steps:
            st["bundle"] = f"{src}->{dst}"  # market buys and their courier contract stay in one block
        return {"steps": steps, "value": profit, "cash": value + n * route["contract_fee"]}

    # ---- new buy orders --------------------------------------------------------
    def new_buys(self, hub, avoid):
        out = []
        for (h, ty), sp in self.specs.items():
            if h != hub or sp["selling"]:
                continue
            need = int(sp["qty"]) - self.held_at(hub, ty)
            if need > 0 and not any(o["hub"] == hub and o["type_id"] == ty and o["side"] == "buy"
                                    for o in self.pf["orders"]):
                out.append(("spec", ty, need, sp["max_buy"], 0.0, float("inf")))
        have = {o["type_id"] for o in self.pf["orders"] if o["hub"] == hub and o["side"] == "buy"}
        T = self.c["logon_gap_hours"]
        if not self.s.get("station_enabled", True):
            return out  # imports-only: no new station bids (cash stays free for courier loads)
        for ty, r in self.station.get(hub, pd.DataFrame()).iterrows():
            if ty in have or ty in avoid:
                continue
            out.append(("station", int(ty), math.ceil(r.q * T / 24 * 2), buy_cap(self.fees, self.cfg, r.ask_ref),
                        float(r.profit_day), float(r.density)))
        return out

    # ---- priority blocks ----------------------------------------------------------
    def rate(self, hub, ty, side):
        """Units/day we'd move on this side if we keep repricing at sessions."""
        st = self.stats.get(hub)
        col = "A" if side == "a" else "B"
        if st is None or not len(st) or ty not in st.index:
            return 0.0
        lam = st.loc[ty, [f"lam_{side}{b}" for b in range(4)]].to_numpy(dtype=float)
        return self.c["alpha"] * float(st.loc[ty, col]) * float(surv_avg(lam, self.c["logon_gap_hours"],
                                                                          self.start_w, self.c, side)[0])

    def aged(self, st):
        """Stock sitting unlisted in a hangar this long gets listed even if the step looks low-value."""
        if st["kind"] not in ("new_sell", "instant_sell"):
            return False
        it = self.pf["inventory"].get(st["hub"], {}).get(str(st.get("type_id")))
        days = self.s.get("list_after_days", 3)
        # Dust isn't worth forcing: 2026-12-02 the Jita plan forced 3 aged sells worth 5k-0.8M (135 s, ~0.1 M/min)
        # while new buys at ~18 M/min were cut for time.
        if it and it["qty"] * it["cost"] < self.s.get("aged_min_frac", 0.0) * getattr(self, "nw", 0.0):
            return False
        return bool(it) and (self.t - it.get("since", self.t)) / 86400 >= days

    def forced(self, st):
        """Steps an analysis session ordered through state/overrides.json (exit: sell at a loss, avoid/exit: cancel
        bids) carry ~0 ISK benefit, so the low-value filter used to drop them: 2026-11-23 the Antikythera exit
        (Jita, on the list since 11-21) sat untouched through two Jita sessions. They always run."""
        ty, k = st.get("type_id"), st["kind"]
        if ty in self.exits and k in ("modify_sell", "new_sell", "instant_sell", "cancel"):
            return True
        if (k == "cancel" and st.get("move_to")) or (k == "courier" and set(st.get("type_ids", [])) & set(self.moves)):
            return True
        return k == "cancel" and ty in self.avoid

    def benefit(self, st):
        """Rough ISK gained over the next gap between sessions by doing this step (for ordering only)."""
        days = self.c["logon_gap_hours"] / 24
        idle = 0.01 * days  # stock or escrow doing nothing costs ~1%/day of opportunity
        k, hub, ty = st["kind"], st["hub"], st.get("type_id")
        if k in ("new_buy", "instant_buy"):
            return st["value"] * days  # value = expected profit/day
        if k == "courier":
            return 0.0  # carries its bundle's value
        if k == "cancel":
            return st["value"] * idle
        if k == "modify_buy":
            o = self.sim.order(st["oid"])
            units = min(o["remain"], self.rate(hub, ty, "b") * days) if o else 0
            cands = self.station.get(hub)
            gain = (float(cands.unit_margin.get(ty, 0.05 * st["target"])) if cands is not None and len(cands)
                    else 0.05 * st["target"])
            return units * max(gain, 0.0)
        if k in ("modify_sell", "new_sell", "instant_sell"):
            if k == "modify_sell":
                o = self.sim.order(st["oid"])
                qty, cost = (o["remain"], o["unit_cost"]) if o else (0, 0.0)
            else:
                it = self.pf["inventory"].get(hub, {}).get(str(ty)) or {"qty": 0, "cost": 0.0}
                qty, cost = st.get("qty", it["qty"]), it["cost"]
            price = st.get("min_price") or st.get("target") or cost
            units = qty if k == "instant_sell" else min(qty, self.rate(hub, ty, "a") * days)
            return units * max(price * (1 - self.fees.tax) - cost, 0.0) + qty * price * idle
        return 0.0

    def assign_blocks(self, steps):
        """Block 1 = must do, 2 = should do, 3 = if time; by benefit per second of your time."""
        units = [[s] for s in steps if not s.get("bundle")]
        for key in dict.fromkeys(s["bundle"] for s in steps if s.get("bundle")):
            units.append([s for s in steps if s.get("bundle") == key])
        units.sort(key=lambda u: -sum(s["benefit"] for s in u) / max(sum(s["secs"] for s in u), 1))
        total = sum(s["secs"] for s in steps) or 1
        done = 0
        for u in units:
            secs = sum(s["secs"] for s in u)
            mid = (done + secs / 2) / total  # where this unit sits in the session
            blk = 1 if mid <= self.s["block1_share"] else 2 if mid <= self.s["block1_share"] + self.s["block2_share"] else 3
            for s in u:
                s["block"] = blk
            done += secs

    # ---- assemble ---------------------------------------------------------------
    def next_import_hub(self):
        """With several import hubs: go where unlisted stock is waiting (or arriving), else the one seen least
        recently. Stock shipped to a hub we then skip sat unlisted for days (rotation, Nov 2026)."""
        if not self.import_hubs:
            return None
        waiting = {h: sum(it["cost"] * it["qty"] for it in self.pf["inventory"].get(h, {}).values())
                   + sum(c.get("value", 0.0) for c in self.pf.get("in_transit", []) if c.get("to") == h)
                   for h in self.import_hubs}
        if max(waiting.values()) > 0:
            return max(self.import_hubs, key=lambda h: waiting[h])
        visits = self.pf.get("visits", {})
        return min(self.import_hubs, key=lambda h: visits.get(h, 0))

    def split_maintenance(self, t1, t2):
        """Order upkeep steps (tier 1 then tier 2, by value). With [strategy] maint_defer_rate > 0 (ISK per minute),
        steps earning less than that per minute go to a second list that is admitted after new buys, unless they
        are aged or forced (12-09: in full sessions ~30% of start_1b's time went to repricing at 1-5 M/min while
        new bids earn 10-80 M/min)."""
        rate = self.s.get("maint_defer_rate", 0) / 60
        now, later = [], []
        for st in sorted(t1, key=lambda s: -s["value"]) + sorted(t2, key=lambda s: -s["value"]):
            if "benefit" not in st:
                st["benefit"] = self.benefit(st)
            if rate > 0 and st["benefit"] < rate * st["secs"] and not (self.aged(st) or self.forced(st)):
                later.append(st)
            else:
                now.append(st)
        return now, later

    def plan(self):
        L = self.pf["location"]
        if L == self.home:
            O = self.next_import_hub()
        else:
            O = self.home
        budget = self.s["plan_seconds"] - self.c["secs_overhead"]
        used, jumped = 0, False
        chosen = []

        min_rate = self.s["min_step_value_frac"] * self.nw / 60  # ISK per second of your time
        dropped = []

        def fits(steps):
            nonlocal used, jumped
            secs = sum(s["secs"] for s in steps)
            for st in steps:
                st.setdefault("benefit", self.benefit(st))
            if sum(st["benefit"] for st in steps) < min_rate * secs and not any(
                    self.aged(st) or self.forced(st) for st in steps):
                dropped.extend(steps)  # not worth the player's time at this bankroll
                return False
            extra = self.c["secs_jump"] if (O and not jumped and any(s["hub"] == O for s in steps)) else 0
            if used + secs + extra > budget:
                return False
            used += secs + extra
            jumped = jumped or extra > 0
            chosen.extend(steps)
            return True

        t1, t2 = [], []
        for h in [L] + ([O] if O else []):
            a, b = self.maintenance(h)
            t1 += a
            t2 += b
        now, later = self.split_maintenance(t1, t2)
        for st in now:
            fits([st])

        cash = self.pf["cash"] - self.s["cash_reserve_frac"] * self.nw
        slots = self.cfg["skills"]["order_slots"] - 4
        n_orders = len(self.pf["orders"]) + sum(s["kind"] == "new_sell" for s in chosen) \
            - sum(s["kind"] == "cancel" for s in chosen)
        bundles = []
        if self.home in (L, O):
            bundles += [self.ship_bundle(self.home, h, self.imports.get(h), "import", cash) for h in self.import_hubs]
        for h in (L, O):
            if h and h != self.home and (h in self.exports or self.home in self.moves.values()):
                bundles.append(self.ship_bundle(h, self.home, self.exports.get(h), "export"))
        shipped = []
        for b in sorted([b for b in bundles if b], key=lambda b: -b["value"]):
            if b["cash"] <= cash and fits(b["steps"]):
                cash -= b["cash"]
                n_orders += sum(s["kind"] == "instant_buy" for s in b["steps"])  # their sell orders later
                shipped += b["steps"]

        # keep strategies on separate items so stock and results don't mix
        avoid = {ty for (_, ty) in self.specs} | set(self.avoid)
        avoid |= {s["type_id"] for s in shipped if s["kind"] == "instant_buy"}
        avoid |= {o["type_id"] for o in self.pf["orders"] if o.get("tag") == "import"}
        avoid |= {i["type_id"] for c in self.pf["in_transit"] for i in c["items"]}
        avoid |= {int(k) for h in self.pf["inventory"].values() for k, it in h.items() if it.get("tag") == "import"}
        buys = []
        for h in [L] + ([O] if O else []):
            buys += [(h, *b) for b in self.new_buys(h, avoid)]
        limit = self.s["max_type_frac"] * self.nw
        spec_room = self.s["spec_max_frac"] * self.nw - sum(
            self.exposure(ty) for (_, ty) in self.specs)
        for hub, tag, ty, qty, cap, prof, _ in sorted(buys, key=lambda b: -b[6]):
            if n_orders + 2 > slots or cash <= 0:
                break
            bb = self.best(hub, ty, "best_bid")
            if np.isnan(bb) or bb >= cap:
                continue
            price = min(cap, tick_up(bb))
            room = (spec_room if tag == "spec" else limit - self.exposure(ty)) / price
            qty = int(min(qty, room, cash / (price * (1 + self.fees.broker))))
            if qty < 1:
                continue
            st = self.step("new_buy", hub, prof, type_id=ty, qty=qty, cap=cap, ref=bb,
                           target=price, tag=tag)
            if fits([st]):
                cash -= qty * price * (1 + self.fees.broker)
                n_orders += 2
                if tag == "spec":
                    spec_room -= qty * price

        for st in later:  # low-rate upkeep only takes time the new buys left over
            fits([st])

        def name(st):
            return str(self.names.get(st.get("type_id"), st.get("type_id", "")))

        for st in chosen:
            st["benefit"] = self.benefit(st)
        steps = []
        for h in [L] + ([O] if O else []):
            part = [s for s in chosen if s["hub"] == h]
            self.assign_blocks(part)
            part.sort(key=lambda s: (s["block"], s["group"], name(s)))
            if h == O and part:
                steps.append({"kind": "jump", "hub": L, "to": O, "secs": self.c["secs_jump"], "group": 0,
                              "value": 0.0, "block": 0})
            steps += part
        for i, st in enumerate(steps, 1):
            st["n"] = i
        return {"generated": self.t, "hub": L, "location": L, "other": O, "steps": steps,
                "est_secs": used + self.c["secs_overhead"], "skipped_low_value": len(dropped),
                "min_isk_per_min": round(min_rate * 60)}


def contracts(route, value, m3):
    """Courier contracts needed: each holds at most max_collateral of value and max_m3."""
    return max(1, math.ceil(value / route["max_collateral"] - 1e-9), math.ceil(m3 / route["max_m3"] - 1e-9))


def choose_import_hub(cfg, imports_by_hub, current):
    want = cfg["strategy"]["import_hub"]
    if want == "none":
        return None
    if want != "auto":
        return want
    if current:
        return current  # moving the second clone is a deliberate decision for a review
    scores = {h: float(df.head(30).profit_day.sum()) for h, df in imports_by_hub.items() if len(df)}
    return max(scores, key=scores.get) if scores else None
