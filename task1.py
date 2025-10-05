from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.tools import WikipediaQueryRun
from langchain_community.utilities import WikipediaAPIWrapper
from langchain.agents import initialize_agent, AgentType

load_dotenv()

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")
wikipedia_api_wrapper = WikipediaAPIWrapper(top_k_results=3, lang="en")
wikipedia_tool = WikipediaQueryRun(api_wrapper=wikipedia_api_wrapper)

agent = initialize_agent(
    tools=[wikipedia_tool],
    llm=llm,
    agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    verbose = True
)

query = "Who is Rajnikanth and what is his contribution in indian cinemas?"
response = agent.run(query)
print("\nAnswer:\n", response)