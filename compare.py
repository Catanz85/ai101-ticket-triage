"""Compare the frozen rule router and accepted Bayes classifier.

The controlled project runner performs one paired comparison. Direct
execution only displays the previously saved artifact; it does not
load tickets or invoke a classifier.
"""
import copy
import hashlib
import json
import os
import sys
from collections import Counter
from pathlib import Path

CATEGORIES = frozenset(("account", "billing", "other", "technical"))
OUTCOMES = (
    "both correct",
    "both wrong",
    "only rule router wrong",
    "only classifier wrong",
)
SELECTION_SHA256 = "31a42a77491619f1c778d694156168604f45b3b5beadb7374d3b8efc995f2a4c"
BASE_COMMIT = "34eccdf85c9690624b82c3ad54143566e98f5205"
ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "outputs" / "lesson-11"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def fingerprint(value):
    content = json.dumps(
        value, sort_keys=True, ensure_ascii=False,
        separators=(",", ":"), allow_nan=False,
    ).encode("utf-8")
    return hashlib.sha256(content).hexdigest()


def checked_records(records, count):
    """Validate population size, unique IDs, labels and text."""
    rows = list(records)
    require(count > 0 and len(rows) == count, "population size mismatch")
    ids = set()
    for row in rows:
        require(isinstance(row, dict), "record must be a dictionary")
        ident = row.get("id")
        require(isinstance(ident, str) and bool(ident.strip()), "invalid ID")
        require(ident not in ids, "duplicate ID")
        ids.add(ident)
        require(isinstance(row.get("text"), str), "invalid ticket text")
        require(row.get("category") in CATEGORIES, "invalid expected category")
    return rows


def outcome(expected, rule, bayes):
    require(all(v in CATEGORIES for v in (expected, rule, bayes)),
            "invalid category")
    if rule == expected and bayes == expected:
        return OUTCOMES[0]
    if rule != expected and bayes != expected:
        return OUTCOMES[1]
    if rule != expected:
        return OUTCOMES[2]
    return OUTCOMES[3]


def summarize(rows):
    """Derive all counts independently from the paired predictions."""
    require(bool(rows), "empty comparison")
    checked_records(
        [{"id": r["id"], "text": r["text"], "category": r["expected"]}
         for r in rows],
        len(rows),
    )
    groups = Counter({name: 0 for name in OUTCOMES})
    for row in rows:
        actual = outcome(row["expected"], row["rule"], row["bayes"])
        require(row["outcome"] == actual, "outcome does not match predictions")
        groups[actual] += 1
    total = len(rows)
    rule_correct = sum(r["rule"] == r["expected"] for r in rows)
    bayes_correct = sum(r["bayes"] == r["expected"] for r in rows)
    require(sum(groups.values()) == total, "group reconciliation failed")
    require(rule_correct == groups[OUTCOMES[0]] + groups[OUTCOMES[3]],
            "rule count reconciliation failed")
    require(bayes_correct == groups[OUTCOMES[0]] + groups[OUTCOMES[2]],
            "Bayes count reconciliation failed")
    return {
        "total": total,
        "groups": dict(groups),
        "rule": {"correct": rule_correct, "wrong": total - rule_correct,
                 "accuracy": rule_correct / total},
        "bayes": {"correct": bayes_correct, "wrong": total - bayes_correct,
                  "accuracy": bayes_correct / total},
        "accuracy_difference": (bayes_correct - rule_correct) / total,
    }


def paired_rows(test_records, rule_predict, bayes_predict, count):
    """Pass exactly the same text once to each predictor per test record."""
    rows = checked_records(test_records, count)
    before = fingerprint(rows)
    result = []
    for row in rows:
        text = row["text"]
        rule = rule_predict(text)
        bayes = bayes_predict(text)
        result.append({
            "id": row["id"], "text": text, "expected": row["category"],
            "rule": rule, "bayes": bayes,
            "outcome": outcome(row["category"], rule, bayes),
        })
    require(fingerprint(rows) == before, "test records changed")
    return result


def write_once(path, value):
    """Exclusive evidence write, flushed to disk; never overwrite."""
    with Path(path).open("x", encoding="utf-8") as stream:
        json.dump(value, stream, ensure_ascii=False, indent=2,
                  sort_keys=True, allow_nan=False)
        stream.write("\n")
        stream.flush()
        os.fsync(stream.fileno())


