from airscore import WalletActivity, score_wallet


def test_power_user_scores_high():
    a = WalletActivity(tx_count=400, unique_contracts=20, age_days=600,
                       bridged_usd=5000, distinct_active_months=12, has_ens=True)
    card = score_wallet(a)
    assert card.tier == "POWER"
    assert card.score >= 75


def test_dust_wallet_scores_low():
    a = WalletActivity(tx_count=2, unique_contracts=1, age_days=5,
                       bridged_usd=0, distinct_active_months=1)
    card = score_wallet(a)
    assert card.tier == "DUST"
    assert card.score < 20


def test_score_never_exceeds_100():
    a = WalletActivity(tx_count=99999, unique_contracts=999, age_days=99999,
                       bridged_usd=1e9, distinct_active_months=999, has_ens=True)
    assert score_wallet(a).score == 100


def test_ens_adds_bonus():
    base = WalletActivity(tx_count=40, unique_contracts=5, age_days=180,
                          bridged_usd=500, distinct_active_months=3, has_ens=False)
    with_ens = WalletActivity(**{**base.__dict__, "has_ens": True})
    assert score_wallet(with_ens).score == score_wallet(base).score + 5


def test_reasons_are_populated():
    a = WalletActivity(tx_count=100, unique_contracts=10, age_days=200,
                       bridged_usd=1000, distinct_active_months=5)
    card = score_wallet(a)
    assert len(card.reasons) >= 4
