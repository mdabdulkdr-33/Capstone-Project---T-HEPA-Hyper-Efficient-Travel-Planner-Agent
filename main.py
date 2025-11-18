import os
import asyncio
from google import genai
from google.genai.errors import APIError
from pydantic import ValidationError
from agents.base_agent import (
    DestinationResearch,
    TravelLogistics,
    TravelPlanInput,
    FinalItinerary
)
from agents.research_agent import get_research_agent
from agents.logistics_agent import get_logistics_agent
from agents.compiler_agent import get_compiler_agent

# --- T-HEPA: The Travel Manager Agent (Orchestration) ---

async def run_thepa(user_input: TravelPlanInput):
    """
    The main orchestrator function (Travel Manager Agent).
    It manages the sequential and parallel execution of sub-agents.
    """
    try:

        # 1. Initialization and Setup

        print("--- ✈️ T-HEPA: Hyper-Efficient Travel Planner Agent Initialized ---")

        if not os.getenv("GEMINI_API_KEY"):
            raise ValueError("GEMINI_API_KEY environment variable not set. Please set it up.")
            
        client = genai.Client()
        research_agent = get_research_agent(client)
        logistics_agent = get_logistics_agent(client)
        compiler_agent = get_compiler_agent(client)

        # Convert Pydantic input to a string prompt for the models

        base_prompt = f"""
        Travel Request Details:
        - Destination: {user_input.destination}
        - Dates: {user_input.start_date} to {user_input.end_date}
        - Daily Budget (Approx): ${user_input.budget_per_day_usd} USD
        - Interests: {user_input.user_interests}
        """

        # 2. Parallel Execution (Research Agent & Logistics Agent)

        print("\n--- 🧠 Step 1: Parallel Research & Logistics Started ---")
        
        # We need to run the agent calls concurrently

        research_task = research_agent.generate_content_async(base_prompt)
        logistics_task = logistics_agent.generate_content_async(base_prompt)
        
        # Wait for both to complete

        research_response, logistics_response = await asyncio.gather(research_task, logistics_task)

        # Extract structured data from the responses

        research_data = research_response.response_model
        logistics_data = logistics_response.response_model
        
        # Error handling for structured output

        if not research_data or not isinstance(research_data, DestinationResearch):
             raise APIError("Research Agent failed to return a valid DestinationResearch model.")
        if not logistics_data or not isinstance(logistics_data, TravelLogistics):
             raise APIError("Logistics Agent failed to return a valid TravelLogistics model.")

        print("--- ✅ Step 1 Complete. Data Gathered. ---")
        print(f"Research Data Keys: {list(research_data.model_dump().keys())}")
        print(f"Logistics Data Keys: {list(logistics_data.model_dump().keys())}")

        # 3. Sequential Execution (Itinerary Compiler Agent)

        print("\n--- ✨ Step 2: Itinerary Compilation Started ---")

        # Prepare the final synthesis prompt

        synthesis_prompt = f"""
        Original User Request: {base_prompt}
        
        RESEARCH DATA (Use this for the 'what to do'):
        {research_data.model_dump_json(indent=2)}
        
        LOGISTICS DATA (Use this for the 'how to get there/stay'):
        {logistics_data.model_dump_json(indent=2)}
        
        TASK: Combine all this information into a cohesive, day-by-day travel plan (FinalItinerary).
        """
        
        compiler_response = await compiler_agent.generate_content_async(synthesis_prompt)
        final_itinerary = compiler_response.response_model

        if not final_itinerary or not isinstance(final_itinerary, FinalItinerary):
            raise APIError("Compiler Agent failed to return a valid FinalItinerary model.")

        print("--- ✅ Step 2 Complete. Itinerary Finalized. ---")

        # 4. Final Output Presentation

        print("\n" + "="*80)
        print(f"🌟 FINALIZED ITINERARY: {final_itinerary.title}")
        print("="*80)
        print(f"\n{final_itinerary.itinerary_summary}\n")
        
        print("## 🧭 Travel Logistics Summary:")
        print(final_itinerary.logistics_summary)
        
        print("\n## 🗓️ Day-by-Day Plan:")
        for i, day_plan in enumerate(final_itinerary.daily_plan, 1):
            print(f"Day {i}: {day_plan}")
            
        print("\n" + "="*80)

    except (APIError, ValueError, ValidationError) as e:
        print(f"\n🚨 An error occurred during the T-HEPA execution: {e}")
    except Exception as e:
        print(f"\n❌ An unexpected error occurred: {e}")


# --- Main Execution Block ---

if __name__ == "_main_":

    # Example User Input (Customize this to test different scenarios)

    example_input = TravelPlanInput(
        destination="Kyoto, Japan",
        start_date="2026-03-10",
        end_date="2026-03-14",
        budget_per_day_usd=150,
        user_interests="Ancient temples, quiet gardens, traditional tea houses, and street food."
    )
    
    # Run the main async function
    # Note: If running this outside of an environment that supports asyncio.run, 
    # you might need to adjust how the async function is called.

    print("Starting T-HEPA process...")
    try:
        asyncio.run(run_thepa(example_input))
    except RuntimeError as e:
        if "cannot run the event loop while another loop is       running" in str(e):
            # Handles cases where environment might already have a running loop (e.g., Jupyter)
            import nest_asyncio
            nest_asyncio.apply()
            asyncio.run(run_thepa(example_input))
        else:
            raise e




        


