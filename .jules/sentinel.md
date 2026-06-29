# Sentinel Journal

## 2025-05-15 - NaN Capacity Denial of Service
**Vulnerability:** The `LRUCache` accepted non-integer types like `float('nan')` for capacity. Since `any_number > float('nan')` is always `False`, the cache would never evict items, leading to uncontrolled memory growth and potential Denial of Service.
**Learning:** Python's dynamic typing and comparison behavior with `NaN` can bypass simple bounds checks like `capacity <= 0`.
**Prevention:** Strictly validate input types using `isinstance(capacity, int)` before performing range checks.
