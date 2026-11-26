
import os
import asyncio

from dotenv import load_dotenv
from web_search import web_search
from agents import (
    Agent,
    Runner,
    AsyncOpenAI,
    OpenAIChatCompletionsModel,
    set_tracing_disabled
)

# Load environment variables
load_dotenv()

# Disable OpenAI tracing
set_tracing_disabled(True)

# Gemini client
client = AsyncOpenAI(
    api_key=os.getenv("API_KEY"),
    base_url=os.getenv("BASE_URL")
)

# Gemini model
model = OpenAIChatCompletionsModel(
    model=os.getenv("MODEL_NAME"),
    openai_client=client
)

# Create Agent
agent = Agent(
    name="My First Agent",
    instructions="You are a helpful AI assistant. Answer simply and clearly.",
    model=model
)

# Run Agent
async def main():

    print("Welcome to My AI Agent!")

    while True:

        question = input("\nYou: ")

        if question.lower() == "exit":
            print("Goodbye!")
            break

        result = await Runner.run(agent, question)

        print("\nAI:", result.final_output)


if __name__ == "__main__":
    asyncio.run(main())
