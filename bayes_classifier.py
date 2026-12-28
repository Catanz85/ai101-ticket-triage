"""Plain-Python Bayes classification using training-ticket counts."""

from collections import Counter
from math import isfinite


def _tokenize(text):
    """Return distinct normalized whole words."""
    if not isinstance(text, str):
        raise TypeError("text must be a string")

    normalized = "".join(
        character if character.isalnum() else " "
        for character in text.lower()
    )

    return set(normalized.split())


def _training_statistics(training_tickets):
    """Build category populations and binary word-presence counts."""
    records = list(training_tickets)

    if not records:
        raise ValueError("training population is empty")

    category_counts = Counter()
    word_counts = {}
    vocabulary = set()

    for ticket in records:
        category = ticket["category"]

        if not isinstance(category, str) or not category:
            raise ValueError("category must be a nonempty string")

        words = _tokenize(ticket["text"])

        category_counts[category] += 1
        vocabulary.update(words)

        if category not in word_counts:
            word_counts[category] = Counter()

        word_counts[category].update(words)

    return (
        len(records),
        category_counts,
        word_counts,
        vocabulary,
    )


def bayes_scores(text, training_tickets):
    """Return unnormalized scores for known distinct query words."""
    query_words = _tokenize(text)

    (
        total,
        category_counts,
        word_counts,
        vocabulary,
    ) = _training_statistics(training_tickets)

    known_words = sorted(query_words & vocabulary)
    scores = {}

    for category in sorted(category_counts):
        population = category_counts[category]

        score = population / total

        for word in known_words:
            count = word_counts[category][word]

            likelihood = (count + 1) / (population + 2)

            score *= likelihood

        if not isfinite(score) or score < 0:
            raise ArithmeticError("invalid category score")

        scores[category] = score

    return scores


def bayes_classify(text, training_tickets):
    """Return prediction and normalized model confidence scores."""
    scores = bayes_scores(text, training_tickets)
    total = sum(scores.values())

    if not isfinite(total) or total <= 0:
        raise ArithmeticError("cannot normalize category scores")

    confidence = {
        category: score / total
        for category, score in scores.items()
    }

    # Alphabetical ordering makes equal-score ties deterministic.
    prediction = max(
        sorted(confidence),
        key=confidence.__getitem__,
    )

    return {
        "prediction": prediction,
        "confidence": confidence,
    }
