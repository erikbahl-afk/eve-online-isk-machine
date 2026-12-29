"""One scheduled run: snapshot hubs -> infer trades -> fill paper orders -> simulated session -> new plan.

python -m trader.run
"""
import csv
import datetime as dt
import pickle
import shutil
import sys
import time

import numpy as np
import pandas as pd

import os

from . import alerts, character, corners, logons, market, render, sso, structure
from .common import CACHE, DATA, HUBS, ROOT, STATE, load_config, load_json, save_json
from .esi import ESI
from .fees import Fees
from .sim import Sim, new_portfolio, top_check
TOT_COLS = ["t", "portfolio", "hub", "type_id", "side", "age_h", "pred", "top"]
from .strategy import Planner, add_density, apply_reach, candidates, choose_import_hub, import_candidates, seed_candidates

LEDGER_COLS = ["t", "event", "hub", "type_id", "qty", "price", "cash_delta", "note"]


def load_day(today):
    try:
        with open(CACHE / "day.pkl", "rb") as f:
            day = pickle.load(f)
        return day if hasattr(day, "hb") else market.Day(today)  # older format
    except (FileNotFoundError, EOFError, pickle.UnpicklingError, AttributeError):
        return market.Day(today)


def roll_day(day, today, min_isk, keep=7):
    """Flush a finished day to data/daily, with a copy in the cache, and restore any copy git lost.

    12-25's file was lost: the first run after midnight flushed it, saved the cache (already on 12-26),
    then failed to push. The cached copy lets the next run write the file again.
    """
    backup = CACHE / "daily"
    if day.date != today:
        f = day.flush(min_isk)
        if len(f):
            backup.mkdir(parents=True, exist_ok=True)
            f.to_csv(backup / f"{day.date}.csv.gz", index=False, float_format="%.6g")
        day = market.Day(today)
    if backup.exists():
        copies = sorted(backup.glob("*.csv.gz"))
        for p in copies:
            target = DATA / "daily" / p.name
            if not target.exists():
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(p, target)
        for p in copies[:-keep]:
            p.unlink()
    return day


def collect(cfg, esi, now, day):
    """Snapshot every hub and fold the interval since the previous snapshot into `day`."""
    cc = cfg["collect"]
    meta = load_json(CACHE / "meta.json", {})
    tops, books, prints, intervals, health = {}, {}, {}, {}, {}
    for hub in cc["hubs"]:
        info = HUBS[hub]
        try:
            df, consistent, lm = esi.region_orders(info["region"])
        except Exception as e:  # one bad hub shouldn't kill the run
            health[hub] = {"note": f"fetch failed: {e}"[:120]}
            continue
        cur = market.station_book(df, info["station"], cfg.get("reach", {}).get(hub))
        del df
        t1 = lm or now
        top = market.tops(cur)
        path = CACHE / f"snap_{hub}.pkl"
        prev = pd.read_pickle(path) if path.exists() else None
        t0 = meta.get(hub)
        pr, note = pd.DataFrame(columns=market.PRINT_COLS), ""
        if not consistent:
            note = "pages from mixed cache generations; skipped"
        elif prev is None or t0 is None:
            note = "first snapshot"
        elif t1 <= t0:
            note = "no new data since last run"
        elif (t1 - t0) / 3600 > cc["max_gap_hours"]:
            note = f"gap {(t1 - t0) / 3600:.1f}h too long; restarted"
        elif market.gone_fraction(prev, cur) > cc["max_gone_frac"]:
            note = f"{market.gone_fraction(prev, cur):.0%} of orders vanished; skipped"
        else:
            pr = market.diff_prints(prev, cur, market.tops(prev), top, t1, cc["gone_weight"])
            upd = market.update_counts(cur, top, t0, market.tops(prev))
            day.add(hub, market.aggregate(pr, upd, top), t0, t1)
            intervals[hub], prints[hub] = (t0, t1), pr
        if consistent and (t0 is None or t1 > t0):
            cur.to_pickle(path)
            meta[hub] = t1
        tops[hub], books[hub] = top, cur
        health[hub] = {"orders": len(cur), "hours": day.hours.get(hub, 0.0), "prints": len(pr), "note": note}
    save_json(CACHE / "meta.json", meta)
    return tops, books, prints, intervals, health


