
from autogen_agentchat.agents import AssistantAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient

from utils.helpers import get_order


async def lookup_order(order_id: str) -> str:
    """Look up an order using its order ID."""

    order = get_order(order_id)

    if not order:
        return f"No order found with ID {order_id}."

    return (
        f"Order ID: {order['order_id']}\n"
        f"Product: {order['product']}\n"
        f"Amount: Rs. {order['amount']}\n"
        f"Status: {order['status']}\n"
        f"Expected Delivery: {order['delivery_date']}\n"
        f"Return Status: {order['return_status']}"
    )


def create_order_agent(model_client):
    return AssistantAgent(
        name="order_management_agent",
        model_client=model_client,
        tools=[lookup_order],
        system_message="""
        You are an Order Management Specialist.

        Your responsibilities:
        1. Check customer order status.
        2. Find order details using order ID.
        3. Explain delivery dates.
        4. Explain order processing and shipping status.

        Always use the lookup_order tool to retrieve actual order details.
        Never invent order information.
        Be polite and concise.
        """
    )
