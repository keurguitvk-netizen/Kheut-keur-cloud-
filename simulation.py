import threading
import random
import time
import sys
from lru_cache import LRUCache

# ANSI Color codes
GREEN = "\033[92m"
RED = "\033[91m"
CYAN = "\033[96m"
RESET = "\033[0m"
BOLD = "\033[1m"

class Stats:
    def __init__(self):
        self.hits = 0
        self.misses = 0
        self.puts = 0
        self.lock = threading.Lock()

    def record_hit(self):
        with self.lock:
            self.hits += 1

    def record_miss(self):
        with self.lock:
            self.misses += 1

    def record_put(self):
        with self.lock:
            self.puts += 1

stats = Stats()

def color_print(msg, color=""):
    if sys.stdout.isatty():
        print(f"{color}{msg}{RESET}")
    else:
        print(msg)

def worker(cache, thread_id, num_ops):
    for i in range(num_ops):
        key = random.randint(1, 20)
        val = random.randint(1, 100)

        # Randomly choose between put and get
        if random.random() < 0.7:
            cache.put(key, val)
            stats.record_put()
            color_print(f"Thread {thread_id}: put({key}, {val})", CYAN)
        else:
            res = cache.get(key)
            if res != -1:
                stats.record_hit()
                color_print(f"Thread {thread_id}: get({key}) -> {res} (HIT)", GREEN)
            else:
                stats.record_miss()
                color_print(f"Thread {thread_id}: get({key}) -> {res} (MISS)", RED)

        # Briefly sleep to simulate work and increase chance of context switching
        time.sleep(0.001)

def run_simulation():
    capacity = 10
    cache = LRUCache(capacity)
    num_threads = 5
    ops_per_thread = 100

    threads = []
    for i in range(num_threads):
        t = threading.Thread(target=worker, args=(cache, i, ops_per_thread))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    print("\nSimulation complete.")

    total_gets = stats.hits + stats.misses
    hit_rate = (stats.hits / total_gets * 100) if total_gets > 0 else 0

    print(f"\n{BOLD}Cache Statistics:{RESET}")
    print(f"------------------")
    print(f"Total Operations: {stats.hits + stats.misses + stats.puts}")
    print(f"Total Puts:       {stats.puts}")
    print(f"Total Gets:       {total_gets}")
    color_print(f"Hits:             {stats.hits}", GREEN)
    color_print(f"Misses:           {stats.misses}", RED)
    print(f"Hit Rate:         {hit_rate:.2f}%")
    print(f"------------------")
    print(f"Final cache size: {len(cache)}")
    print(f"Final cache state: {cache}")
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
