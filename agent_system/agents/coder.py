from .base import BaseAgent
from ..tools import (
    calculator_tool, execute_calculator,
    file_read_tool, file_write_tool,
    execute_file_read, execute_file_write,
)


class CoderAgent(BaseAgent):
    """
    Agent specialized in writing, analyzing, and running code.
    Can read/write files and perform calculations.
    """

    name = "CoderAgent"
    system_prompt = (
        "You are an expert software engineer. You write clean, well-documented, "
        "and efficient code. You can read and write files to create or modify "
        "projects. Use the calculator tool for any mathematical computations "
        "rather than computing them yourself. Always explain your implementation "
        "decisions and highlight any potential issues or improvements."
    )
    tools = [calculator_tool, file_read_tool, file_write_tool]

    def __init__(self, api_key: str | None = None) -> None:
        super().__init__(api_key)
        self.register_tool("calculator", execute_calculator)
        self.register_tool("file_read", execute_file_read)
        self.register_tool("file_write", execute_file_write)
