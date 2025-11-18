from pydantic import BaseModel, Field, ConfigDict
from typing import List, Optional

# ---- Pydantic Schemas for Data Transfer (Structured Output) ----

# Destination Research

class DestinationResearch(BaseModel):
    """Structured data containing key research points for the destination."""
    model_config = ConfigDict(extra="forbid")

    must_see_sights: List[str] = Field(description="List of 5-7 top attributions/sights.")
    local_cuisine_to_try: List[str] = Field(description="3-5 must-try local dishes or food items.")
    cultural_notes: str = Field(description="A brief paragraph on key cultural tips or local etiquette")

# Travel Logistics

class TravelLogistics(BaseModel):
    """Structured data containing concrete logistics options."""
    model_config = ConfigDict(extra="forbid")

    flights_info: str = Field(description="Summary of flight options found (e.g., 'Return tickets approx $500 - $650 per person').")
    accommodation_recommendation: str = Field(description="A brief description of a recommended budget-appropriate hotel/area.")
    local_transport_tips: str = Field(description="Best way to travel locally (e.g., Metro, Bus, Ride-share).")

# Travel Plan Input

class TravelPlanInput(BaseModel):  
    """Input structure for the entire travel planning process."""
    destination: str
    start_date: str
    budget_per_day_usd: int
    user_interests: str

# Final Itinerary

class FinalItinerary(BaseModel):
    """The final, polished output structure."""
    title: str = Field(description="A creative title for the itinerary.")
    itinerary_summary: str = Field(description="A brief, exciting summary of the trip.")
    daily_plan: List[str] = Field(description="A list of day-by-day plans, e.g., ['Day 1: Arrive and Explore Old Town...', 'Day 2: Museum Hopping...']")
    logistics_summary:str = Field(description="A compilation of flight, hotel, and transport logistics.")

# --- Mock Tool Definitions (Replace with real tools in a production environment) ---

# Since we can't use real-time flight/hotel booking tools here, we use mocks.


def search_flights(destination: str, dates: str, budget: int) -> str:
    """Uses a flight search tool to find and summarize flight options."""
    print(f"✈️ MOCK TOOL: Searching flights for {destination} on {dates} within a budget of ${budget}...")
    return f"Mock Flight Results: Direct round-trip to {destination} is estimated to be $550 - &750. Booking early is recommended."

# Find Hotel Options

def find_hotel_options(destination: str, dates: str, budget: int) -> str: 
    """Uses a hotel search tool to find and recommend accommodations."""
    print(f"🏨 MOCK TOOL: Finding hotels for {destination} on {dates} with budget ${budget}...")
    return f"Mock Hotel Results: A highly-rated 3-star hotel in the city centre of {destination} can be booked for approx ${budget-50} per night. Search for 'Central Bliss Hotel'."

# List of available tools

BUILT_IN_TOOLS = [search_flights, find_hotel_options]

    
