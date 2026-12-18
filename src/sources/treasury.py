"""美國國債殖利率：Treasury FiscalData API (主) → Treasury XML / Yahoo (備援)。

- 主：FiscalData 候選端點 (波動大，失敗即備援，不中斷)
- 備援：Treasury yield.xml 支援 2Y／20Y；Yahoo ^TNX (10Y)、^TYX (30Y)
- 日變化單位：百分點
"""
from __future__ import annotations
from src import budget as _budget
from datetime import datetime, timezone
from time import perf_counter
from src.sources.us_market import quote


def _retrieved_at() -> str:
    """Return the UTC timestamp when the upstream response was received."""
    return datetime.now(timezone.utc).isoformat(timespec="seconds")

CANDIDATES = [
    "https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v2/accounting/od/daily_treasury_yield_curve?sort=-record_date&page[size]=3",
    "https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/od/daily_treasury_yield_curve?sort=-record_date&page[size]=3",
]
YIELD_XML = "https://home.treasury.gov/sites/default/files/interest-rates/yield.xml"


def _treasury() -> dict | None:
    import requests
    from src.utils import HEADERS
    for url in CANDIDATES:
        candidate_started = perf_counter()
        candidate_status = "error"
        candidate = "v2" if "/v2/" in url else "v1"
        try:
            r = requests.get(url, headers={**HEADERS, "Accept": "application/json"}, timeout=_budget.require(20, tier=0, label='treasury', domain=_budget.MARKET_QUOTES_DOMAIN))
            if r.status_code != 200:
                candidate_status = f"http_{r.status_code}"
                continue
            retrieved_at = _retrieved_at()
            rows = r.json().get("data") or []
            if len(rows) < 1:
                candidate_status = "empty"
                continue
            last, prev = rows[0], rows[1] if len(rows) > 1 else rows[0]
            def y(row, *keys):
                for k in keys:
                    for kk in (k, k.replace(" ", "_"), k.lower()):
                        if row.get(kk) not in (None, ""):
                            try:
                                return float(row[kk])
                            except (ValueError, TypeError):
                                pass
                return None
            out = {}
            for label, keys in (
                ("2Y", ("2 Yr", "2yr", "bc_2year")),
                ("10Y", ("10 Yr", "10yr", "bc_10year")),
                ("20Y", ("20 Yr", "20yr", "bc_20year")),
                ("30Y", ("30 Yr", "30yr", "bc_30year")),
            ):
                v, p = y(last, *keys), y(prev, *keys)
                out[label] = {"yield": v, "chg": (v - p) if v is not None and p is not None else None,
                              "date": last.get("record_date"), "retrieved_at": retrieved_at,
                              "source": "U.S. Treasury FiscalData API", "ok": v is not None}
            if any(v["ok"] for v in out.values()):
                candidate_status = "ok"
                return out
            candidate_status = "no_valid_yields"
        except Exception as e:  # noqa: BLE001
            candidate_status = "error"
            print(f"[WARN] treasury {url[:60]} failed: {e}")
            continue
        finally:
            print(f"[TIMING] treasury_fiscaldata_candidate={candidate} status={candidate_status} "
                  f"elapsed={perf_counter() - candidate_started:.2f}s")
    return None


def _xml_yields(fields: dict[str, str]) -> dict[str, dict]:
    """Fetch Treasury yield.xml once and extract all requested BC_* tenors."""
    import re
    import requests
    from src.utils import HEADERS

    started = perf_counter()
    unavailable = {
        label: {"yield": None, "chg": None, "date": None, "retrieved_at": None,
                "source": "unavailable", "ok": False}
        for label in fields
    }
    try:
        r = requests.get(YIELD_XML, headers={**HEADERS, "Accept": "application/xml"}, timeout=_budget.require(30, tier=0, label='treasury_yield_xml', domain=_budget.MARKET_QUOTES_DOMAIN))
        r.raise_for_status()
        retrieved_at = _retrieved_at()
        bodies = re.findall(r"<G_NEW_DATE>(.*?)</G_NEW_DATE>", r.text, re.S)
        results = {}
        for label, field in fields.items():
            rows = []
            for body in bodies:
                date_match = re.search(r"<BID_CURVE_DATE>(.*?)</BID_CURVE_DATE>", body)
                value_match = re.search(rf"<{re.escape(field)}>(.*?)</{re.escape(field)}>", body)
                if date_match and value_match:
                    try:
                        rows.append((date_match.group(1).strip(), float(value_match.group(1).strip())))
                    except ValueError:
                        pass
            if rows:
                latest = rows[-1]
                previous = rows[-2] if len(rows) > 1 else rows[-1]
                results[label] = {
                    "yield": latest[1], "chg": latest[1] - previous[1], "date": latest[0],
                    "retrieved_at": retrieved_at,
                    "source": f"U.S. Treasury yield.xml（{field} 備援）", "ok": True,
                }
            else:
                results[label] = unavailable[label]
        return results
    except Exception as e:  # noqa: BLE001
        print(f"[WARN] treasury xml fetch failed: {e}")
        return unavailable
    finally:
        print(f"[TIMING] treasury_stage=xml_fetch elapsed={perf_counter() - started:.2f}s")


def get_yields() -> dict:
    """Return each tenor independently; use a field-specific fallback for missing tenors."""
    total_started = perf_counter()
    out = {}
    try:
        stage_started = perf_counter()
        try:
            out = _treasury() or {}
        finally:
            _available = [((out.get(k) or {}).get("yield") is not None) for k in ("2Y", "10Y", "20Y", "30Y")]
            status = "ok" if all(_available) else ("partial" if any(_available) else "fallback")
            print(f"[TIMING] treasury_stage=fiscaldata status={status} elapsed={perf_counter() - stage_started:.2f}s")

        fallbacks = {
            "2Y": ("xml", "BC_2YEAR", None),
            "10Y": ("yahoo", None, "^TNX"),
            "20Y": ("xml", "BC_20YEAR", None),
            "30Y": ("yahoo", None, "^TYX"),
        }
        xml_fields = {
            label: xml_field
            for label, (kind, xml_field, _symbol) in fallbacks.items()
            if kind == "xml" and (out.get(label) or {}).get("yield") is None
        }
        xml_results = _xml_yields(xml_fields) if xml_fields else {}

        for label, (kind, xml_field, symbol) in fallbacks.items():
            current = out.get(label) or {}
            if current.get("yield") is not None:
                continue
            stage_started = perf_counter()
            try:
                if kind == "xml":
                    fallback = xml_results[label]
                else:
                    q = quote(symbol)
                    fallback = {"yield": q.get("price"), "chg": q.get("change"), "date": q.get("date"),
                                "retrieved_at": q.get("retrieved_at"),
                                "source": "Yahoo Finance (備援)", "ok": bool(q.get("ok") and q.get("price") is not None)}
                out[label] = fallback
            finally:
                status = "ok" if (out.get(label) or {}).get("yield") is not None else "unavailable"
                source = f"xml_{xml_field}" if kind == "xml" else f"yahoo_{symbol}"
                print(f"[TIMING] treasury_stage={source} tenor={label} status={status} elapsed={perf_counter() - stage_started:.2f}s")
        return out
    finally:
        print(f"[TIMING] treasury_stage=total elapsed={perf_counter() - total_started:.2f}s")
