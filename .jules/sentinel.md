# Sentinel Journal

This journal tracks critical security learnings and constraints.

## 2026-06-18 - Input Validation Bypass with NaN
**Vulnerability:** The `LRUCache` capacity check could be bypassed by passing `float('nan')`, leading to unbounded cache growth (DoS).
**Learning:** In Python, comparison operations (e.g., `>` or `<=`) involving `float('nan')` always return `False`. This allows values that should be rejected to pass through logical gates if only numerical range checks are used.
**Prevention:** Always perform strict type validation (e.g., `isinstance(val, int)`) before range checks for critical configuration parameters.
