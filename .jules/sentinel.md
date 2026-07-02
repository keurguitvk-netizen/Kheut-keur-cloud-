## 2025-02-12 - Denial of Service via NaN Capacity Bypass
**Vulnerability:** The `LRUCache` constructor used `capacity <= 0` for validation. Passing `float('nan')` as capacity bypassed this check because any comparison with `NaN` returns `False`. This allowed the cache to grow indefinitely, leading to a potential Denial of Service (DoS) via memory exhaustion.
**Learning:** Numeric comparisons in Python (and many other languages) are not sufficient to validate inputs that could be `NaN` or `Infinity`.
**Prevention:** Use `isinstance(capacity, int)` to enforce strict type validation for critical resource-limiting parameters, ensuring they are actual integers before performing range checks.
