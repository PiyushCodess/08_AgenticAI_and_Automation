#  mail password -> ngtf iekh hmwz dfff

from dotenv import load_dotenv
import yagmail
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.tools import WikipediaQueryRun
from langchain_community.utilities import WikipediaAPIWrapper
from langchain.agents import initialize_agent, AgentType
from langchain.tools import Tool

load_dotenv()

GMAIL_USER = "piyushpatrikar459@gmail.com"
GMAIL_PASS = "ngtf iekh hmwz dfff"
RECIPIENT = "ppatrikar7@gmail.com"

llm = ChatGoogleGenerativeAI(model = "gemini-2.5-flash")
wikipedia_api_wrapper = WikipediaAPIWrapper(top_k_results=3, lang="en")
wikipedia_tool = WikipediaQueryRun(api_wrapper=wikipedia_api_wrapper)

def sendMail(input_text : str):
    try:
        yag = yagmail.SMTP(GMAIL_USER, GMAIL_PASS)
        yag.send(to=RECIPIENT, subject="Testing it for task", contents=input_text)
        return "Mail Sent successfully"
    except Exception as e:
        return f"Email failed : {str(e)}"

email_tool = Tool(
    name="SendEmail",
    func=sendMail,
    description="Send the final text"
)

agent = initialize_agent(
    tools=[wikipedia_tool, email_tool],
    llm=llm,
    agent = AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    verbose = True
)

query = "Find about Cloud Computing and mail me a summary."
response = agent.run(query)
print("\nAnswer:\n", response)

