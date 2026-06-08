# Sentinel Security Journal

🛡️ This journal records critical security learnings for the LRUCache project.

## 2026-06-02 - Unbounded Memory Growth via NaN/Infinity Capacity
**Vulnerability:** Inputting `float('inf')` or `float('nan')` for cache capacity bypassed eviction logic.
**Learning:** Python's numeric comparisons with `NaN` always return `False`, and `Infinity` is always greater than any integer. Strict type checking with `isinstance(capacity, int)` is necessary for resource limits.
**Prevention:** Always validate that resource limits are of the expected integer type and positive.
