# Bolt's Journal - Critical Learnings Only

## 2026-10-24 - [Vectorization & np.partition for Stochastic Simulations]
**Learning:** For stochastic simulations (such as Monte Carlo), executing loops in pure Python with the standard `random` library is highly inefficient. Vectorizing the calculations using NumPy arrays and fetching quantiles using `np.partition` instead of sorting the whole list yields around a 7-8x speedup.
**Action:** Avoid Python-level loops for large random iterations; use multi-dimensional NumPy arrays and fast partitioning functions.
