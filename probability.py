"""Estimate ticket probabilities directly from training counts."""

import numpy as np

from vectors import tokenize


def _normalize_word(word):
    """Require one normalized word, not a phrase."""
    if not isinstance(word, str):
        raise ValueError("word must be a string")

    tokens = tokenize(word)

    if len(tokens) != 1:
        raise ValueError("word must contain exactly one token")

    return tokens[0]


def _validate_category(category):
    if not isinstance(category, str) or not category:
        raise ValueError("category must be a nonempty string")


def _counts(
    tickets,
    *,
    word=None,
    category=None,
    population="all",
    backend="python",
):
    """Return the event count and conditioning population count."""

    if backend not in ("python", "numpy"):
        raise ValueError("backend must be python or numpy")

    if population not in ("all", "category", "word"):
        raise ValueError("invalid conditioning population")

    records = list(tickets)

    if backend == "python":
        numerator = 0
        denominator = 0

        for ticket in records:
            category_match = (
                category is None
                or ticket["category"] == category
            )

            word_match = (
                word is None
                or word in tokenize(ticket["text"])
            )

            if population == "category":
                eligible = category_match
            elif population == "word":
                eligible = word_match
            else:
                eligible = True

            if eligible:
                denominator += 1

                if category_match and word_match:
                    numerator += 1

        return numerator, denominator

    # NumPy implementation: count Boolean masks.
    category_mask = np.array(
        [
            category is None
            or ticket["category"] == category
            for ticket in records
        ],
        dtype=bool,
    )

    word_mask = np.array(
        [
            word is None
            or word in tokenize(ticket["text"])
            for ticket in records
        ],
        dtype=bool,
    )

    if population == "category":
        population_mask = category_mask
    elif population == "word":
        population_mask = word_mask
    else:
        population_mask = np.ones(len(records), dtype=bool)

    event_mask = (
        population_mask & category_mask & word_mask
    )

    return (
        int(np.count_nonzero(event_mask)),
        int(np.count_nonzero(population_mask)),
    )


def _probability(numerator, denominator):
    if denominator == 0:
        raise ValueError("probability population is empty")

    return numerator / denominator


def prior(category, tickets, *, backend="python"):
    """Return P(category) over all supplied training tickets."""

    _validate_category(category)

    return _probability(
        *_counts(
            tickets,
            category=category,
            population="all",
            backend=backend,
        )
    )


def p_word_given_category(
    word, category, tickets, *, backend="python"
):
    """Return P(word occurrence | category)."""

    word = _normalize_word(word)
    _validate_category(category)

    return _probability(
        *_counts(
            tickets,
            word=word,
            category=category,
            population="category",
            backend=backend,
        )
    )


def p_category_given_word(
    category, word, tickets, *, backend="python"
):
    """Return P(category | word occurrence)."""

    word = _normalize_word(word)
    _validate_category(category)

    return _probability(
        *_counts(
            tickets,
            word=word,
            category=category,
            population="word",
            backend=backend,
        )
    )
