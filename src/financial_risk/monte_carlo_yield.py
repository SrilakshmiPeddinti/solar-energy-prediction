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
        """Executes Monte Carlo simulations for P10, P50, and P90 financial yield curves.

        OPTIMIZATION NOTES (BOLT ⚡):
        1. Vectorized simulation: Replaced pure Python loop with vectorized NumPy random array generation
           to avoid python overhead and utilise C-speed SIMD operations.
        2. Fast quantile selection: Replaced O(N log N) full list sort with O(N) linear time selection
           using np.partition.
        """
        # Vectorized generation of Gaussian weather factors, uniform degradation factors, and Gaussian market factors
        weather_factors = np.random.normal(1.0, 0.08, self.iterations)
        degradation_factors = np.random.uniform(0.985, 0.995, self.iterations)
        market_factors = np.random.normal(1.0, 0.05, self.iterations)

        # Element-wise operations computed in C-speed
        annual_mwh = baseline_annual_mwh * weather_factors * degradation_factors
        yields = annual_mwh * price_per_mwh_usd * market_factors

        # Calculate exact indices matching the original implementation
        idx_p10 = int(0.10 * self.iterations)
        idx_p50 = int(0.50 * self.iterations)
        idx_p90 = int(0.90 * self.iterations)

        # Retrieve the percentile elements using O(N) partitioning rather than full sorting
        partitioned = np.partition(yields, [idx_p10, idx_p50, idx_p90])
        p10_rev = partitioned[idx_p10]
        p50_rev = partitioned[idx_p50]
        p90_rev = partitioned[idx_p90]

        return {
            "iterations": self.iterations,
            "baseline_annual_mwh": baseline_annual_mwh,
            "p10_downside_revenue_usd": round(float(p10_rev), 2),
            "p50_expected_revenue_usd": round(float(p50_rev), 2),
            "p90_optimistic_revenue_usd": round(float(p90_rev), 2),
            "value_at_risk_95_pct_usd": round(float(p50_rev - p10_rev), 2),
        }
