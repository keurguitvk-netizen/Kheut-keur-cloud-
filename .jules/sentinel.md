## 2026-07-03 - NaN Capacity Denial of Service (DoS) Bypass
**Vulnerability:** The `LRUCache` could be initialized with `float('nan')` as its capacity. Since any comparison with `NaN` (like `len(self.cache) > self.capacity`) returns `False`, the eviction logic was never triggered, allowing the cache to grow indefinitely and potentially exhaust system memory.

**Learning:** Relying on simple inequality checks for numeric bounds can be bypassed by special floating-point values like `NaN` or `Infinity`. Python's `int` type does not include these values, but a type hint of `: int` does not strictly enforce the type at runtime.

**Prevention:** Always perform strict type validation (e.g., `isinstance(capacity, int)`) for critical configuration parameters, especially those used in resource management logic.
