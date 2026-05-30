# Sentinel Security Journal

## 2026-05-20 - Initialized Security Journal
**Vulnerability:** N/A
**Learning:** Security journal initialization.
**Prevention:** N/A

## 2026-05-20 - Unbounded Memory Growth via NaN/Infinity Capacity
**Vulnerability:** The `LRUCache` constructor accepted `NaN` and `Infinity` as capacity values. Because `any_value <= 0` is false for `NaN`, the capacity check `if capacity <= 0` was bypassed. Since `len(cache) > NaN` is also false, eviction never occurred, leading to unbounded memory growth (DoS risk).
**Learning:** Standard numeric comparisons in Python can behave unexpectedly with `NaN`. `NaN` is not less than, equal to, or greater than any number, meaning it can bypass both lower-bound and upper-bound checks if they are not carefully constructed.
**Prevention:** Always use `isinstance(val, int)` for capacity and count-based constraints to ensure the value is a well-behaved integer and to prevent `NaN` or `Infinity` from bypassing security-critical bounds.
