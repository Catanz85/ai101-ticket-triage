"""Tune existing ticket classifiers using a separate tuning population."""

import random


def split_training(tickets):
    """Return (fit, tuning): the first 180 and the last 60 of a seeded shuffle."""
    shuffled = list(tickets)
    random.Random(101).shuffle(shuffled)
    return shuffled[:180], shuffled[180:]


import hashlib
import json
import os

from datetime import datetime, timezone
from pathlib import Path

from classifier import NearestNeighborClassifier
from bayes_classifier import bayes_classify


CANDIDATES = ("k=1", "k=3", "k=5", "k=9", "Bayes")


def require(condition, message):
    """Reject invalid evaluation states."""
    if not condition:
        raise ValueError(message)


def fingerprint(value):
    """Return a deterministic SHA-256 fingerprint of JSON data."""
    encoded = json.dumps(
        value,
        sort_keys=True,
        ensure_ascii=False,
        separators=(",", ":"),
        allow_nan=False,
    ).encode("utf-8")

    return hashlib.sha256(encoded).hexdigest()


def write_json_once(path, value):
    """Create and flush a new evidence record without overwriting."""
    with Path(path).open("x", encoding="utf-8") as stream:
        json.dump(
            value,
            stream,
            indent=2,
            sort_keys=True,
            allow_nan=False,
        )
        stream.write("\n")
        stream.flush()
        os.fsync(stream.fileno())


def checked_split(training):
    """Verify the supplied split without changing its behavior."""
    records = list(training)

    require(
        len(records) == 240,
        "Expected exactly 240 training tickets",
    )

    original = fingerprint(records)
    ids = [ticket["id"] for ticket in records]

    require(
        len(set(ids)) == 240,
        "Training ticket IDs must be unique",
    )

    fit, tuning = split_training(records)

    require(len(fit) == 180, "Expected 180 fit tickets")
    require(len(tuning) == 60, "Expected 60 tuning tickets")

    fit_ids = [ticket["id"] for ticket in fit]
    tuning_ids = [ticket["id"] for ticket in tuning]

    require(
        not set(fit_ids) & set(tuning_ids),
        "Fit and tuning populations overlap",
    )

    require(
        set(fit_ids) | set(tuning_ids) == set(ids),
        "Incomplete training partition",
    )

    require(
        fingerprint(records) == original,
        "Original training records changed",
    )

    return fit, tuning


def classification_error(predictions, actual):
    """Return incorrect count, population and error rate."""
    predictions = list(predictions)
    actual = list(actual)

    require(bool(actual), "Evaluation population is empty")

    require(
        len(predictions) == len(actual),
        "Prediction and label counts differ",
    )

    wrong = sum(
        predicted != expected
        for predicted, expected in zip(predictions, actual)
    )

    return {
        "wrong": wrong,
        "total": len(actual),
        "error": wrong / len(actual),
    }


def make_predictor(candidate, training):
    """Adapt existing classifier interfaces without modifying them."""
    require(
        candidate in CANDIDATES,
        "Unknown candidate",
    )

    records = list(training)

    require(bool(records), "Empty fit population")

    if candidate == "Bayes":
        def predict(text):
            return bayes_classify(
                text, records
            )["prediction"]

        return predict

    k = int(candidate.split("=")[1])
    model = NearestNeighborClassifier(records)

    def predict(text):
        return model.predict(text, k)

    return predict


def evaluate_predictor(predict, examples):
    """Score predictions on a supplied evaluation population."""
    examples = list(examples)

    predictions = [
        predict(ticket["text"])
        for ticket in examples
    ]

    actual = [
        ticket["category"]
        for ticket in examples
    ]

    return classification_error(predictions, actual)


def evaluate_candidate(candidate, fit, examples):
    """Evaluate one candidate using exclusively the supplied fit data."""
    predictor = make_predictor(candidate, fit)

    result = evaluate_predictor(predictor, examples)

    return {
        "candidate": candidate,
        **result,
    }


