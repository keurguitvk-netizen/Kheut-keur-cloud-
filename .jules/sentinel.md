## 2026-06-16 - Prevent Unbounded Cache via NaN Capacity
**Vulnerability:** Denial of Service (DoS) via unbounded cache growth. Passing `float('nan')` or `float('inf')` as capacity allowed the cache to exceed its intended size because standard inequality comparisons (e.g., `size > capacity`) return `False` for `NaN`.
**Learning:** Python's `float('nan')` and `float('inf')` can bypass simple numeric bounds checks. `NaN` is particularly dangerous as it doesn't satisfy `> `, `< `, or `== ` with other numbers.
**Prevention:** Use `isinstance(capacity, int)` for strict type validation on numeric resource limits to ensure they are true integers and not special floating-point values.
