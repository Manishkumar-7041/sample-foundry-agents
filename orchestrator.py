import json

from config import AGENTS
from foundry_client import client, openai


class Orchestrator:

    def __init__(self):
        pass

    def classify(self, message: str):

        prompt = f"""
You are a routing engine.

Your job is ONLY to decide which retail agents should answer the user's request.

Available agents:

1. order-agent
- order status
- order history
- order details
- order creation
- order tracking

2. Inventory-agent
- stock
- inventory
- product availability

3. Delivery-agent
- shipment
- ETA
- courier
- delivery status

4. Refund-agent
- refund
- cancellation
- return
- damaged product

Rules:

Return ONLY JSON.

Example:

{{"agents":["order-agent"]}}

{{"agents":["order-agent","Refund-agent"]}}

No explanation.

User:

{message}
"""

        response = openai.responses.create(
            model="gpt-4o",
            input=prompt,
        )

        text = response.output_text.strip()

        try:
            data = json.loads(text)
            return data.get("agents", [])
        except Exception:
            return ["order-agent"]

    def combine(self, responses):

        prompt = f"""
You are a retail assistant.

Combine these responses into ONE professional answer.

Responses:

{json.dumps(responses, indent=2)}

Do not repeat information.

If two agents provide related information,
merge them naturally.
"""

        response = openai.responses.create(
            model="gpt-4o",
            input=prompt,
        )

        return response.output_text

    def handle(self, session_id, message):

        agents = self.classify(message)

        print("Selected agents:", agents)

        results = []

        for agent in agents:

            reply = client.ask_agent(
                session_id=session_id,
                agent_name=agent,
                message=message,
            )

            results.append(
                {
                    "agent": agent,
                    "response": reply,
                }
            )

        if len(results) == 1:
            return results[0]["response"]

        return self.combine(results)


orchestrator = Orchestrator()