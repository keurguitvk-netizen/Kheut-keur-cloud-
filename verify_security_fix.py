from lru_cache import LRUCache
import math

def test_invalid(val):
    try:
        LRUCache(val)
        return False
    except ValueError:
        return True

if __name__ == "__main__":
    vals = [math.nan, math.inf, 0, -1, 1.5, "10", None]
    for v in vals:
        assert test_invalid(v), f"Failed for {v}"
    LRUCache(10)
    print("Security tests passed.")
