import unittest
import math
from lru_cache import LRUCache

class TestLRUCacheSecurity(unittest.TestCase):
    def test_invalid_capacities(self):
        invalid_capacities = [
            0,
            -1,
            1.5,
            float('nan'),
            float('inf'),
            -float('inf'),
            "10",
            None,
            [],
            {}
        ]

        for cap in invalid_capacities:
            with self.subTest(cap=cap):
                with self.assertRaises(ValueError, msg=f"Capacity {cap} should have raised ValueError"):
                    LRUCache(cap)

    def test_valid_capacity(self):
        try:
            cache = LRUCache(10)
            self.assertEqual(cache.capacity, 10)
        except ValueError:
            self.fail("LRUCache raised ValueError with valid capacity 10")

if __name__ == "__main__":
    unittest.main()
