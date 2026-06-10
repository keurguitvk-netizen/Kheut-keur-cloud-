import threading
import random
import time
import sys
from lru_cache import LRUCache

class Stats:
    def __init__(self):
        self.hits = 0
        self.misses = 0
        self.lock = threading.Lock()

    def record_hit(self):
        with self.lock:
            self.hits += 1

    def record_miss(self):
        with self.lock:
            self.misses += 1

def color_print(msg, color_code=None):
    if sys.stdout.isatty() and color_code:
        print(f"\033[{color_code}m{msg}\033[0m")
    else:
        print(msg)

def worker(cache, thread_id, num_ops, stats):
    for i in range(num_ops):
        key = random.randint(1, 20)
        val = random.randint(1, 100)

        # Randomly choose between put and get
        if random.random() < 0.7:
            cache.put(key, val)
            color_print(f"Thread {thread_id}: put({key}, {val})", "34")
        else:
            res = cache.get(key)
            if res != -1:
                stats.record_hit()
                color_print(f"Thread {thread_id}: get({key}) -> {res} (HIT)", "32")
            else:
                stats.record_miss()
                color_print(f"Thread {thread_id}: get({key}) -> {res} (MISS)", "33")

        # Briefly sleep to simulate work and increase chance of context switching
        time.sleep(0.001)

def run_simulation():
    capacity = 10
    cache = LRUCache(capacity)
    stats = Stats()
    num_threads = 5
    ops_per_thread = 100

    color_print(f"Starting simulation with {num_threads} threads... 🚀", "36")
    start_time = time.perf_counter()

    threads = []
    for i in range(num_threads):
        t = threading.Thread(target=worker, args=(cache, i, ops_per_thread, stats), daemon=True)
        threads.append(t)
        t.start()

    try:
        while any(t.is_alive() for t in threads):
            for t in threads:
                t.join(0.1)
    except KeyboardInterrupt:
        color_print("\nSimulation interrupted by user.", "31")
        sys.exit(1)

    duration = time.perf_counter() - start_time
    total_gets = stats.hits + stats.misses
    hit_rate = (stats.hits / total_gets * 100) if total_gets > 0 else 0

    color_print("\n✨ Simulation complete.", "32")
    color_print(f"📊 Stats: {stats.hits} Hits, {stats.misses} Misses (Hit Rate: {hit_rate:.2f}%)", "32")
    color_print(f"📦 Cache State (MRU -> LRU): {cache}", "32")
    color_print(f"📦 Final cache size: {len(cache)} (Capacity: {capacity})", "32")
    color_print(f"⏱️  Duration: {duration:.3f}s", "32")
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

        color_print(f"✅ Internal list size: {count}", "32")
        assert count == len(cache.cache), f"List size {count} != Cache dict size {len(cache.cache)}"
        assert count <= capacity, f"List size {count} exceeds capacity {capacity}"

        # Check all keys in dict are in list
        for key in cache.cache:
            assert key in keys_in_list, f"Key {key} in dict but not in list"

    color_print("✅ All checks passed! No corruption detected and eviction logic is working.", "32")

if __name__ == "__main__":
    run_simulation()