def evaluate_candidates(fit, tuning):
    """Evaluate all candidates on the same fit and tuning populations."""
    fit = list(fit)
    tuning = list(tuning)

    before_fit = fingerprint(fit)
    before_tuning = fingerprint(tuning)

    results = []

    for candidate in CANDIDATES:
        result = evaluate_candidate(
            candidate, fit, tuning
        )

        require(
            result["total"] == len(tuning),
            "Candidate evaluation population differs",
        )

        require(
            fingerprint(fit) == before_fit,
            "Candidate modified fit records",
        )

        require(
            fingerprint(tuning) == before_tuning,
            "Candidate modified tuning records",
        )

        results.append(result)

    return results


def validate_error_record(record, total=None):
    """Verify that an evaluation record is internally consistent."""
    wrong = record["wrong"]
    population = record["total"]

    require(
        type(wrong) is int and type(population) is int,
        "Wrong count and population must be integers",
    )

    require(
        population > 0 and 0 <= wrong <= population,
        "Invalid wrong count or population",
    )

    require(
        record["error"] == wrong / population,
        "Incorrect recorded error rate",
    )

    if total is not None:
        require(
            population == total,
            "Unexpected evaluation population",
        )


def select_candidate(results):
    """Select minimum wrong count using the approved fixed tie order."""
    results = list(results)

    require(
        len(results) == len(CANDIDATES),
        "Incomplete candidate results",
    )

    require(
        {row["candidate"] for row in results}
        == set(CANDIDATES),
        "Candidate inventory mismatch",
    )

    total = results[0]["total"]

    for row in results:
        validate_error_record(row, total)

    priority = {
        candidate: index
        for index, candidate in enumerate(CANDIDATES)
    }

    winner = min(
        results,
        key=lambda row: (
            row["wrong"],
            priority[row["candidate"]],
        ),
    )

    return winner["candidate"]


def measure_fit_error(fit):
    """Evaluate k=1 on its own fit tickets with self-matching allowed."""
    return evaluate_candidate("k=1", fit, fit)


def render_error_chart(results):
    """Render measured k-error points and identify the minimum."""
    selected = select_candidate(results)

    by_name = {
        row["candidate"]: row
        for row in results
    }

    nearest = [
        by_name[candidate]
        for candidate in CANDIDATES[:-1]
    ]

    maximum = max(row["wrong"] for row in nearest)
    minimum = min(row["wrong"] for row in nearest)
    total = nearest[0]["total"]

    lines = [
        "Tuning error versus k",
        "Error (%)",
    ]

    for level in range(maximum, -1, -1):
        points = []

        for row in nearest:
            if row["wrong"] == level:
                mark = "*" if level == minimum else "o"
            else:
                mark = " "

            points.append(f"{mark:^9}")

        lines.append(
            f"{level / total * 100:7.2f} |"
            + "".join(points)
        )

    lines.append("        +" + "-" * 36)

    lines.append(
        "         "
        + "".join(
            f"{row['candidate']:^9}"
            for row in nearest
        )
    )

    lines.append(
        "         "
        + "".join(
            f"{row['error'] * 100:^9.2f}"
            for row in nearest
        )
    )

    lines.append("Horizontal axis: nearest-neighbor k")
    lines.append("* = lowest measured nearest-neighbor error")
    lines.append("o = other measured nearest-neighbor error")

    bayes = by_name["Bayes"]

    lines.append(
        f"Bayes (not a k value): "
        f"{bayes['wrong']}/{bayes['total']} "
        f"= {bayes['error']:.2%}"
    )

    lines.append("Overall selected candidate: " + selected)

    return "\n".join(lines) + "\n"


