
import asyncio
from agents import Runner
from simple_agent import agent

async def main():

    print("========================")
    print("     MY AI AGENT 🤖")
    print("========================")
    print("Type exit to stop\n")

    while True:

        prompt = input("You: ")

        if prompt.lower() == "exit":
            print("Goodbye!")
            break

        if not prompt.strip():
            continue

        result = await Runner.run(agent, prompt)

        print("\nAI:", result.final_output)
        print()

asyncio.run(main())
