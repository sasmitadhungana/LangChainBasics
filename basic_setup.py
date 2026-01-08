import os
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

# 1. Load environment variables from .env
load_dotenv()

# 2. Get your API key
api_key = os.getenv("OPENAI_API_KEY")

# 3. Initialize the LLM
llm = ChatOpenAI(
    temperature=0.7,        # creativity level
    model="gpt-4o-mini",    # cost-effective model
    openai_api_key=api_key
)

# 4. Invoke the model
response = llm.invoke("Explain Python in one sentence.")
# response = llm.invoke("Explain machine learning in one sentence.")

# 5. Print the result
print("--- AI Response ---")
print(response.content)
