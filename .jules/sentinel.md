## 2026-06-02 - Unbounded Memory Growth via NaN/Infinity Capacity
**Vulnerability:** The `LRUCache` accepted `NaN` and `Infinity` as capacity values. Since `len(cache) > float('nan')` is always `False`, the eviction logic was bypassed for `NaN`. For `Infinity`, the limit was effectively unreachable, leading to potential Denial of Service (DoS) through unbounded memory consumption.
**Learning:** Python's comparison operators can be bypassed by `NaN` values. Explicit type checks or strict numeric validation are necessary for security-critical bounds.
**Prevention:** Always validate that numeric inputs for resource limits are of the expected type (e.g., `int`) and within valid ranges.
