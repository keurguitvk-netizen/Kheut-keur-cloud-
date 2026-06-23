## 2026-06-23 - Denial of Service via NaN Capacity Bypass
**Vulnerability:** The LRUCache constructor's capacity check could be bypassed by passing `float('nan')`.
**Learning:** In Python, comparison operations involving `float('nan')` always return `False`. This caused `capacity <= 0` and subsequent size checks like `len(self.cache) > self.capacity` to fail, allowing the cache to grow without bound.
**Prevention:** Use strict type validation (e.g., `isinstance(capacity, int)`) for resource limits to ensure they cannot be bypassed by special floating-point values like NaN or Infinity.
