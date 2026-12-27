"""Build fixed bag-of-words count vectors from training text."""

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


if __name__ == "__main__":
    main()
