import unittest

from src.option_chain import OptionChainError, analyze_option_chain


class AnalyzeOptionChainTests(unittest.TestCase):
    def setUp(self):
        self.rows = [
            {"strike": 22000, "option_type": "CE", "oi": 100, "change_oi": 10, "ltp": 120},
            {"strike": 22000, "option_type": "PE", "oi": 150, "change_oi": 20, "ltp": 110},
            {"strike": 22100, "option_type": "CE", "oi": 200, "change_oi": -5, "ltp": 80},
            {"strike": 22100, "option_type": "PE", "oi": 250, "change_oi": 15, "ltp": 140},
        ]

    def test_totals_and_pcr(self):
        result = analyze_option_chain(self.rows)
        summary = result["summary"]
        self.assertEqual(summary["total_ce_oi"], 300)
        self.assertEqual(summary["total_pe_oi"], 400)
        self.assertAlmostEqual(summary["pcr_oi"], 400 / 300)
        self.assertEqual(summary["total_ce_change_oi"], 5)
        self.assertEqual(summary["total_pe_change_oi"], 35)
        self.assertEqual(summary["contracts_received"], 4)

    def test_strikes_are_sorted(self):
        result = analyze_option_chain(list(reversed(self.rows)))
        self.assertEqual([x["strike"] for x in result["by_strike"]], [22000, 22100])

    def test_missing_side_is_null(self):
        result = analyze_option_chain([self.rows[0]])
        self.assertIsNone(result["by_strike"][0]["pe_oi"])

    def test_zero_ce_oi_returns_null_pcr(self):
        row = {"strike": 22000, "option_type": "PE", "oi": 10, "change_oi": 1, "ltp": 5}
        self.assertIsNone(analyze_option_chain([row])["summary"]["pcr_oi"])

    def test_invalid_option_type_rejected(self):
        row = {"strike": 22000, "option_type": "CALL", "oi": 10, "change_oi": 1, "ltp": 5}
        with self.assertRaises(OptionChainError):
            analyze_option_chain([row])

    def test_negative_oi_rejected(self):
        row = {"strike": 22000, "option_type": "CE", "oi": -1, "change_oi": 1, "ltp": 5}
        with self.assertRaises(OptionChainError):
            analyze_option_chain([row])

    def test_non_finite_values_rejected(self):
        for invalid in (float("nan"), float("inf"), float("-inf")):
            row = {"strike": 22000, "option_type": "CE", "oi": 10, "change_oi": 1, "ltp": invalid}
            with self.subTest(value=invalid), self.assertRaises(OptionChainError):
                analyze_option_chain([row])

    def test_zero_strike_rejected(self):
        row = {"strike": 0, "option_type": "CE", "oi": 10, "change_oi": 1, "ltp": 5}
        with self.assertRaises(OptionChainError):
            analyze_option_chain([row])

    def test_boolean_numeric_field_rejected(self):
        row = {"strike": 22000, "option_type": "CE", "oi": True, "change_oi": 1, "ltp": 5}
        with self.assertRaises(OptionChainError):
            analyze_option_chain([row])

    def test_duplicate_contract_rejected(self):
        with self.assertRaises(OptionChainError):
            analyze_option_chain([self.rows[0], self.rows[0]])


if __name__ == "__main__":
    unittest.main()
