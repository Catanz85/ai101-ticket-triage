"""Focused tests for the bag-of-words representation."""

import unittest

import numpy as np

from router import words
from vectors import tokenize, build_vocabulary, bag_of_words
from vectors import dot, norm, distance, cosine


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


class VectorOperationTests(unittest.TestCase):
    def assert_operations(self, a, b):
        x = np.array(a, dtype=float)
        y = np.array(b, dtype=float)

        self.assertAlmostEqual(dot(a, b), np.dot(x, y))
        self.assertAlmostEqual(norm(a), np.linalg.norm(x))
        self.assertAlmostEqual(norm(b), np.linalg.norm(y))
        self.assertAlmostEqual(distance(a, b), np.linalg.norm(x - y))

    def test_two_entry_hand_calculations(self):
        a, b = [3, 4], [6, 8]
        self.assertEqual(dot(a, b), 50)
        self.assertEqual(norm(a), 5.0)
        self.assertEqual(norm(b), 10.0)
        self.assertEqual(distance(a, b), 5.0)
        self.assert_operations(a, b)

    def test_three_entry_hand_calculations(self):
        a, b = [1, 2, 2], [3, 0, 1]
        self.assertEqual(dot(a, b), 5)
        self.assertEqual(norm(a), 3.0)
        self.assertAlmostEqual(norm(b), 10 ** 0.5)
        self.assertEqual(distance(a, b), 3.0)
        self.assert_operations(a, b)

    def test_empty_vectors(self):
        for a in ([], (), np.array([])):
            self.assertEqual(dot(a, a), 0)
            self.assertEqual(norm(a), 0.0)
            self.assertEqual(distance(a, a), 0.0)
            self.assert_operations(a, a)

    def test_single_entry(self):
        self.assertEqual(dot([-3], [4]), -12)
        self.assertEqual(norm([-3]), 3.0)
        self.assertEqual(distance([-3], [4]), 7.0)
        self.assert_operations([-3], [4])

    def test_negative_coordinates(self):
        self.assert_operations([-3, 4], [6, -8])

    def test_mixed_numeric_types(self):
        self.assert_operations([1, 2.5, -3], [0.5, 4, 2])

    def test_zero_vectors(self):
        self.assert_operations([0, 0], [3, 4])
        self.assertEqual(norm([0, 0]), 0.0)

    def test_identical_vectors(self):
        self.assertEqual(distance([3, -4], [3, -4]), 0.0)
        self.assert_operations([3, -4], [3, -4])

    def test_tuple_inputs(self):
        self.assert_operations((3, 4), (6, 8))

    def test_numpy_inputs(self):
        self.assert_operations(
            np.array([3, 4], dtype=np.int64),
            np.array([6.0, 8.0]),
        )

    def test_unequal_lengths(self):
        for operation in (dot, distance):
            with self.subTest(operation=operation.__name__):
                with self.assertRaises(ValueError):
                    operation([1], [1, 2])

    def test_empty_nonempty_mismatch(self):
        for operation in (dot, distance):
            with self.assertRaises(ValueError):
                operation([], [1])

    def test_multidimensional_arrays(self):
        bad = np.array([[1, 2]])
        with self.assertRaises(ValueError):
            norm(bad)
        for operation in (dot, distance):
            with self.assertRaises(ValueError):
                operation([1, 2], bad)

    def test_scalar_arrays(self):
        with self.assertRaises(ValueError):
            norm(np.array(1))

    def test_nested_sequences(self):
        for bad in ([[1]], [(1,)], [np.array([1])]):
            with self.assertRaises(ValueError):
                norm(bad)

    def test_non_numeric_coordinates(self):
        for bad in (["1"], [None], [object()]):
            with self.assertRaises(TypeError):
                norm(bad)
            for operation in (dot, distance):
                with self.assertRaises(TypeError):
                    operation([1], bad)

    def test_complex_and_boolean_coordinates(self):
        for value in (1 + 2j, True, np.bool_(False), np.complex128(1j)):
            with self.assertRaises(TypeError):
                norm([value])

    def test_nonfinite_coordinates(self):
        for value in (float("nan"), float("inf"), -float("inf")):
            with self.assertRaises(ValueError):
                norm([value])
            for operation in (dot, distance):
                with self.assertRaises(ValueError):
                    operation([1], [value])

    def test_unsupported_containers(self):
        for bad in ("123", 3, None, {1, 2}, {"x": 1}):
            with self.assertRaises(TypeError):
                norm(bad)

    def test_return_types(self):
        self.assertIsInstance(dot([1], [2]), int)
        self.assertIsInstance(dot([1.5], [2]), float)
        self.assertIsInstance(norm([1]), float)
        self.assertIsInstance(distance([1], [2]), float)

    def test_input_not_mutated(self):
        a = np.array([3, 4])
        b = [6, 8]
        before_a = a.copy()
        before_b = b.copy()
        self.assert_operations(a, b)
        np.testing.assert_array_equal(a, before_a)
        self.assertEqual(b, before_b)

    def test_integer_arithmetic_not_fixed_width(self):
        a = np.array([2 ** 40], dtype=np.int64)
        self.assertEqual(dot(a, a), 2 ** 80)
        self.assertEqual(norm(a), float(2 ** 40))
        self.assertEqual(distance(a, [0]), float(2 ** 40))

    def test_scaling_and_coordinate_permutation(self):
        a, b = [3, 4], [6, 8]
        aa, bb = [6, 8], [12, 16]
        self.assertEqual(dot(aa, bb), 4 * dot(a, b))
        self.assertEqual(norm(aa), 2 * norm(a))
        self.assertEqual(distance(aa, bb), 2 * distance(a, b))
        self.assertEqual(dot(a[::-1], b[::-1]), dot(a, b))
        self.assertEqual(distance(a[::-1], b[::-1]), distance(a, b))
        self.assertEqual(dot(a, [8, 6]), 48)
        self.assertAlmostEqual(distance(a, [8, 6]), 29 ** 0.5)

    def test_bag_of_words_repetition(self):
        vocab = build_vocabulary([
            "engine warning light",
            "engine warning",
            "battery warning light",
        ])
        before = vocab.copy()
        a = bag_of_words("engine warning light", vocab)
        b = bag_of_words("engine warning light engine warning light", vocab)
        np.testing.assert_array_equal(b, 2 * a)
        self.assertAlmostEqual(distance(a, b), 3 ** 0.5)
        self.assertEqual(vocab, before)
        self.assert_operations(a, b)


