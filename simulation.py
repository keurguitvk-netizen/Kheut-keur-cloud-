import sys
import threading
import random
import time
from lru_cache import LRUCache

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

def color_print(color_code, text):
    """Prints text in color if stdout is a TTY."""
    if sys.stdout.isatty():
        print(f"\033[{color_code}m{text}\033[0m")
    else:
        print(text)

def worker(cache, stats, thread_id, num_ops):
    for i in range(num_ops):
        key = random.randint(1, 20)
        val = random.randint(1, 100)

        # Randomly choose between put and get
        if random.random() < 0.7:
            cache.put(key, val)
            stats.record_put()
            color_print(34, f"Thread {thread_id}: put({key}, {val})")
        else:
            res = cache.get(key)
            if res != -1:
                stats.record_hit()
                color_print(32, f"Thread {thread_id}: get({key}) -> {res} (HIT)")
            else:
                stats.record_miss()
                color_print(33, f"Thread {thread_id}: get({key}) -> {res} (MISS)")

        # Briefly sleep to simulate work and increase chance of context switching
        time.sleep(0.001)

def run_simulation():
    capacity = 10
    cache = LRUCache(capacity)
    stats = Stats()
    num_threads = 5
    ops_per_thread = 100

    start_time = time.time()
    threads = []
    for i in range(num_threads):
        t = threading.Thread(target=worker, args=(cache, stats, i, ops_per_thread))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()
    end_time = time.time()

    print("\nSimulation complete.")
    total_gets = stats.hits + stats.misses
    hit_rate = (stats.hits / total_gets * 100) if total_gets > 0 else 0
    print("-" * 30)
    print(f"Stats: Total={stats.puts+total_gets} Puts={stats.puts} Hits={stats.hits} Misses={stats.misses} Rate={hit_rate:.2f}% Duration={end_time-start_time:.4f}s")
    print("-" * 30)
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
