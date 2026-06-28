# Sentinel Journal

## 2025-05-14 - NaN Capacity Bypass in LRUCache
**Vulnerability:** The LRUCache accepted `float('nan')` as capacity, which caused the eviction logic (`len(self.cache) > self.capacity`) to always evaluate to `False`, leading to unbounded memory growth (DoS).
**Learning:** In Python, comparisons with `NaN` always return `False`. Type checking and strict validation are necessary when inputs are used in control flow.
**Prevention:** Use `isinstance(capacity, int)` to ensure the capacity is a discrete integer and raise `TypeError` if it's not.
