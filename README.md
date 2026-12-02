
# AI E-Commerce Customer Support System

An intelligent multi-agent customer support chatbot built using
Microsoft AutoGen, OpenAI and Streamlit.

## Project Overview

This project provides automated customer support for an
e-commerce platform using four specialized AI agents.

## AI Agents

1. Customer Support Agent
   - Understands customer queries
   - Coordinates specialist agents
   - Provides final responses

2. Order Management Agent
   - Retrieves order information
   - Checks delivery status
   - Provides order details

3. Return & Refund Agent
   - Checks return eligibility
   - Explains refund policies
   - Records return requests

4. Product Knowledge Agent
   - Searches product catalogue
   - Provides prices and descriptions
   - Checks product availability

## Technologies

- Python
- Microsoft AutoGen AgentChat
- OpenAI GPT-4o-mini
- Streamlit
- SQLite
- JSON

## Features

- Multi-agent collaboration
- Intelligent query routing
- Order tracking
- Return request processing
- Product catalogue search
- Interactive Streamlit chatbot
- SQLite return request storage

## Project Structure

```text
AI_Ecommerce_Customer_Support/
├── agents/
├── database/
├── data/
├── utils/
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

1. Clone the repository.
2. Create a Python virtual environment.
3. Install the required packages.
4. Configure the OPENAI_API_KEY environment variable.
5. Run the Streamlit application.

## Run Application

```bash
streamlit run app.py
```

## Sample Order IDs

- ORD1001
- ORD1002
- ORD1003
- ORD1004

## Disclaimer

This is a demonstration project using sample customer,
product and order data. It is not connected to a real
e-commerce platform or payment gateway.
