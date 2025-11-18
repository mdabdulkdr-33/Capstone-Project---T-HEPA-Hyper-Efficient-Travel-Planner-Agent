import google.generativeai as genai
from google.generativeai import GenerativeModel
from .base_agent import TravelLogistics, BUILT_IN_TOOLS, TravelPlanInput

def get_logistics_agent(Client) -> GenerativeModel:
    """The Logistics Agent is responsible for finding concrete, budget-appropriate options using built-in tools. It runs in parallel with the Research Agent."""

    print(" 🧠 Initializing Logistics Agent...")

    # We must explicitly define the tool definitions for the agent

    logistics_agent = GenerativeModel(
        display_name="Logistics Agent",
        model_name="gemini-2.5-pro",
        system_instruction=("You are a logistics and booking specialist. Use the provided tools (search_flights, find_hotel_options)"
                            "to find concrete, budget-appropriate information based on the user's travel plan input. "
                            "You must summarize the tool outputs and provide your final response STRICTLY as a TravelLogistics object."
                            ),
                            response_model=TravelLogistics,
                            tools=BUILT_IN_TOOLS,
    )
    return logistics_agent