def run_once(load_training, load_test, rule_predict, bayes_predict,
             attempt_dir, expected_training_sha, train_count=240,
             test_count=60, selection_sha=None):
    """Claim a persistent attempt before loading held-out records.

    A failed or interrupted claim deliberately cannot be retried.
    Synthetic callers supply temporary paths and in-memory loaders.
    """
    attempt = Path(attempt_dir)
    require(not attempt.exists() and not attempt.is_symlink(),
            "comparison already attempted; do not repeat")
    training = checked_records(load_training(), train_count)
    training_sha = fingerprint(training)
    require(training_sha == expected_training_sha,
            "training differs from accepted checkpoint")
    # mkdir is exclusive even if two invocations race.
    attempt.mkdir(exist_ok=False)
    write_once(attempt / "attempt.json", {
        "policy": "one paired comparison; no tuning",
        "candidate": "Bayes", "training_count": train_count,
        "training_sha256": training_sha,
        "selection_sha256": selection_sha,
    })
    test = checked_records(load_test(), test_count)
    train_ids = {row["id"] for row in training}
    require(not train_ids.intersection(row["id"] for row in test),
            "training and test IDs overlap")
    # Give Bayes training only. Neither predictor receives the expected
    # label or ID of the test record, and no channel is used for analysis.
    train_for_bayes = copy.deepcopy(training)
    calls = Counter()
    def predict_rule(text):
        calls["rule"] += 1
        return rule_predict(text)
    def predict_bayes(text):
        calls["bayes"] += 1
        return bayes_predict(text, train_for_bayes)
    rows = paired_rows(test, predict_rule, predict_bayes, test_count)
    require(fingerprint(train_for_bayes) == training_sha,
            "Bayes modified training records")
    require(fingerprint(training) == training_sha, "training records changed")
    require(dict(calls) == {"rule": test_count, "bayes": test_count},
            "prediction count mismatch")
    payload = {
        "candidate": "Bayes", "training_count": train_count,
        "training_sha256": training_sha, "selection_sha256": selection_sha,
        "test_count": test_count, "prediction_calls": dict(calls),
        "rows": rows, "summary": summarize(rows),
    }
    artifact = {"payload": payload, "sha256": fingerprint(payload)}
    validate_artifact(artifact)
    write_once(attempt / "comparison.json", artifact)
    return artifact


def validate_artifact(artifact):
    payload = artifact["payload"]
    require(artifact["sha256"] == fingerprint(payload), "artifact checksum mismatch")
    require(payload["candidate"] == "Bayes", "candidate mismatch")
    require(payload["test_count"] == len(payload["rows"]), "test count mismatch")
    require(payload["prediction_calls"] == {
        "rule": payload["test_count"], "bayes": payload["test_count"]},
        "recorded invocation counts mismatch")
    require(payload["summary"] == summarize(payload["rows"]), "summary mismatch")
    return payload


def print_report(artifact):
    payload = validate_artifact(artifact)
    summary = payload["summary"]
    print("=== ONE PAIRED COMPARISON ===")
    print("Training count:", payload["training_count"])
    print("Test count:", summary["total"])
    print("Training fingerprint:", payload["training_sha256"])
    print("Selection fingerprint:", payload["selection_sha256"])
    print("Prediction calls:", payload["prediction_calls"])
    print("Artifact fingerprint:", artifact["sha256"])
    for name in ("rule", "bayes"):
        result = summary[name]
        print(f"{name}: correct={result['correct']}/{summary['total']}, "
              f"wrong={result['wrong']}/{summary['total']}, "
              f"accuracy={result['accuracy']:.2%}")
    print(f"Bayes minus rule: {summary['accuracy_difference'] * 100:+.2f} percentage points")
    for name in OUTCOMES:
        print(f"{name}: {summary['groups'][name]}")
    print("=== ALL PAIRED PREDICTIONS (JSON lines) ===")
    for row in payload["rows"]:
        print(json.dumps({key: row[key] for key in
                          ("id", "expected", "rule", "bayes", "outcome")},
                         ensure_ascii=False))
    print("=== ALL ERROR TICKET WORDING (JSON lines) ===")
    for row in payload["rows"]:
        if row["outcome"] != OUTCOMES[0]:
            print(json.dumps(row, ensure_ascii=False))


def run_project(selection_path):
    """Actual entry point; only the installed project guard may invoke it."""
    guard = sys.modules.get("lesson11_guard")
    require(guard is not None and guard.ACTIVE_MODE == "actual",
            "actual comparison requires the approved dataset guard")
    require(not (OUTPUT / "attempt").exists(), "persistent attempt exists")
    with Path(selection_path).open(encoding="utf-8") as stream:
        selection = json.load(stream)
    require(fingerprint(selection) == SELECTION_SHA256, "selection fingerprint mismatch")
    require(selection["selected"] == "Bayes" and selection["training_count"] == 240,
            "accepted selection mismatch")
    from tickets import load_tickets
    from router import route
    from bayes_classifier import bayes_classify
    import inspect
    inspect.signature(route).bind("synthetic")
    inspect.signature(bayes_classify).bind("synthetic", [])
    inspect.signature(load_tickets).bind("train")
    artifact = run_once(
        lambda: load_tickets("train"), lambda: load_tickets("test"),
        route, lambda text, training: bayes_classify(text, training)["prediction"],
        OUTPUT / "attempt", selection["training_sha256"],
        selection_sha=SELECTION_SHA256,
    )
    print_report(artifact)


if __name__ == "__main__":
    # Safe read-only report from retained results. Never repeats inference.
    with (OUTPUT / "attempt" / "comparison.json").open(encoding="utf-8") as stream:
        print_report(json.load(stream))
