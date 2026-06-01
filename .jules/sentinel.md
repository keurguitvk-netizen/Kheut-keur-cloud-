## 2026-05-20 - Unbounded Memory Growth via NaN/Infinity Capacity
**Vulnerability:** The `LRUCache` allowed `float('nan')` or `float('inf')` as capacity. In Python, `NaN` comparisons (e.g., `nan <= 0`) return `False`, which bypassed the capacity validation. A `NaN` capacity resulted in the eviction logic never triggering (`len(cache) > nan` is always `False`), leading to unbounded memory growth and potential Denial of Service (DoS).
**Learning:** Standard numeric bounds checks (`x <= 0`) are insufficient when the input type can be `float`, as special values like `NaN` bypass these checks.
**Prevention:** Use `isinstance(val, int)` to enforce integer types for resource limits, or explicitly check for `math.isnan()` and `math.isinf()` if floats are allowed.
