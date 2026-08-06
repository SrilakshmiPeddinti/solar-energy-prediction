# Bolt's Journal

## 2026-03-05 - Vectorization and O(N) Partitioning for Monte Carlo Simulations
**Learning:** Pure Python loops combined with repeated calls to `random.gauss` and `random.uniform` and followed by standard full sorting (O(N log N)) are a significant bottleneck in Monte Carlo engines. Vectorizing simulation paths with NumPy's vectorized distributions (`np.random.normal`, `np.random.uniform`) and using `np.partition` for O(N) quantile retrieval achieves a ~7x speedup.
**Action:** Always favor vectorized array generation in NumPy over pure Python `for` loops and standard library `random` functions for stochastic processes. Retrieve target percentiles/quantiles using `np.partition` instead of sorting the entire array first.
