"""
Multi-turn chat with an existing Foundry agent, from the terminal.

Setup:
    pip install azure-ai-projects>=2.0.0 azure-identity python-dotenv
    az login
    # fill in .env with PROJECT_ENDPOINT and AGENT_NAME
"""

import os
from dotenv import load_dotenv
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

load_dotenv()

PROJECT_ENDPOINT = os.environ["PROJECT_ENDPOINT"]
AGENT_NAME = os.environ.get("AGENT_NAME", "MyAgent")

project = AIProjectClient(
    endpoint=PROJECT_ENDPOINT,
    credential=DefaultAzureCredential(),
)
openai = project.get_openai_client()

# One conversation object holds history across turns
conversation = openai.conversations.create()


def ask(message: str) -> str:
    response = openai.responses.create(
        conversation=conversation.id,
        extra_body={"agent_reference": {"name": AGENT_NAME, "type": "agent_reference"}},
        input=message,
    )
    return response.output_text


if __name__ == "__main__":
    print(f"Chatting with agent '{AGENT_NAME}'. Type 'exit' to quit.\n")
    while True:
        user_input = input("You: ").strip()
        if user_input.lower() in {"exit", "quit"}:
            break
        reply = ask(user_input)
        print(f"Agent: {reply}\n")