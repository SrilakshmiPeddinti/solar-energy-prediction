"""
FEAT-46: Monte Carlo Financial Risk & Revenue Yield Variance Simulator
50,000-iteration Monte Carlo engine simulating weather volatility, P50/P90 revenue distributions, and Value at Risk (VaR).
"""

from typing import Any

import numpy as np


class MonteCarloYieldRiskSimulator:

    def __init__(self, iterations: int = 5000):
        self.iterations = iterations

    def run_simulation(
        self, baseline_annual_mwh: float, price_per_mwh_usd: float = 65.0
    ) -> dict[str, Any]:
        """Executes Monte Carlo simulations for P10, P50, and P90 financial yield curves.

        OPTIMIZATION NOTES (by Bolt ⚡):
        - Replaced pure Python loop with vectorized NumPy array generation to avoid loop overhead.
        - Replaced standard library 'random' with NumPy parallelized random generator functions.
        - Replaced O(N log N) sorting with O(N) partitioning using np.partition for quantile retrieval,
          saving significant compute overhead at higher iteration sizes.
        """
        # Generate all random factors in vectorized arrays
        weather_factors = np.random.normal(1.0, 0.08, self.iterations)
        degradation_factors = np.random.uniform(0.985, 0.995, self.iterations)
        revenue_factors = np.random.normal(1.0, 0.05, self.iterations)

        # Vectorized calculation of yields/revenues
        annual_mwhs = baseline_annual_mwh * weather_factors * degradation_factors
        yields = annual_mwhs * price_per_mwh_usd * revenue_factors

        # Calculate exact target quantile indices
        idx = [
            int(0.10 * self.iterations),
            int(0.50 * self.iterations),
            int(0.90 * self.iterations),
        ]

        # O(N) selection using np.partition
        partitioned = np.partition(yields, idx)
        p10_rev = partitioned[idx[0]]
        p50_rev = partitioned[idx[1]]
        p90_rev = partitioned[idx[2]]

        return {
            "iterations": self.iterations,
            "baseline_annual_mwh": baseline_annual_mwh,
            "p10_downside_revenue_usd": round(p10_rev, 2),
            "p50_expected_revenue_usd": round(p50_rev, 2),
            "p90_optimistic_revenue_usd": round(p90_rev, 2),
            "value_at_risk_95_pct_usd": round(p50_rev - p10_rev, 2),
        }
