import unittest
from lru_cache import LRUCache

class TestLRUCacheSecurity(unittest.TestCase):
    def test_nan_capacity(self):
        """Verify that NaN capacity is rejected to prevent unbounded growth."""
        with self.assertRaisesRegex(ValueError, "Capacity must be a positive integer"):
            LRUCache(float('nan'))

    def test_inf_capacity(self):
        """Verify that Infinity capacity is rejected."""
        with self.assertRaisesRegex(ValueError, "Capacity must be a positive integer"):
            LRUCache(float('inf'))

    def test_non_int_capacity(self):
        """Verify that non-integer capacities are rejected."""
        with self.assertRaisesRegex(ValueError, "Capacity must be a positive integer"):
            LRUCache(1.5)
        with self.assertRaisesRegex(ValueError, "Capacity must be a positive integer"):
            LRUCache("10")

    def test_valid_capacity(self):
        """Verify that valid capacities still work."""
        cache = LRUCache(10)
        self.assertEqual(cache.capacity, 10)
        cache.put(1, 1)
        self.assertEqual(cache.get(1), 1)

if __name__ == "__main__":
    unittest.main()
