import unittest

from classifier import NearestNeighborClassifier


class TestNearestNeighborClassifier(unittest.TestCase):

    def setUp(self):
        self.training = [
            {"id": "A", "text": "payment failed",
             "category": "billing"},
            {"id": "B", "text": "payment payment failed",
             "category": "technical"},
            {"id": "C", "text": "payment failed refund",
             "category": "technical"},
            {"id": "D", "text": "payment refund",
             "category": "billing"},
            {"id": "E", "text": "account payment",
             "category": "technical"},
        ]

        self.classifier = NearestNeighborClassifier(
            self.training
        )

        self.query = "payment failed"

    def test_k1_nearest_neighbor(self):
        self.assertEqual(
            self.classifier.predict(self.query, 1),
            "billing",
        )

    def test_k5_majority_vote(self):
        self.assertEqual(
            self.classifier.predict(self.query, 5),
            "technical",
        )

    def test_tied_vote_uses_nearest(self):
        trace = self.classifier.trace(self.query, 2)

        self.assertEqual(trace["prediction"], "billing")
        self.assertTrue(trace["tie_break_used"])
        self.assertEqual(
            trace["votes"],
            {"billing": 1, "technical": 1},
        )

    def test_vote_share(self):
        for k, expected in (
            (1, 1.0),
            (2, 0.5),
            (5, 0.6),
        ):
            with self.subTest(k=k):
                trace = self.classifier.trace(self.query, k)
                self.assertAlmostEqual(
                    trace["vote_share"], expected
                )

    def test_cosine_scores_and_ranking(self):
        trace = self.classifier.trace(self.query, 5)

        self.assertEqual(
            [n["id"] for n in trace["neighbors"]],
            ["A", "B", "C", "D", "E"],
        )

        expected = [
            1.0,
            3 / (10 ** 0.5),
            2 / (6 ** 0.5),
            0.5,
            0.5,
        ]

        for neighbor, score in zip(
            trace["neighbors"], expected
        ):
            self.assertAlmostEqual(
                neighbor["similarity"], score, places=12
            )

    def test_equal_similarity_uses_ticket_id(self):
        classifier = NearestNeighborClassifier(
            list(reversed(self.training))
        )

        trace = classifier.trace(self.query, 5)

        self.assertEqual(
            [n["id"] for n in trace["neighbors"]],
            ["A", "B", "C", "D", "E"],
        )

    def test_all_zero_similarity(self):
        trace = self.classifier.trace("zzzxxyy", 5)

        self.assertTrue(trace["all_zero_similarity"])
        self.assertTrue(
            all(
                n["similarity"] == 0.0
                for n in trace["neighbors"]
            )
        )

        self.assertEqual(
            [n["id"] for n in trace["neighbors"]],
            ["A", "B", "C", "D", "E"],
        )

        self.assertEqual(trace["prediction"], "technical")

    def test_empty_query(self):
        trace = self.classifier.trace("", 1)

        self.assertTrue(trace["all_zero_similarity"])
        self.assertEqual(trace["neighbors"][0]["id"], "A")

    def test_invalid_k_type(self):
        for k in (True, False, 1.5, "1", None):
            with self.subTest(k=k):
                with self.assertRaises(TypeError):
                    self.classifier.predict(self.query, k)

    def test_invalid_k_range(self):
        for k in (-1, 0, 6):
            with self.subTest(k=k):
                with self.assertRaises(ValueError):
                    self.classifier.predict(self.query, k)

    def test_empty_training(self):
        classifier = NearestNeighborClassifier([])

        with self.assertRaises(ValueError):
            classifier.predict(self.query)

    def test_category_only_prediction(self):
        prediction = self.classifier.predict(self.query)

        self.assertIsInstance(prediction, str)
        self.assertEqual(prediction, "billing")

    def test_trace_contract(self):
        trace = self.classifier.trace(self.query, 5)

        self.assertEqual(
            set(trace),
            {
                "prediction",
                "k",
                "neighbors",
                "votes",
                "vote_share",
                "tie_break_used",
                "all_zero_similarity",
                "excluded_id",
            },
        )

        self.assertEqual(trace["k"], 5)
        self.assertEqual(len(trace["neighbors"]), 5)
        self.assertEqual(sum(trace["votes"].values()), 5)
        self.assertFalse(trace["all_zero_similarity"])
        self.assertIsNone(trace["excluded_id"])

        for neighbor in trace["neighbors"]:
            self.assertEqual(
                set(neighbor),
                {"id", "text", "category", "similarity"},
            )

    def test_self_match_exclusion(self):
        trace = self.classifier.trace(
            self.query, 1, exclude_id="A"
        )

        self.assertEqual(trace["neighbors"][0]["id"], "B")
        self.assertEqual(trace["prediction"], "technical")
        self.assertEqual(trace["excluded_id"], "A")

    def test_k_limit_after_exclusion(self):
        with self.assertRaises(ValueError):
            self.classifier.predict(
                self.query, 5, exclude_id="A"
            )

    def test_training_vocabulary_remains_fixed(self):
        before = tuple(self.classifier.vocab)

        self.classifier.predict(
            "payment unseenwordxyz", 1
        )

        self.assertEqual(
            tuple(self.classifier.vocab), before
        )

        self.assertNotIn(
            "unseenwordxyz", self.classifier.vocab
        )

    def test_degenerate_tie_uses_nearest_leader(self):
        training = [
            {"id": "A", "text": "payment",
             "category": "other"},
            {"id": "B", "text": "payment payment",
             "category": "billing"},
            {"id": "C", "text": "payment payment payment",
             "category": "technical"},
            {"id": "D", "text": "payment",
             "category": "billing"},
            {"id": "E", "text": "payment",
             "category": "technical"},
        ]

        classifier = NearestNeighborClassifier(training)
        trace = classifier.trace("payment", 5)

        self.assertEqual(trace["neighbors"][0]["id"], "A")
        self.assertEqual(trace["prediction"], "billing")
        self.assertTrue(trace["tie_break_used"])
        self.assertAlmostEqual(trace["vote_share"], 0.4)

    def test_labels_are_learned_from_examples(self):
        training = [
            {"id": "A", "text": "payment failed",
             "category": "custom_label"},
        ]

        classifier = NearestNeighborClassifier(training)

        self.assertEqual(
            classifier.predict("payment failed"),
            "custom_label",
        )


if __name__ == "__main__":
    unittest.main()
