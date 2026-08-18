"""
FEAT-46: Monte Carlo Financial Risk & Revenue Yield Variance Simulator
50,000-iteration Monte Carlo engine simulating weather volatility, P50/P90 revenue distributions, and Value at Risk (VaR).
"""

import numpy as np
from typing import Dict, Any


class MonteCarloYieldRiskSimulator:
    def __init__(self, iterations: int = 5000):
        self.iterations = iterations

    def run_simulation(
        self, baseline_annual_mwh: float, price_per_mwh_usd: float = 65.0
    ) -> Dict[str, Any]:
        """Executes Monte Carlo simulations for P10, P50, and P90 financial yield curves."""
        # Bolt ⚡ Performance Optimization:
        # Vectorized simulation using NumPy array generation instead of pure Python loops.
        # Vectorized random sampling:
        weather_factor = np.random.normal(1.0, 0.08, size=self.iterations)
        degradation_factor = np.random.uniform(0.985, 0.995, size=self.iterations)
        price_factor = np.random.normal(1.0, 0.05, size=self.iterations)

        # Compute yields in vectorized array operations
        yields = (
            baseline_annual_mwh
            * weather_factor
            * degradation_factor
            * price_per_mwh_usd
            * price_factor
        )

        # O(N) quantile selection via np.partition instead of full O(N log N) sorting
        p10_idx = int(0.10 * self.iterations)
        p50_idx = int(0.50 * self.iterations)
        p90_idx = int(0.90 * self.iterations)

        part = np.partition(yields, (p10_idx, p50_idx, p90_idx))
        p10_rev = float(part[p10_idx])
        p50_rev = float(part[p50_idx])
        p90_rev = float(part[p90_idx])

        return {
            "iterations": self.iterations,
            "baseline_annual_mwh": baseline_annual_mwh,
            "p10_downside_revenue_usd": round(p10_rev, 2),
            "p50_expected_revenue_usd": round(p50_rev, 2),
            "p90_optimistic_revenue_usd": round(p90_rev, 2),
            "value_at_risk_95_pct_usd": round(p50_rev - p10_rev, 2),
        }
