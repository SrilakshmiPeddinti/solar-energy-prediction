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
        """
        Executes Monte Carlo simulations for P10, P50, and P90 financial yield curves.

        ⚡ Optimized by Bolt:
          1. Vectorized sample generation using NumPy arrays instead of pure Python loops and 'random.gauss'/'random.uniform'.
          2. Used O(N) 'np.partition' to retrieve exact percentiles without sorting the entire yields array (O(N log N)).
        """
        # Generate random factor arrays directly with NumPy (vectorized)
        weather_factor = np.random.normal(1.0, 0.08, self.iterations)
        degradation_factor = np.random.uniform(0.985, 0.995, self.iterations)
        price_factor = np.random.normal(1.0, 0.05, self.iterations)

        # Calculate yields across all elements in parallel (vectorized)
        annual_mwh = baseline_annual_mwh * weather_factor * degradation_factor
        yields = annual_mwh * price_per_mwh_usd * price_factor

        # Retrieve exact index corresponding to percentile rank
        # Standard np.percentile works too, but np.partition ensures exact index indexing as in original code
        p10_idx = int(0.10 * self.iterations)
        p50_idx = int(0.50 * self.iterations)
        p90_idx = int(0.90 * self.iterations)

        partitioned = np.partition(yields, [p10_idx, p50_idx, p90_idx])
        p10_rev = float(partitioned[p10_idx])
        p50_rev = float(partitioned[p50_idx])
        p90_rev = float(partitioned[p90_idx])

        return {
            "iterations": self.iterations,
            "baseline_annual_mwh": baseline_annual_mwh,
            "p10_downside_revenue_usd": round(p10_rev, 2),
            "p50_expected_revenue_usd": round(p50_rev, 2),
            "p90_optimistic_revenue_usd": round(p90_rev, 2),
            "value_at_risk_95_pct_usd": round(p50_rev - p10_rev, 2),
        }
