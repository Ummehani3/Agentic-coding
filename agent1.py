from llm import model
from agents import Agent, Runner

INSTRUCTIONS = """
You are a helpful assistant for the client.
Answer questions clearly and politely.
Always provide useful information.
"""

agent = Agent(
    name="Assistant",
    instructions=INSTRUCTIONS,
    model=model
)

result = Runner.run_sync(
    agent,
    "Hello, introduce yourself."
)

print(result.final_output)

