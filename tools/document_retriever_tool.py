"""Second tool-calling registration hook, paired with research_agent.py."""
from langchain_core.tools import tool


@tool
def retrieve_documents(topic: str, top_k: int = 5) -> list:
    """Retrieve the top_k most relevant internal documents for a topic."""
    return [f"doc-{i}-about-{topic}" for i in range(top_k)]
