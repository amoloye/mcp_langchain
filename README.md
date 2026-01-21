# MCP LangChain Construction Intelligence

A multi-server Model Context Protocol (MCP) project that bridges LLMs with real-time construction site data, BIM models, and Montreal building safety codes. This project allows AI to inspect live feeds, query design specs, and validate against regulations for engineering recommendations.

_______________________________________________________________________________________________________________________



**Features**

Live Feed Analysis – Inspect cracks and structural issues using MCP tools.

BIM Querying – Retrieve design specifications for structural elements.

Regulatory Checks – Fetch Montreal building code limits for safety validation.

Multi-Server Architecture – Each server handles specific responsibilities: site feed, BIM, and regulatory data.

Streaming & Async Support – Real-time crack progression and live data analysis.


_______________________________________________________________________________________________________________________

**Project Structure**

mcp_langchain/
│
├─ .env                 # Environment variables (GROQ API key)
├─ app.py               # Main entry (optional orchestrator)
├─ bim_server.py        # MCP server for BIM queries
├─ site_server.py       # MCP server for live feed analysis
├─ client.py            # MCP client to orchestrate servers
├─ requirements.txt     # Python dependencies
└─ README.md


_______________________________________________________________________________________________________________________


**Getting Started**

**1. Initialize Project with UV**
uv init <Project Name>
cd <Project Name>

_______________________________________________________________________________________________________________________

**2. Create & Activate Virtual Environment**
uv venv
Copy the "Activate with:" path and run it in terminal

_______________________________________________________________________________________________________________________


**3. Install Required Libraries**

LangChain + Groq:

uv add langchain-groq
uv add langchain-openai
Other libraries / MCP SDK:

uv add mcp-use
 or install from requirements.txt
uv add -r requirements.txt

Example requirements.txt:

langchain-groq
langchain-mcp-adapters
mcp
langgraph
langchain

_______________________________________________________________________________________________________________________


**4. Configure Environment**

Create a .env file in the project root:

GROQ_API_KEY=gsk_your_actual_key_here


Security Note:  Please don't forget to commit your API keys.

_______________________________________________________________________________________________________________________


**5. Run MCP Servers**
BIM Server (bim_server.py) – StdIO Transport
python3 bim_server.py

Site Intelligence Server (site_server.py) – Streamable HTTP Transport
python3 site_server.py

_______________________________________________________________________________________________________________________


**6. Run the Client (client.py)**
python3 client.py


The client connects to the MCP servers, inspects a site pillar, queries BIM design specs, validates against Montreal codes, and outputs an engineering recommendation.


