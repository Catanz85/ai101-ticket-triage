"""Build fixed bag-of-words count vectors from training text."""

import sys
from math import isclose, isfinite, sqrt
from numbers import Integral, Real

import numpy as np

from stats import summarize_spread
from tickets import load_tickets


def tokenize(text):
    """Normalize text like router.words(), retaining repeated tokens."""
    cleaned = "".join(
        character if character.isalnum() else " "
        for character in text.lower()
    )
    return cleaned.split()


def build_vocabulary(texts):
    """Return unique vocabulary words in deterministic sorted order."""
    vocabulary = set()

    for text in texts:
        vocabulary.update(tokenize(text))

    return sorted(vocabulary)


def bag_of_words(text, vocab):
    """Return integer counts using the supplied vocabulary order."""
    positions = {
        word: index for index, word in enumerate(vocab)
    }

    vector = np.zeros(len(vocab), dtype=np.int64)

    for token in tokenize(text):
        if token in positions:
            vector[positions[token]] += 1

    return vector


def main():
    """Demonstrate count vectors and validate dataset dimensions."""
    practice_texts = [
        "engine warning light",
        "engine warning",
        "battery warning light",
    ]

    practice_vocab = build_vocabulary(practice_texts)

    assert practice_vocab == [
        "battery", "engine", "light", "warning"
    ]

    print("=== PRACTICE VOCABULARY ===")
    print("Vocabulary size:", len(practice_vocab))
    print("Vocabulary order:", practice_vocab)

    practice_cases = [
        ("engine warning light", [0, 1, 1, 1]),
        ("engine warning", [0, 1, 0, 1]),
        ("battery warning light", [1, 0, 1, 1]),
        ("engine engine warning", [0, 2, 0, 1]),
        ("engine turbo warning", [0, 1, 0, 1]),
        ("warning engine light", [0, 1, 1, 1]),
        ("turbo turbo", [0, 0, 0, 0]),
        ("", [0, 0, 0, 0]),
    ]

    for text, expected in practice_cases:
        vector = bag_of_words(text, practice_vocab)

        assert vector.shape == (len(practice_vocab),)
        assert vector.tolist() == expected

        print(f"{text!r} -> {vector.tolist()}")

    repeated = bag_of_words(
        "engine engine warning", practice_vocab
    )

    print("Repeated-word nonzero positions:")

    for index in np.flatnonzero(repeated):
        print(
            f"  {index}: {practice_vocab[index]} "
            f"= {repeated[index]}"
        )

    print("PASS: Practice vectors match hand calculations")
    print("PASS: Repetition and unknown-word handling verified")
    print("PASS: Reordered text preserves counts")

    training = load_tickets("train")
    assert len(training) == 240

    # Build exclusively from training text, before loading test data.
    vocab = build_vocabulary(
        ticket["text"] for ticket in training
    )

    frozen_vocab = tuple(vocab)

    assert vocab == sorted(set(vocab))
    assert len(vocab) > 0

    print()
    print("=== TRAINING VOCABULARY ===")
    print("Vocabulary source: train")
    print("Training tickets:", len(training))
    print("Vocabulary size:", len(vocab))
    print("Vocabulary order:", vocab)

    training_vectors = [
        bag_of_words(ticket["text"], vocab)
        for ticket in training
    ]

    assert all(
        vector.shape == (len(vocab),)
        for vector in training_vectors
    )

    assert tuple(vocab) == frozen_vocab

    first_vector = training_vectors[0]

    print()
    print("=== FIRST TRAINING TICKET ===")
    print("Ticket ID:", training[0]["id"])
    print("Ticket text:", training[0]["text"])
    print("Vector:", first_vector.tolist())
    print("Nonzero entries:")

    for index in np.flatnonzero(first_vector):
        print(
            f"  {index}: {vocab[index]} "
            f"= {first_vector[index]}"
        )

    nonzero_counts = [
        int(np.count_nonzero(vector))
        for vector in training_vectors
    ]

    print()
    print("=== TRAINING NONZERO ENTRY COUNTS ===")
    print("Total nonzero entries:", sum(nonzero_counts))
    print("Minimum:", min(nonzero_counts))
    print("Maximum:", max(nonzero_counts))

    summarize_spread(
        "NONZERO ENTRIES PER TRAINING TICKET",
        nonzero_counts,
    )

    print("PASS: All 240 training vector dimensions verified")

    # Held-out texts are transformed only with the fixed vocabulary.
    held_out = load_tickets("test")
    assert len(held_out) == 60

    held_out_vectors = [
        bag_of_words(ticket["text"], vocab)
        for ticket in held_out
    ]

    assert all(
        vector.shape == (len(vocab),)
        for vector in held_out_vectors
    )

    assert tuple(vocab) == frozen_vocab

    print()
    print("=== HELD-OUT DIMENSION VALIDATION ===")
    print("Held-out tickets:", len(held_out))
    print("Entries per vector:", len(vocab))
    print("PASS: All 60 held-out vector dimensions verified")
    print("PASS: Training vocabulary remains unchanged")
    print("PASS: All 300 vectors have identical dimensions")
    print("Labels used for representation: none")
    print("Held-out vocabulary statistics: none")
    print("Classification performance evaluation: none")


