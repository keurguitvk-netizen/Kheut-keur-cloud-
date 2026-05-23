## 2024-05-23 - Defensive Capacity Validation for LRU Cache
**Vulnerability:** The `LRUCache` accepted non-integer values for `capacity`, including `float('inf')`. This allowed for a potential Denial of Service (DoS) attack where the cache would grow indefinitely without ever triggering eviction logic.
**Learning:** Python's dynamic typing and numeric comparisons (e.g., `capacity <= 0`) are insufficient for resource-limiting parameters. Special values like `inf` or large floats can bypass simple boundary checks if not explicitly restricted to integers.
**Prevention:** Always validate that resource-limiting parameters (like capacity or length limits) are strictly of type `int` using `isinstance(capacity, int)` before applying boundary checks.
