## 2026-06-02 - Unbounded Memory Growth via NaN/Infinity Capacity

**Vulnerability:** The `LRUCache` implementation allowed `float('nan')` and `float('inf')` as capacity values. This caused the cache to grow without bounds because comparisons like `len(self.cache) > self.capacity` always return `False` for `NaN` and rarely for `Infinity`, leading to a potential Denial of Service (DoS) via memory exhaustion.

**Learning:** Standard numeric comparisons in Python can be bypassed by special float values. `NaN` in particular is not greater than, less than, or equal to any other number, including itself.

**Prevention:** Use strict type validation (`isinstance(capacity, int)`) for resource limits to ensure they are well-defined integers and cannot be bypassed by special floating-point values.
