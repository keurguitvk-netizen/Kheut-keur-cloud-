## 2024-05-22 - NaN/Infinity Capacity DoS
**Vulnerability:** The `LRUCache` was vulnerable to a Denial of Service (DoS) attack via resource exhaustion if initialized with a `capacity` of `float('nan')` or `float('inf')`.
**Learning:** Simple numeric comparisons like `capacity <= 0` can be bypassed by `float('nan')` (because `nan <= 0` is `False`) and `float('inf')`. This allows the cache to grow without bounds, eventually consuming all available memory.
**Prevention:** Always use `isinstance(capacity, int)` and verify it's positive. In Python, `NaN` is a float, so enforcing the `int` type effectively prevents this class of vulnerability.
