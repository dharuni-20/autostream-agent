def detect_intent(user_input):
    text = user_input.lower()

    greetings = ["hi", "hello", "hey"]
    buying_signals = ["buy", "want", "interested", "try", "subscribe"]

    for word in greetings:
        if word in text:
            return "greeting"

    for word in buying_signals:
        if word in text:
            return "high_intent"

    return "query"