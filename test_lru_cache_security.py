from lru_cache import LRUCache
import unittest

class TestLRUCacheSecurity(unittest.TestCase):
    def test_infinite_capacity(self):
        with self.assertRaises(TypeError):
            LRUCache(float('inf'))

    def test_non_integer_capacity(self):
        with self.assertRaises(TypeError):
            LRUCache(10.5)

    def test_zero_capacity(self):
        with self.assertRaises(ValueError):
            LRUCache(0)

    def test_negative_capacity(self):
        with self.assertRaises(ValueError):
            LRUCache(-1)

if __name__ == "__main__":
    unittest.main()
