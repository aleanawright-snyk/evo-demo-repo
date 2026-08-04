"""
Prompt templates built with LangChain's PromptTemplate -- a common pattern
Evo's Code Discovery recognizes as a distinct Prompt asset.
"""
from langchain_core.prompts import PromptTemplate

RESEARCH_SUMMARY_PROMPT = PromptTemplate.from_template(
    "Summarize the following findings for a security engineering audience:\n\n{findings}"
)

CUSTOMER_TRIAGE_PROMPT = PromptTemplate.from_template(
    "Ticket: {ticket_body}\n\n"
    "Classify this ticket as one of: billing, account, troubleshooting, other."
)
