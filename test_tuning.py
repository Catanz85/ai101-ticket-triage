"""Synthetic validation of tuning and one-time final evaluation."""

import copy
import inspect
import json
import random
import tempfile
import unittest

from pathlib import Path
from unittest.mock import patch

import tuning


def fixture(count=240, prefix="T"):
    return [
        {
            "id": f"{prefix}{index:03d}",
            "text": "payment refund",
            "category": "billing",
        }
        for index in range(count)
    ]


def results_for(wrong_counts, total=60):
    return [
        {
            "candidate": candidate,
            "wrong": wrong,
            "total": total,
            "error": wrong / total,
        }
        for candidate, wrong in zip(
            tuning.CANDIDATES, wrong_counts
        )
    ]


def selection_fixture(training):
    fit, validation = tuning.checked_split(training)

    results = results_for([13, 11, 7, 9, 10])

    return {
        "seed": 101,
        "training_count": 240,
        "fit_count": 180,
        "tuning_count": 60,
        "training_sha256": tuning.fingerprint(training),
        "fit_ids_sha256": tuning.fingerprint(
            [ticket["id"] for ticket in fit]
        ),
        "tuning_ids_sha256": tuning.fingerprint(
            [ticket["id"] for ticket in validation]
        ),
        "candidate_priority": list(tuning.CANDIDATES),
        "results": results,
        "selected": "k=5",
        "fit_error": {
            "candidate": "k=1",
            "wrong": 0,
            "total": 180,
            "error": 0.0,
        },
    }


