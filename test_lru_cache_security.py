import unittest
from lru_cache import LRUCache

class TestLRUCacheSecurity(unittest.TestCase):
    def test_invalid_capacity_types(self):
        invalid_capacities = [
            float('nan'),
            float('inf'),
            -float('inf'),
            "10",
            [10],
            10.5,
            None
        ]
        for cap in invalid_capacities:
            with self.subTest(cap=cap):
                with self.assertRaisesRegex(ValueError, "Capacity must be a positive integer"):
                    LRUCache(cap)

    def test_invalid_capacity_values(self):
        invalid_values = [0, -1, -100]
        for cap in invalid_values:
            with self.subTest(cap=cap):
                with self.assertRaisesRegex(ValueError, "Capacity must be a positive integer"):
                    LRUCache(cap)

    def test_valid_capacity(self):
        try:
            LRUCache(1)
            LRUCache(100)
        except ValueError:
            self.fail("LRUCache raised ValueError unexpectedly for valid positive integer capacity")

if __name__ == '__main__':
    unittest.main()
