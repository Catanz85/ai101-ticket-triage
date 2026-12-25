def route(text):
    text = text.lower()

    if "refund" in text:
        return "billing"

    if "crash" in text:
        return "technical"

    if "password" in text:
        return "account"

    return "other"
