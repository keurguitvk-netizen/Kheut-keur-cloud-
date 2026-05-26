## 2026-05-26 - Unbounded Memory Growth via NaN/Infinity capacity inputs
**Vulnerability:** The `LRUCache` implementation previously only checked if `capacity <= 0`, which allowed non-integer numeric types like `NaN` or `Infinity` to pass. In Python, `len(cache) > float('nan')` is always `False`, leading to unbounded cache growth and potential Denial of Service (DoS) through memory exhaustion.
**Learning:** Standard numeric bounds checks (like `val <= 0`) are insufficient in languages where `NaN` values bypass comparison operators without raising errors. Explicit type validation is necessary for security-critical parameters.
**Prevention:** Always use `isinstance(val, int)` for integer-constrained security parameters to ensure they cannot be bypassed by special float values.
