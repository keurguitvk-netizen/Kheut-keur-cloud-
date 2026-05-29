## 2026-05-20 - Unbounded Memory Growth via NaN/Infinity Capacity
**Vulnerability:** Input validation for cache capacity used `>= 0` but did not verify the type was strictly an integer. In Python, `NaN` values bypass standard comparison operators (e.g., `nan <= 0` is `False`), allowing a cache to be initialized with a capacity that never triggers eviction, leading to Unbounded Memory Growth (DoS).
**Learning:** Standard numeric bounds checks are insufficient when dealing with floating-point values like `NaN` or `Inf`. Always use `isinstance(val, int)` for resource-limiting parameters.
**Prevention:** Enforce strict type checking for capacity and other resource limits to ensure they are finite, positive integers.
