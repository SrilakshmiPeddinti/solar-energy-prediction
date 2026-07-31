# Bolt's Journal - Critical Learnings Only

This journal contains Bolt's critical learnings for performance improvements in this codebase.

## 2026-03-05 - [Monte Carlo Optimization with Vectorization]
**Learning:** For stochastic/Monte Carlo workloads, pure Python loops and standard library random functions are highly inefficient. Using vectorized NumPy array operations drastically reduces runtime. Using O(N) partitioning like `np.partition` instead of sorting the whole list `yields.sort()` further optimizes percentile/quantile retrieval.
**Action:** Replace manual loops and `random.gauss` or `random.uniform` calls in simulation functions with vectorized NumPy calls, and use `np.percentile` or `np.partition` for quantile extraction.
