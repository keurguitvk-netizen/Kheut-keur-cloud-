# Sentinel Journal

This journal tracks critical security learnings and patterns discovered in the codebase.

## 2026-06-25 - LRU Cache DoS via NaN/Inf capacity
**Vulnerability:** Denial of Service (DoS) risk through non-integer capacity values.
**Learning:** Using `float('nan')` as capacity allowed the cache to grow indefinitely because comparisons like `len(cache) > capacity` always return `False`.
**Prevention:** Always enforce strict type validation for resource limits (e.g., `isinstance(x, int)`) in Python to prevent bypasses using special float values.
