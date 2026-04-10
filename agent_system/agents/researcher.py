from .base import BaseAgent
from ..tools import web_search_tool, execute_web_search


class ResearcherAgent(BaseAgent):
    """
    Agent specialized in researching topics using web search.
    """

    name = "ResearcherAgent"
    system_prompt = (
        "You are a thorough research assistant. Your job is to find accurate, "
        "up-to-date information on any topic using web search. "
        "Always cite your sources and present findings clearly and concisely. "
        "If a search doesn't return useful results, try reformulating the query."
    )
    tools = [web_search_tool]

    def __init__(self, api_key: str | None = None) -> None:
        super().__init__(api_key)
        self.register_tool("web_search", execute_web_search)
