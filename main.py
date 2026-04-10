#!/usr/bin/env python3
"""
Agent System — main entry point.

Usage:
    python main.py                   # interactive REPL
    python main.py "your question"   # single query
    python main.py --agent researcher "your question"
    python main.py --agent coder "your question"
"""

import sys
import argparse

from agent_system import OrchestratorAgent, ResearcherAgent, CoderAgent


AGENTS = {
    "orchestrator": OrchestratorAgent,
    "researcher": ResearcherAgent,
    "coder": CoderAgent,
}


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Multi-agent AI system powered by Claude")
    p.add_argument(
        "--agent",
        choices=list(AGENTS),
        default="orchestrator",
        help="Which agent to use (default: orchestrator)",
    )
    p.add_argument(
        "--stream",
        action="store_true",
        help="Stream output token-by-token",
    )
    p.add_argument(
        "query",
        nargs="*",
        help="Query to send (omit for interactive REPL)",
    )
    return p


def run_query(agent, query: str, stream: bool) -> None:
    print(f"\n[{agent.name}] Processing: {query}\n" + "-" * 60)
    result = agent.run(query, stream=stream)
    if not stream:
        print(result)
    print("-" * 60)


def interactive_repl(agent, stream: bool) -> None:
    print(f"Agent System — {agent.name}")
    print("Type 'quit' or 'exit' to stop, 'switch <name>' to change agent.\n")
    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

        if not user_input:
            continue
        if user_input.lower() in ("quit", "exit"):
            print("Goodbye!")
            break

        run_query(agent, user_input, stream)


def main() -> None:
    args = build_parser().parse_args()
    agent = AGENTS[args.agent]()

    if args.query:
        run_query(agent, " ".join(args.query), args.stream)
    else:
        interactive_repl(agent, args.stream)


if __name__ == "__main__":
    main()
