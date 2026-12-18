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

Budget math (pinned in tests): total deadline 170s leaves 10s of the
180s cap for rendering/writing. A segment may start only if the
remaining budget covers its tier reserve; its timeout is capped at
remaining - reserve(lower tiers) so later core work is never starved
by an optional fetch. Worst case therefore bounded by deadline +
one in-flight capped request already accounted in the cap.
"""
from __future__ import annotations
import threading
import time

TOTAL_BUDGET_S = 170.0
RENDER_RESERVE_S = 10.0
# Seconds kept in reserve for higher-priority work when a tier starts.
TIER_RESERVE_S = {0: 0.0, 1: 25.0, 2: 60.0}
MIN_SEGMENT_S = 3.0

_lock = threading.Lock()
_deadline: float | None = None
_degraded: list[str] = []


def start(total_s: float = TOTAL_BUDGET_S) -> None:
    global _deadline
    with _lock:
        _deadline = time.monotonic() + total_s
        _degraded.clear()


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
