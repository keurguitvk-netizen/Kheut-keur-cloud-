## 2026-05-20 - Unbounded Memory Growth via NaN/Infinity Capacity
**Vulnerability:** The `LRUCache` constructor accepted `NaN` and `Infinity` as capacity values. Because `nan <= 0` is false and `Infinity > 0` is true, these values bypassed the initial sanity check, allowing the cache to grow without bound and potentially causing a Denial of Service (DoS) through memory exhaustion.
**Learning:** Standard numeric comparisons in Python (and many other languages) fail to account for special floating-point values like `NaN`. Relying solely on `value <= 0` is insufficient when the input can be a float.
**Prevention:** Always validate that capacity-related inputs are strictly of the expected type (e.g., `int`) using `isinstance(val, int)` before performing range checks.
