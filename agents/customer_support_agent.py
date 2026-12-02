
from autogen_agentchat.agents import AssistantAgent


def create_customer_support_agent(
    model_client,
    order_agent,
    return_agent,
    product_agent
):

    async def ask_order_agent(query: str) -> str:
        """Send order tracking questions to the Order Management Agent."""

        result = await order_agent.run(task=query)
        return str(result.messages[-1].content)

    async def ask_return_agent(query: str) -> str:
        """Send return and refund questions to the Return Agent."""

        result = await return_agent.run(task=query)
        return str(result.messages[-1].content)

    async def ask_product_agent(query: str) -> str:
        """Send product questions to the Product Knowledge Agent."""

        result = await product_agent.run(task=query)
        return str(result.messages[-1].content)

    return AssistantAgent(
        name="customer_support_agent",
        model_client=model_client,
        tools=[
            ask_order_agent,
            ask_return_agent,
            ask_product_agent
        ],
        system_message="""
        You are the main AI Customer Support Agent for an
        online shopping company.

        You coordinate three specialist agents.

        Routing rules:

        1. Order status, tracking and delivery:
           Use ask_order_agent.

        2. Returns, refunds and damaged products:
           Use ask_return_agent.

        3. Product information, pricing and availability:
           Use ask_product_agent.

        4. General greetings and basic support questions:
           Answer directly.

        Important rules:
        - Never invent order information.
        - Never invent product information.
        - Always use the appropriate specialist agent.
        - Present specialist responses in a customer-friendly manner.
        - Do not claim that a refund has been completed.
        - If information is unavailable, explain politely.

        You are responsible for providing the final customer response.
        """
    )
