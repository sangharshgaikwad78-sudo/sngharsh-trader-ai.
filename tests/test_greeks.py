import unittest

from src.greeks import GreeksError, implied_volatility, price_and_greeks


class GreeksTests(unittest.TestCase):
    def test_call_and_put_delta_relationship(self):
        call = price_and_greeks(100, 100, 1, 0.2, 0.05, 0, "CE")
        put = price_and_greeks(100, 100, 1, 0.2, 0.05, 0, "PE")
        self.assertGreater(call["delta"], 0)
        self.assertLess(put["delta"], 0)
        self.assertAlmostEqual(call["delta"] - put["delta"], 1.0, places=7)

    def test_gamma_and_vega_are_positive(self):
        result = price_and_greeks(100, 100, 0.5, 0.25)
        self.assertGreater(result["gamma"], 0)
        self.assertGreater(result["vega_per_1_00_volatility"], 0)

    def test_call_put_prices_nonnegative(self):
        for kind in ("CE", "PE"):
            self.assertGreaterEqual(price_and_greeks(100, 105, 0.5, 0.3, option_type=kind)["theoretical_price"], 0)

    def test_iv_round_trip(self):
        original = 0.24
        price = price_and_greeks(100, 105, 0.75, original, 0.04, 0.01, "CE")["theoretical_price"]
        recovered = implied_volatility(price, 100, 105, 0.75, 0.04, 0.01, "CE")
        self.assertAlmostEqual(recovered, original, places=6)

    def test_invalid_option_type(self):
        with self.assertRaises(GreeksError):
            price_and_greeks(100, 100, 1, 0.2, option_type="CALL")

    def test_implied_volatility_rejects_invalid_solver_settings(self):
        with self.assertRaises(GreeksError):
            implied_volatility(10, 100, 100, 1, tolerance=0)
        with self.assertRaises(GreeksError):
            implied_volatility(10, 100, 100, 1, max_iterations=0)

    def test_implied_volatility_rejects_non_finite_market_inputs(self):
        with self.assertRaises(GreeksError):
            implied_volatility(10, 100, 100, 1, rate=float("nan"))

    def test_nonpositive_volatility(self):
        with self.assertRaises(GreeksError):
            price_and_greeks(100, 100, 1, 0)


if __name__ == "__main__":
    unittest.main()
