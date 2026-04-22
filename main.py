from intent import detect_intent
from rag import fetch_response
from tools import mock_lead_capture


def run_agent():
    print("AutoStream Assistant: Hi! How can I help you today?\n")

    # Memory (state)
    user_data = {
        "intent": None,
        "name": None,
        "email": None,
        "platform": None,
        "lead_mode": False
    }

    while True:
        user_input = input("You: ").strip()

        if not user_input:
            print("Bot: Please type something so I can help you.\n")
            continue

        # Detect intent only if not already in lead flow
        if not user_data["lead_mode"]:
            intent = detect_intent(user_input)
            user_data["intent"] = intent
        else:
            intent = "high_intent"

        # 1. Greeting
        if intent == "greeting" and not user_data["lead_mode"]:
            print("Bot: Hello! You can ask me about pricing, plans, or features.\n")

        # 2. Query (RAG)
        elif intent == "query" and not user_data["lead_mode"]:
            response = fetch_response(user_input)
            print("Bot:", response, "\n")

        # 3. High Intent → Lead Flow
        elif intent == "high_intent":

            if not user_data["lead_mode"]:
                print("Bot: Awesome! The Pro plan is a great choice 🚀")
                print("Bot: Let me collect a few details to get you started.\n")
                user_data["lead_mode"] = True

            # Smooth sequential questioning
            if not user_data["name"]:
                user_data["name"] = input("Bot: Your name: ").strip()

            if not user_data["email"]:
                user_data["email"] = input("Bot: Your email: ").strip()

            if not user_data["platform"]:
                user_data["platform"] = input("Bot: Your content platform (YouTube/Instagram): ").strip()

            # Final tool execution
            if user_data["name"] and user_data["email"] and user_data["platform"]:
                mock_lead_capture(
                    user_data["name"],
                    user_data["email"],
                    user_data["platform"]
                )

                print("Bot: Thanks! Our team will contact you soon.\n")
                break


if __name__ == "__main__":
    run_agent()