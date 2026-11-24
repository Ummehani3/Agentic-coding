
import streamlit as st
import asyncio

from agents import Runner
from simple_agent import agent

# Page settings
st.set_page_config(
    page_title="My AI Agent",
    page_icon="🤖"
)

# Heading
st.title("🤖 My AI Assistant")
st.caption("Powered by Gemini + OpenAI Agents SDK")

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Show old messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.write(message["content"])

# User input
prompt = st.chat_input("Ask me anything...")

if prompt:

    # Show user message
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.write(prompt)

    # Get AI response
    with st.chat_message("assistant"):

        with st.spinner("AI is thinking..."):

            result = asyncio.run(
                Runner.run(agent, prompt)
            )

            response = result.final_output

            st.write(response)

    # Save response
    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })
