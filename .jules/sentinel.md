# Sentinel Security Journal

## 2026-05-27 - Unbounded Memory Growth via NaN/Infinity Capacity
**Vulnerability:** The `LRUCache` accepted `float('nan')` and `float('inf')` as valid capacities because comparisons like `nan <= 0` return `False`. This allowed the cache to grow indefinitely, leading to a potential Denial of Service (DoS) via memory exhaustion.
**Learning:** Standard numeric bounds checks are insufficient when floating-point special values like `NaN` are involved. `NaN` does not behave like a normal number in comparisons.
**Prevention:** Always use `isinstance(val, int)` for security-critical numeric bounds to ensure only valid integers are accepted.
