import unittest
from lru_cache import LRUCache

class TestLRUCacheSecurity(unittest.TestCase):
    def test_invalid_capacity_types(self):
        """Ensure non-integer capacities are rejected."""
        invalid_capacities = [
            float('nan'),
            float('inf'),
            -float('inf'),
            "10",
            10.5,
            None,
            [],
            {}
        ]
        for cap in invalid_capacities:
            with self.subTest(cap=cap):
                with self.assertRaisesRegex(ValueError, "Capacity must be a positive integer"):
                    LRUCache(cap)

    def test_non_positive_integer_capacity(self):
        """Ensure non-positive integers are rejected."""
        invalid_capacities = [0, -1, -100]
        for cap in invalid_capacities:
            with self.subTest(cap=cap):
                with self.assertRaisesRegex(ValueError, "Capacity must be a positive integer"):
                    LRUCache(cap)

    def test_valid_capacity(self):
        """Ensure valid positive integers are accepted."""
        try:
            LRUCache(1)
            LRUCache(100)
        except ValueError:
            self.fail("LRUCache raised ValueError unexpectedly for valid capacity")

if __name__ == '__main__':
    unittest.main()
