# Sentinel Security Journal

## 2026-05-28 - Unbounded Memory Growth via NaN/Infinity Capacity
**Vulnerability:** The `LRUCache` allowed `float('nan')` and `float('inf')` as capacity. In Python, `nan <= 0` is `False`, so it bypassed the `capacity <= 0` check. Since `len(self.cache) > nan` is also always `False`, no eviction ever occurred, leading to unbounded memory growth and potential Denial of Service (DoS).
**Learning:** Standard numeric comparisons in Python can be bypassed by `NaN` values. Using simple `>=` or `<=` checks is insufficient for security-critical bounds when the input type might be a float.
**Prevention:** Always use `isinstance(val, int)` for security-critical numeric bounds that must be integers to ensure that `NaN` or `Infinity` (which are floats) cannot bypass validation logic.
