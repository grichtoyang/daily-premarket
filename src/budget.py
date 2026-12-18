"""Global time budget for daily-data (stage 3, 2026-12-18).

Root cause of over-cap runs: per-segment retry budgets each looked
reasonable but summed past the user's 3-minute cap under compound
upstream failure (2026-12-18 rerun 4m16s). One shared deadline now
governs every network segment: timeouts shrink as the deadline
approaches, low-priority datasets degrade to honest unavailable
(reason=budget) instead of silently breaching the cap.

Priority tiers (lower = protected longer):
  0 core      spot, TAIFEX bundle/core endpoints, night anchor
  1 important US/Asia quotes, Top10, institutional backups
  2 optional  treasury detail, news bodies, historical fallbacks

Budget math (pinned in tests): the 180s cap is the whole fetch JOB,
not just this process. Measured overhead outside build() was ~41s
(checkout fetch-depth 0, setup, pip, 6 unittest files, commit/push),
so a 170s process deadline still produced a 3m21s job. Accounting now:
  job cap 180 = checkout reserve 10 (before the workflow stamps
  DAILY_DATA_JOB_START_EPOCH) + elapsed setup/pip (measured from that
  stamp; unittests moved to a parallel validate job, checkout is
  depth-1) + process budget + render reserve 10 + commit reserve 10.
Without the stamp (local runs) the process budget defaults to
180-10-10-10 = 150s. A segment may start only if the
remaining budget covers its tier reserve; its timeout is capped at
remaining - reserve(lower tiers) so later core work is never starved
by an optional fetch. Worst case therefore bounded by deadline +
one in-flight capped request already accounted in the cap.
"""
from __future__ import annotations
import os
import threading
import time

JOB_CAP_S = 180.0
RENDER_RESERVE_S = 10.0
COMMIT_RESERVE_S = 10.0
CHECKOUT_RESERVE_S = 10.0
TOTAL_BUDGET_S = JOB_CAP_S - RENDER_RESERVE_S - COMMIT_RESERVE_S - CHECKOUT_RESERVE_S
JOB_START_ENV = "DAILY_DATA_JOB_START_EPOCH"
# Seconds kept in reserve for higher-priority work when a tier starts.
TIER_RESERVE_S = {0: 0.0, 1: 25.0, 2: 60.0}
MIN_SEGMENT_S = 3.0

_lock = threading.Lock()
_deadline: float | None = None
_degraded: list[str] = []


class BudgetDegraded(Exception):
    """Raised by require() when the deadline forbids starting a fetch.

    Callers already treat fetch exceptions as honest unavailable, so
    raising here degrades the dataset instead of leaking a fixed 3s
    timeout past the deadline (the old ``cap(...) or 3`` pattern).
    """


def start(total_s: float | None = None) -> None:
    """Start the deadline, accounting for job overhead already spent.

    With DAILY_DATA_JOB_START_EPOCH set by the workflow right after
    checkout, elapsed setup/pip time is subtracted from the job cap.
    A 20s floor keeps core (tier 0) work possible if overhead ate the
    budget; that floor is the only documented worst-case breach path
    and requires >130s of pre-process overhead.
    """
    global _deadline
    if total_s is None:
        total_s = TOTAL_BUDGET_S
        stamp = os.getenv(JOB_START_ENV)
        if stamp:
            try:
                elapsed = time.time() - float(stamp)
            except ValueError:
                elapsed = None
            if elapsed is not None and elapsed >= 0:
                total_s = min(TOTAL_BUDGET_S, max(20.0,
                    JOB_CAP_S - CHECKOUT_RESERVE_S - elapsed
                    - RENDER_RESERVE_S - COMMIT_RESERVE_S))
    with _lock:
        _deadline = time.monotonic() + total_s
        _degraded.clear()
    print(f"[BUDGET] process budget {total_s:.0f}s "
          f"(job cap {JOB_CAP_S:.0f}s incl. overhead/render/commit reserves)",
          flush=True)


def active() -> bool:
    return _deadline is not None


def reset() -> None:
    global _deadline
    with _lock:
        _deadline = None
        _degraded.clear()


def remaining() -> float | None:
    if _deadline is None:
        return None
    return max(0.0, _deadline - time.monotonic())


def cap(timeout: float, tier: int = 1) -> float | None:
    """Effective timeout for a segment, or None to degrade (skip).

    Without an active budget (unit tests, builder) returns timeout
    unchanged. With a budget, timeout is min(requested, remaining -
    tier reserve); below MIN_SEGMENT_S the segment is degraded.
    """
    rem = remaining()
    if rem is None:
        return timeout
    allowed = rem - TIER_RESERVE_S.get(tier, 25.0)
    if allowed < MIN_SEGMENT_S:
        return None
    return max(MIN_SEGMENT_S, min(float(timeout), allowed))


def degrade(label: str) -> None:
    with _lock:
        if label not in _degraded:
            _degraded.append(label)
    print(f"[BUDGET] degrade {label}: remaining={remaining()}s "
          f"reason=budget", flush=True)


def degraded() -> list[str]:
    with _lock:
        return list(_degraded)


def require(timeout: float, tier: int = 1, label: str = "segment") -> float:
    """Effective timeout, or raise BudgetDegraded to skip the fetch.

    Replacement for ``cap(...) or 3``: past the deadline the dataset
    degrades to honest unavailable instead of starting another request.
    """
    capped = cap(timeout, tier=tier)
    if capped is None:
        degrade(label)
        raise BudgetDegraded(label)
    return capped
