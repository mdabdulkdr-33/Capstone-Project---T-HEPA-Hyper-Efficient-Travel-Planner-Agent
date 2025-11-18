import google.generativeai as genai
from google.generativeai import GenerativeModel
from .base_agent import DestinationResearch

def get_research_agent(Client) -> GenerativeModel:
    """The Research Agent is responsible for gathering general information about the destination"""
    print(" 🧠 Initializing Research Agent...")

    research_agent = GenerativeModel(
        display_name="Research Agent",
        model_name="gemini-2.5-pro", 
        system_instruction="You are an export travel researcher. Your task is to gather the most compelling and essential information for a given destination and format is strictly as a DestinationResearch object. Do not include logistics (flights, hotels) or daily plans.",
                                          
                                          
response_model=DestinationResearch, 
        tools=[],
    )
    return research_agent