## 2026-06-02 - Unbounded Memory Growth via Non-Integer Capacity
**Vulnerability:** The `LRUCache` allowed non-integer capacities such as `float('inf')` and `float('nan')`. Using `float('inf')` bypassed the eviction logic entirely (`len(cache) > float('inf')` is always false), leading to unbounded memory growth and potential Denial of Service (DoS). `float('nan')` also exhibited unpredictable behavior as comparisons with `NaN` always return `False`.
**Learning:** Standard numeric comparisons in Python can be bypassed by special floating-point values. Relying solely on `capacity <= 0` is insufficient when the input can be a float.
**Prevention:** Use strict type validation with `isinstance(capacity, int)` for resource limits to ensure they behave as expected in comparison logic.
