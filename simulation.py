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
            color_print(f"Thread {thread_id}: put({key}, {val}) (PUT)", "34")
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

    color_print("🚀 Starting Multi-threaded LRU Cache Simulation...", "1;36")
    print(f"Capacity: {capacity} | Threads: 5 | Ops per Thread: 100\n")
    stats = Stats()
    num_threads = 5
    ops_per_thread = 100

    threads = []
    for i in range(num_threads):
        t = threading.Thread(target=worker, args=(cache, i, ops_per_thread, stats))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    color_print("\n✨ Simulation complete.", "1")

    print("\n" + "="*40)
    color_print("📊 CACHE STATISTICS", "1")
    print("="*40)
    total_gets = stats.hits + stats.misses
    hit_rate = (stats.hits / total_gets * 100) if total_gets > 0 else 0
    print(f"Hits:      {stats.hits}")
    print(f"Misses:    {stats.misses}")
    print(f"Hit Rate:  {hit_rate:.2f}%")
    print(f"Final Size: {len(cache)}")

    print("\n" + "="*40)
    color_print("🔍 FINAL CACHE STATE (LRU -> MRU)", "1")
    print("="*40)
    color_print(repr(cache), "36")
    print("="*40 + "\n")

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

    color_print("✅ All checks passed! No corruption detected and eviction logic is working.", "32")

if __name__ == "__main__":
    run_simulation()
