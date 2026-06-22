# Sentinel Journal

This journal tracks critical security learnings.

## 2026-06-15 - Capacity Validation Bypass with NaN
**Vulnerability:** The `LRUCache` capacity check `if capacity <= 0` can be bypassed by passing `float('nan')`, as comparisons with NaN always return `False`.
**Learning:** In Python, `float('nan') <= 0` is `False`, allowing the cache to be initialized with a non-positive, non-numeric capacity that never triggers eviction.
**Prevention:** Always validate that numeric inputs are of the expected type (e.g., `int`) and within valid ranges before use in logic-critical sections.