def _coordinates(vector):
    """Validate a one-dimensional finite real numeric vector."""
    if not isinstance(vector, (list, tuple, np.ndarray)):
        raise TypeError("Expected a list, tuple, or NumPy array")

    if isinstance(vector, np.ndarray) and vector.ndim != 1:
        raise ValueError("Expected a one-dimensional vector")

    values = []

    for value in vector:
        if isinstance(value, (list, tuple, np.ndarray)):
            raise ValueError("Nested coordinates are not supported")

        if isinstance(value, (bool, np.bool_)):
            raise TypeError("Boolean coordinates are not supported")

        if isinstance(value, Integral):
            values.append(int(value))
        elif isinstance(value, Real):
            number = float(value)

            if not isfinite(number):
                raise ValueError("Coordinates must be finite")

            values.append(number)
        else:
            raise TypeError("Coordinates must be real numbers")

    return values


def _coordinate_pair(a, b):
    """Validate two vectors with matching dimensions."""
    left = _coordinates(a)
    right = _coordinates(b)

    if len(left) != len(right):
        raise ValueError("Vectors must have equal lengths")

    return left, right


def dot(a, b):
    """Return the sum of corresponding coordinate products."""
    left, right = _coordinate_pair(a, b)
    return sum(x * y for x, y in zip(left, right))


def norm(a):
    """Return the Euclidean magnitude from the origin."""
    values = _coordinates(a)
    return sqrt(sum(value * value for value in values))


def distance(a, b):
    """Return the Euclidean distance between vector endpoints."""
    left, right = _coordinate_pair(a, b)
    return sqrt(sum((x - y) ** 2 for x, y in zip(left, right)))


