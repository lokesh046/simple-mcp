from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import asyncio, os

load_dotenv()

async def main():
    client = MultiServerMCPClient({
        "math": {"command": "python", "args": ["mathserver.py"], "transport": "stdio"},
    })

    os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")
    tools = await client.get_tools()

   
    model = ChatGroq(model="qwen/qwen3-32b")

    agent = create_react_agent(model, tools)

    response = await agent.ainvoke({
        "messages": [{"role": "user", "content": "what's (3 + 5) x 12?"}]
    })
    print("Math response:", response["messages"][-1].content)

asyncio.run(main())
