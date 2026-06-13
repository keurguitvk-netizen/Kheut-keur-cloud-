## 2026-06-02 - Unbounded Memory Growth in LRUCache
**Vulnerability:** The `LRUCache` was vulnerable to Unbounded Memory Growth (DoS) when initialized with `float('nan')` or `float('inf')` as the capacity. Comparisons like `len(self.cache) > float('nan')` always return `False`, effectively disabling the eviction logic.
**Learning:** Python's special float values like `NaN` and `Infinity` can bypass simple inequality checks if the input is not strictly type-validated as an integer. `Infinity` is always greater than any integer, but `NaN` comparisons always yield `False`.
**Prevention:** Use `isinstance(capacity, int)` to ensure resource limits are strictly integers and cannot be bypassed by special float values.
