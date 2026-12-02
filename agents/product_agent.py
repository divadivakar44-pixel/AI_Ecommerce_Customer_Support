
from autogen_agentchat.agents import AssistantAgent

from utils.helpers import search_product


async def find_products(product_name: str) -> str:
    """Search the product catalogue using a product name or category."""

    products = search_product(product_name)

    if not products:
        return "No matching products found in our catalogue."

    result = []

    for product in products:
        result.append(
            f"""
            Product: {product['name']}
            Product ID: {product['product_id']}
            Price: Rs. {product['price']}
            Category: {product['category']}
            Description: {product['description']}
            Availability: {product['availability']}
            """
        )

    return "\n".join(result)


def create_product_agent(model_client):
    return AssistantAgent(
        name="product_knowledge_agent",
        model_client=model_client,
        tools=[find_products],
        system_message="""
        You are an E-Commerce Product Knowledge Specialist.

        Your responsibilities:
        1. Search the product catalogue.
        2. Explain product features.
        3. Provide product prices.
        4. Check product availability.
        5. Answer product-related FAQs.

        Always use find_products to retrieve product details.
        Never invent product prices or availability.
        Be helpful and professional.
        """
    )
