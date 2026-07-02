import os
from dotenv import load_dotenv

load_dotenv()

PROJECT_ENDPOINT = os.getenv("PROJECT_ENDPOINT")

ROUTER_MODEL = os.getenv("ROUTER_MODEL", "gpt-4o")

AGENTS = {
    "order": "order-agent",
    "inventory": "Inventory-agent",
    "delivery": "Delivery-agent",
    "refund": "Refund-agent",
}