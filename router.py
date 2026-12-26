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

    # First-match priority: billing > technical > account > other.
    # Billing takes priority because payment and charge problems
    # may also mention technical errors or customer accounts
    # (T147, T230, T272).
    # Technical issues retain priority over broader account
    # keywords to preserve the established routing policy.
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


if __name__ == "__main__":
    from collections import Counter
    from tickets import load_tickets

    training = load_tickets("train")
    assert len(training) == 240

    counts = Counter()
    allowed = {"billing", "technical", "account", "other"}

    for ticket in training:
        category = route(ticket["text"])

        assert isinstance(category, str)
        assert category in allowed

        marker = "other-default" if category == "other" else category
        counts[marker] += 1

    total = sum(counts.values())

    print("=== BUILD DATA ROUTING COVERAGE ===")
    print("Dataset: train")

    for category in ("billing", "technical", "account", "other-default"):
        print(f"{category}: {counts[category]}")

    print(f"total build tickets: {len(training)}")
    print(f"count reconciliation: {total} == {len(training)}")

    assert total == len(training) == 240

    print("PASS: Coverage counts reconcile")
