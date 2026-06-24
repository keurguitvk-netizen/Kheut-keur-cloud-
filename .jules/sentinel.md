## 2026-06-25 - Prevent DoS via NaN/Infinity Capacity Bypass
**Vulnerability:** The `LRUCache` constructor only checked `capacity <= 0`. In Python, comparisons with `float('nan')` always return `False`. This allowed a cache to be initialized with `NaN` capacity, which subsequently caused `len(self.cache) > self.capacity` to always be `False`, resulting in unbounded memory growth and potential Denial of Service.
**Learning:** Input validation that relies on comparison operators (like `<=`) can be bypassed by special float values like `NaN` if the type is not strictly enforced.
**Prevention:** Always use `isinstance(x, int)` to enforce integer types for resource-limiting parameters, or use `math.isfinite()` and explicit range checks if floats must be supported.
