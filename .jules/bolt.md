# Bolt's Journal

## 2026-03-05 - Vectorizing Monte Carlo Simulations in Python
**Learning:** Pure Python loops and the standard library `random` module introduce significant performance overhead for high-iteration stochastic workloads. Vectorizing these operations using NumPy's array-based random generators and using $O(N)$ partitioning (`np.partition`) instead of sorting the whole array improves execution speed by several orders of magnitude.
**Action:** Always vectorize simulation workloads using NumPy, and retrieve quantiles using `np.partition`.
