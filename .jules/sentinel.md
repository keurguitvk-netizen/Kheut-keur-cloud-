# Sentinel Journal

## 2026-06-15 - Unbounded Memory Growth via Non-Integer Capacity
**Vulnerability:** Denial of Service (DoS) via unbounded memory growth. The `LRUCache` did not strictly enforce that `capacity` was an integer, allowing values like `float('inf')` or `float('nan')` to bypass eviction logic.
**Learning:** In Python, comparison logic like `len(self.cache) > self.capacity` may not behave as expected with special float values. Specifically, `any_int > float('nan')` is always `False`, and `any_int > float('inf')` is also `False` (for finite integers), meaning the cache never triggers eviction.
**Prevention:** Always use strict type checking (`isinstance(x, int)`) for parameters that define resource limits or bounds to prevent bypasses using special floating-point values.
