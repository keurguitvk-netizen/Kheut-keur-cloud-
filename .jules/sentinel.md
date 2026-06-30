## 2025-01-24 - DoS via NaN/Infinity Capacity Bypass

**Vulnerability:** The `LRUCache` allowed initialization with non-integer capacities such as `float('nan')` or `float('inf')`. Because comparisons with `NaN` (e.g., `len(cache) > capacity`) always return `False` in Python, the eviction logic was bypassed, allowing the cache to grow unbounded and potentially exhaust system memory (Denial of Service).

**Learning:** Python's dynamic typing combined with the unique behavior of `float('nan')` (always returning `False` in comparisons) can lead to logic bypasses in resource management code if input types are not strictly validated.

**Prevention:** Always use strict type validation (e.g., `isinstance(val, int)`) for parameters that control resource limits, such as cache sizes, rate limits, or memory allocations, especially when these values are used in conditional checks.
