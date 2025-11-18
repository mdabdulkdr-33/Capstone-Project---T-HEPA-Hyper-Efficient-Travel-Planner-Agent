import google.generativeai as genai
from google.generativeai import GenerativeModel
from .base_agent import FinalItinerary, DestinationResearch, TravelLogistics, TravelPlanInput

def get_compiler_agent(Client) -> GenerativeModel:
    """The Itinerary Compiler Agent is the LLM-powered creative engine.
    It synthesizes the structured output from the other agents into the final, polished itinerary."""

    print("🧠 Initializing Itinerary Compiler Agent...")

    compiler_agent = GenerativeModel(
        display_name="Itinerary Compiler Agent",
        model_name="gemini-2.5-pro",
        system_instruction=(
            "You are a professional travel writer and itinerary creator."
            "Your task is to take the raw, structured data from the Research Agent and the Logistics Agent"
            "and creatively synthesize them with the original user constraints into a polished",
            "day-by-day travel plan. Be engaging and highly personalized."
            "The final output must strictly be a FinalItinerary object."
        ),
        response_model=FinalItinerary,
        tools=[],
    )
    return compiler_agent