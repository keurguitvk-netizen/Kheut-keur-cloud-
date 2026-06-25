# Sentinel Journal

## 2026-06-25 - LRUCache Capacity Bypass
**Vulnerability:** The LRUCache could be initialized with `float('nan')` or `float('inf')` as capacity, bypassing the `capacity <= 0` check and the eviction logic (`len(self.cache) > self.capacity`).
**Learning:** Python's comparison operators involving `float('nan')` always return `False`, which can lead to logic bypasses if types are not strictly validated.
**Prevention:** Strictly validate input types for resource-limiting parameters (like capacity) to ensure they are integers.
