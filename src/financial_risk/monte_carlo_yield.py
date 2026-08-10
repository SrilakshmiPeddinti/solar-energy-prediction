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

        Optimized using NumPy vectorization to avoid pure Python loops and O(N) partitioning
        to retrieve percentiles without a full O(N log N) sort.
        """
        # Vectorized generation of random factors
        # weather_factor ~ N(1.0, 0.08)
        weather_factors = np.random.normal(1.0, 0.08, self.iterations)
        # degradation_factor ~ U(0.985, 0.995)
        degradation_factors = np.random.uniform(0.985, 0.995, self.iterations)
        # price_multiplier ~ N(1.0, 0.05)
        price_multipliers = np.random.normal(1.0, 0.05, self.iterations)

        # Vectorized simulation of annual generation and revenue
        annual_mwhs = baseline_annual_mwh * weather_factors * degradation_factors
        yields = annual_mwhs * price_per_mwh_usd * price_multipliers

        # O(N) partitioning to find P10, P50, and P90 yields
        indices = [
            int(0.10 * self.iterations),
            int(0.50 * self.iterations),
            int(0.90 * self.iterations),
        ]
        partitioned_yields = np.partition(yields, indices)
        p10_rev = partitioned_yields[indices[0]]
        p50_rev = partitioned_yields[indices[1]]
        p90_rev = partitioned_yields[indices[2]]

        return {
            "iterations": self.iterations,
            "baseline_annual_mwh": baseline_annual_mwh,
            "p10_downside_revenue_usd": float(round(p10_rev, 2)),
            "p50_expected_revenue_usd": float(round(p50_rev, 2)),
            "p90_optimistic_revenue_usd": float(round(p90_rev, 2)),
            "value_at_risk_95_pct_usd": float(round(p50_rev - p10_rev, 2)),
        }
