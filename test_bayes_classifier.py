"""Verify binary word-presence Bayes classification."""

import copy
import math
import unittest
from fractions import Fraction

from bayes_classifier import bayes_scores, bayes_classify


class TestBayesClassifier(unittest.TestCase):
    def setUp(self):
        self.training = [
            {"category": "account", "text": "password reset"},
            {"category": "account", "text": "password password"},
            {"category": "account", "text": "profile"},
            {"category": "billing", "text": "refund payment"},
            {"category": "billing", "text": "payment"},
            {"category": "other", "text": "suggestion"},
            {"category": "technical", "text": "error"},
            {"category": "technical", "text": "crash"},
        ]

    def assert_scores(self, actual, expected):
        self.assertEqual(set(actual), set(expected))

        for category in expected:
            self.assertTrue(
                math.isclose(
                    actual[category],
                    float(expected[category]),
                    rel_tol=1e-12,
                    abs_tol=1e-15,
                ),
                category,
            )

    def expected_priors(self):
        return {
            "account": Fraction(3, 8),
            "billing": Fraction(2, 8),
            "other": Fraction(1, 8),
            "technical": Fraction(2, 8),
        }

    def expected_scores(self):
        return {
            "account": (
                Fraction(3, 8)
                * Fraction(3, 5)
                * Fraction(2, 5)
            ),
            "billing": Fraction(2, 8) * Fraction(1, 4) ** 2,
            "other": Fraction(1, 8) * Fraction(1, 3) ** 2,
            "technical": Fraction(2, 8) * Fraction(1, 4) ** 2,
        }

    def test_multiple_likelihoods(self):
        self.assert_scores(
            bayes_scores("password reset", self.training),
            self.expected_scores(),
        )

    def test_unsmoothed_zero(self):
        unsmoothed = Fraction(2, 8) * Fraction(0, 2)
        self.assertEqual(unsmoothed, 0)

        scores = bayes_scores("password", self.training)
        self.assertGreater(scores["billing"], 0)

    def test_add_one_smoothing(self):
        scores = bayes_scores("password", self.training)

        self.assertAlmostEqual(
            scores["billing"],
            float(Fraction(2, 8) * Fraction(1, 4)),
        )

    def test_prior_inclusion(self):
        scores = bayes_scores("password", self.training)

        self.assertAlmostEqual(
            scores["account"],
            float(Fraction(3, 8) * Fraction(3, 5)),
        )

    def test_repeated_query_words(self):
        self.assertEqual(
            bayes_scores("password reset", self.training),
            bayes_scores(
                "password password reset reset",
                self.training,
            ),
        )

    def test_repeated_training_words(self):
        modified = copy.deepcopy(self.training)
        modified[1]["text"] = "password"

        self.assertEqual(
            bayes_scores("password", self.training),
            bayes_scores("password", modified),
        )

    def test_unknown_word_exclusion(self):
        self.assertEqual(
            bayes_scores("password reset", self.training),
            bayes_scores(
                "password reset zzunknownwordzz",
                self.training,
            ),
        )

    def test_category_absent_known_word(self):
        scores = bayes_scores("refund", self.training)

        self.assertAlmostEqual(
            scores["account"],
            float(Fraction(3, 8) * Fraction(1, 5)),
        )

        self.assertGreater(scores["account"], 0)

    def test_denominator_cancellation(self):
        raw = bayes_scores("password reset", self.training)

        result = bayes_classify(
            "password reset", self.training
        )

        confidence = result["confidence"]

        self.assertEqual(
            sorted(raw, key=raw.__getitem__),
            sorted(confidence, key=confidence.__getitem__),
        )

    def test_normalized_scores(self):
        raw = self.expected_scores()
        total = sum(raw.values())

        expected = {
            category: score / total
            for category, score in raw.items()
        }

        result = bayes_classify(
            "password reset", self.training
        )

        self.assert_scores(result["confidence"], expected)

        self.assertAlmostEqual(
            sum(result["confidence"].values()), 1.0
        )

    def test_maximum_prediction(self):
        result = bayes_classify(
            "password reset", self.training
        )

        self.assertEqual(result["prediction"], "account")

        self.assertEqual(
            result["prediction"],
            max(
                result["confidence"],
                key=result["confidence"].__getitem__,
            ),
        )

    def test_empty_query(self):
        result = bayes_classify("", self.training)

        self.assert_scores(
            result["confidence"],
            self.expected_priors(),
        )

    def test_unknown_only_query(self):
        result = bayes_classify(
            "zzunknownwordzz", self.training
        )

        self.assert_scores(
            result["confidence"],
            self.expected_priors(),
        )

    def test_case_and_punctuation(self):
        self.assertEqual(
            bayes_scores("password reset", self.training),
            bayes_scores("PASSWORD, RESET!", self.training),
        )

    def test_whole_word_matching(self):
        self.assert_scores(
            bayes_scores("pass", self.training),
            self.expected_priors(),
        )

    def test_word_order(self):
        self.assertEqual(
            bayes_scores("password reset", self.training),
            bayes_scores("reset password", self.training),
        )

    def test_training_records_unchanged(self):
        before = copy.deepcopy(self.training)

        bayes_classify("password reset", self.training)

        self.assertEqual(self.training, before)

    def test_empty_training(self):
        with self.assertRaises(ValueError):
            bayes_scores("password", [])

    def test_deterministic_tie(self):
        training = [
            {"category": "technical", "text": "help"},
            {"category": "account", "text": "help"},
        ]

        result = bayes_classify("help", training)

        self.assertEqual(result["prediction"], "account")
        self.assertEqual(
            result["confidence"],
            {"account": 0.5, "technical": 0.5},
        )

    def test_finite_nonnegative_scores(self):
        result = bayes_classify(
            "password reset refund", self.training
        )

        for score in result["confidence"].values():
            self.assertTrue(math.isfinite(score))
            self.assertGreaterEqual(score, 0)
            self.assertLessEqual(score, 1)

    def test_generator_training_input(self):
        self.assertEqual(
            bayes_classify("password", self.training),
            bayes_classify("password", iter(self.training)),
        )

    def test_invalid_text(self):
        with self.assertRaises(TypeError):
            bayes_scores(None, self.training)

    def test_categories_learned_from_training(self):
        training = [
            {"category": "custom", "text": "example"},
        ]

        self.assertEqual(
            bayes_classify("example", training),
            {
                "prediction": "custom",
                "confidence": {"custom": 1.0},
            },
        )


if __name__ == "__main__":
    unittest.main()
