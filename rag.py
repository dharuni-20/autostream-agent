import json

def load_knowledge():
    with open("data.json", "r") as f:
        return json.load(f)

def fetch_response(user_query):
    data = load_knowledge()
    query = user_query.lower()

    # FIX: handle more variations
    if "price" in query or "pricing" in query or "plan" in query:
        pricing = data["pricing"]
        return f"{pricing['basic']}\n{pricing['pro']}"

    if "refund" in query or "policy" in query or "support" in query:
        return "\n".join(data["policies"])

    return "I can help you with pricing, plans, and features."