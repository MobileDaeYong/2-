from __future__ import annotations

import os
from typing import Any

import anthropic
from dotenv import load_dotenv

load_dotenv()

MODEL = "claude-opus-4-6"


class BaseAgent:
    """
    Base class for all agents.

    Subclasses define their system prompt and tools, then call
    `run()` to execute the agentic loop.
    """

    name: str = "BaseAgent"
    system_prompt: str = "You are a helpful assistant."
    tools: list[dict] = []

    def __init__(self, api_key: str | None = None) -> None:
        self.client = anthropic.Anthropic(
            api_key=api_key or os.environ["ANTHROPIC_API_KEY"]
        )
        self._tool_handlers: dict[str, Any] = {}

    def register_tool(self, name: str, handler) -> None:
        """Register a callable handler for a tool by name."""
        self._tool_handlers[name] = handler

    def _execute_tool(self, tool_name: str, tool_input: dict) -> str:
        handler = self._tool_handlers.get(tool_name)
        if handler is None:
            return f"Error: unknown tool '{tool_name}'"
        try:
            return handler(**tool_input)
        except Exception as e:
            return f"Tool '{tool_name}' raised an error: {e}"

    def run(self, user_message: str, *, stream: bool = False) -> str:
        """
        Run the agentic loop for a user message.

        Parameters
        ----------
        user_message:
            The initial message from the user.
        stream:
            If True, stream text tokens to stdout while running.

        Returns
        -------
        The final text response from the agent.
        """
        messages: list[dict] = [{"role": "user", "content": user_message}]

        while True:
            if stream:
                response = self._stream_turn(messages)
            else:
                response = self.client.messages.create(
                    model=MODEL,
                    max_tokens=16000,
                    system=self.system_prompt,
                    tools=self.tools or anthropic.NOT_GIVEN,
                    messages=messages,
                    thinking={"type": "adaptive"},
                )

            messages.append({"role": "assistant", "content": response.content})

            if response.stop_reason != "tool_use":
                return self._extract_text(response.content)

            tool_results = []
            for block in response.content:
                if block.type == "tool_use":
                    result = self._execute_tool(block.name, block.input)
                    print(f"  [tool: {block.name}] -> {result[:120]}...")
                    tool_results.append({
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": result,
                    })

            messages.append({"role": "user", "content": tool_results})

    def _stream_turn(self, messages: list[dict]):
        """Run one API turn with streaming, printing text as it arrives."""
        with self.client.messages.stream(
            model=MODEL,
            max_tokens=16000,
            system=self.system_prompt,
            tools=self.tools or anthropic.NOT_GIVEN,
            messages=messages,
            thinking={"type": "adaptive"},
        ) as stream:
            for text in stream.text_stream:
                print(text, end="", flush=True)
            print()
            return stream.get_final_message()

    @staticmethod
    def _extract_text(content: list) -> str:
        parts = [block.text for block in content if hasattr(block, "text")]
        return "\n".join(parts)
