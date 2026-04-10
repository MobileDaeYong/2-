from __future__ import annotations

from .base import BaseAgent, MODEL
from .researcher import ResearcherAgent
from .coder import CoderAgent
from ..tools import calculator_tool, execute_calculator


_delegate_tool = {
    "name": "delegate_task",
    "description": (
        "Delegate a subtask to a specialized sub-agent. "
        "Use 'researcher' when you need to look up information on the web. "
        "Use 'coder' when you need to write, read, or analyze code or files."
    ),
    "input_schema": {
        "type": "object",
        "properties": {
            "agent": {
                "type": "string",
                "enum": ["researcher", "coder"],
                "description": "Which specialized agent to delegate to",
            },
            "task": {
                "type": "string",
                "description": "The specific task description to give to the sub-agent",
            },
        },
        "required": ["agent", "task"],
    },
}


class OrchestratorAgent(BaseAgent):
    """
    Top-level orchestrator that breaks complex tasks into subtasks and
    delegates them to specialized sub-agents (researcher and coder).
    """

    name = "OrchestratorAgent"
    system_prompt = (
        "You are a master orchestrator AI assistant. Your role is to understand "
        "complex requests and break them down into subtasks. You can delegate "
        "research tasks to the 'researcher' agent and coding/file tasks to the "
        "'coder' agent. For straightforward calculations or simple questions you "
        "can answer directly. Always synthesize results from sub-agents into a "
        "clear, cohesive final response for the user."
    )
    tools = [_delegate_tool, calculator_tool]

    def __init__(self, api_key: str | None = None) -> None:
        super().__init__(api_key)
        self._researcher = ResearcherAgent(api_key)
        self._coder = CoderAgent(api_key)
        self.register_tool("delegate_task", self._delegate)
        self.register_tool("calculator", execute_calculator)

    def _delegate(self, agent: str, task: str) -> str:
        print(f"\n  >>> Delegating to [{agent}]: {task[:80]}...")
        if agent == "researcher":
            return self._researcher.run(task)
        if agent == "coder":
            return self._coder.run(task)
        return f"Error: unknown agent '{agent}'"
