"""
Demo agent built on LangGraph, using an Anthropic foundation model and
registering tool-calling functions -- surfaces as an Agent asset in Evo.
"""
import os
from langchain_anthropic import ChatAnthropic
from langgraph.prebuilt import create_react_agent

from tools.web_search_tool import web_search
from tools.document_retriever_tool import retrieve_documents

model = ChatAnthropic(
    model="claude-3-5-sonnet-20241022",
    api_key=os.environ.get("ANTHROPIC_API_KEY"),
)

agent = create_react_agent(model, tools=[web_search, retrieve_documents])

if __name__ == "__main__":
    result = agent.invoke({"messages": [("user", "Summarize today's top AI security news")]})
    print(result)
