## 2026-06-02 - Unbounded Memory Growth via Non-Integer Capacity
**Vulnerability:** The `LRUCache` implementation allowed `float('nan')` and `float('inf')` as capacity values. When capacity was `NaN`, the comparison `len(self.cache) > self.capacity` always evaluated to `False`, allowing the cache to grow without bound and potentially causing a Denial of Service (DoS) via memory exhaustion.
**Learning:** Python's comparison logic with `NaN` can be leveraged to bypass security boundaries or resource limits if type and value validation are not strictly enforced.
**Prevention:** Always validate that resource limits (like cache capacity) are not just positive, but also of the expected numeric type (e.g., `int`) to prevent non-standard float values from bypassing checks.
