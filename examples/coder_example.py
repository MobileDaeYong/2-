"""
Example: Coder Agent
--------------------
Demonstrates the CoderAgent writing a Python script to a file.
"""

from agent_system import CoderAgent


def main():
    agent = CoderAgent()
    result = agent.run(
        "Write a Python function that implements binary search, "
        "then save it to 'binary_search.py' with proper docstrings and tests.",
        stream=True,
    )
    print("\nFinal answer:\n", result)


if __name__ == "__main__":
    main()
