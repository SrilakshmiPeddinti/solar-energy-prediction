## 2026-03-30 - Vectorized Monte Carlo & O(N) Quantile Partitioning
**Learning:** In stochastic Monte Carlo simulations, standard Python `for` loops combined with `random` and list sorting (`sort()`) are performance bottlenecks. Vectorizing random generation via `np.random.default_rng()` and replacing $O(N \log N)$ sorting with $O(N)$ `np.partition` reduces execution time from ~98ms to ~5.7ms for 50,000 iterations (~17x speedup).
**Action:** Always prefer vectorized NumPy generation and $O(N)$ partitioning for percentile/quantile extraction in Monte Carlo simulation engines.
