import unittest

from probability import (
    _counts,
    _probability,
    prior,
    p_word_given_category,
    p_category_given_word,
)


FIXTURE = [
    {"id": "A", "text": "My account was charged twice",
     "category": "billing"},
    {"id": "B", "text": "Refund my account payment",
     "category": "billing"},
    {"id": "C", "text": "Incorrect monthly bill",
     "category": "billing"},
    {"id": "D", "text": "Reset my account password",
     "category": "account"},
    {"id": "E", "text": "Update my mailing address",
     "category": "account"},
    {"id": "F", "text": "Change my email address",
     "category": "account"},
    {"id": "G", "text": "My account page displays an error",
     "category": "technical"},
    {"id": "H", "text": "The application keeps crashing",
     "category": "technical"},
]

BACKENDS = ("python", "numpy")


class TestProbability(unittest.TestCase):

    def test_event_probability(self):
        for backend in BACKENDS:
            with self.subTest(backend=backend):
                counts = _counts(
                    FIXTURE,
                    word="account",
                    backend=backend,
                )
                self.assertEqual(counts, (4, 8))
                self.assertEqual(_probability(*counts), 0.5)

    def test_prior(self):
        for backend in BACKENDS:
            with self.subTest(backend=backend):
                self.assertEqual(
                    prior("billing", FIXTURE, backend=backend),
                    3 / 8,
                )

    def test_word_given_category(self):
        for backend in BACKENDS:
            with self.subTest(backend=backend):
                self.assertEqual(
                    p_word_given_category(
                        "account", "billing", FIXTURE,
                        backend=backend,
                    ),
                    2 / 3,
                )

    def test_category_given_word(self):
        for backend in BACKENDS:
            with self.subTest(backend=backend):
                self.assertEqual(
                    p_category_given_word(
                        "billing", "account", FIXTURE,
                        backend=backend,
                    ),
                    2 / 4,
                )

    def test_conditional_denominators(self):
        for backend in BACKENDS:
            with self.subTest(backend=backend):
                self.assertEqual(
                    _counts(
                        FIXTURE,
                        word="account",
                        category="billing",
                        population="category",
                        backend=backend,
                    ),
                    (2, 3),
                )
                self.assertEqual(
                    _counts(
                        FIXTURE,
                        word="account",
                        category="billing",
                        population="word",
                        backend=backend,
                    ),
                    (2, 4),
                )

    def test_backend_agreement(self):
        for category in ("billing", "account", "technical"):
            for word in ("account", "my"):
                for function, args in (
                    (prior, (category, FIXTURE)),
                    (p_word_given_category,
                     (word, category, FIXTURE)),
                    (p_category_given_word,
                     (category, word, FIXTURE)),
                ):
                    with self.subTest(
                        category=category,
                        word=word,
                        function=function.__name__,
                    ):
                        self.assertEqual(
                            function(*args, backend="python"),
                            function(*args, backend="numpy"),
                        )

    def test_repetition_and_whole_word_matching(self):
        records = [
            {"text": "Account ACCOUNT account!",
             "category": "billing"},
            {"text": "accounting", "category": "billing"},
        ]

        for backend in BACKENDS:
            with self.subTest(backend=backend):
                self.assertEqual(
                    p_word_given_category(
                        "ACCOUNT!", "billing", records,
                        backend=backend,
                    ),
                    1 / 2,
                )

    def test_zero_numerator(self):
        for backend in BACKENDS:
            with self.subTest(backend=backend):
                self.assertEqual(
                    prior("unknown", FIXTURE, backend=backend),
                    0.0,
                )
                self.assertEqual(
                    p_word_given_category(
                        "unseenword", "billing", FIXTURE,
                        backend=backend,
                    ),
                    0.0,
                )
                self.assertEqual(
                    p_category_given_word(
                        "unknown", "account", FIXTURE,
                        backend=backend,
                    ),
                    0.0,
                )

    def test_zero_conditioning_population(self):
        for backend in BACKENDS:
            with self.subTest(backend=backend):
                with self.assertRaises(ValueError):
                    p_word_given_category(
                        "account", "unknown", FIXTURE,
                        backend=backend,
                    )

                with self.assertRaises(ValueError):
                    p_category_given_word(
                        "billing", "unseenword", FIXTURE,
                        backend=backend,
                    )

    def test_empty_training(self):
        for backend in BACKENDS:
            for function, args in (
                (prior, ("billing", [])),
                (p_word_given_category,
                 ("account", "billing", [])),
                (p_category_given_word,
                 ("billing", "account", [])),
            ):
                with self.subTest(
                    backend=backend,
                    function=function.__name__,
                ):
                    with self.assertRaises(ValueError):
                        function(*args, backend=backend)

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            prior("billing", FIXTURE, backend="invalid")

        for backend in BACKENDS:
            with self.subTest(backend=backend):
                for word in ("", "two words", "!!!", None):
                    with self.assertRaises(ValueError):
                        p_word_given_category(
                            word, "billing", FIXTURE,
                            backend=backend,
                        )

                with self.assertRaises(ValueError):
                    prior(None, FIXTURE, backend=backend)

    def test_training_records_unchanged(self):
        records = [dict(ticket) for ticket in FIXTURE]
        before = [dict(ticket) for ticket in records]

        for backend in BACKENDS:
            prior("billing", records, backend=backend)

            p_word_given_category(
                "account", "billing", records,
                backend=backend,
            )

            p_category_given_word(
                "billing", "account", records,
                backend=backend,
            )

        self.assertEqual(records, before)


if __name__ == "__main__":
    unittest.main()
