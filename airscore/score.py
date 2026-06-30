"""airscore — score a wallet's airdrop eligibility from on-chain activity.

Heuristic, explainable scoring. Feed it an activity snapshot, get back a
0-100 eligibility score plus a tier and the reasons behind it.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Literal

Tier = Literal["DUST", "CASUAL", "ACTIVE", "POWER"]


@dataclass
class WalletActivity:
    tx_count: int
    unique_contracts: int
    age_days: int
    bridged_usd: float
    distinct_active_months: int
    has_ens: bool = False


@dataclass
class ScoreCard:
    score: int
    tier: Tier
    reasons: list[str] = field(default_factory=list)


def _bounded(v: int) -> int:
    return max(0, min(100, v))


def score_wallet(a: WalletActivity) -> ScoreCard:
    """Weighted heuristic. Each signal contributes capped points."""
    score = 0
    reasons: list[str] = []

    # transaction volume (max 25)
    tx_pts = min(a.tx_count // 4, 25)
    if tx_pts:
        score += tx_pts
        reasons.append(f"+{tx_pts} for {a.tx_count} txs")

    # protocol diversity (max 25)
    div_pts = min(a.unique_contracts * 2, 25)
    if div_pts:
        score += div_pts
        reasons.append(f"+{div_pts} for {a.unique_contracts} unique contracts")

    # account age (max 20)
    age_pts = min(a.age_days // 18, 20)
    if age_pts:
        score += age_pts
        reasons.append(f"+{age_pts} for {a.age_days}d account age")

    # bridged capital (max 15)
    bridge_pts = min(int(a.bridged_usd // 200), 15)
    if bridge_pts:
        score += bridge_pts
        reasons.append(f"+{bridge_pts} for ${a.bridged_usd:,.0f} bridged")

    # consistency (max 10)
    consist_pts = min(a.distinct_active_months * 2, 10)
    if consist_pts:
        score += consist_pts
        reasons.append(f"+{consist_pts} for {a.distinct_active_months} active months")

    # ens bonus (max 5)
    if a.has_ens:
        score += 5
        reasons.append("+5 for ENS name")

    score = _bounded(score)
    if score < 20:
        tier: Tier = "DUST"
    elif score < 45:
        tier = "CASUAL"
    elif score < 75:
        tier = "ACTIVE"
    else:
        tier = "POWER"
    return ScoreCard(score=score, tier=tier, reasons=reasons)
