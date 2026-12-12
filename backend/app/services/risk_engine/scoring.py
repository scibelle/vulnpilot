def calculate_risk(
    cvss_score: float | None,
    epss_score: float | None,
    in_kev: bool,
    internet_exposed: bool,
    business_criticality: int,
) -> float:
    """Transparent 0-100 contextual score; weights are project assumptions."""
    cvss = (cvss_score or 0.0) * 10
    epss = (epss_score or 0.0) * 100
    kev = 100 if in_kev else 0
    exposure = 100 if internet_exposed else 25
    business = max(0, min(100, business_criticality))

    score = (
        0.20 * cvss
        + 0.20 * epss
        + 0.25 * kev
        + 0.15 * exposure
        + 0.20 * business
    )
    return round(min(100.0, max(0.0, score)), 2)

def risk_level(score: float) -> str:
    if score >= 80:
        return "critical"
    if score >= 60:
        return "high"
    if score >= 35:
        return "medium"
    return "low"
