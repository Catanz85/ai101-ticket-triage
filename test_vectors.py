"""Focused tests for the bag-of-words representation."""

import unittest

import numpy as np

from router import words
from vectors import tokenize, build_vocabulary, bag_of_words


class TokenizeTests(unittest.TestCase):
    def test_repeated_tokens_preserved(self):
        self.assertEqual(
            tokenize("Engine ENGINE engine!"),
            ["engine", "engine", "engine"],
        )

    def test_punctuation_boundaries(self):
        self.assertEqual(
            tokenize("Login,failed—reset/password_2FA!"),
            ["login", "failed", "reset", "password", "2fa"],
        )

    def test_empty_and_punctuation_only(self):
        for text in ("", " \t\n", "?!.,—_"):
            with self.subTest(text=text):
                self.assertEqual(tokenize(text), [])

    def test_frozen_router_normalization(self):
        examples = [
            "Refund REFUND refund!",
            "Login,failed—reset/password_2FA!",
            "Café CAFÉ 123",
            "İstanbul Straße ²",
            "re-fund",
            "",
        ]

        for text in examples:
            with self.subTest(text=text):
                self.assertEqual(
                    set(tokenize(text)), words(text)
                )


class VocabularyTests(unittest.TestCase):
    def test_sorted_unique_words(self):
        self.assertEqual(
            build_vocabulary([
                "engine warning light",
                "engine warning",
                "battery warning light",
            ]),
            ["battery", "engine", "light", "warning"],
        )

    def test_deterministic_order(self):
        texts = ["warning engine", "battery light"]

        self.assertEqual(
            build_vocabulary(texts),
            build_vocabulary(reversed(texts)),
        )

    def test_generator_input(self):
        texts = (text for text in ["B A", "C B"])

        self.assertEqual(
            build_vocabulary(texts), ["a", "b", "c"]
        )

    def test_empty_collection(self):
        self.assertEqual(build_vocabulary([]), [])
        self.assertEqual(build_vocabulary(["?!"]), [])


class BagOfWordsTests(unittest.TestCase):
    def setUp(self):
        self.vocab = [
            "battery", "engine", "light", "warning"
        ]

    def assert_vector(self, text, expected):
        vector = bag_of_words(text, self.vocab)

        self.assertIsInstance(vector, np.ndarray)
        self.assertTrue(
            np.issubdtype(vector.dtype, np.integer)
        )
        self.assertEqual(
            vector.shape, (len(self.vocab),)
        )

        np.testing.assert_array_equal(vector, expected)

    def test_known_and_absent_words(self):
        self.assert_vector(
            "engine warning light", [0, 1, 1, 1]
        )

    def test_repeated_words(self):
        self.assert_vector(
            "engine engine warning", [0, 2, 0, 1]
        )

    def test_unknown_words(self):
        self.assert_vector(
            "engine turbo warning", [0, 1, 0, 1]
        )

    def test_unknown_only(self):
        self.assert_vector("turbo turbo", [0, 0, 0, 0])

    def test_empty_text(self):
        self.assert_vector("", [0, 0, 0, 0])

    def test_punctuation_only(self):
        self.assert_vector("?!—_", [0, 0, 0, 0])

    def test_reordered_text(self):
        first = bag_of_words(
            "engine warning light", self.vocab
        )
        second = bag_of_words(
            "warning light engine", self.vocab
        )

        np.testing.assert_array_equal(first, second)

    def test_supplied_vocabulary_order(self):
        vector = bag_of_words(
            "engine engine battery",
            ["engine", "battery"],
        )

        np.testing.assert_array_equal(vector, [2, 1])

    def test_vocabulary_not_mutated(self):
        before = self.vocab.copy()

        bag_of_words("engine turbo turbo", self.vocab)

        self.assertEqual(self.vocab, before)

    def test_empty_vocabulary(self):
        vector = bag_of_words("engine warning", [])

        self.assertIsInstance(vector, np.ndarray)
        self.assertEqual(vector.shape, (0,))
        self.assertTrue(
            np.issubdtype(vector.dtype, np.integer)
        )

    def test_independent_vectors(self):
        first = bag_of_words("engine", self.vocab)
        second = bag_of_words("engine", self.vocab)

        first[1] = 99

        np.testing.assert_array_equal(
            second, [0, 1, 0, 0]
        )


if __name__ == "__main__":
    unittest.main()