class Types:
    """Cached type facts: names, packaged volume, group, and group -> category."""

    def __init__(self):
        path = DATA / "types.csv"
        df = pd.read_csv(path) if path.exists() else pd.DataFrame(columns=["type_id", "name", "volume", "group_id"])
        for c in ("volume", "group_id"):
            if c not in df:
                df[c] = np.nan
        self.names = {int(t): str(n) for t, n in zip(df.type_id, df.name) if isinstance(n, str) and n}
        self.vols = {int(t): float(v) for t, v in zip(df.type_id, df.volume) if not pd.isna(v)}
        self.groups = {int(t): int(g) for t, g in zip(df.type_id, df.group_id) if not pd.isna(g)}
        self.cats = {int(k): v for k, v in load_json(DATA / "groups.json", {}).items()}

    def save(self):
        ids = sorted(set(self.names) | set(self.vols) | set(self.groups))
        pd.DataFrame({"type_id": ids, "name": [self.names.get(i, "") for i in ids],
                      "volume": [self.vols.get(i, np.nan) for i in ids],
                      "group_id": [self.groups.get(i, np.nan) for i in ids]}).to_csv(DATA / "types.csv", index=False,
                                                                                      float_format="%.10g")
        save_json(DATA / "groups.json", {str(k): v for k, v in self.cats.items()})

    def category(self, ty):
        return self.cats.get(self.groups.get(int(ty), -1))


def lookup(esi, types, need_names, need_info):
    try:
        miss = set(int(i) for i in need_names) - set(types.names)
        if miss:
            types.names.update(esi.names(miss))
        miss = set(int(i) for i in need_info) - (set(types.vols) & set(types.groups))
        if miss:
            for ty, (vol, grp) in esi.type_info(miss).items():
                types.vols[ty], types.groups[ty] = vol, grp
        miss = {types.groups[i] for i in need_info if int(i) in types.groups} - set(types.cats)
        if miss:
            types.cats.update(esi.group_categories(miss))
    except Exception as e:
        print("type lookup failed:", e, file=sys.stderr)


def hub_rows(now, station, imports_by_hub):
    """One row per hub: count and summed profit/day of the best 30 station and import candidates."""
    def top30(df):
        return (len(df), round(float(df.head(30).profit_day.sum()))) if df is not None and len(df) else (0, 0)
    return [(int(now), h, *top30(station.get(h)), *top30(imports_by_hub.get(h)))
            for h in sorted(set(station) | set(imports_by_hub))]


def append_csv(path, cols, rows):
    new = not path.exists()
    with open(path, "a", newline="") as f:
        w = csv.writer(f)
        if new:
            w.writerow(cols)
        w.writerows(rows)


