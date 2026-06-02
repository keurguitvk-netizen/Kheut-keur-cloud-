## 2026-05-20 - Unbounded Memory Growth via NaN/Infinity Capacity
**Vulnerability:** The `LRUCache` could be initialized with `float('nan')` or `float('inf')` as capacity, leading to unbounded memory growth and potential Denial of Service (DoS).
**Learning:** Python's `NaN` values return `False` for almost all comparisons (e.g., `nan <= 0` is `False`), allowing them to bypass simple range checks.
**Prevention:** Always validate that numeric capacities are of the expected type (e.g., `int`) and within strictly defined bounds.
