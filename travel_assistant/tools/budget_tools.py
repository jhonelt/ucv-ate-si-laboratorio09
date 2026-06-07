def estimate_trip_budget(destination: str, days: int, daily_budget_usd: float) -> dict:
    total = days * daily_budget_usd

    return {
        "destination": destination,
        "days": days,
        "daily_budget_usd": daily_budget_usd,
        "estimated_total_usd": total,
    }