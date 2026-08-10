# Bolt's Journal - Critical Learnings Only

## 2025-02-17 - Vectorizing Monte Carlo Yield Simulations and O(N) Partitioning
**Learning:** Using pure Python loops with `random.gauss` or `random.uniform` in a multi-thousand iteration Monte Carlo simulation creates a significant execution bottleneck. Additionally, using a full O(N log N) sort (`yields.sort()`) to retrieve percentiles like P10, P50, and P90 is highly inefficient when compared to O(N) selection. Vectorizing array generation using NumPy's standard random distributions and retrieving target quantiles via NumPy's O(N) `np.partition` reduces execution time drastically.
**Action:** For stochastic or Monte Carlo simulation workloads in this codebase, avoid pure Python loops and standard library random functions; vectorize using NumPy array generation and use O(N) partitioning with `np.partition` for quantile retrieval.
