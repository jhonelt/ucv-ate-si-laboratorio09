from travel_assistant.tools.budget_tools import estimate_trip_budget


def test_estimate_trip_budget():
    result = estimate_trip_budget("Lima", 5, 100)

    assert result["destination"] == "Lima"
    assert result["days"] == 5
    assert result["estimated_total_usd"] == 500