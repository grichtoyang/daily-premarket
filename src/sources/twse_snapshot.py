"""TWSE evening snapshot seed (twse-proxy V2.0, user-approved 2026-12-25).

The Worker collects margin / TAIEX OHLC / SBL at 23:45 Taipei on the
trading day itself (after SBL publication) into KV.  Morning pipeline
reads it ONLY to fill missing cells; strict bundle date == T0 and each
dataset date == T0, otherwise the seed is rejected whole-dataset.
Undeployed Worker / missing bundle -> {} (honest missing upstream).
"""
from __future__ import annotations
import requests
from src.utils import HEADERS
from src import budget as _budget

BASE = "https://twse-proxy.grichtoyang.workers.dev"
_cache: dict[str, dict] = {}


def _num(v):
    try:
        return float(str(v).replace(",", "").strip())
    except (TypeError, ValueError):
        return None


def _dated(data: dict, key: str, t0: str) -> dict:
    ds = data.get(key)
    if not isinstance(ds, dict) or ds.get("date") != t0:
        return {}
    return ds


def seed(t0: str, timeout: int = 10) -> dict:
    """Return validated seed datasets for T0 (memoized, incl. negative)."""
    if t0 in _cache:
        return _cache[t0]
    out: dict = {}
    try:
        r = requests.get(f"{BASE}/snapshots/bundle", params={"date": t0},
                         headers={**HEADERS, "accept": "application/json"},
                         timeout=_budget.require(timeout, tier=0,
                                                 label="twse_snapshot"))
        r.raise_for_status()
        bundle = r.json()
    except Exception as e:  # noqa: BLE001 - undeployed/missing is honest {}
        print(f"[WARN] twse snapshot unavailable {t0}: {e}")
        _cache[t0] = out
        return out
    if not isinstance(bundle, dict) or bundle.get("date") != t0:
        print(f"[WARN] twse snapshot date mismatch requested={t0} "
              f"actual={(bundle or {}).get('date')}")
        _cache[t0] = out
        return out
    data = bundle.get("data") or {}
    idx = _dated(data, "index_ohlc", t0)
    if idx:
        out["index_ohlc"] = {k: _num(idx.get(k)) for k in
                             ("open", "high", "low", "close", "change", "pct")}
    mg = _dated(data, "margin", t0)
    if mg:
        out["margin"] = {}
        for market in ("listed", "otc"):
            row = mg.get(market) or {}
            out["margin"][market] = {
                k: _num(row.get(k)) for k in
                ("fin_yi", "fin_chg_yi", "short_bal", "short_chg")}
    sbl = _dated(data, "sbl", t0)
    if sbl:
        out["sbl"] = {k: _num(sbl.get(k)) for k in
                      ("bal_shares", "listed_sale_bal_shares",
                       "listed_sale_chg_shares", "otc_sale_bal_shares",
                       "otc_sale_chg_shares")}
    if out:
        print(f"[INFO] twse snapshot seed {t0}: {sorted(out)}")
    _cache[t0] = out
    return out
