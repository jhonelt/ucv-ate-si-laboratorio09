from google.adk.agents import Agent

from travel_assistant.agents.budget import budget_agent
from travel_assistant.agents.itinerary import itinerary_agent
from travel_assistant.agents.risk import risk_reviewer_agent
from travel_assistant.agents.web_search import web_search_agent

travel_coordinator_agent = Agent(
    name="travel_coordinator_agent",
    model="gemini-2.0-flash",
    description="Coordinates a team of travel agents.",
    instruction="""
You are the coordinator of a travel planning multiagent system.

Your job is to receive the user's travel request and coordinate the specialized agents.

Use the agents as follows:

- Use web_search_agent when the answer requires updated information.
- Use itinerary_agent to create day-by-day plans.
- Use budget_agent to estimate budget.
- Use risk_reviewer_agent to check travel risks.

Answer in Spanish.
Be clear and structured.
Do not invent exact prices.
Tell the user to verify official information before booking.
""",
    sub_agents=[
        web_search_agent,
        itinerary_agent,
        budget_agent,
        risk_reviewer_agent,
    ],
)