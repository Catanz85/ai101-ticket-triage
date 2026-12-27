"""Summarize practice data and training-ticket word counts."""

from math import isclose

import numpy as np

from router import words
from tickets import load_tickets


PRACTICE_VALUES = [2, 3, 4, 5, 28]


def mean(values):
    """Return the arithmetic mean using plain Python."""
    if len(values) == 0:
        raise ValueError("Mean requires at least one value.")

    return sum(values) / len(values)


def median(values):
    """Return the median using plain Python without changing the input."""
    if len(values) == 0:
        raise ValueError("Median requires at least one value.")

    ordered = sorted(values)
    count = len(ordered)
    middle = count // 2

    if count % 2 == 1:
        return ordered[middle]

    return (ordered[middle - 1] + ordered[middle]) / 2


def summarize(label, values):
    """Calculate, display, and verify both statistical measures."""
    python_mean = mean(values)
    python_median = median(values)

    numpy_mean = float(np.mean(values))
    numpy_median = float(np.median(values))

    print(f"=== {label} ===")
    print(f"Observation count: {len(values)}")
    print(f"Plain Python mean: {python_mean}")
    print(f"Plain Python median: {python_median}")
    print(f"NumPy mean: {numpy_mean}")
    print(f"NumPy median: {numpy_median}")

    if not isclose(
        python_mean, numpy_mean, rel_tol=1e-12, abs_tol=1e-12
    ):
        raise AssertionError("Plain Python and NumPy means differ.")

    if not isclose(
        python_median, numpy_median, rel_tol=1e-12, abs_tol=1e-12
    ):
        raise AssertionError("Plain Python and NumPy medians differ.")

    print("PASS: Plain Python and NumPy results match")

    return python_mean, python_median


def main():
    """Verify practice calculations and summarize training tickets."""
    print("Student-selected practice dataset:", PRACTICE_VALUES)

    practice_mean, practice_median = summarize(
        "PRACTICE DATASET", PRACTICE_VALUES
    )

    print("Hand-calculated mean: 8.4")
    print("Hand-calculated median: 4")

    if not isclose(
        practice_mean, 8.4, rel_tol=1e-12, abs_tol=1e-12
    ):
        raise AssertionError("Practice mean differs from hand calculation.")

    if practice_median != 4:
        raise AssertionError("Practice median differs from hand calculation.")

    print("PASS: Hand calculations match both implementations")

    training = load_tickets("train")

    if len(training) != 240:
        raise AssertionError("Expected 240 training tickets.")

    # Preserve the frozen router's definition of a word count.
    # Repeated normalized whole words count only once per ticket.
    word_counts = [len(words(ticket["text"])) for ticket in training]

    print()
    print("Dataset split: train")
    print("Tokenization: router.words()")
    print("Measure: unique normalized whole words per ticket")

    summarize("TRAINING-TICKET WORD COUNTS", word_counts)


if __name__ == "__main__":
    main()
