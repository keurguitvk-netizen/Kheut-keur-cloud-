import unittest
from lru_cache import LRUCache

class TestLRUCacheSecurity(unittest.TestCase):
    def test_invalid_capacities(self):
        invalid_capacities = [
            float('nan'),
            float('inf'),
            -1,
            0,
            "10",
            None,
            1.5
        ]
        for cap in invalid_capacities:
            with self.subTest(cap=cap):
                with self.assertRaises(ValueError):
                    LRUCache(cap)

    def test_valid_capacity(self):
        try:
            cache = LRUCache(10)
            self.assertEqual(cache.capacity, 10)
        except Exception as e:
            self.fail(f"LRUCache(10) raised {type(e).__name__} unexpectedly!")

if __name__ == "__main__":
    unittest.main()