def operations_main():
    """Demonstrate and validate Lesson 04 vector operations."""
    def check(label, actual, expected, reference):
        print(
            f"{label}: Python={actual!r}, "
            f"expected={expected!r}, NumPy={float(reference)!r}"
        )

        assert isclose(actual, expected, rel_tol=1e-12, abs_tol=1e-12)
        assert isclose(actual, reference, rel_tol=1e-12, abs_tol=1e-12)

        print("PASS:", label)

    cases = [
        ("Two-entry", [3, 4], [6, 8], 50, 5, 10, 5),
        ("Three-entry", [1, 2, 2], [3, 0, 1], 5, 3, sqrt(10), 3),
    ]

    for label, a, b, d, na, nb, dist in cases:
        print()
        print(f"=== {label.upper()} CASE ===")
        print("A:", a)
        print("B:", b)

        products = [x * y for x, y in zip(a, b)]
        squares_a = [x * x for x in a]
        squares_b = [y * y for y in b]
        differences = [x - y for x, y in zip(a, b)]
        squared_differences = [x * x for x in differences]

        print("Coordinate products:", products)
        print("Sum of products:", sum(products))
        print("A squared coordinates:", squares_a)
        print("A square sum:", sum(squares_a))
        print("B squared coordinates:", squares_b)
        print("B square sum:", sum(squares_b))
        print("Coordinate differences:", differences)
        print("Squared differences:", squared_differences)
        print("Difference square sum:", sum(squared_differences))

        x = np.array(a, dtype=float)
        y = np.array(b, dtype=float)

        check("Dot product", dot(a, b), d, np.dot(x, y))
        check("Magnitude A", norm(a), na, np.linalg.norm(x))
        check("Magnitude B", norm(b), nb, np.linalg.norm(y))
        check("Distance", distance(a, b), dist, np.linalg.norm(x - y))

    print()
    print("=== SCALING AND COORDINATE ORDER ===")

    a = [3, 4]
    b = [6, 8]
    doubled_a = [2 * x for x in a]
    doubled_b = [2 * x for x in b]

    x = np.array(doubled_a, dtype=float)
    y = np.array(doubled_b, dtype=float)

    check("Doubled dot", dot(doubled_a, doubled_b), 200, np.dot(x, y))
    check("Doubled norm A", norm(doubled_a), 10, np.linalg.norm(x))
    check("Doubled norm B", norm(doubled_b), 20, np.linalg.norm(y))
    check(
        "Doubled distance",
        distance(doubled_a, doubled_b),
        10,
        np.linalg.norm(x - y),
    )

    reordered = [8, 6]
    x = np.array(a, dtype=float)
    y = np.array(reordered, dtype=float)

    check("Reordered dot", dot(a, reordered), 48, np.dot(x, y))
    check(
        "Reordered distance",
        distance(a, reordered),
        sqrt(29),
        np.linalg.norm(x - y),
    )

    assert norm(reordered) == norm(b)
    assert dot(a[::-1], b[::-1]) == dot(a, b)
    assert distance(a[::-1], b[::-1]) == distance(a, b)

    print("PASS: Consistent coordinate permutation preserves results")

    print()
    print("=== PRACTICE WORD-COUNT REPETITION ===")

    practice_vocab = build_vocabulary([
        "engine warning light",
        "engine warning",
        "battery warning light",
    ])

    text = "engine warning light"
    repeated = text + " " + text

    original = bag_of_words(text, practice_vocab)
    doubled = bag_of_words(repeated, practice_vocab)

    print("Vocabulary:", practice_vocab)
    print("Original text:", text)
    print("Repeated text:", repeated)
    print("Original vector:", original.tolist())
    print("Repeated vector:", doubled.tolist())

    assert original.tolist() == [0, 1, 1, 1]
    assert doubled.tolist() == [0, 2, 2, 2]

    check(
        "Practice repetition distance",
        distance(original, doubled),
        sqrt(3),
        np.linalg.norm(original - doubled),
    )

    print()
    print("=== TRAINING TICKET REPETITION ===")

    training = load_tickets("train")
    assert len(training) == 240

    vocab = build_vocabulary(ticket["text"] for ticket in training)
    frozen = tuple(vocab)
    assert len(vocab) == 688

    ticket = training[0]
    assert ticket["id"] == "T001"

    text = ticket["text"]
    original = bag_of_words(text, vocab)
    doubled = bag_of_words(text + " " + text, vocab)

    np.testing.assert_array_equal(doubled, 2 * original)
    assert tuple(vocab) == frozen

    print("Vocabulary source: train")
    print("Vocabulary size:", len(vocab))
    print("Ticket ID:", ticket["id"])
    print("Original text:", text)
    print("Original and repeated nonzero coordinates:")

    for index in np.flatnonzero(original):
        print(
            f"  {index}: {vocab[index]} "
            f"{original[index]} -> {doubled[index]}"
        )

    check(
        "T001 repetition distance",
        distance(original, doubled),
        sqrt(12),
        np.linalg.norm(original - doubled),
    )

    print("PASS: Fixed vocabulary and doubled counts verified")
    print("Same word pattern does not imply identical raw counts.")
    print("Positive raw distance does not prove unrelated words.")
    print("Held-out dataset usage: none")
    print("Classification evaluation: none")

    print()
    print("=== EXPECTED VALIDATION EXCEPTIONS ===")

    invalid_cases = [
        ("Unequal lengths", lambda: dot([1], [1, 2]), ValueError),
        ("Nested vector", lambda: norm([[1, 2]]), ValueError),
        ("Non-numeric", lambda: norm(["1"]), TypeError),
        ("Non-finite", lambda: norm([float("inf")]), ValueError),
        ("Boolean", lambda: norm([True]), TypeError),
    ]

    for label, operation, expected in invalid_cases:
        try:
            operation()
        except expected as error:
            print(f"PASS: {label}: {type(error).__name__}: {error}")
        else:
            raise AssertionError(f"Expected exception: {label}")

    print("PASS: All Lesson 04 demonstration checks completed")


if __name__ == "__main__":
    if sys.argv[1:] == ["--operations"]:
        operations_main()
    else:
        main()
