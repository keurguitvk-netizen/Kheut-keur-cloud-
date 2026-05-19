import threading
import random
import time
import sys
from lru_cache import LRUCache

class Stats:
    def __init__(self):
        self.hits = 0
        self.misses = 0
        self.puts = 0
        self.lock = threading.Lock()

    def record_hit(self):
        with self.lock: self.hits += 1
    def record_miss(self):
        with self.lock: self.misses += 1
    def record_put(self):
        with self.lock: self.puts += 1
    def get_summary(self):
        with self.lock:
            total_gets = self.hits + self.misses
            hit_rate = (self.hits / total_gets * 100) if total_gets > 0 else 0
            return self.hits, self.misses, self.puts, total_gets, hit_rate

def color_print(text, color_code):
    """Prints colored text if stdout is a TTY."""
    if sys.stdout.isatty():
        print(f"\033[{color_code}m{text}\033[0m")
    else:
        print(text)

def worker(cache, thread_id, num_ops, stats):
    for i in range(num_ops):
        key = random.randint(1, 20)
        val = random.randint(1, 100)

        # Randomly choose between put and get
        if random.random() < 0.7:
            cache.put(key, val)
            stats.record_put()
            print(f"Thread {thread_id}: put({key}, {val})")
        else:
            res = cache.get(key)
            if res != -1:
                stats.record_hit()
            else:
                stats.record_miss()
            print(f"Thread {thread_id}: get({key}) -> {res}")

        # Briefly sleep to simulate work and increase chance of context switching
        time.sleep(0.001)

def run_simulation():
    capacity = 10
    cache = LRUCache(capacity)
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

    hits, misses, puts, total_gets, hit_rate = stats.get_summary()
    print("\n" + "="*30)
    color_print("SIMULATION COMPLETE", "1;34") # Bold Blue
    print("="*30)
    print(f"Final cache size: {len(cache)}")
    print(f"Total operations: {num_threads * ops_per_thread}")
    print(f"Puts: {puts}")
    print(f"Gets: {total_gets} (Hits: {hits}, Misses: {misses})")
    color_print(f"Hit Rate: {hit_rate:.2f}%", "1;32") # Bold Green
    print("="*30)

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
