import unittest

from router import ACCOUNT, BILLING, TECHNICAL, route, words
from router import _promotion_rules, route_with_trace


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


class BooleanRouteTests(unittest.TestCase):
    def test_compound_truth_table(self):
        cases = [
            ("", "other"),
            ("discount", "other"),
            ("text", "other"),
            ("text discount", "other"),
            ("code", "other"),
            ("code discount", "other"),
            ("code text", "account"),
            ("code text discount", "other"),
        ]

        for text, expected in cases:
            with self.subTest(text=text):
                self.assertEqual(route(text), expected)

    def test_boolean_routing_cases(self):
        cases = [
            ("sign-in code by text message", "account"),
            ("two-factor code", "account"),
            ("factor", "other"),
            ("code email", "other"),
            ("discount code by text", "other"),
            ("code factor discount", "other"),
            ("password", "account"),
            ("password discount code text", "account"),
            ("refund code text", "billing"),
            ("crash code factor", "technical"),
            ("", "other"),
        ]

        for text, expected in cases:
            with self.subTest(text=text):
                self.assertEqual(route(text), expected)


class ForwardChainingTests(unittest.TestCase):
    def test_initial_fact_extraction(self):
        facts = words("DISCOUNT code, at checkout!")
        self.assertEqual(facts, {"discount", "code", "at", "checkout"})
        self.assertNotIn("promotion_detected", facts)

    def test_intermediate_fact_creation(self):
        initial = words("discount code")
        derived = set()
        trace = []

        result = _promotion_rules(initial, derived, trace)

        self.assertIsNone(result)
        self.assertEqual(derived, {"promotion_detected"})
        self.assertEqual(trace, ["identify_promotion"])
        self.assertEqual(initial, {"discount", "code"})

    def test_t005_ordered_chain(self):
        text = (
            "The student discount code STUDY20 says "
            "it is invalid at checkout."
        )
        self.assertEqual(
            route_with_trace(text),
            ("billing", ["identify_promotion", "promotion_billing"]),
        )

    def test_t251_ordered_chain(self):
        text = (
            "The promo code from your newsletter only "
            "took 10% off instead of 25%."
        )
        self.assertEqual(
            route_with_trace(text),
            ("billing", ["identify_promotion", "promotion_billing"]),
        )

    def test_additional_training_supported_cases(self):
        examples = (
            "Is there a discount if we pay for two years upfront?",
            "Do you offer a nonprofit discount for the Team plan?",
        )

        for text in examples:
            with self.subTest(text=text):
                self.assertEqual(
                    route_with_trace(text),
                    ("billing", ["identify_promotion", "promotion_billing"]),
                )

    def test_missing_prerequisite(self):
        for text in ("checkout", "pay", "plan", "off"):
            with self.subTest(text=text):
                derived = set()
                trace = []

                result = _promotion_rules(words(text), derived, trace)

                self.assertIsNone(result)
                self.assertEqual(derived, set())
                self.assertEqual(trace, [])
                self.assertEqual(
                    route_with_trace(text),
                    ("other", ["other_default"]),
                )

    def test_missing_commercial_context(self):
        for text in ("discount", "promo", "discount code by text"):
            with self.subTest(text=text):
                self.assertEqual(
                    route_with_trace(text),
                    ("other", ["identify_promotion", "other_default"]),
                )

    def test_customer_cannot_supply_derived_fact(self):
        self.assertEqual(
            route_with_trace("promotion_detected checkout"),
            ("other", ["other_default"]),
        )

    def test_unrelated_tickets(self):
        for text in ("", "Thanks for the new colors", "?!..."):
            with self.subTest(text=text):
                self.assertEqual(
                    route_with_trace(text),
                    ("other", ["other_default"]),
                )

    def test_existing_rule_priority_and_traces(self):
        cases = (
            ("refund discount checkout", "billing", "billing_keyword"),
            ("crash discount checkout", "technical", "technical_keyword"),
            ("password discount checkout", "account", "account_keyword"),
            ("code text", "account", "account_verification_code"),
            ("two-factor code", "account", "account_verification_code"),
            ("refund crash password", "billing", "billing_keyword"),
        )

        for text, category, rule in cases:
            with self.subTest(text=text):
                self.assertEqual(route_with_trace(text), (category, [rule]))

    def test_category_only_contract(self):
        examples = (
            "discount checkout",
            "promo code off",
            "password",
            "crash",
            "refund",
            "discount",
            "unrelated",
        )

        for text in examples:
            with self.subTest(text=text):
                category, trace = route_with_trace(text)
                self.assertIs(type(route(text)), str)
                self.assertIs(type(trace), list)
                self.assertEqual(route(text), category)

    def test_whole_words_and_fact_isolation(self):
        self.assertEqual(route("discount checkout"), "billing")

        for text in (
            "discounted checkout",
            "promotion checkout",
            "discount payoff",
            "checkout",
        ):
            with self.subTest(text=text):
                self.assertEqual(route(text), "other")


if __name__ == "__main__":
    unittest.main()
