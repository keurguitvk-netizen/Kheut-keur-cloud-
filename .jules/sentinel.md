## 2024-05-22 - Initial Sentinel Reconnaissance
**Vulnerability:** Potential DoS via NaN capacity in LRUCache.
**Learning:** Python's comparison with NaN always returns False, allowing capacity checks to be bypassed if type validation is missing.
**Prevention:** Strictly validate input types and values, especially for resource limits.
