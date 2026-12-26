"""Evaluate ticket predictors without changing classification rules."""

from collections import Counter

from router import route


def predict_router(ticket):
    """Apply the frozen text router to a ticket dictionary."""
    return route(ticket["text"])


def accuracy(predict, tickets):
    """Return the fraction of tickets classified correctly."""
    if not tickets:
        raise ValueError("Accuracy requires at least one ticket.")

    correct = 0

    for ticket in tickets:
        predicted = predict(ticket)

        if predicted == ticket["category"]:
            correct += 1

    return correct / len(tickets)


def misses(predict, tickets):
    """Return structured records for incorrect predictions."""
    incorrect = []

    for ticket in tickets:
        predicted = predict(ticket)
        expected = ticket["category"]

        if predicted != expected:
            incorrect.append({
                "id": ticket["id"],
                "channel": ticket["channel"],
                "text": ticket["text"],
                "expected": expected,
                "predicted": predicted,
            })

    return incorrect


def majority_category(tickets):
    """Return the most common label from the supplied build tickets.

    Ties are resolved by first appearance in the supplied collection.
    """
    if not tickets:
        raise ValueError("A majority category requires at least one ticket.")

    counts = Counter(ticket["category"] for ticket in tickets)

    return counts.most_common(1)[0][0]


def make_baseline(category):
    """Return a predictor that always selects the fixed category."""
    def predict(ticket):
        return category

    return predict


def report(label, predict, tickets):
    """Print accuracy and reconcile correct and incorrect counts."""
    score = accuracy(predict, tickets)
    incorrect = misses(predict, tickets)

    total = len(tickets)
    wrong = len(incorrect)
    correct = total - wrong

    if score != correct / total:
        raise ValueError("Accuracy and miss counts disagree.")

    print(f"\n=== {label} ===")
    print(f"Total tickets: {total}")
    print(f"Correct: {correct}")
    print(f"Incorrect: {wrong}")
    print(f"Accuracy: {correct}/{total} = {score:.2%}")
    print(f"Reconciliation: {correct} + {wrong} = {total}")
    print("PASS: Accuracy and miss counts agree")

    return incorrect


def report_build_errors(incorrect, limit=12):
    """Display a limited sample of structured build errors."""
    sample = incorrect[:limit]

    print("\n=== BUILD ERROR SAMPLE ===")
    print(f"Total build misses: {len(incorrect)}")
    print(f"Displayed build misses: {len(sample)}")

    for number, record in enumerate(sample, start=1):
        print(f"\nError {number}")
        print(f'ID: {record["id"]}')
        print(f'Channel: {record["channel"]}')
        print(f'Text: {record["text"]}')
        print(f'Expected: {record["expected"]}')
        print(f'Predicted: {record["predicted"]}')


def main():
    """Run only the explicitly selected evaluation mode."""
    import argparse

    from tickets import load_tickets

    parser = argparse.ArgumentParser(
        description="Evaluate the frozen ticket router."
    )

    modes = parser.add_mutually_exclusive_group(required=True)

    modes.add_argument(
        "--train",
        action="store_true",
        help="Evaluate build tickets and display build errors.",
    )

    modes.add_argument(
        "--test",
        action="store_true",
        help="Evaluate held-out router and majority baseline.",
    )

    args = parser.parse_args()

    training = load_tickets("train")

    if len(training) != 240:
        raise ValueError(
            f"Expected 240 build tickets, received {len(training)}."
        )

    counts = Counter(ticket["category"] for ticket in training)
    majority = majority_category(training)

    print("=== BUILD LABEL DISTRIBUTION ===")

    for category, count in sorted(counts.items()):
        print(f"{category}: {count}")

    print(f"Total build tickets: {len(training)}")
    print(f"Majority category: {majority}")
    print(f"Majority count: {counts[majority]}")

    if args.train:
        incorrect = report(
            "BUILD ROUTER ACCURACY",
            predict_router,
            training,
        )

        report_build_errors(incorrect)
        return

    if args.test:
        baseline = make_baseline(majority)
        held_out = load_tickets("test")

        if len(held_out) != 60:
            raise ValueError(
                f"Expected 60 held-out tickets, received {len(held_out)}."
            )

        report(
            "HELD-OUT ROUTER ACCURACY",
            predict_router,
            held_out,
        )

        report(
            "HELD-OUT MAJORITY BASELINE",
            baseline,
            held_out,
        )


if __name__ == "__main__":
    main()
