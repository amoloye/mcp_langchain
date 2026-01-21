import mcp
from mcp.server.fastmcp import FastMCP

mcp_server = FastMCP("BIM")

@mcp_server.tool()
async def query_bim_element(pillar_id: str) -> dict:
    """Return design specs for a pillar from BIM"""
    # Mock example; in production, query IfcOpenShell or BIM database
    return {
        "pillar_id": pillar_id,
        "material": "reinforced concrete",
        "load_bearing": True,
        "height_m": 3.5,
    }

if __name__ == "__main__":
    print("Starting BIM MCP server...")
    mcp_server.run(transport="stdio")