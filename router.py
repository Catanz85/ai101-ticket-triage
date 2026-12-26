def route(text):
    text = text.lower()

    if text.find("refund") >= 0:
        return "billing"

    if text.find("crash") >= 0:
        return "technical"

    if text.find("password") >= 0:
        return "account"

    return "other"
