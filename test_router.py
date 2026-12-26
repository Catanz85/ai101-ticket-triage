import unittest

from router import ACCOUNT, BILLING, TECHNICAL, route, words


class WordsTests(unittest.TestCase):
    def test_unique_lowercase_words(self):
        result = words("Refund REFUND refund!")
        self.assertIs(type(result), set)
        self.assertEqual(result, {"refund"})

    def test_punctuation_separates_words(self):
        self.assertEqual(
            words("Login,failed—reset/password_2FA!"),
            {"login", "failed", "reset", "password", "2fa"},
        )

    def test_empty_sets(self):
        for text in ("", "  \t\n", "?!.,—_"):
            with self.subTest(text=text):
                result = words(text)
                self.assertIs(type(result), set)
                self.assertEqual(result, set())

    def test_set_operations(self):
        ticket = words("Refund, password reset!")
        self.assertTrue("refund" in ticket)
        self.assertEqual(ticket & BILLING, {"refund"})
        keywords = BILLING | TECHNICAL | ACCOUNT
        self.assertEqual(ticket & keywords, {"refund", "password"})
        self.assertEqual(ticket - keywords, {"reset"})


class RouteTests(unittest.TestCase):
    def test_lesson_examples(self):
        self.assertEqual(route("i need a refund for my subscription"), "billing")
        self.assertEqual(route("I NEED A REFUND FOR MY SUBSCRIPTION"), "billing")
        self.assertEqual(route("My app keeps crashing when I open a note"), "technical")
        self.assertEqual(route("I forgot my password"), "account")
        self.assertEqual(route("Can you add more notebook colors?"), "other")

    def test_exact_words(self):
        self.assertEqual(route(text="refund"), "billing")
        self.assertEqual(route("crash"), "technical")
        self.assertEqual(route("password"), "account")

    def test_case_punctuation_and_repetition(self):
        self.assertEqual(route("INVOICE,invoice!"), "billing")
        self.assertEqual(route("It/CrAsHeS."), "technical")
        self.assertEqual(route("Forgot:PW?"), "account")

    def test_fallback(self):
        for text in ("", "?!...", "Thanks for the new colors"):
            with self.subTest(text=text):
                self.assertEqual(route(text), "other")

    def test_substrings_do_not_match(self):
        for text in ("nonrefundable", "gatecrasher", "passwordless", "re-fund"):
            with self.subTest(text=text):
                self.assertEqual(route(text), "other")

    def test_precedence(self):
        self.assertEqual(route("password/crash,refund"), "billing")
        self.assertEqual(route("password crash"), "technical")


if __name__ == "__main__":
    unittest.main()
