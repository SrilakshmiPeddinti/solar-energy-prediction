## 2025-05-20 - Vectorized Monte Carlo Simulations with NumPy & np.partition

**Learning:** Pure Python `for` loops with standard library `random` functions and full array sorting (`sort()`) create significant performance bottlenecks in stochastic simulations. Vectorizing random generation and replacing full O(N log N) sorting with O(N) selection using `np.partition` yields a 7x-10x speedup while maintaining float type compatibility.
**Action:** When working on Monte Carlo or stochastic risk simulation modules, generate samples in bulk via NumPy vector operations and retrieve quantiles with `np.partition` instead of sorting the whole array.
