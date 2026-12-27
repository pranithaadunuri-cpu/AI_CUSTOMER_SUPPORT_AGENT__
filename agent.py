import json
import re

# Load store data
def load_data(filename):
    with open(filename, "r") as file:
        return json.load(file)


products = load_data("products.json")["products"]
orders = load_data("orders.json")["orders"]
policies = load_data("policies.json")


# Main customer support agent
def get_response(question):

    question = preprocess_text(question)

    # 1. Human support for risky issues
    risky_words = [
        "damaged", "payment problem",
        "wrong product", "complaint",
        "fraud", "angry"
    ]

    if any(word in question for word in risky_words):
        return "This issue needs human assistance. Please contact our support team."
    

    # 2. Check order status
    order_match = re.search(r"\b\d{4}\b", question)

    if "order" in question and order_match:
        order_id = int(order_match.group())

        for order in orders:
            if order["order_id"] == order_id:
                return (
                    f"Your order {order_id} is {order['status']}. "
                    f"Expected delivery: {order['delivery_date']}."
                )

        return "Order not found. Please contact human support."

    # 3. Return policy
    if "return" in question:
        return policies["return_policy"]

    # 4. Refund policy
    if "refund" in question:
        return policies["refund_policy"]

    # 5. Cancellation policy
    if "cancel" in question:
        return policies["cancellation_policy"]

    # 6. Shipping policy
    if "shipping" in question or "delivery" in question:
        return policies["shipping_policy"]

    # 7. Product information
    # Show all available products
    if (
    ("product" in question or "items" in question)
    and any(word in question for word in ["show", "list", "display", "available", "sell"])
) or "what do you sell" in question:
        response = "Available products:\n"

        for product in products:
            response += (
                f"\n{product['name']} - "
                f"Rs. {product['price']}"
            )

        return response
    for product in products:
        if product["name"].lower() in question:
            return (
                f"Product: {product['name']}\n"
                f"Price: Rs. {product['price']}\n"
                f"Category: {product['category']}\n"
                f"Description: {product['description']}"
            )

    # 8. Unknown questions
    return "I'm not sure about this question. Let me connect you with human support."


# Test the agent
if __name__ == "__main__":

    print("AI CUSTOMER SUPPORT AGENT")
    print("Type 'exit' to stop.")

    while True:
        user_question = input("\nYou: ")

        if user_question.lower() == "exit":
            print("Agent: Thank you for contacting us!")
            break

        response = get_response(user_question)

        print("\nAgent:", response)
        # Basic NLP text preprocessing
def preprocess_text(text):
    text = text.lower().strip()

    synonyms = {
        "items": "products",
        "display": "show",
        "list": "show",
        "broken": "damaged",
        "not working": "damaged",
        "money back": "refund",
        "money returned": "refund"
    }

    for word, replacement in synonyms.items():
        text = text.replace(word, replacement)

    return text