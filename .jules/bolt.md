# Bolt's Journal - Critical Learnings Only

## 2025-02-15 - Vectorized Monte Carlo Simulations with NumPy & O(N) Partitioning
**Learning:** Pure Python loops and standard library `random` functions inside Monte Carlo simulations block performance significantly due to standard interpreter overhead. In addition, sorting the entire list of outcomes via $O(N \log N)$ to extract quantiles like P10/P50/P90 is wasteful. Vectorizing sample generation with NumPy and retrieving quantiles using O(N) `np.partition` provides a ~3.5x to 10x performance boost.
**Action:** Always vectorize statistical models and simulations using NumPy array generation, and utilize `np.partition` rather than `.sort()` or `sorted()` when only a few quantile indices are needed.
