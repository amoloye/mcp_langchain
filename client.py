import asyncio
import os
from dotenv import load_dotenv

from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent
from langchain_groq import ChatGroq


load_dotenv()


os.environ["GROQ_API_KEY"]=os.getenv("GROQ_API_KEY")


SYSTEM_PROMPT = """
You are a construction engineering AI.

You have access to tools that:
- Inspect live construction site feeds
- Query BIM (as-designed) specifications
- Retrieve Montreal building safety codes

Your job is to:
1. Inspect the site
2. Compare against design intent
3. Validate against Montreal safety codes
4. Produce an engineering recommendation
"""

async def main():
    # Connect to MCP servers
    client = MultiServerMCPClient(
        {
            "bim": {
                "command": "python3",
                "args": ["bim_server.py"],
                "transport": "stdio",
            },
            
            "site": {
                "url": "http://localhost:8000/mcp",
                "transport": "streamable-http",
                  
                  },
    })


    tools=await client.get_tools()
    model=ChatGroq(model="openai/gpt-oss-20b",api_key=os.getenv("GROQ_API_KEY"))
    agent = create_agent(
        model=model,
        tools=tools,
        system_prompt=SYSTEM_PROMPT,
    )

    user_query = (
        "Check the concrete pillar A4 in the live feed. "
        "Is the observed crack a violation of Montreal safety codes?"
    )

    response=await agent.ainvoke(
        {"messages":[{"role":"user","content":user_query}]}
        )

    print("\n===== FINAL ENGINEERING ASSESSMENT =====\n")
    print("response:", response['messages'][-1].content)

if __name__ == "__main__":
    asyncio.run(main())

