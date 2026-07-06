## 2026-07-03 - NaN/Infinity capacity logic bypass
**Vulnerability:** The `LRUCache` constructor used `capacity <= 0` to validate input. However, in Python, `float('nan') <= 0` is `False` and `float('inf') <= 0` is `False`. This allowed a cache to be initialized with a non-integer capacity that bypasses eviction logic (e.g., `len(self.cache) > float('nan')` is always `False`), leading to uncontrolled memory growth and potential Denial of Service (DoS).

**Learning:** Type hints in Python are not enforced at runtime. Relying solely on comparison operators for numeric validation can be dangerous when floating-point special values like `NaN` are involved.

**Prevention:** Use `isinstance(variable, int)` for strict type validation of critical resource management parameters, and perform explicit bounds checking.
