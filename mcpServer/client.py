from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain_groq import ChatGroq
import os
import asyncio
from langchain.agents import create_agent

from dotenv import load_dotenv
load_dotenv()

async def main():
    client = MultiServerMCPClient(
        {
            "math" : {
                "command" : "python",
                "args" : ["mathServer.py"], # ensure correct absolute path if necessary
                "transport" : "stdio"
            },
            "weather" : {
                "url" : "http://localhost:8000/mcp", # ensure this matches the server's actual URL and port
                "transport" : "streamable-http"
            }
        }
    )
    
    os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")
    tools = await client.get_tools()
    llm = ChatGroq(model="qwen/qwen3-32b")
    agent = create_agent(llm, tools)
    
    math_response = await agent.ainvoke(
        {"messages": [{"role": "user", "content": "What is (5 + 3) x 12?"}]}
    )
    
    weather_response = await agent.ainvoke(
        {"messages": [{"role": "user", "content": "What's the weather like in New York?"}]}
    )
    print("Math Response:", math_response["messages"][-1].content)
    print("Weather Response:", weather_response["messages"][-1].content)
    
asyncio.run(main())
