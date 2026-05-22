import threading
import random
import time
import sys
from lru_cache import LRUCache

class Stats:
    def __init__(self):
        self.h = self.m = self.p = 0
        self.lock = threading.Lock()
    def record(self, k):
        with self.lock:
            if k == 'h': self.h += 1
            elif k == 'm': self.m += 1
            else: self.p += 1

def cp(msg, code):
    if sys.stdout.isatty(): print(f"\033[{code}m{msg}\033[0m")
    else: print(msg)

def worker(cache, tid, num_ops, stats):
    for i in range(num_ops):
        key, val = random.randint(1, 20), random.randint(1, 100)
        if random.random() < 0.7:
            cache.put(key, val)
            stats.record('p')
            cp(f"Thread {tid}: put({key}, {val})", 34)
        else:
            res = cache.get(key)
            stats.record('h' if res != -1 else 'm')
            cp(f"Thread {tid}: get({key}) -> {res}", 32 if res != -1 else 33)

        # Briefly sleep to simulate work and increase chance of context switching
        time.sleep(0.001)

def run_simulation():
    capacity, n_threads, ops, stats = 10, 5, 100, Stats()
    cache = LRUCache(capacity)
    threads = [threading.Thread(target=worker, args=(cache, i, ops, stats)) for i in range(n_threads)]
    for t in threads: t.start()
    for t in threads: t.join()

    print("\nSimulation complete.")
    total = stats.h + stats.m
    hr = (stats.h / total * 100) if total > 0 else 0
    print(f"Stats: Puts: {stats.p}, Hits: {stats.h}, Misses: {stats.m}, Hit Rate: {hr:.2f}%")
    print(f"Final cache size: {len(cache)}")
    assert len(cache) <= capacity, f"Cache size {len(cache)} exceeds capacity {capacity}!"

    # Verify internal consistency
    with cache.lock:
        # Check dictionary and list size match
        curr = cache.head.next
        count = 0
        keys_in_list = []
        while curr != cache.tail:
            keys_in_list.append(curr.key)
            curr = curr.next
            count += 1

        print(f"Internal list size: {count}")
        assert count == len(cache.cache), f"List size {count} != Cache dict size {len(cache.cache)}"
        assert count <= capacity, f"List size {count} exceeds capacity {capacity}"

        # Check all keys in dict are in list
        for key in cache.cache:
            assert key in keys_in_list, f"Key {key} in dict but not in list"

    print("All checks passed! No corruption detected and eviction logic is working.")

if __name__ == "__main__":
    run_simulation()