def main():
    cfg = load_config()
    fees = Fees(cfg)
    now = time.time()
    today = market.utc_date(now)
    CACHE.mkdir(exist_ok=True)
    STATE.mkdir(exist_ok=True)
    esi = ESI()

    clock = {"start": time.perf_counter()}
    timing = {}

    def lap(name):
        now_ = time.perf_counter()
        timing[name] = timing.get(name, 0.0) + now_ - clock.get("last", clock["start"])
        clock["last"] = now_

    day = roll_day(load_day(today), today, cfg["collect"]["daily_min_isk"])
    if hasattr(esi, "healthy") and not esi.healthy():
        skip_run(now, "ESI (CCP's API) is not answering; this run was skipped and the previous checklist kept.")
        return
    tops, books, prints, intervals, health = collect(cfg, esi, now, day)
    lap("market data")
    if not tops:
        skip_run(now, "No market data could be downloaded; this run was skipped and the previous checklist kept.")
        return
    char = None
    secret = os.environ.get("ESI_CLIENT_SECRET")
    if secret and sso.TOKEN_FILE.exists():
        try:
            token, cid = sso.access_token(cfg, secret)
            char = character.report(cfg, esi, token, cid, STATE / "character.json")
        except Exception as e:  # never let the character read break the market run
            health["character"] = {"note": f"SSO read failed: {type(e).__name__}"}
    with open(CACHE / "day.pkl", "wb") as f:
        pickle.dump(day, f)

    frames = market.load_window(today, cfg["strategy"]["window_days"])
    today_frame = day.frame()
    stats = {h: market.build_stats(h, frames, today_frame) for h in tops}
    start_w = logons.start_profile(cfg, now)

    types = Types()
    names, vols = types.names, types.vols
    if char is not None and "jita" in tops and cfg.get("structure", {}).get("enabled", True):
        try:  # open questions 3 and 9: the Perimeter Keepstar's market vs Jita 4-4
            structure.report(cfg, esi, token, cid, tops["jita"], STATE / "structure.json",
                             names if isinstance(names, dict) else None)
        except Exception as e:
            health["structure"] = {"note": f"structure market read failed: {type(e).__name__}"}
    levels = (market.PriceLevels(esi, {h: HUBS[h]["region"] for h in HUBS}, cfg["sim"].get("history_days", 14),
                                    reach_days=cfg["sim"].get("reach_days"))
              if cfg["sim"].get("history_gate", True) else None)
    shared = {"levels": levels, "esi": esi, "now": now, "tops": tops, "books": books, "prints": prints, "intervals": intervals,
              "stats": stats, "start_w": start_w, "names": names, "vols": vols, "types": types}
    lap("stats and character")
    variants = {}
    for v in cfg.get("variants", []):
        vcfg = merge(cfg, {k: val for k, val in v.items() if k not in ("name", "note")})
        try:
            r = run_portfolio(vcfg, STATE / "variants" / v["name"], shared)
        except Exception as e:  # one broken experiment must not stop the main portfolio (11-13: 20 h outage)
            import traceback
            traceback.print_exc()
            health[f"variant:{v['name']}"] = {"note": f"experiment failed: {type(e).__name__}: {e}"[:120]}
            continue
        day.keep |= held_types(r["pf"])
        variants[v["name"]] = {"nw": r["val"]["nw_book"], "realized": r["pf"]["pnl"]["realized"], "note": v["note"],
                               "start": r["pf"]["start_isk"], "kind": v.get("kind", "regular"),
                               "liquid": r["val"]["nw_liquid"]}
    lap("experiments")
    r = run_portfolio(cfg, STATE, shared)
    pf, val, plan = r["pf"], r["val"], r["plan"]
    day.keep |= held_types(pf)
    with open(CACHE / "day.pkl", "wb") as f:  # again, with the held types to keep at the next flush
        pickle.dump(day, f)
    lap("main portfolio")
    corner = corners.scan_all(cfg, Fees(cfg), books, stats, tops, val["nw_book"], today)
    lookup(esi, types, corner.type_id.head(15) if len(corner) else [], [])
    types.save()
    lap("cornering scan")

    hub = cfg["strategy"]["hub"]
    hours = float(stats[hub].hours.max()) if hub in stats and len(stats[hub]) else 0.0
    warm = None
    if hours < cfg["strategy"]["warmup_hours"]:
        warm = f"Warming up: {hours:.0f} of {cfg['strategy']['warmup_hours']} hours of market data collected."
    timing["total"] = time.perf_counter() - clock["start"]
    timing["ESI calls"] = esi.calls
    timing["ESI back-off"] = getattr(esi, "waited", 0.0)
    alert_list = alerts.compute(cfg, pf, val, plan, health, char, now, names)
    save_json(STATE / "alerts.json", alert_list)
    (ROOT / "INSTRUCTIONS.md").write_text(render.instructions(cfg, plan, names, val, warm))
    summary = render.summary(cfg, pf, val, health, r["sessions"], names,
                             {h: add_density(df, cfg, val["nw_book"]) for h, df in r["station"].items()},
                             {h: add_density(df, cfg, val["nw_book"]) for h, df in r["imports_by_hub"].items()},
                             now, stats, plan, variants, corner, char, alert_list, timing)
    (STATE / "summary.md").write_text(summary)
    week = dt.date.fromtimestamp(now).isocalendar()
    week = f"{week[0]}-W{week[1]:02d}"
    if pf.get("report_week") and pf["report_week"] != week:
        (ROOT / "reports" / f"{pf['report_week']}.md").write_text(summary)
    pf["report_week"] = week
    save_json(STATE / "portfolio.json", pf)
    print(summary)


def load_overrides(now):
    """Avoid / exit lists the analysis sessions maintain in state/overrides.json (no code changes needed)."""
    today = dt.datetime.fromtimestamp(now, dt.timezone.utc).date().isoformat()
    o = load_json(STATE / "overrides.json", {})
    live = [e for e in o.get("avoid", []) if e.get("until", "9999") >= today]
    ex = [e for e in o.get("exit", []) if e.get("until", "9999") >= today]
    # move entries may carry "then" (12-18: moved stock sat listed at break-even far above the target hub's
    # market): once the stock is in e["to"] it exits in that mode. "min_frac" caps the loss: never below cost x frac.
    exits = {int(e["type_id"]): e.get("mode", "fast") for e in ex if e.get("mode") != "move"}
    exits.update({int(e["type_id"]): e["then"] for e in ex if e.get("mode") == "move" and e.get("then")})
    return ({int(e["type_id"]) for e in live}, exits,
            {int(e["type_id"]): e["to"] for e in ex if e.get("mode") == "move"},  # move: ship stock to e["to"]
            {int(e["type_id"]): float(e["min_frac"]) for e in ex if e.get("min_frac")})


