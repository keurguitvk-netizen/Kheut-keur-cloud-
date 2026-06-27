## 2026-06-27 - Denial of Service via NaN/Infinity Capacity Bypass
**Vulnerability:** The `LRUCache` allowed initialization with `float('nan')` or `float('inf')` as the capacity. Since Python comparisons with `NaN` always return `False`, the `len(self.cache) > self.capacity` check failed to trigger eviction, leading to unbounded memory growth.
**Learning:** Python's dynamic typing and IEEE 754 float behavior (specifically `NaN`) can lead to subtle logic bypasses in resource management code if types are not strictly validated.
**Prevention:** Always use `isinstance(val, int)` when validating capacity or size-related parameters in performance-critical or resource-constrained data structures.
