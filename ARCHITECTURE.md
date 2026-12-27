# Architecture

## Overview
AI Customer Support Agent that answers customer queries about orders, products, and policies.

## Components
- app.py: Streamlit user interface, chat input and output
- agent.py: AI logic, understands user intent and generates reply
- orders.json: Order details and tracking data
- products.json: Product details and prices
- policies.json: Return, refund, and delivery policies
- README.md: Project description and setup steps

## Data Flow
User question -> app.py -> agent.py -> checks intent
-> reads orders.json / products.json / policies.json
-> returns answer to user in chat

## Tech Stack
- Python
- Streamlit
- JSON files for data storage
