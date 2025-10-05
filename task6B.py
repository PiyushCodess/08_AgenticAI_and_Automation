# task6B.py
import os
from dotenv import load_dotenv
import google.generativeai as genai
from autogen import Agent
from autogen.oai.client import BaseLLM # Protocol-compliant base class

# -----------------------------
# 1. Load environment variables
# -----------------------------
load_dotenv()
GEMINI_KEY = os.getenv("GEMINI_API_KEY")
if not GEMINI_KEY:
    raise ValueError("❌ GEMINI_API_KEY missing in .env")

# -----------------------------
# 2. Configure Gemini
# -----------------------------
genai.configure(api_key=GEMINI_KEY)

# -----------------------------
# 3. Gemini LLM wrapper
# -----------------------------
class GeminiLLM(BaseLLM):
    def __init__(self, model="text-bison-001", temperature=0.7):
        self.model = model
        self.temperature = temperature
        self.client = genai.GenerativeModel(model)

    def generate(self, messages, **kwargs):
        """
        messages: list of dicts like {"role": "user", "content": "..."}
        Returns: string response
        """
        # Convert messages to plain text
        prompt = "\n".join(m.get("content", "") for m in messages)
        response = self.client.generate_content(
            prompt,
            generation_config={"temperature": self.temperature}
        )
        return response.text

# -----------------------------
# 4. Create agents
# -----------------------------
assistant = Agent(
    name="assistant",
    llm=GeminiLLM()
)

user = Agent(
    name="user",
    human_input_mode="NEVER"
)

# -----------------------------
# 5. Start chat
# -----------------------------
if __name__ == "__main__":
    user.initiate_chat(
        assistant,
        message="Hello! Can you summarize the latest trends in AI?"
    )