class TestTuning(unittest.TestCase):

    def test_supplied_split_source(self):
        expected = (
            'def split_training(tickets):\n'
            '    """Return (fit, tuning): the first 180 '
            'and the last 60 of a seeded shuffle."""\n'
            '    shuffled = list(tickets)\n'
            '    random.Random(101).shuffle(shuffled)\n'
            '    return shuffled[:180], shuffled[180:]\n'
        )

        self.assertEqual(
            inspect.getsource(tuning.split_training),
            expected,
        )

    def test_seeded_shuffle(self):
        records = fixture()

        expected = list(records)
        random.Random(101).shuffle(expected)

        fit, validation = tuning.split_training(records)

        self.assertEqual(fit, expected[:180])
        self.assertEqual(validation, expected[180:])

        self.assertEqual(
            tuning.split_training(records),
            tuning.split_training(records),
        )

    def test_input_preservation(self):
        records = fixture()
        before = copy.deepcopy(records)

        tuning.checked_split(records)

        self.assertEqual(records, before)

    def test_partition_sizes_and_membership(self):
        records = fixture()

        fit, validation = tuning.checked_split(records)

        self.assertEqual(len(fit), 180)
        self.assertEqual(len(validation), 60)

        fit_ids = {ticket["id"] for ticket in fit}
        tuning_ids = {
            ticket["id"] for ticket in validation
        }

        self.assertFalse(fit_ids & tuning_ids)

        self.assertEqual(
            fit_ids | tuning_ids,
            {ticket["id"] for ticket in records},
        )

    def test_invalid_training_size(self):
        with self.assertRaises(ValueError):
            tuning.checked_split(fixture(239))

    def test_duplicate_training_id(self):
        records = fixture()
        records[1]["id"] = records[0]["id"]

        with self.assertRaises(ValueError):
            tuning.checked_split(records)

    def test_hand_calculated_error(self):
        expected = ["a", "b", "c", "d", "a"]

        a = tuning.classification_error(
            ["a", "b", "a", "d", "b"], expected
        )

        b = tuning.classification_error(
            ["a", "b", "c", "d", "b"], expected
        )

        self.assertEqual(a["wrong"], 2)
        self.assertEqual(a["error"], 0.4)
        self.assertEqual(b["wrong"], 1)
        self.assertEqual(b["error"], 0.2)

    def test_zero_error(self):
        self.assertEqual(
            tuning.classification_error(["a"], ["a"]),
            {"wrong": 0, "total": 1, "error": 0.0},
        )

    def test_complete_error(self):
        self.assertEqual(
            tuning.classification_error(["a"], ["b"]),
            {"wrong": 1, "total": 1, "error": 1.0},
        )

    def test_empty_evaluation(self):
        with self.assertRaises(ValueError):
            tuning.classification_error([], [])

    def test_mismatched_prediction_lengths(self):
        with self.assertRaises(ValueError):
            tuning.classification_error(["a"], ["a", "b"])

    def test_all_candidates_same_examples(self):
        fit, validation = tuning.checked_split(fixture())

        seen = []

        def mocked(candidate, supplied_fit, examples):
            seen.append(candidate)
            self.assertEqual(supplied_fit, fit)
            self.assertEqual(examples, validation)

            return {
                "candidate": candidate,
                "wrong": 12,
                "total": 60,
                "error": 0.2,
            }

        with patch(
            "tuning.evaluate_candidate",
            side_effect=mocked,
        ):
            results = tuning.evaluate_candidates(
                fit, validation
            )

        self.assertEqual(seen, list(tuning.CANDIDATES))
        self.assertEqual(len(results), 5)

    def test_existing_nearest_neighbor_interface(self):
        fit = fixture(9)
        validation = fixture(2, "V")

        result = tuning.evaluate_candidate(
            "k=3", fit, validation
        )

        self.assertEqual(result["wrong"], 0)
        self.assertEqual(result["total"], 2)

    def test_existing_bayes_interface(self):
        result = tuning.evaluate_candidate(
            "Bayes", fixture(9), fixture(2, "V")
        )

        self.assertEqual(result["wrong"], 0)

    def test_select_minimum_error(self):
        results = results_for([13, 11, 7, 9, 10])

        self.assertEqual(
            tuning.select_candidate(results),
            "k=5",
        )

    def test_smaller_k_tie(self):
        results = results_for([12, 8, 8, 9, 10])

        self.assertEqual(
            tuning.select_candidate(list(reversed(results))),
            "k=3",
        )

    def test_bayes_tie_priority(self):
        results = results_for([12, 11, 8, 9, 8])

        self.assertEqual(
            tuning.select_candidate(results),
            "k=5",
        )

    def test_bayes_outright_winner(self):
        results = results_for([12, 11, 8, 9, 7])

        self.assertEqual(
            tuning.select_candidate(results),
            "Bayes",
        )

    def test_incomplete_candidate_inventory(self):
        with self.assertRaises(ValueError):
            tuning.select_candidate(
                results_for([13, 11, 7, 9, 10])[:-1]
            )

    def test_inconsistent_error_rate(self):
        results = results_for([13, 11, 7, 9, 10])
        results[0]["error"] = 0.0

        with self.assertRaises(ValueError):
            tuning.select_candidate(results)

    def test_fit_self_matching(self):
        records = [
            {
                "id": "A",
                "text": "password",
                "category": "account",
            },
            {
                "id": "B",
                "text": "refund",
                "category": "billing",
            },
        ]

        result = tuning.measure_fit_error(records)

        self.assertEqual(result["candidate"], "k=1")
        self.assertEqual(result["wrong"], 0)
        self.assertEqual(result["total"], 2)

    def test_error_chart(self):
        chart = tuning.render_error_chart(
            results_for([13, 11, 7, 9, 6])
        )

        for candidate in tuning.CANDIDATES:
            self.assertIn(candidate, chart)

        self.assertIn("* = lowest", chart)
        self.assertIn("11.67", chart)
        self.assertIn(
            "Overall selected candidate: Bayes",
            chart,
        )

    def test_run_tuning_workflow(self):
        records = fixture()

        results = results_for([13, 11, 7, 9, 10])

        fit_error = {
            "candidate": "k=1",
            "wrong": 0,
            "total": 180,
            "error": 0.0,
        }

        with patch(
            "tuning.evaluate_candidates",
            return_value=results,
        ) as compare, patch(
            "tuning.measure_fit_error",
            return_value=fit_error,
        ) as measure:
            selection = tuning.run_tuning(records)

        fit, validation = compare.call_args.args

        self.assertEqual(len(fit), 180)
        self.assertEqual(len(validation), 60)
        measure.assert_called_once_with(fit)

        self.assertEqual(selection["selected"], "k=5")

        tuning.validate_selection(records, selection)

    def test_changed_training_rejected(self):
        records = fixture()
        selection = selection_fixture(records)

        records[0]["text"] = "changed"

        with self.assertRaises(ValueError):
            tuning.validate_selection(records, selection)

    def test_invalid_selected_candidate(self):
        records = fixture()
        selection = selection_fixture(records)

        selection["selected"] = "k=9"

        with self.assertRaises(ValueError):
            tuning.validate_selection(records, selection)

    def test_final_sequence_and_persistent_lock(self):
        training = fixture()
        selection = selection_fixture(training)

        events = []

        with tempfile.TemporaryDirectory() as temporary:
            attempt = Path(temporary) / "attempt"

            def make(candidate, records):
                self.assertEqual(candidate, "k=5")
                self.assertEqual(records, training)
                self.assertEqual(len(records), 240)

                events.append("refit")

                return lambda text: "billing"

            def load():
                self.assertTrue(
                    (attempt / "attempt.json").is_file()
                )

                events.append("load-final")

                return fixture(60, "F")

            with patch(
                "tuning.make_predictor",
                side_effect=make,
            ):
                result = tuning.evaluate_final(
                    training, selection, load, attempt
                )

                self.assertEqual(
                    events, ["refit", "load-final"]
                )

                self.assertEqual(result["candidate"], "k=5")
                self.assertEqual(result["fit_count"], 240)
                self.assertEqual(result["total"], 60)
                self.assertEqual(result["wrong"], 0)

                saved = json.loads(
                    (attempt / "final-result.json").read_text()
                )

                self.assertEqual(result, saved)

                with self.assertRaises(FileExistsError):
                    tuning.evaluate_final(
                        training, selection, load, attempt
                    )

                self.assertEqual(
                    events.count("load-final"), 1
                )

    def test_invalid_selection_never_loads_final(self):
        training = fixture()
        selection = selection_fixture(training)
        selection["selected"] = "Bayes"

        with tempfile.TemporaryDirectory() as temporary:
            attempt = Path(temporary) / "attempt"

            with patch(
                "tuning.make_predictor"
            ) as predictor, patch(
                "tuning.evaluate_predictor"
            ) as evaluate:

                def forbidden():
                    self.fail("Final loader was called")

                with self.assertRaises(ValueError):
                    tuning.evaluate_final(
                        training,
                        selection,
                        forbidden,
                        attempt,
                    )

                predictor.assert_not_called()
                evaluate.assert_not_called()

            self.assertFalse(attempt.exists())

    def test_interrupted_attempt_blocks_repeat(self):
        training = fixture()
        selection = selection_fixture(training)

        with tempfile.TemporaryDirectory() as temporary:
            attempt = Path(temporary) / "attempt"

            calls = []

            def failing_loader():
                calls.append("load")
                raise OSError("Synthetic interruption")

            with patch(
                "tuning.make_predictor",
                return_value=lambda text: "billing",
            ):
                with self.assertRaises(OSError):
                    tuning.evaluate_final(
                        training,
                        selection,
                        failing_loader,
                        attempt,
                    )

                self.assertTrue(
                    (attempt / "attempt.json").exists()
                )

                self.assertFalse(
                    (attempt / "final-result.json").exists()
                )

                with self.assertRaises(FileExistsError):
                    tuning.evaluate_final(
                        training,
                        selection,
                        failing_loader,
                        attempt,
                    )

            self.assertEqual(calls, ["load"])


if __name__ == "__main__":
    unittest.main()
