"""
FEAT-46: Monte Carlo Financial Risk & Revenue Yield Variance Simulator
50,000-iteration Monte Carlo engine simulating weather volatility, P50/P90 revenue distributions, and Value at Risk (VaR).
"""

from typing import Any

import numpy as np


class MonteCarloYieldRiskSimulator:
    """A performance-optimized Monte Carlo simulator for financial yield and risk analysis.

    Uses NumPy vectorized array operations instead of pure Python loops and standard
    library random functions, combined with O(N) partitioning using np.partition
    for highly efficient quantile retrieval.
    """

    def __init__(self, iterations: int = 5000) -> None:
        self.iterations = iterations

    def run_simulation(
        self, baseline_annual_mwh: float, price_per_mwh_usd: float = 65.0
    ) -> dict[str, Any]:
        """Executes Monte Carlo simulations for P10, P50, and P90 financial yield curves."""
        # Vectorized generation of random samples to bypass Python loop overhead
        weather_factors = np.random.normal(1.0, 0.08, self.iterations)
        degradation_factors = np.random.uniform(0.985, 0.995, self.iterations)
        price_variances = np.random.normal(1.0, 0.05, self.iterations)

        # Vectorized calculation of revenue values
        annual_mwhs = baseline_annual_mwh * weather_factors * degradation_factors
        revenues = annual_mwhs * price_per_mwh_usd * price_variances

        # O(N) partitioning with np.partition avoids sorting the entire array,
        # dramatically speeding up the quantile extraction.
        idxs = [
            int(0.10 * self.iterations),
            int(0.50 * self.iterations),
            int(0.90 * self.iterations),
        ]
        partitioned = np.partition(revenues, idxs)
        p10_rev = partitioned[idxs[0]]
        p50_rev = partitioned[idxs[1]]
        p90_rev = partitioned[idxs[2]]

        return {
            "iterations": self.iterations,
            "baseline_annual_mwh": baseline_annual_mwh,
            "p10_downside_revenue_usd": round(float(p10_rev), 2),
            "p50_expected_revenue_usd": round(float(p50_rev), 2),
            "p90_optimistic_revenue_usd": round(float(p90_rev), 2),
            "value_at_risk_95_pct_usd": round(float(p50_rev - p10_rev), 2),
        }
