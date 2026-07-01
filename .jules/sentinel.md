## 2025-05-15 - NaN Capacity DoS Vulnerability
**Vulnerability:** The LRUCache implementation allowed `float('nan')` as a capacity. Because comparisons with `NaN` (e.g., `current_size > NaN`) always return `False` in Python, the eviction logic was never triggered, allowing the cache to grow without bound and potentially causing a Denial of Service (DoS) via memory exhaustion.

**Learning:** Relying on simple inequality checks for resource limits is dangerous in languages like Python where special float values like `NaN` or `Infinity` can bypass these checks if the input type is not strictly enforced.

**Prevention:** Always use `isinstance(val, int)` or similar strict type validation when a parameter is expected to be a discrete count or size, especially when it controls resource allocation or eviction logic.
