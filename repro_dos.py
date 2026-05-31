from lru_cache import LRUCache
import math

def test_nan_capacity():
    print("Testing NaN capacity...")
    try:
        cache = LRUCache(float('nan'))
        for i in range(100):
            cache.put(i, i)
        print(f"Cache size with NaN capacity: {len(cache)}")
        if len(cache) > 0:
            print("VULNERABLE: Cache allowed NaN capacity and grew.")
    except ValueError as e:
        print(f"SUCCESS: Caught expected error: {e}")

def test_inf_capacity():
    print("\nTesting Infinity capacity...")
    try:
        cache = LRUCache(float('inf'))
        for i in range(100):
            cache.put(i, i)
        print(f"Cache size with Infinity capacity: {len(cache)}")
        if len(cache) > 0:
            print("VULNERABLE: Cache allowed Infinity capacity and grew.")
    except ValueError as e:
        print(f"SUCCESS: Caught expected error: {e}")

if __name__ == "__main__":
    test_nan_capacity()
    test_inf_capacity()
