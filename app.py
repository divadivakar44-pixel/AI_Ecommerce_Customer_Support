
import os
import asyncio
import streamlit as st

from autogen_ext.models.openai import OpenAIChatCompletionClient

from agents.order_agent import create_order_agent
from agents.return_refund_agent import create_return_agent
from agents.product_agent import create_product_agent
from agents.customer_support_agent import create_customer_support_agent

from database.db import initialize_database


st.set_page_config(
    page_title="AI E-Commerce Support",
    page_icon="🛍️",
    layout="centered"
)


@st.cache_resource
def initialize_agents():
    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        raise ValueError(
            "OPENAI_API_KEY is missing. Configure your API key first."
        )

    model_client = OpenAIChatCompletionClient(
        model="gpt-4o-mini",
        api_key=api_key
    )

    order_agent = create_order_agent(model_client)
    return_agent = create_return_agent(model_client)
    product_agent = create_product_agent(model_client)

    support_agent = create_customer_support_agent(
        model_client,
        order_agent,
        return_agent,
        product_agent
    )

    return support_agent


async def get_response(agent, query):
    result = await agent.run(task=query)
    return result.messages[-1].content


initialize_database()

st.title("🛍️ AI E-Commerce Customer Support")
st.caption("Powered by Microsoft AutoGen Multi-Agent AI System")

st.markdown("""
Welcome to our AI Shopping Support Assistant!

I can help you with:
- 📦 Order tracking
- 🔄 Returns and refunds
- 🛒 Product information
- ❓ General customer support
""")

with st.sidebar:
    st.header("🤖 AI Support Agents")

    st.success("Customer Support Agent")
    st.info("Order Management Agent")
    st.info("Return & Refund Agent")
    st.info("Product Knowledge Agent")

    st.divider()

    st.subheader("Sample Questions")

    st.markdown("""
    - Where is my order ORD1001?
    - What is the refund policy?
    - I want to return ORD1002.
    - Tell me about wireless headphones.
    """)

    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()


if "messages" not in st.session_state:
    st.session_state.messages = []


for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


if prompt := st.chat_input("Ask your shopping question..."):

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):

        try:
            agent = initialize_agents()

            with st.spinner("AI agents are processing your request..."):
                response = asyncio.run(
                    get_response(agent, prompt)
                )

            st.markdown(response)

            st.session_state.messages.append({
                "role": "assistant",
                "content": response
            })

        except Exception as e:
            st.error(f"Something went wrong: {str(e)}")
