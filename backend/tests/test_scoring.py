from app.services.risk_engine.scoring import calculate_risk, risk_level

def test_kev_exposed_critical_asset_scores_high():
    score = calculate_risk(9.8, 0.95, True, True, 100)
    assert score >= 80
    assert risk_level(score) == "critical"

def test_missing_intelligence_is_handled():
    score = calculate_risk(None, None, False, False, 20)
    assert 0 <= score <= 100
