"""Verify Bayes' rule using one word of training evidence."""

from math import isclose

from probability import (
    prior,
    p_word_given_category,
    p_category_given_word,
)
from tickets import load_tickets
from vectors import tokenize


if __name__ == "__main__":
    word = "account"
    category = "billing"

    records = load_tickets("train")

    total_count = len(records)

    category_rows = [
        ticket for ticket in records
        if ticket["category"] == category
    ]

    word_rows = [
        ticket for ticket in records
        if word in tokenize(ticket["text"])
    ]

    joint_rows = [
        ticket for ticket in word_rows
        if ticket["category"] == category
    ]

    category_count = len(category_rows)
    word_count = len(word_rows)
    joint_count = len(joint_rows)

    prior_probability = prior(
        category, records, backend="python"
    )

    likelihood = p_word_given_category(
        word, category, records, backend="python"
    )

    evidence = word_count / total_count

    posterior = (
        prior_probability * likelihood / evidence
    )

    direct_probability = p_category_given_word(
        category, word, records, backend="python"
    )

    direct_recount = joint_count / word_count

    print("One-word Bayes verification")
    print(f"Category: {category}")
    print(f"Evidence word: {word}")
    print(f"Training tickets: {total_count}")

    print()
    print("Training counts")
    print(f"Category tickets: {category_count}")
    print(f"Word tickets: {word_count}")
    print(f"Joint tickets: {joint_count}")

    print()
    print("Direct row-by-row recount")

    for ticket in word_rows:
        print(
            f'{ticket["id"]} | '
            f'{ticket["category"]} | '
            f'{ticket["text"]}'
        )

    print()
    print("Probability components")

    print(
        f"Prior P({category}): "
        f"{category_count}/{total_count} = "
        f"{prior_probability:.12f}"
    )

    print(
        f"Likelihood P({word} | {category}): "
        f"{joint_count}/{category_count} = "
        f"{likelihood:.12f}"
    )

    print(
        f"Evidence P({word}): "
        f"{word_count}/{total_count} = "
        f"{evidence:.12f}"
    )

    print()
    print("Bayes substitution")

    print(
        f"({category_count}/{total_count}) * "
        f"({joint_count}/{category_count}) / "
        f"({word_count}/{total_count})"
    )

    print(
        f"Bayes posterior P({category} | {word}): "
        f"{posterior:.12f}"
    )

    print(
        f"Direct conditional helper: "
        f"{direct_probability:.12f}"
    )

    print(
        f"Direct row recount: "
        f"{joint_count}/{word_count} = "
        f"{direct_recount:.12f}"
    )

    print()
    print(f"Prior: {prior_probability:.6%}")
    print(f"Posterior: {posterior:.6%}")

    change = (posterior - prior_probability) * 100

    print(f"Change: {change:+.6f} percentage points")

    comparisons = (
        (
            "Prior versus direct count",
            prior_probability,
            category_count / total_count,
        ),
        (
            "Likelihood versus direct count",
            likelihood,
            joint_count / category_count,
        ),
        (
            "Bayes versus conditional helper",
            posterior,
            direct_probability,
        ),
        (
            "Bayes versus direct row recount",
            posterior,
            direct_recount,
        ),
    )

    print()

    for label, calculated, expected in comparisons:
        if not isclose(
            calculated,
            expected,
            rel_tol=1e-12,
            abs_tol=0.0,
        ):
            raise AssertionError(
                f"{label}: {calculated!r} != {expected!r}"
            )

        print(f"PASS: {label}")

    print("PASS: One-word Bayes verification")
