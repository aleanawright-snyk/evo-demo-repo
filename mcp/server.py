"""
Demo MCP server built with the official Model Context Protocol Python SDK.
Exposes two tools over MCP so it registers as an MCP server asset in Evo's AI-BOM.
"""
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("evo-demo-mcp-server")


@mcp.tool()
def search_knowledge_base(query: str) -> str:
    """Search the internal knowledge base for relevant documents."""
    return f"Top results for: {query}"


@mcp.tool()
def get_customer_record(customer_id: str) -> dict:
    """Fetch a customer record by ID from the CRM."""
    return {"customer_id": customer_id, "status": "active"}


if __name__ == "__main__":
    mcp.run(transport="stdio")
