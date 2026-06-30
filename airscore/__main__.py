"""CLI:  python -m airscore  (runs fixtures)  or  --json '<activity>'"""
from __future__ import annotations

import argparse
import json
import sys

from .score import WalletActivity, score_wallet

ICON = {"DUST": "🌫️", "CASUAL": "🌱", "ACTIVE": "⚡", "POWER": "🔥"}


def _render(label: str, a: WalletActivity) -> None:
    card = score_wallet(a)
    print(f"{ICON[card.tier]} {label}  [{card.tier} {card.score}/100]")
    for r in card.reasons:
        print(f"     {r}")


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="airscore", description="airdrop eligibility scorer")
    p.add_argument("--json", help="score a single wallet from a JSON activity blob")
    args = p.parse_args(argv)

    if args.json:
        data = json.loads(args.json)
        card = score_wallet(WalletActivity(**data))
        print(json.dumps({"score": card.score, "tier": card.tier,
                          "reasons": card.reasons}))
        return 0

    # default: demo fixtures
    _render("0xfarmer", WalletActivity(tx_count=320, unique_contracts=18, age_days=540,
            bridged_usd=4200, distinct_active_months=9, has_ens=True))
    _render("0xtourist", WalletActivity(tx_count=6, unique_contracts=2, age_days=40,
            bridged_usd=120, distinct_active_months=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
