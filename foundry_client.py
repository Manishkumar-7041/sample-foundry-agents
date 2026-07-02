from azure.ai.projects import AIProjectClient
from azure.identity import AzureCliCredential

from config import PROJECT_ENDPOINT

credential = AzureCliCredential()

project = AIProjectClient(
    endpoint=PROJECT_ENDPOINT,
    credential=credential,
)

openai = project.get_openai_client()


class FoundryClient:

    def __init__(self):
        self.sessions = {}

    def ask_agent(self, session_id: str, agent_name: str, message: str):

        key = f"{session_id}_{agent_name}"

        if key not in self.sessions:
            conversation = openai.conversations.create()
            self.sessions[key] = conversation.id

        response = openai.responses.create(
            conversation=self.sessions[key],
            extra_body={
                "agent_reference": {
                    "name": agent_name,
                    "type": "agent_reference",
                }
            },
            input=message,
        )

        return response.output_text


client = FoundryClient()