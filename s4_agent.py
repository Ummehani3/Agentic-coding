from llm import model
from agents import Agent, Runner

INSTRUCTIONS = 'You are a helpful assistant for the Client. Answer clearly and concisely.'

agent = Agent(instructions=INSTRUCTIONS, model=model)

while True:
    user_input = input('> ')
    if user_input.strip().lower() == 'quit':
        break
    result = Runner.run_sync(agent, user_input)
    print(result.final_output)