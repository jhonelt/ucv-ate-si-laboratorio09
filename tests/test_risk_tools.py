from travel_assistant.tools.risk_tools import assess_basic_travel_risks


def test_assess_basic_travel_risks():
    result = assess_basic_travel_risks("Cusco", "winter")

    assert result["destination"] == "Cusco"
    assert result["risk_level"] == "medium"