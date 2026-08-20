## 2025-05-18 - Monte Carlo Simulation Vectorization & Partitioning

**Learning:** Stochastic Monte Carlo calculations in Python are bounded by standard library `random` loop overhead and full array sorting ($O(N \log N)$). Replacing loops with `np.random.default_rng` vectorized array operations and using `np.partition` for $O(N)$ quantile selection reduced execution time by ~18x (~100ms down to ~5ms for 50k iterations).
**Action:** For Monte Carlo simulations or quantile calculations, generate all random draws in bulk via NumPy arrays and partition target quantiles with `np.partition` instead of sorting the whole array.
