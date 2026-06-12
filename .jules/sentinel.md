## 2026-06-02 - Unbounded Memory Growth via Non-Integer Capacity
**Vulnerability:** The `LRUCache` allowed `float('inf')` and `float('nan')` as capacity values. `inf` bypasses the eviction logic (`len(cache) > capacity` is always false), and `nan` results in unpredictable comparison behavior, both leading to unbounded memory growth (DoS risk).
**Learning:** Standard inequality checks (`<= 0`) are insufficient for floating-point inputs in security-critical resource limits. `NaN` and `Infinity` can bypass simple bounds checks.
**Prevention:** Use strict type validation `isinstance(capacity, int)` for all resource limits to ensure they behave as discrete, finite values.
