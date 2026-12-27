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


def cosine(a, b):
    """Return cosine similarity for compatible finite real vectors.

    A compatible zero vector, including two empty vectors, returns 0.0.
    Invalid inputs retain the established vector validation conventions.
    """
    left, right = _coordinate_pair(a, b)
    length_a = norm(left)
    length_b = norm(right)

    if length_a == 0.0 or length_b == 0.0:
        return 0.0

    return float(dot(left, right) / (length_a * length_b))


def cosine_main():
    """Demonstrate cosine similarity using training data only."""
    def check(label, actual, expected, reference):
        print(
            f"{label}: Python={actual!r}, "
            f"expected={expected!r}, NumPy={float(reference)!r}"
        )
        assert isclose(actual, expected, rel_tol=1e-12, abs_tol=1e-12)
        assert isclose(actual, reference, rel_tol=1e-12, abs_tol=1e-12)
        print("PASS:", label)

    def numpy_cosine(a, b):
        x = np.array(a, dtype=float)
        y = np.array(b, dtype=float)
        denominator = np.linalg.norm(x) * np.linalg.norm(y)

        if denominator == 0.0:
            return 0.0

        return float(np.dot(x, y) / denominator)

    print("=== HAND CALCULATION ===")
    print("A: [1, 2, 2]")
    print("B: [3, 0, 1]")
    print("Products: 3, 0, 2")
    print("Dot product: 5")
    print("Magnitude A: sqrt(1 + 4 + 4) = 3")
    print("Magnitude B: sqrt(9 + 0 + 1) = sqrt(10)")
    print("Denominator: 3 * sqrt(10)")
    print("Cosine ratio: 5 / (3 * sqrt(10))")
    print("Distance: sqrt(4 + 4 + 1) = 3")

    cases = [
        ("P01 Ordinary", [1, 2, 2], [3, 0, 1],
         5 / (3 * sqrt(10)), 3),
        ("P02 Identical", [3, 4], [3, 4], 1, 0),
        ("P03 Doubled", [3, 4], [6, 8], 1, 5),
        ("P04 Tripled", [3, 4], [9, 12], 1, 10),
        ("P05 Orthogonal", [3, 0], [0, 4], 0, 5),
        ("P06 Opposite", [3, 4], [-3, -4], -1, 10),
        ("P07 One zero", [0, 0], [3, 4], 0, 5),
        ("P08 Both zero", [0, 0], [0, 0], 0, 0),
        ("P09 Empty", [], [], 0, 0),
        ("P10 Reordered", [3, 4], [8, 6], 0.96, sqrt(29)),
    ]

    print()
    print("=== PREDETERMINED VECTOR COMPARISONS ===")

    for label, a, b, expected_cosine, expected_distance in cases:
        print()
        print(label)
        print("A:", a)
        print("B:", b)
        print("Dot:", dot(a, b))
        print("Magnitude A:", norm(a))
        print("Magnitude B:", norm(b))
        print("Magnitude product:", norm(a) * norm(b))

        check(
            label + " cosine",
            cosine(a, b),
            expected_cosine,
            numpy_cosine(a, b),
        )

        check(
            label + " distance",
            distance(a, b),
            expected_distance,
            np.linalg.norm(
                np.array(a, dtype=float) - np.array(b, dtype=float)
            ),
        )

    print()
    print("=== P11 PRACTICE TEXT REPETITION ===")

    practice_vocab = build_vocabulary([
        "engine warning light",
        "engine warning",
        "battery warning light",
    ])

    text = "engine warning light"
    a = bag_of_words(text, practice_vocab)
    b = bag_of_words(text + " " + text, practice_vocab)

    print("Vocabulary:", practice_vocab)
    print("Original text:", text)
    print("Repeated text:", text + " " + text)
    print("Original vector:", a.tolist())
    print("Repeated vector:", b.tolist())
    print("Prediction: distance increases from zero to sqrt(3).")
    print("Prediction: cosine remains 1.")

    assert a.tolist() == [0, 1, 1, 1]
    assert b.tolist() == [0, 2, 2, 2]

    check("Original self cosine", cosine(a, a), 1, numpy_cosine(a, a))
    check("Original self distance", distance(a, a), 0, 0)
    check("P11 cosine", cosine(a, b), 1, numpy_cosine(a, b))
    check("P11 distance", distance(a, b), sqrt(3), np.linalg.norm(a - b))

    print()
    print("=== TRAINING-ONLY TICKET APPLICATION ===")

    training = load_tickets("train")
    assert len(training) == 240

    vocab = build_vocabulary(ticket["text"] for ticket in training)
    frozen_vocab = tuple(vocab)
    assert len(vocab) == 688

    ordered = sorted(training, key=lambda ticket: ticket["id"])
    assert len({ticket["id"] for ticket in ordered}) == 240

    reference = ordered[0]
    comparisons = ordered[1:4]

    print("Selection: first four training IDs in sorted order.")
    print("Selection fixed before comparison scores are calculated.")
    print("Vocabulary source: train")
    print("Training tickets:", len(training))
    print("Vocabulary dimensions:", len(vocab))

    ref_vector = bag_of_words(reference["text"], vocab)
    assert reference["id"] == "T001"

    repeated = bag_of_words(
        reference["text"] + " " + reference["text"], vocab
    )

    print()
    print("=== P12 TRAINING TEXT REPETITION ===")
    print("Reference ID:", reference["id"])
    print("Reference text:", reference["text"])
    print("Prediction: distance increases from zero to sqrt(12).")
    print("Prediction: cosine remains 1.")

    np.testing.assert_array_equal(repeated, 2 * ref_vector)

    check(
        "Reference self cosine",
        cosine(ref_vector, ref_vector),
        1,
        numpy_cosine(ref_vector, ref_vector),
    )
    check("Reference self distance", distance(ref_vector, ref_vector), 0, 0)
    check(
        "P12 cosine",
        cosine(ref_vector, repeated),
        1,
        numpy_cosine(ref_vector, repeated),
    )
    check(
        "P12 distance",
        distance(ref_vector, repeated),
        sqrt(12),
        np.linalg.norm(ref_vector - repeated),
    )

    print("Observed repetition results match predictions.")
    print("Positive scaling preserves direction but changes raw counts.")

    print()
    print("=== FIXED THREE-TICKET COMPARISON ===")
    print("Reference:", reference["id"])
    print("Text:", reference["text"])
    print("Counted words:", int(ref_vector.sum()))

    results = []

    for ticket in comparisons:
        vector = bag_of_words(ticket["text"], vocab)
        similarity = cosine(ref_vector, vector)
        separation = distance(ref_vector, vector)

        expected_cosine = numpy_cosine(ref_vector, vector)
        expected_distance = np.linalg.norm(
            ref_vector.astype(float) - vector.astype(float)
        )

        assert isclose(
            similarity, expected_cosine, rel_tol=1e-12, abs_tol=1e-12
        )
        assert isclose(
            separation, expected_distance, rel_tol=1e-12, abs_tol=1e-12
        )
        assert -1e-12 <= similarity <= 1 + 1e-12

        print()
        print("Comparison:", ticket["id"])
        print("Text:", ticket["text"])
        print("Counted words:", int(vector.sum()))
        print("Shared nonzero coordinates:")
        for index, (left, right) in enumerate(zip(ref_vector, vector)):
            if left and right:
                print(f"  {index}: {vocab[index]} ({left}, {right})")

        print("Dot product:", dot(ref_vector, vector))
        print("Reference magnitude:", norm(ref_vector))
        print("Comparison magnitude:", norm(vector))
        print("Cosine similarity:", similarity)
        print("Euclidean distance:", separation)
        print("NumPy cosine:", expected_cosine)
        print("NumPy distance:", float(expected_distance))

        results.append((ticket["id"], similarity, separation))

    cosine_order = sorted(results, key=lambda row: -row[1])
    distance_order = sorted(results, key=lambda row: row[2])

    print()
    print("Cosine ranking, descending:")
    for position, (ticket_id, similarity, _) in enumerate(cosine_order, 1):
        print(f"  {position}. {ticket_id}: {similarity:.12f}")

    print("Euclidean ranking, ascending:")
    for position, (ticket_id, _, separation) in enumerate(distance_order, 1):
        print(f"  {position}. {ticket_id}: {separation:.12f}")

    cosine_ids = [row[0] for row in cosine_order]
    distance_ids = [row[0] for row in distance_order]

    print("Equal scores retain the original fixed comparison order.")

    if cosine_ids == distance_ids:
        print("The two rankings agree for these three selected tickets.")
    else:
        print("The two rankings differ for these three selected tickets.")

    print("Cosine compares direction in the fixed word-count space.")
    print("Distance compares raw coordinate differences.")
    print("Cosine is less sensitive to positive proportional scaling.")
    print("Neither measure establishes semantic understanding.")

    assert tuple(vocab) == frozen_vocab

    print()
    print("=== EXPECTED VALIDATION EXCEPTIONS ===")

    invalid_cases = [
        ("Unequal lengths", [1], [1, 2], ValueError),
        ("Empty mismatch", [], [1], ValueError),
        ("Nested vector", [[1]], [1], ValueError),
        ("Multidimensional", np.array([[1]]), [1], ValueError),
        ("Nonnumeric", ["1"], [1], TypeError),
        ("Boolean", [True], [1], TypeError),
        ("Complex", [1j], [1], TypeError),
        ("Nonfinite", [float("inf")], [1], ValueError),
        ("Invalid beside zero", [0], ["1"], TypeError),
    ]

    for label, a, b, expected in invalid_cases:
        try:
            cosine(a, b)
        except expected as error:
            print(f"PASS: {label}: {type(error).__name__}: {error}")
        else:
            raise AssertionError(f"Expected exception: {label}")

    print("PASS: All 12 predetermined cases verified")
    print("PASS: Fixed training vocabulary preserved")
    print("PASS: Three-ticket rankings completed")
    print("Category labels used: none")
    print("Held-out dataset usage: none")
    print("Classification evaluation: none")


if __name__ == "__main__":
    if sys.argv[1:] == ["--operations"]:
        operations_main()
    elif sys.argv[1:] == ["--cosine"]:
        cosine_main()
    else:
        main()
