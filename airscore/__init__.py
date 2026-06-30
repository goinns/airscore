"""airscore — airdrop eligibility scorer."""
from .score import ScoreCard, WalletActivity, score_wallet

__version__ = "0.1.0"
__all__ = ["score_wallet", "WalletActivity", "ScoreCard"]