def skip_run(now, why):
    """Keep the last good checklist and summary; just flag the outage."""
    prev = [a for a in load_json(STATE / "alerts.json", []) if a["key"] != "esi_down"]
    since = next((a["since"] for a in load_json(STATE / "alerts.json", []) if a["key"] == "esi_down"), now)
    save_json(STATE / "alerts.json", [{"key": "esi_down", "severity": "high", "text": why, "since": since}] + prev)
    path = STATE / "summary.md"
    if path.exists():
        lines = [ln for ln in path.read_text().splitlines() if not ln.startswith("> ⚠ Skipped run")]
        stamp = dt.datetime.fromtimestamp(now, dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
        lines.insert(1, f"> ⚠ Skipped run {stamp}: {why}")
        path.write_text("\n".join(lines) + "\n")
    print(why)


def merge(base, over):
    out = dict(base)
    for k, v in over.items():
        out[k] = merge(base.get(k, {}), v) if isinstance(v, dict) else v
    return out


def held_types(pf):
    """type_ids a portfolio holds or has orders on (kept in the daily files so rival activity is visible, 12-23)."""
    ids = {int(t) for inv in pf.get("inventory", {}).values() for t in inv}
    return ids | {int(o["type_id"]) for o in pf.get("orders", [])}


def run_portfolio(cfg, sdir, sh):
    """Advance one paper portfolio (fills, a due session, a new plan) and save it under sdir."""
    sdir.mkdir(parents=True, exist_ok=True)
    now, tops, books, stats, names, vols = sh["now"], sh["tops"], sh["books"], sh["stats"], sh["names"], sh["vols"]
    fees = Fees(cfg)
    pf = load_json(sdir / "portfolio.json", None) or new_portfolio(cfg, now)
    ledger = []
    sim = Sim(cfg, pf, fees, np.random.default_rng(int(now)), ledger)
    sim.arrivals(now)
    fresh = {h: tops[h] for h in sh["intervals"] if h in tops}
    tot = [(int(now), sdir.name if sdir != STATE else "main", *r)
           for r in top_check(pf["orders"], fresh, stats, now)]
    if tot:
        append_csv(STATE / "time_on_top.csv", TOT_COLS, tot)
    for h, (t0, t1) in sh["intervals"].items():
        sim.apply_fills(h, sh["prints"][h], stats[h], t0, t1, sh.get("levels"))
        sim.seed_fills(h, tops[h], t0, t1)

    hub = cfg["strategy"]["hub"]
    sched = logons.ensure(cfg, load_json(sdir / "logons.json", []), now)
    sessions = load_json(sdir / "sessions.json", [])
    due = logons.due(sched, now)
    if due and pf["location"] in tops:
        e = due[-1]
        plan_prev = load_json(sdir / "plan.json", {"steps": []})
        loc0 = pf["location"]
        done, used = sim.execute(plan_prev, tops, books, vols, now, cfg["sim"]["session_seconds"] * e["frac"])
        for x in due:
            x["done"] = True
        sessions.append({"t": e["t"], "local": e["local"], "frac": e["frac"], "planned": len(plan_prev["steps"]),
                         "done": done, "secs": used, "run_t": now, "merged": len(due), "from": loc0,
                         "to": pf["location"]})

    val = sim.valuation(tops)
    spec = load_json(STATE / "spec.json", [])
    spec_types = {int(e["type_id"]) for e in spec if e.get("active", True)}
    avoid, exits, moves, exit_floor = load_overrides(now)
    types = sh["types"]
    station = {h: candidates(cfg, fees, stats[h], tops[h], sh["start_w"], spec_types) for h in tops}
    pool = {int(i) for df in station.values() for i in df.index[:300]}
    rough_imports = {}
    if hub in tops:
        for h in tops:
            if h == hub or h not in cfg["routes"]:
                continue
            rough_imports[h] = import_candidates(cfg, fees, tops[hub], stats[h], tops[h], vols, cfg["routes"][h],
                                                 sh["start_w"], spec_types)
            pool |= {int(i) for i in rough_imports[h].index[:150]}
    lookup(sh["esi"], types, [], pool)
    # cosmetics (SKINs, clothing) are too thin and unpredictable to stock
    banned = {ty for ty in pool if types.category(ty) in cfg["strategy"]["exclude_categories"]}
    skip = spec_types | banned | avoid | set(exits) | set(moves)
    station = {h: candidates(cfg, fees, stats[h], tops[h], sh["start_w"], skip) for h in tops}
    if not cfg["strategy"].get("station_enabled", True):
        station = {h: pd.DataFrame() for h in tops}
    imports_by_hub = {h: import_candidates(cfg, fees, tops[hub], stats[h], tops[h], vols, cfg["routes"][h],
                                           sh["start_w"], skip) for h in rough_imports}
    st_cfg = cfg["strategy"]
    lv, mr, tn = sh.get("levels"), st_cfg.get("pick_min_reach", 0.0), st_cfg.get("pick_reach_top", 40)
    ma, mx = st_cfg.get("pick_min_history_days", 0), st_cfg.get("pick_max_spike", 0.0)
    mn = st_cfg.get("pick_min_spike", 0.0)
    if lv is not None and mr > 0:
        station = {h: apply_reach(df, lv, h, now, mr, tn, buy_col="bid_t", min_age_days=ma, max_spike=mx, min_spike=mn) for h, df in station.items()}
        imports_by_hub = {h: apply_reach(df, lv, h, now, mr, tn, sell_col="sell", min_age_days=ma, max_spike=mx, min_spike=mn)
                          for h, df in imports_by_hub.items()}
    if sdir == STATE:  # history for the "which import hub?" question (summary history gets squashed)
        append_csv(STATE / "hubs.csv", ["t", "hub", "station_items", "station_profit_day", "import_items",
                                        "import_profit_day"], hub_rows(now, station, imports_by_hub))
    pf["import_hub"] = choose_import_hub(cfg, imports_by_hub, pf.get("import_hub"))
    st = cfg["strategy"]
    import_hubs = [h for h in (st.get("import_hubs") or ([pf["import_hub"]] if pf["import_hub"] else []))
                   if h in imports_by_hub]
    imports = {h: imports_by_hub[h] for h in import_hubs}
    exports = {}
    for h in import_hubs:
        if st.get("seeding_enabled"):
            seeds = seed_candidates(cfg, fees, tops[hub], stats[h], tops[h], vols, cfg["routes"][h], sh["start_w"], skip)
            imports[h] = pd.concat([imports[h].assign(tag="import"), seeds]).sort_values("profit_day", ascending=False)
        if st.get("exports_enabled"):
            rough = import_candidates(cfg, fees, tops[h], stats[hub], tops[hub], vols, cfg["routes"][h],
                                      sh["start_w"], skip)
            lookup(sh["esi"], types, [], rough.index[:150])
            exports[h] = import_candidates(cfg, fees, tops[h], stats[hub], tops[hub], vols, cfg["routes"][h],
                                           sh["start_w"], skip)
            if lv is not None and mr > 0:
                exports[h] = apply_reach(exports[h], lv, hub, now, mr, tn, sell_col="sell")

    need = {int(k.split(":")[1]) for k in pf["per_type"]} | spec_types
    need |= {int(o["type_id"]) for o in pf["orders"]}
    for h in pf["inventory"].values():
        need |= {int(k) for k in h}
    for df in list(station.values()) + list(imports_by_hub.values()):
        need |= {int(i) for i in df.index[:60]}
    lookup(sh["esi"], types, need, [])

    plan = Planner({"cfg": cfg, "fees": fees, "sim": sim, "t": now, "nw": val["nw_book"], "names": names,
                    "tops": tops, "stats": stats, "books": books, "vols": vols, "start_w": sh["start_w"],
                    "station": station, "imports": imports, "import_hub": pf["import_hub"],
                    "import_hubs": import_hubs, "exports": exports,
                    "spec": spec, "exits": exits, "avoid": avoid, "moves": moves,
                     "exit_floor": exit_floor}).plan()
    pf["last_t"] = now
    save_json(sdir / "portfolio.json", pf)
    save_json(sdir / "plan.json", plan)
    save_json(sdir / "logons.json", sched)
    save_json(sdir / "sessions.json", sessions)
    append_csv(sdir / "ledger.csv", LEDGER_COLS, [(int(r[0]), *r[1:]) for r in ledger])
    append_csv(sdir / "metrics.csv", ["t", "cash", "escrow", "stock_cost", "transit", "nw_book", "nw_liquid",
                                      "realized", "orders", "esi_calls"],
               [(int(now), *(round(val[k]) for k in ("cash", "escrow", "stock_cost", "transit", "nw_book",
                                                     "nw_liquid")),
                 round(pf["pnl"]["realized"]), len(pf["orders"]), sh["esi"].calls)])
    return {"pf": pf, "val": val, "plan": plan, "sessions": sessions, "station": station,
            "imports_by_hub": imports_by_hub}


if __name__ == "__main__":
    main()
