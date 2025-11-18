Title :
​The Hyper-Efficient Travel Planner Agent (T-HEPA)
​Subtitle :
​Automating end-to-end personal travel logistics and itinerary creation using a specialized multi-agent architecture.
​Submission Track :
​Concierge Agents


​📝 Project Description  :
​01. The Pitch: Problem, Solution, and Value (Category 1) :
​The Problem :
​Planning a personal trip—whether a weekend getaway or an extended vacation—is often tedious and time-intensive. It requires manually juggling research, logistics (flights, hotels, transport), budgeting, and synthesizing all information into a coherent daily itinerary. This process is fragmented across multiple platforms and can lead to decision fatigue, taking hours or even days away from the traveler.
​The Solution :
​We introduce The Hyper-Efficient Travel Planner Agent (T-HEPA), a sophisticated Multi-Agent System designed to solve this problem autonomously. T-HEPA takes simple user inputs (Destination, Dates, Budget, Interests) and orchestrates a team of specialized agents to deliver a complete, optimized, and ready-to-use travel plan in minutes.
​Core Concept & Value  :
​T-HEPA leverages the power of agents to reduce the travel planning time by over 70% and ensure a high-quality, personalized outcome. The core value lies in its seamless integration of different data sources (through tools) and the expert synthesis of that data (through an LLM-powered compiler agent). The agent approach is central because no single LLM or tool can handle the entire complex, multi-stage task effectively; only a coordinated team of specialists can.
​02. The Implementation Overview (Category 2) :
​Multi-Agent Architecture :
​T-HEPA operates as a Sequential Multi-Agent System orchestrated by the Travel Manager Agent.
​Travel Manager Agent (Sequential/Loop) : Accepts user input and passes the core requirements (destination, dates) to the sub-agents. It manages the state of the session.
​Research Agent (Parallel): Gathers general destination information, sights, and cultural notes.
​Logistics Agent (Parallel) : Uses external tools (flights, hotels, maps) to find concrete, budget-appropriate options.
​Itinerary Compiler Agent (Sequential/LLM-Powered) : Receives structured outputs from the Research and Logistics Agents and utilizes the Gemini API to creatively synthesize them into a polished, day-by-day travel plan.
​Demonstrated Key Concepts (Min. 3 Features) :
​We have intentionally incorporated three of the required concepts to showcase a comprehensive understanding of the course material:
​Multi-agent System : Utilizes Sequential Agents (the overall flow) and Parallel Agents (Research and Logistics run concurrently for speed).
​Tools : The Logistics Agent uses several Built-in Tools (like flights, hotels, maps) and Google Search to perform real-time data lookups.
​Sessions & Memory : We employ an InMemorySessionService to ensure Sessions & State Management—crucial for maintaining the user's specific travel parameters (e.g., budget and dates) throughout the entire sequential process.
​Bonus Implementation :
​Effective Use of Gemini: The final and most creative step—itinerary writing—is powered by the Gemini LLM for its superior reasoning and creative synthesis capabilities.
​Agent Deployment : The code includes necessary configurations for deployment using a cloud-based runtime like Cloud Run or Vertex AI Agent Engine.
​💾 The README.md (GitHub Repository Documentation) :
​✈️ T-HEPA: The Hyper-Efficient Travel Planner Agent --
​This repository contains the code for T-HEPA, a Capstone Project for the Kaggle Agents Intensive Course, designed to fully automate personalized travel planning.
​1. Project Overview :
​T-HEPA is a Concierge Agent that transforms a single prompt into a detailed travel plan, complete with logistics and a day-by-day itinerary.
​2. Architecture: A Sequential Multi-Agent Team :
​T-HEPA is structured aspython a Sequential Multi-Agent System to break down the complex task of planning into manageable, specialized.
Check this Capstone Project Video : https://youtu.be/VA8TDe6Ky0s?si=d1u8QqgINzCelF6-