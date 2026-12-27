"""Summarize practice data and training-ticket word counts."""

import sys
from math import isclose, sqrt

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


def data_range(values):
    """Return the maximum minus the minimum."""
    if len(values) == 0:
        raise ValueError("Range requires at least one value.")

    return max(values) - min(values)


def variance(values):
    """Return population variance using plain Python."""
    if len(values) == 0:
        raise ValueError("Variance requires at least one value.")

    center = mean(values)
    squared_deviations = [
        (value - center) ** 2 for value in values
    ]

    return sum(squared_deviations) / len(values)


def standard_deviation(values):
    """Return the square root of population variance."""
    return sqrt(variance(values))


def summarize_spread(label, values):
    """Display center and verify spread against NumPy."""
    summarize(label, values)

    python_results = {
        "Range": data_range(values),
        "Population variance": variance(values),
        "Population standard deviation": standard_deviation(values),
    }

    numpy_results = {
        "Range": float(np.ptp(values)),
        "Population variance": float(np.var(values, ddof=0)),
        "Population standard deviation": float(np.std(values, ddof=0)),
    }

    for measure, result in python_results.items():
        reference = numpy_results[measure]

        print(f"Plain Python {measure}: {result}")
        print(f"NumPy {measure}: {reference}")

        if not isclose(
            result, reference, rel_tol=1e-12, abs_tol=1e-12
        ):
            raise AssertionError(
                f"{measure} mismatch: Python={result}, NumPy={reference}"
            )

    print("PASS: Plain Python and NumPy spread results match")

    return python_results


def histogram(values, bin_width=3):
    """Print and return bins for nonnegative integer observations."""
    if len(values) == 0:
        raise ValueError("Histogram requires at least one value.")

    if type(bin_width) is not int or bin_width <= 0:
        raise ValueError("Bin width must be a positive integer.")

    if any(type(value) is not int or value < 0 for value in values):
        raise ValueError(
            "Histogram requires nonnegative integer observations."
        )

    counts = [0] * (max(values) // bin_width + 1)

    for value in values:
        counts[value // bin_width] += 1

    bins = []

    print("=== TRAINING-TICKET WORD-COUNT HISTOGRAM ===")
    print(f"Bin width: {bin_width}")
    print("Each # represents one observation.")

    for index, count in enumerate(counts):
        lower = index * bin_width
        upper = lower + bin_width - 1
        bins.append((lower, upper, count))

        print(f"{lower:3d}-{upper:<3d} | {'#' * count} ({count})")

    total = sum(counts)

    print(f"Histogram total: {total}")

    if total != len(values):
        raise AssertionError("Histogram observation count mismatch.")

    return bins


def spread_main():
    """Execute Lesson 02 without changing Lesson 01 behavior."""
    required_values = [2, 4, 6, 8]

    print("Required practice dataset:", required_values)

    results = summarize_spread(
        "REQUIRED PRACTICE DATASET", required_values
    )

    expected = {
        "Range": 6,
        "Population variance": 5,
        "Population standard deviation": sqrt(5),
    }

    for measure, reference in expected.items():
        if not isclose(
            results[measure], reference,
            rel_tol=1e-12, abs_tol=1e-12
        ):
            raise AssertionError(
                f"{measure} differs from hand calculation."
            )

    print("PASS: Required hand calculations verified")

    dataset_a = [4, 5, 5, 6]
    dataset_b = [1, 3, 7, 9]

    print()
    print("Student-selected comparison dataset A:", dataset_a)
    result_a = summarize_spread("COMPARISON DATASET A", dataset_a)

    print()
    print("Student-selected comparison dataset B:", dataset_b)
    result_b = summarize_spread("COMPARISON DATASET B", dataset_b)

    if mean(dataset_a) != mean(dataset_b):
        raise AssertionError("Comparison means differ.")

    for measure in result_a:
        if result_a[measure] >= result_b[measure]:
            raise AssertionError(
                f"Expected greater spread in dataset B: {measure}"
            )

    print("PASS: Equal means with different spread verified")

    training = load_tickets("train")

    if len(training) != 240:
        raise AssertionError("Expected 240 training tickets.")

    word_counts = [len(words(ticket["text"])) for ticket in training]

    print()
    print("Dataset split: train")
    print("Tokenization: router.words()")
    print("Measure: unique normalized whole words per ticket")
    print("Subgroup splits: none")

    summarize_spread("TRAINING-TICKET WORD COUNTS", word_counts)

    print()
    histogram(word_counts)


if __name__ == "__main__":
    if sys.argv[1:] == ["--spread"]:
        spread_main()
    else:
        main()
