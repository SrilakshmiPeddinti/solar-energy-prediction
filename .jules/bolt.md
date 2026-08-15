# Bolt's Journal

## 2026-03-30 - Vectorized Monte Carlo simulation with O(N) quantile extraction
**Learning:** Pure Python `for` loops and `random.gauss()` calls in stochastic simulation loops create significant interpreter overhead. Combining NumPy vectorization (`np.random.normal`, `np.random.uniform`) with `np.partition` for quantile extraction reduces execution time by ~7.5x (from ~98ms to ~13ms for 50k iterations).
**Action:** Use NumPy vectorized generation and `np.partition` instead of Python loops and `list.sort()` when calculating quantiles/percentiles in Monte Carlo or stochastic engines.
