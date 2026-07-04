## 2026-07-03 - NaN/Infinity Capacity Logic Bypass
**Vulnerability:** The `LRUCache` constructor used a simple `capacity <= 0` check which could be bypassed by passing `float('nan')` or `float('inf')`.
**Learning:** In Python, `NaN` comparisons always return `False`, allowing it to bypass boundary checks that don't explicitly validate types or handle `NaN`. `Infinity` can bypass upper bounds or lead to unexpected resource consumption if used as a limit.
**Prevention:** Use `isinstance(var, int)` for critical resource management parameters to ensure they are strictly integers and cannot be bypassed by special floating-point values.
