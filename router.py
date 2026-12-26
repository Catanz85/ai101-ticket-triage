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


def _promotion_rules(ticket_words, derived_facts, trace):
    """Apply promotional rules in dependency order."""

    # T005, T098, T251 and T279 support promotional language.
    if ticket_words & {"discount", "promo"}:
        derived_facts.add("promotion_detected")
        trace.append("identify_promotion")

    # Commercial context alone cannot establish promotion billing.
    if (
        "promotion_detected" in derived_facts
        and ticket_words & {"checkout", "pay", "plan", "off"}
    ):
        trace.append("promotion_billing")
        return "billing"

    return None


def route_with_trace(text):
    """Return the final category and successful rules in firing order."""
    ticket_words = words(text)
    derived_facts = set()
    trace = []

    # Preserve existing first-match routing priority.
    # Billing takes priority because payment and charge problems
    # may also mention technical errors or customer accounts
    # (T147, T230, T272).
    if ticket_words & BILLING:
        trace.append("billing_keyword")
        return "billing", trace

    # Technical issues retain priority over broader account keywords.
    if ticket_words & TECHNICAL:
        trace.append("technical_keyword")
        return "technical", trace

    if ticket_words & ACCOUNT:
        trace.append("account_keyword")
        return "account", trace

    # T020: sign-in code by text; T062: two-factor code.
    # T005: discount codes are not authentication codes.
    if (
        "code" in ticket_words
        and ("text" in ticket_words or "factor" in ticket_words)
        and not ("discount" in ticket_words)
    ):
        trace.append("account_verification_code")
        return "account", trace

    # Forward chaining is attempted before the original fallback.
    category = _promotion_rules(ticket_words, derived_facts, trace)

    if category is not None:
        return category, trace

    trace.append("other_default")
    return "other", trace


def route(text):
    """Preserve the original category-only routing interface."""
    category, _ = route_with_trace(text)
    return category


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
