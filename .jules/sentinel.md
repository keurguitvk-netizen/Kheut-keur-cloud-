## 2025-05-15 - NaN Capacity DoS Bypass
**Vulnerability:** The `LRUCache` accepted `float('nan')` as a valid capacity. Because `len(self.cache) > float('nan')` always evaluates to `False`, the eviction logic was never triggered, allowing the cache to grow unbounded and potentially leading to a Denial of Service (DoS) through memory exhaustion.
**Learning:** In Python, comparison operations (e.g., `>` or `<`) involving `float('nan')` always return `False`. This can lead to critical logic bypasses in resource management code if types are not strictly validated.
**Prevention:** Strictly validate that capacity and other resource limits are of the expected numeric type (e.g., `int`) and within valid ranges before use.
