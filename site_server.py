from mcp.server.fastmcp import FastMCP
import random
import time

mcp = FastMCP("Site-Intelligence")

# -------------------------------
# LIVE FEED TOOL
# -------------------------------
@mcp.tool()
async def analyze_live_feed(pillar_id: str) -> dict:
    return {
        "pillar_id": pillar_id,
        "crack_width_mm": 5.0,
        "orientation": "vertical",
        "confidence": 0.92
    }

# -------------------------------
# STREAMING TOOL
# -------------------------------
@mcp.tool()
def stream_crack_progression(pillar_id: str):
    for t in range(5):
        yield {
            "time_min": t * 10,
            "crack_width_mm": 4.5 + random.random(),
        }
        time.sleep(1)

# -------------------------------
# MONTREAL CODES TOOL
# -------------------------------
@mcp.tool()
async def get_mtl_code(section: str) -> dict:
    if section == "concrete_structures":
        return {
            "section": section,
            "max_crack_mm": 2,
            "bylaw": "MTL-X-123",
            "action": "Immediate structural assessment"
        }
    return {"section": section, "max_crack_mm": 5}

# -------------------------------
if __name__ == "__main__":
    print("Starting Site Intelligence MCP server...")
    mcp.run(transport="streamable-http")
