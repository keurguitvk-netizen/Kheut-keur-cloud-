## 2026-06-02 - Unbounded Memory Growth via NaN/Infinity Capacity

**Vulnerability:** The `LRUCache` was susceptible to unbounded memory growth if initialized with `float('inf')` or `float('nan')` as the capacity. In Python, comparisons like `len(cache) > float('inf')` or `len(cache) > float('nan')` always return `False`, meaning the eviction logic would never trigger.

**Learning:** Standard numeric comparisons in Python can be bypassed by special float values. `isinstance(x, int)` is a safer check for resource limits that must be discrete integers.

**Prevention:** Always use strict type validation for numeric resource limits to ensure security logic (like evictions or rate limiting) cannot be bypassed by special floating-point values.
