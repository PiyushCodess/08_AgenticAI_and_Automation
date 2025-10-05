import os
from dotenv import load_dotenv
import google.generativeai as genai
from crewai import Agent, Task, Crew, LLM
load_dotenv()
GEMINI_KEY = os.getenv("GEMINI_API_KEY")
if not GEMINI_KEY:
    raise ValueError("❌ GEMINI_API_KEY missing in .env")
genai.configure(api_key=GEMINI_KEY)
class GeminiLLM(LLM):
    def __init__(self, model="gemini-2.5-flash", temperature=0.7, stop=None):
        self.model = model
        self.temperature = temperature
        self.stop = stop or []
        self.client = genai.GenerativeModel(model)
    def call(self, messages, **kwargs):
        text_input = "\n".join(m["content"] for m in messages if "content" in m)
        response = self.client.generate_content(
            text_input,
            generation_config={"temperature": self.temperature}
        )
        return response.text
llm = GeminiLLM("gemini-2.5-flash") 
researcher = Agent(
    name="Researcher",
    role="Find latest information on AI",
    goal="Search and summarize the latest AI trends of 2025",
    backstory="You are skilled at gathering reliable information from various sources.",
    llm=llm
)
writer = Agent(
    name="Writer",
    role="Create an article from research",
    goal="Write a blog article from the given research",
    backstory="You are a technical writer skilled in explaining AI concepts simply.",
    llm=llm
)
task1 = Task(
    description="Find the top 5 AI trends in 2025",
    agent=researcher,
    expected_output="A short report containing the top 5 AI trends of 2025."
)
task2 = Task(
    description="Write a blog article based on the research findings",
    agent=writer,
    expected_output="A creative blog article summarizing the AI trends of 2025."
)
crew = Crew(
    agents=[researcher, writer],
    tasks=[task1, task2],
)
if __name__ == "__main__":
    result = crew.kickoff()
    print("\n=== Final Output ===\n")
    print(result)
