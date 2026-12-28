"""Synthetic comparison controls; never load project ticket datasets."""
import copy
import tempfile
import unittest
from pathlib import Path

import compare as c


def ticket(ident, category="account", text="synthetic"):
    return {"id": ident, "category": category, "text": text}


def pair(ident, expected, rule, bayes):
    return {"id": ident, "text": "synthetic", "expected": expected,
            "rule": rule, "bayes": bayes,
            "outcome": c.outcome(expected, rule, bayes)}


def worksheet():
    return (
        [pair(str(i), "account", "account", "account") for i in range(3)]
        + [pair("3", "account", "billing", "technical")]
        + [pair(str(i), "account", "other", "account") for i in range(4, 7)]
        + [pair("7", "account", "account", "billing")]
    )


class TestComparison(unittest.TestCase):
    # Four outcome cases.
    def test_both_correct(self):
        self.assertEqual(c.outcome("account", "account", "account"), c.OUTCOMES[0])

    def test_both_wrong(self):
        self.assertEqual(c.outcome("account", "billing", "other"), c.OUTCOMES[1])

    def test_only_rule_wrong(self):
        self.assertEqual(c.outcome("account", "technical", "account"), c.OUTCOMES[2])

    def test_only_classifier_wrong(self):
        self.assertEqual(c.outcome("account", "account", "technical"), c.OUTCOMES[3])

    # Five arithmetic and reconciliation controls.
    def test_worksheet_group_counts(self):
        self.assertEqual(list(c.summarize(worksheet())["groups"].values()), [3, 1, 3, 1])

    def test_worksheet_rule_accuracy(self):
        self.assertEqual(c.summarize(worksheet())["rule"],
                         {"correct": 4, "wrong": 4, "accuracy": .5})

    def test_worksheet_bayes_accuracy(self):
        self.assertEqual(c.summarize(worksheet())["bayes"],
                         {"correct": 6, "wrong": 2, "accuracy": .75})

    def test_worksheet_difference(self):
        self.assertEqual(c.summarize(worksheet())["accuracy_difference"], .25)

    def test_groups_sum_and_zero_counts(self):
        summary = c.summarize([pair("1", "other", "other", "other")])
        self.assertEqual(sum(summary["groups"].values()), 1)
        self.assertEqual(list(summary["groups"].values()), [1, 0, 0, 0])

    # Five invalid-input controls.
    def test_duplicate_ids(self):
        with self.assertRaisesRegex(ValueError, "duplicate ID"):
            c.checked_records([ticket("1"), ticket("1")], 2)

    def test_wrong_population(self):
        with self.assertRaisesRegex(ValueError, "population"):
            c.checked_records([ticket("1")], 2)

    def test_invalid_expected_label(self):
        with self.assertRaisesRegex(ValueError, "expected category"):
            c.checked_records([ticket("1", "invalid")], 1)

    def test_invalid_prediction(self):
        with self.assertRaisesRegex(ValueError, "invalid category"):
            c.paired_rows([ticket("1")], lambda _: "invalid", lambda _: "other", 1)

    def test_invalid_text_and_empty_id(self):
        for row in (ticket("1", text=None), ticket("")):
            with self.subTest(row=row), self.assertRaises(ValueError):
                c.checked_records([row], 1)

    # Four invocation / preservation controls.
    def test_same_text_and_exact_calls(self):
        calls = []
        rows = [ticket("1", text="a?"), ticket("2", text="B!")]
        def rule(text):
            calls.append(("rule", text))
            return "account"
        def bayes(text):
            calls.append(("bayes", text))
            return "account"
        c.paired_rows(rows, rule, bayes, 2)
        self.assertEqual(calls, [("rule", "a?"), ("bayes", "a?"),
                                 ("rule", "B!"), ("bayes", "B!")])

    def test_input_preservation(self):
        rows = [ticket("1")]
        original = copy.deepcopy(rows)
        c.paired_rows(rows, lambda _: "account", lambda _: "other", 1)
        self.assertEqual(rows, original)

    def test_expected_values_and_id_retained(self):
        row = c.paired_rows([ticket("A", "billing")],
                            lambda _: "other", lambda _: "billing", 1)[0]
        self.assertEqual((row["id"], row["expected"], row["rule"], row["bayes"]),
                         ("A", "billing", "other", "billing"))

    def test_bayes_receives_only_training(self):
        with tempfile.TemporaryDirectory() as directory:
            training = [ticket("train", "account")]
            testing = [ticket("test", "other")]
            received = []
            def predict(text, records):
                received.append(copy.deepcopy(records))
                return "other"
            c.run_once(lambda: training, lambda: testing, lambda _: "other",
                       predict, Path(directory) / "attempt", c.fingerprint(training), 1, 1)
            self.assertEqual(received, [training])
            self.assertEqual(training, [ticket("train", "account")])

    # Four persistent sequencing controls.
    def test_claim_before_heldout_and_repeat_blocked(self):
        with tempfile.TemporaryDirectory() as directory:
            attempt = Path(directory) / "attempt"
            training = [ticket("train")]
            calls = []
            def load_training():
                calls.append("train")
                return training
            def load_test():
                self.assertTrue((attempt / "attempt.json").is_file())
                calls.append("test")
                return [ticket("test")]
            args = (load_training, load_test, lambda _: "account",
                    lambda _, __: "account", attempt, c.fingerprint(training), 1, 1)
            c.run_once(*args)
            with self.assertRaisesRegex(ValueError, "already attempted"):
                c.run_once(*args)
            self.assertEqual(calls, ["train", "test"])

    def test_interrupted_attempt_blocks_repeat(self):
        with tempfile.TemporaryDirectory() as directory:
            attempt = Path(directory) / "attempt"
            training = [ticket("train")]
            def fail():
                raise RuntimeError("synthetic interruption")
            args = (lambda: training, fail, lambda _: "account",
                    lambda _, __: "account", attempt, c.fingerprint(training), 1, 1)
            with self.assertRaisesRegex(RuntimeError, "interruption"):
                c.run_once(*args)
            self.assertTrue((attempt / "attempt.json").is_file())
            with self.assertRaisesRegex(ValueError, "already attempted"):
                c.run_once(*args)

    def test_bad_training_fingerprint_blocks_test(self):
        with tempfile.TemporaryDirectory() as directory:
            attempt = Path(directory) / "attempt"
            with self.assertRaisesRegex(ValueError, "training differs"):
                c.run_once(lambda: [ticket("train")],
                           lambda: self.fail("test must not load"),
                           lambda _: "account", lambda _, __: "account",
                           attempt, "incorrect", 1, 1)
            self.assertFalse(attempt.exists())

    def test_train_test_overlap_rejected_before_predictions(self):
        with tempfile.TemporaryDirectory() as directory:
            training = [ticket("same")]
            with self.assertRaisesRegex(ValueError, "overlap"):
                c.run_once(lambda: training, lambda: training,
                           lambda _: self.fail("must not predict"),
                           lambda _, __: self.fail("must not predict"),
                           Path(directory) / "attempt", c.fingerprint(training), 1, 1)

    # Two integrity controls.
    def test_artifact_saved_and_validated(self):
        import json
        with tempfile.TemporaryDirectory() as directory:
            attempt = Path(directory) / "attempt"
            training = [ticket("train")]
            artifact = c.run_once(lambda: training, lambda: [ticket("test")],
                                  lambda _: "other", lambda _, __: "account",
                                  attempt, c.fingerprint(training), 1, 1)
            with (attempt / "comparison.json").open() as stream:
                saved = json.load(stream)
            self.assertEqual(saved, artifact)
            self.assertEqual(c.validate_artifact(saved)["summary"]["bayes"]["correct"], 1)

    def test_artifact_tampering_and_inconsistent_summary(self):
        with tempfile.TemporaryDirectory() as directory:
            training = [ticket("train")]
            artifact = c.run_once(lambda: training, lambda: [ticket("test")],
                                  lambda _: "other", lambda _, __: "account",
                                  Path(directory) / "attempt", c.fingerprint(training), 1, 1)
            artifact["payload"]["summary"]["bayes"]["correct"] = 0
            with self.assertRaisesRegex(ValueError, "checksum"):
                c.validate_artifact(artifact)
            artifact["sha256"] = c.fingerprint(artifact["payload"])
            with self.assertRaisesRegex(ValueError, "summary"):
                c.validate_artifact(artifact)


if __name__ == "__main__":
    unittest.main()
