import unittest
from lru_cache import LRUCache
import math

class TestLRUCacheSecurity(unittest.TestCase):
    def test_nan_capacity(self):
        """Verifies that NaN capacity is rejected to prevent unbounded memory growth."""
        with self.assertRaises(ValueError):
            LRUCache(float('nan'))

    def test_inf_capacity(self):
        """Verifies that Infinity capacity is rejected to prevent potential DoS."""
        with self.assertRaises(ValueError):
            LRUCache(float('inf'))

    def test_negative_capacity(self):
        """Verifies that negative capacity is rejected."""
        with self.assertRaises(ValueError):
            LRUCache(-1)

    def test_zero_capacity(self):
        """Verifies that zero capacity is rejected."""
        with self.assertRaises(ValueError):
            LRUCache(0)

    def test_non_int_capacity(self):
        """Verifies that non-integer capacity is rejected."""
        with self.assertRaises(ValueError):
            LRUCache(10.5)
        with self.assertRaises(ValueError):
            LRUCache("10")

if __name__ == "__main__":
    unittest.main()