class CosineTests(unittest.TestCase):
    def assert_cosine(self, a, b, expected):
        actual = cosine(a, b)
        self.assertIsInstance(actual, float)
        self.assertAlmostEqual(actual, expected, places=12)

        x = np.array(a, dtype=float)
        y = np.array(b, dtype=float)
        denominator = np.linalg.norm(x) * np.linalg.norm(y)
        reference = 0.0 if denominator == 0 else np.dot(x, y) / denominator
        self.assertAlmostEqual(actual, reference, places=12)

    def test_cosine_hand_calculation(self):
        self.assert_cosine([1, 2, 2], [3, 0, 1], 5 / (3 * 10 ** 0.5))

    def test_cosine_identical(self):
        self.assert_cosine([3, -4], [3, -4], 1.0)

    def test_cosine_positive_multiple(self):
        self.assert_cosine([3, 4], [6, 8], 1.0)
        self.assert_cosine([3, 4], [9, 12], 1.0)

    def test_cosine_orthogonal(self):
        self.assert_cosine([3, 0], [0, 4], 0.0)

    def test_cosine_opposite(self):
        self.assert_cosine([3, 4], [-3, -4], -1.0)

    def test_cosine_one_zero(self):
        self.assert_cosine([0, 0], [3, 4], 0.0)
        self.assert_cosine([3, 4], [0, 0], 0.0)

    def test_cosine_both_zero(self):
        self.assert_cosine([0, 0], [0, 0], 0.0)

    def test_cosine_empty(self):
        for value in ([], (), np.array([])):
            with self.subTest(value=value):
                self.assert_cosine(value, value, 0.0)

    def test_cosine_unequal_lengths(self):
        with self.assertRaises(ValueError):
            cosine([1], [1, 2])

    def test_cosine_empty_mismatch(self):
        for a, b in (([], [1]), ([1], [])):
            with self.assertRaises(ValueError):
                cosine(a, b)

    def test_cosine_nested(self):
        for bad in ([[1]], [(1,)], [np.array([1])]):
            with self.assertRaises(ValueError):
                cosine(bad, [1])

    def test_cosine_multidimensional(self):
        with self.assertRaises(ValueError):
            cosine(np.array([[1]]), [1])

    def test_cosine_scalar_array(self):
        with self.assertRaises(ValueError):
            cosine(np.array(1), [1])

    def test_cosine_nonnumeric(self):
        for bad in (["1"], [None], [object()]):
            with self.assertRaises(TypeError):
                cosine([1], bad)

    def test_cosine_boolean_complex(self):
        for value in (True, np.bool_(False), 1j, np.complex128(1j)):
            with self.assertRaises(TypeError):
                cosine([1], [value])

    def test_cosine_nonfinite(self):
        for value in (float("nan"), float("inf"), -float("inf")):
            with self.assertRaises(ValueError):
                cosine([1], [value])

    def test_cosine_unsupported_container(self):
        for bad in ("1", 1, None, {1}, {"x": 1}):
            with self.assertRaises(TypeError):
                cosine(bad, [1])

    def test_cosine_validates_before_zero_shortcut(self):
        with self.assertRaises(TypeError):
            cosine([0], ["1"])
        with self.assertRaises(ValueError):
            cosine([0], [0, 0])
        with self.assertRaises(ValueError):
            cosine([float("nan")], [0])

    def test_cosine_mixed_types(self):
        self.assert_cosine(
            (3, 4.0), np.array([6.0, 8]), 1.0
        )

    def test_cosine_symmetry(self):
        a, b = [1, 2, 3], [4, -2, 1]
        self.assertAlmostEqual(cosine(a, b), cosine(b, a), places=12)

    def test_cosine_coordinate_permutation(self):
        a, b = [3, 4], [6, 8]
        self.assert_cosine(a[::-1], b[::-1], 1.0)
        self.assert_cosine(a, b[::-1], 0.96)

    def test_cosine_inputs_preserved(self):
        a = np.array([3, 4])
        b = [6, 8]
        before_a = a.copy()
        before_b = b.copy()
        self.assert_cosine(a, b, 1.0)
        np.testing.assert_array_equal(a, before_a)
        self.assertEqual(b, before_b)

    def test_cosine_float_tolerance_and_range(self):
        a, b = [0.1, 0.3], [0.2, 0.6]
        self.assert_cosine(a, b, 1.0)
        self.assertGreaterEqual(cosine(a, b), -1e-12)
        self.assertLessEqual(cosine(a, b), 1.0 + 1e-12)

    def test_cosine_bag_of_words_repetition(self):
        vocab = build_vocabulary([
            "engine warning light",
            "battery warning light",
        ])
        before = vocab.copy()
        a = bag_of_words("engine warning light", vocab)
        b = bag_of_words("engine warning light engine warning light", vocab)
        self.assert_cosine(a, b, 1.0)
        self.assertEqual(distance(a, a), 0.0)
        self.assertAlmostEqual(distance(a, b), 3 ** 0.5)
        self.assertEqual(vocab, before)


if __name__ == "__main__":
    unittest.main()
