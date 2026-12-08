from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent
from dotenv import load_dotenv

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.7
)

agent = create_agent(
    model=llm
)

# response1 = llm.invoke("How is the Weather in Rome?")
response1 = agent.invoke({"messages": [{'role': 'user', 'content': 'How is the Weather in Rome?'}]})
print(response1['messages'][-1].text)
