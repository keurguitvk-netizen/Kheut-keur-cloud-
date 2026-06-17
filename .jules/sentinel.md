## 2025-05-15 - Strict Numeric Type Validation for Resource Limits
**Vulnerability:** Resource exhaustion (DoS) via `NaN` or `Infinity` capacity.
**Learning:** In Python, `float('nan')` and `float('inf')` can bypass standard inequality checks like `capacity <= 0`. Specifically, `float('nan') <= 0` is `False`, allowing a cache to be initialized with a non-positive-appearing but non-functional capacity that leads to unbounded growth.
**Prevention:** Use `isinstance(x, int)` to enforce strict integer types for numeric resource limits, ensuring they behave predictably in comparison logic.
