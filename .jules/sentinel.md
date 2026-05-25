# Sentinel Security Journal

This journal contains critical security learnings for the LRU Cache project.

## 2026-02-17 - Unbounded memory growth via NaN/Infinity capacity
**Vulnerability:** The `LRUCache` accepted `float('nan')` and `float('inf')` as valid `capacity` values. When `capacity` was `NaN`, any comparison like `len(self.cache) > self.capacity` returned `False`, leading to unbounded cache growth and a potential Denial of Service (DoS) via memory exhaustion.
**Learning:** In Python, `NaN` comparisons always return `False`. Relying on numeric bounds checks alone is insufficient for security-critical parameters if the type is not strictly enforced.
**Prevention:** Always validate that `capacity` or similar resource limits are strictly of the expected type (e.g., `isinstance(capacity, int)`) in addition to value-based checks.
