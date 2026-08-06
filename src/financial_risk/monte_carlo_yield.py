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
        """Executes Monte Carlo simulations for P10, P50, and P90 financial yield curves using high-performance vectorized NumPy operations."""
        # Vectorized generation of random factors to avoid slow Python loops and standard random calls
        weather_factors = np.random.normal(1.0, 0.08, self.iterations)
        degradation_factors = np.random.uniform(0.985, 0.995, self.iterations)
        price_deviations = np.random.normal(1.0, 0.05, self.iterations)

        # Vectorized calculation of yields
        annual_mwhs = baseline_annual_mwh * weather_factors * degradation_factors
        yields = annual_mwhs * price_per_mwh_usd * price_deviations

        # Compute indices for quantiles
        idx_p10 = int(0.10 * self.iterations)
        idx_p50 = int(0.50 * self.iterations)
        idx_p90 = int(0.90 * self.iterations)

        # Efficient O(N) partitioning for quantile retrieval instead of O(N log N) full sorting
        partitioned_yields = np.partition(yields, [idx_p10, idx_p50, idx_p90])
        p10_rev = float(partitioned_yields[idx_p10])
        p50_rev = float(partitioned_yields[idx_p50])
        p90_rev = float(partitioned_yields[idx_p90])

        return {
            "iterations": self.iterations,
            "baseline_annual_mwh": baseline_annual_mwh,
            "p10_downside_revenue_usd": round(p10_rev, 2),
            "p50_expected_revenue_usd": round(p50_rev, 2),
            "p90_optimistic_revenue_usd": round(p90_rev, 2),
            "value_at_risk_95_pct_usd": round(p50_rev - p10_rev, 2),
        }
