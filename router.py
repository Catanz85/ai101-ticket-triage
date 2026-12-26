BILLING = {"refund", "charge", "charged", "invoice", "invoices", "payment", "receipt"}
# T071 ("crashing") and T157 ("crashes") led to the original "crash" rule.
# Whole-word matching needs each form listed separately.
TECHNICAL = {"crash", "crashes", "crashing", "error", "freezes", "sync", "syncing"}
ACCOUNT = {"account", "locked", "login", "password", "pw"}


def words(text):
    """Return unique lowercase words, treating punctuation as a separator."""
    cleaned = ""
    for character in text.lower():
        if character.isalnum():
            cleaned += character
        else:
            cleaned += " "
    return set(cleaned.split())


def route(text):
    """Check billing, technical, then account. Return other if none match."""
    ticket_words = words(text)

    if ticket_words & BILLING:
        return "billing"

    if ticket_words & TECHNICAL:
        return "technical"

    # T020: sign-in code by text; T062: two-factor code.
    # T005: discount codes are not authentication codes.
    if (
        (ticket_words & ACCOUNT)
        or (
            "code" in ticket_words
            and ("text" in ticket_words or "factor" in ticket_words)
            and not ("discount" in ticket_words)
        )
    ):
        return "account"

    return "other"
