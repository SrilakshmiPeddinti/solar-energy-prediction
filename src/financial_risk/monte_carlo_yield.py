"""
FEAT-46: Monte Carlo Financial Risk & Revenue Yield Variance Simulator
50,000-iteration Monte Carlo engine simulating weather volatility, P50/P90 revenue distributions, and Value at Risk (VaR).
"""

from typing import Dict, Any, Optional
import numpy as np


class MonteCarloYieldRiskSimulator:
    def __init__(self, iterations: int = 5000):
        self.iterations = iterations

    def run_simulation(
        self,
        baseline_annual_mwh: float,
        price_per_mwh_usd: float = 65.0,
        seed: Optional[int] = None,
    ) -> Dict[str, Any]:
        """Executes Monte Carlo simulations for P10, P50, and P90 financial yield curves using vectorized NumPy operations."""
        # Bolt Optimization: Vectorized simulation avoiding expensive pure Python loops and standard library random functions.
        # Use np.random.default_rng() for fast random number generation and O(N) partitioning with np.partition for rapid quantile retrieval.
        rng = np.random.default_rng(seed)

        weather_factor = rng.normal(1.0, 0.08, self.iterations)
        degradation_factor = rng.uniform(0.985, 0.995, self.iterations)
        price_factor = rng.normal(1.0, 0.05, self.iterations)

        annual_mwh = baseline_annual_mwh * weather_factor * degradation_factor
        revenue = annual_mwh * price_per_mwh_usd * price_factor

        # Calculate partition indices for the quantiles
        idx_10 = int(0.10 * self.iterations)
        idx_50 = int(0.50 * self.iterations)
        idx_90 = int(0.90 * self.iterations)

        # Retrieve exact quantiles in O(N) time with np.partition
        partitioned = np.partition(revenue, [idx_10, idx_50, idx_90])
        p10_rev = float(partitioned[idx_10])
        p50_rev = float(partitioned[idx_50])
        p90_rev = float(partitioned[idx_90])

        return {
            "iterations": self.iterations,
            "baseline_annual_mwh": baseline_annual_mwh,
            "p10_downside_revenue_usd": round(p10_rev, 2),
            "p50_expected_revenue_usd": round(p50_rev, 2),
            "p90_optimistic_revenue_usd": round(p90_rev, 2),
            "value_at_risk_95_pct_usd": round(p50_rev - p10_rev, 2),
        }
