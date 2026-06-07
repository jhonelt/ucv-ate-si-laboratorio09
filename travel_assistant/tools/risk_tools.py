def assess_basic_travel_risks(destination: str, season: str) -> dict:
    risk_level = "low"

    if season.lower() in ["winter", "rainy"]:
        risk_level = "medium"

    return {
        "destination": destination,
        "season": season,
        "risk_level": risk_level,
    }