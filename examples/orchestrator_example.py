"""
Example: Orchestrator Agent
----------------------------
Demonstrates multi-agent collaboration: the orchestrator delegates a
research task and a coding task to specialized sub-agents.
"""

from agent_system import OrchestratorAgent


def main():
    agent = OrchestratorAgent()
    result = agent.run(
        "Research the Fibonacci sequence and its applications, then write a "
        "Python implementation that uses memoization and save it to 'fib.py'.",
        stream=True,
    )
    print("\nFinal answer:\n", result)


if __name__ == "__main__":
    main()
