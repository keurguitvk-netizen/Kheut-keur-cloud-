# Sentinel Journal

This journal tracks critical security learnings.

## 2026-06-15 - Initial Audit
**Vulnerability:** Potential Denial of Service (DoS) via unbounded cache when `capacity` is set to `NaN` or `Inf`.
**Learning:** Python's loose typing and `NaN` comparison behavior (`nan <= 0` is False, `x > nan` is False) can bypass simple numeric bounds checks.
**Prevention:** Always use `isinstance(capacity, int)` to ensure numeric limits are actual integers, especially when they control resource allocation.
