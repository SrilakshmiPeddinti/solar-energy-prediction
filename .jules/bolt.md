# Bolt's Journal - Critical Learnings Only

## 2026-03-05 - [Monte Carlo Performance Vectorization]
**Learning:** Pure Python loops and standard library random functions in stochastic or Monte Carlo simulation workloads present a massive bottleneck. Vectorizing using NumPy array generation yields about ~10x speedup. Furthermore, using O(N) partitioning with `np.partition` instead of sorting the whole array to retrieve quantiles avoids unnecessary O(N log N) sorting.
**Action:** Always use vectorized NumPy operations and `np.partition` for any percentile/quantile retrieval in stochastic simulations.
