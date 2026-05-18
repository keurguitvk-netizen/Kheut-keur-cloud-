import threading
import random
import time
import sys
import signal
from lru_cache import LRUCache

if sys.platform != 'win32':
    signal.signal(signal.SIGPIPE, signal.SIG_DFL)

def color_print(text, color_code=None):
    """Prints text with ANSI color if stdout is a TTY."""
    if sys.stdout.isatty() and color_code:
        print(f"\033[{color_code}m{text}\033[0m")
    else:
        print(text)

class Stats:
    def __init__(self):
        self.hits = self.misses = 0
        self.lock = threading.Lock()
    def record(self, hit):
        with self.lock:
            if hit: self.hits += 1
            else: self.misses += 1

def worker(cache, thread_id, num_ops, stats):
    for i in range(num_ops):
        key = random.randint(1, 20)
        val = random.randint(1, 100)
        if random.random() < 0.7:
            cache.put(key, val)
            color_print(f"Thread {thread_id}: put({key}, {val})")
        else:
            res = cache.get(key)
            stats.record(res != -1)
            msg, color = (f"{res} (HIT)", "32") if res != -1 else (f"{res} (MISS)", "31")
            color_print(f"Thread {thread_id}: get({key}) -> {msg}", color)

        # Briefly sleep to simulate work and increase chance of context switching
        time.sleep(0.001)

def run_simulation():
    capacity = 10
    cache = LRUCache(capacity)
    num_threads = 5
    ops_per_thread = 100
    stats = Stats()
    start_time = time.time()

    threads = []
    for i in range(num_threads):
        t = threading.Thread(target=worker, args=(cache, i, ops_per_thread, stats))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    duration = time.time() - start_time
    total_ops = stats.hits + stats.misses
    hit_rate = (stats.hits / total_ops * 100) if total_ops > 0 else 0
    print(f"\n{'='*30}\n      SIMULATION COMPLETE\n{'='*30}")
    print(f"Total Get Ops: {total_ops}\nHits:          {stats.hits}\nMisses:        {stats.misses}")
    print(f"Hit Rate:      {hit_rate:.2f}%\nDuration:      {duration:.4f}s\n{'='*30}")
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