def run_tuning(training):
    """Perform training-only tuning and retain selection statistics."""
    records = list(training)

    fit, tuning = checked_split(records)

    print("Evaluating five candidates on the 60 tuning tickets...",
          flush=True)

    results = evaluate_candidates(fit, tuning)

    selected = select_candidate(results)

    print("Measuring k=1 fit error on 180 fit tickets...",
          flush=True)

    fit_error = measure_fit_error(fit)

    selection = {
        "seed": 101,
        "training_count": len(records),
        "fit_count": len(fit),
        "tuning_count": len(tuning),
        "training_sha256": fingerprint(records),
        "fit_ids_sha256": fingerprint(
            [ticket["id"] for ticket in fit]
        ),
        "tuning_ids_sha256": fingerprint(
            [ticket["id"] for ticket in tuning]
        ),
        "candidate_priority": list(CANDIDATES),
        "results": results,
        "selected": selected,
        "fit_error": fit_error,
    }

    validate_selection(records, selection)

    return selection


def validate_selection(training, selection):
    """Verify selection evidence before allowing final evaluation."""
    fit, tuning = checked_split(training)

    require(selection["seed"] == 101, "Seed mismatch")

    require(
        selection["training_count"] == 240
        and selection["fit_count"] == 180
        and selection["tuning_count"] == 60,
        "Selection population mismatch",
    )

    require(
        fingerprint(training) == selection["training_sha256"],
        "Training records differ from selection checkpoint",
    )

    require(
        fingerprint([ticket["id"] for ticket in fit])
        == selection["fit_ids_sha256"],
        "Fit checkpoint mismatch",
    )

    require(
        fingerprint([ticket["id"] for ticket in tuning])
        == selection["tuning_ids_sha256"],
        "Tuning checkpoint mismatch",
    )

    require(
        selection["candidate_priority"] == list(CANDIDATES),
        "Candidate priority changed",
    )

    for row in selection["results"]:
        validate_error_record(row, 60)

    require(
        select_candidate(selection["results"])
        == selection["selected"],
        "Selected candidate does not minimize tuning error",
    )

    validate_error_record(selection["fit_error"], 180)

    require(
        selection["fit_error"]["candidate"] == "k=1",
        "Unexpected fit-error candidate",
    )


def claim_final_attempt(attempt_dir, selection):
    """Create an exclusive persistent final-evaluation attempt."""
    directory = Path(attempt_dir)

    # An existing directory prevents another attempt.
    directory.mkdir(exist_ok=False)

    write_json_once(
        directory / "attempt.json",
        {
            "selected": selection["selected"],
            "selection_sha256": fingerprint(selection),
            "created_utc": datetime.now(
                timezone.utc
            ).isoformat(),
            "policy": "single final test evaluation",
        },
    )


def evaluate_final(
    training,
    selection,
    load_final,
    attempt_dir,
):
    """Evaluate the previously selected candidate exactly once."""
    records = list(training)

    validate_selection(records, selection)

    candidate = selection["selected"]

    # Refit the chosen classifier on all 240 training records
    # before invoking the final dataset loader.
    predictor = make_predictor(candidate, records)

    claim_final_attempt(attempt_dir, selection)

    # Actual held-out access occurs only at this point.
    final_tickets = list(load_final())

    require(
        len(final_tickets) == 60,
        "Expected 60 final test tickets",
    )

    final_ids = [
        ticket["id"] for ticket in final_tickets
    ]

    require(
        len(set(final_ids)) == 60,
        "Final test IDs are not unique",
    )

    require(
        not set(final_ids)
        & {ticket["id"] for ticket in records},
        "Training and final test IDs overlap",
    )

    result = {
        "candidate": candidate,
        "fit_count": len(records),
        "selection_sha256": fingerprint(selection),
        **evaluate_predictor(predictor, final_tickets),
    }

    # Save the result immediately; later documentation
    # failures must not require another evaluation.
    write_json_once(
        Path(attempt_dir) / "final-result.json",
        result,
    )

    return result
