# 🪂 airscore

Score any wallet's airdrop eligibility from its on-chain footprint. Explainable
heuristics — every point is justified, no black box. Stdlib-only.

```python
from airscore import WalletActivity, score_wallet

card = score_wallet(WalletActivity(
    tx_count=320, unique_contracts=18, age_days=540,
    bridged_usd=4200, distinct_active_months=9, has_ens=True,
))
print(card.tier, card.score)   # POWER 100
for r in card.reasons:
    print(r)
```

## What it measures

| Signal | Max pts | Rationale |
|---|---|---|
| tx volume | 25 | raw activity |
| unique contracts | 25 | protocol diversity (anti-sybil favorite) |
| account age | 20 | not a freshly-spun wallet |
| bridged capital | 15 | real skin in the game |
| active months | 10 | consistency over time |
| ENS | 5 | identity signal |

Tiers: `DUST` < 20, `CASUAL` < 45, `ACTIVE` < 75, `POWER` ≥ 75.

## CLI

```bash
python -m airscore                       # demo fixtures
python -m airscore --json '{"tx_count":50,"unique_contracts":8,"age_days":300,"bridged_usd":900,"distinct_active_months":4}'
```

```
🔥 0xfarmer  [POWER 100/100]
     +25 for 320 txs
     +25 for 18 unique contracts
     ...
🌱 0xtourist  [CASUAL 21/100]
```

## Test

```bash
python -m pytest -q
```

## Disclaimer

Heuristic only. Real airdrop criteria are secret and vary per project. This
estimates *relative* wallet quality, not a guaranteed allocation.

## License

MIT
