# Bolt Journal

## 2026-03-29 - Vectorizing Monte Carlo simulations for Portfolio Risk
**Learning:** Pure Python loops with standard library `random` functions perform poorly for stochastic or Monte Carlo simulations when scaling to thousands or tens of thousands of iterations. By leveraging vectorized NumPy array operations, we can generate all random vectors at once and run calculations elements-wise. Furthermore, we can replace sorting the entire array with partial partitioning (`np.partition` or exact index lookup using percentiles) or vector operations to significantly speed up quantile retrieval.
**Action:** Replace the standard library `random` loop in `src/financial_risk/monte_carlo_yield.py` with vectorized NumPy array functions (`np.random.normal`, `np.random.uniform`, and `np.percentile`) to compute the simulation in O(N) or vectorized time, maintaining high readability while securing several orders of magnitude speedups.
