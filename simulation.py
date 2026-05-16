import threading
import random
import time
import sys
from lru_cache import LRUCache

hits = 0
misses = 0
stats_lock = threading.Lock()

def worker(cache, thread_id, num_ops):
    global hits, misses
    for i in range(num_ops):
        key = random.randint(1, 20)
        val = random.randint(1, 100)

        # Randomly choose between put and get
        if random.random() < 0.7:
            cache.put(key, val)
            print(f"Thread {thread_id}: put({key}, {val})")
        else:
            res = cache.get(key)
            with stats_lock:
                if res != -1: hits += 1
                else: misses += 1
            print(f"Thread {thread_id}: get({key}) -> {res}")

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

    blue = "\033[94m" if sys.stdout.isatty() else ""
    reset = "\033[0m" if sys.stdout.isatty() else ""
    total = hits + misses
    rate = (hits / total * 100) if total > 0 else 0
    print(f"\nSimulation complete. {blue}Hit Rate: {rate:.2f}%{reset} ({hits} hits, {misses} misses)")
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
