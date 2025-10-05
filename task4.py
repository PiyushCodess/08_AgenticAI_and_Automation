from crewai import Agent, Task, Crew
from crewai.llm import LLM

# Configure the Gemini LLM
gemini_llm = LLM(
    provider="gemini",                   
    model="models/gemini-2.5-flash",     
    api_key="AIzaSyC4K4OLi6zF2NXZPMhXkpQAdgZkeuAQi2M"  
)

# Create the agent
my_agent = Agent(
    role="Research Assistant",
    goal="Help answer user questions with detailed explanations",
    backstory="You are an expert AI assistant that explains concepts step by step.",
    llm=gemini_llm
)

# Create the task
my_task = Task(
    description="Explain what CrewAI is and how to use it.",
    agent=my_agent,
    expected_output="text"  # required
)

# Create the Crew
crew = Crew(
    agents=[my_agent],
    tasks=[my_task]
)

# Run the Crew
result = crew.kickoff()
print("\n=== Agent Result ===")
print(result)
