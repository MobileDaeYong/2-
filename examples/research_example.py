"""
Example: Research Agent
-----------------------
Demonstrates the ResearcherAgent searching the web for information.
"""

from agent_system import ResearcherAgent


def main():
    agent = ResearcherAgent()
    result = agent.run(
        "What are the key differences between Python asyncio and threading?",
        stream=True,
    )
    print("\nFinal answer:\n", result)


if __name__ == "__main__":
    main()
