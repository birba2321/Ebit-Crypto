import importlib.util
import sys
import unittest
from pathlib import Path

MODULE_PATH = (
    Path(__file__).resolve().parents[1] / "wallet-app" / "risk_calculator.py"
)
SPEC = importlib.util.spec_from_file_location("risk_calculator", MODULE_PATH)
risk_calculator = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = risk_calculator
SPEC.loader.exec_module(risk_calculator)

MiningScenario = risk_calculator.MiningScenario
assess = risk_calculator.assess
stress_test = risk_calculator.stress_test


class RiskCalculatorTests(unittest.TestCase):
    def test_electricity_cost_can_exceed_rewards(self):
        scenario = MiningScenario(
            hardware_cost=3000,
            power_watts=3000,
            electricity_price_per_kwh=0.30,
            expected_daily_reward_value=15,
        )

        result = assess(scenario)

        self.assertAlmostEqual(result.daily_electricity_cost, 21.60)
        self.assertAlmostEqual(result.daily_operating_profit, -6.60)
        self.assertAlmostEqual(result.break_even_daily_reward_value, 21.60)
        self.assertIsNone(result.payback_days)

    def test_pool_fee_and_downtime_reduce_rewards(self):
        scenario = MiningScenario(
            hardware_cost=1000,
            power_watts=1000,
            electricity_price_per_kwh=0.20,
            expected_daily_reward_value=20,
            pool_fee_percent=10,
            uptime_percent=50,
        )

        result = assess(scenario)

        self.assertAlmostEqual(result.daily_reward_net, 9.0)
        self.assertAlmostEqual(result.daily_electricity_cost, 2.4)
        self.assertAlmostEqual(result.daily_operating_profit, 6.6)

    def test_payback_and_net_result_include_hardware(self):
        scenario = MiningScenario(
            hardware_cost=660,
            power_watts=0,
            electricity_price_per_kwh=0.30,
            expected_daily_reward_value=10,
            hardware_resale_value=60,
            days=90,
        )

        result = assess(scenario)

        self.assertAlmostEqual(result.payback_days, 60)
        self.assertAlmostEqual(result.net_profit_including_hardware, 300)

    def test_stress_test_reduces_reward_value(self):
        scenario = MiningScenario(
            hardware_cost=1000,
            power_watts=1000,
            electricity_price_per_kwh=0.25,
            expected_daily_reward_value=20,
        )

        result = stress_test(scenario, reward_value_change_percent=-30)

        self.assertAlmostEqual(result.daily_reward_net, 14)
        self.assertAlmostEqual(result.daily_operating_profit, 8)

    def test_invalid_percent_is_rejected(self):
        with self.assertRaises(ValueError):
            MiningScenario(
                hardware_cost=1000,
                power_watts=1000,
                electricity_price_per_kwh=0.25,
                expected_daily_reward_value=20,
                uptime_percent=101,
            )


if __name__ == "__main__":
    unittest.main()
