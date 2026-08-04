"""Tool-calling pattern using LangChain's @tool decorator -- registers as a Tool asset."""
from langchain_core.tools import tool


@tool
def web_search(query: str) -> str:
    """Search the web for the given query and return a short summary of results."""
    return f"Simulated search results for: {query}"
