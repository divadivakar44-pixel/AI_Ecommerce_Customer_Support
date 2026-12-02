
from datetime import date, datetime

from autogen_agentchat.agents import AssistantAgent

from database.db import create_return
from utils.helpers import get_order


async def process_return(order_id: str, reason: str) -> str:
    """
    Check return eligibility and create a return request.
    Returns are allowed within 7 days of delivery.
    """

    order = get_order(order_id)

    if not order:
        return f"Order {order_id} was not found."

    if order["status"] != "Delivered":
        return "Returns are available only for delivered orders."

    if order["return_status"] != "Not Requested":
        return "A return request already exists for this order."

    delivery_date = datetime.strptime(
        order["delivery_date"], "%Y-%m-%d"
    ).date()

    days_since_delivery = (date.today() - delivery_date).days

    if days_since_delivery < 0 or days_since_delivery > 7:
        return "Sorry, this order is outside our 7-day return window."

    result = create_return(order_id, reason)

    return (
        f"{result}\n"
        "Our support team will review your request."
    )


def create_return_agent(model_client):
    return AssistantAgent(
        name="return_refund_agent",
        model_client=model_client,
        tools=[process_return],
        system_message="""
        You are a Return and Refund Specialist.

        Your responsibilities:
        1. Handle return requests.
        2. Check return eligibility.
        3. Explain the 7-day return policy.
        4. Record eligible return requests.

        Always use the process_return tool before confirming a return.
        Never claim a refund has been completed.
        A return request is not the same as a completed refund.
        """
    )
