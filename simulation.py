import threading
import random
import time
import signal
import sys
from lru_cache import LRUCache

# Handle SIGPIPE for clean exits when piping to head (Unix-only)
if sys.platform != 'win32':
    signal.signal(signal.SIGPIPE, signal.SIG_DFL)

# ANSI Color codes for delightful output (only if stdout is a TTY)
if sys.stdout.isatty():
    COLOR_RESET = "\033[0m"
    COLOR_BOLD = "\033[1m"
    COLOR_GREEN = "\033[32m"
    COLOR_BLUE = "\033[34m"
    COLOR_CYAN = "\033[36m"
    COLOR_YELLOW = "\033[33m"
else:
    COLOR_RESET = ""
    COLOR_BOLD = ""
    COLOR_GREEN = ""
    COLOR_BLUE = ""
    COLOR_CYAN = ""
    COLOR_YELLOW = ""

def worker(cache, thread_id, num_ops):
    for i in range(num_ops):
        key = random.randint(1, 20)
        val = random.randint(1, 100)

        # Randomly choose between put and get
        if random.random() < 0.7:
            cache.put(key, val)
            print(f"{COLOR_CYAN}Thread {thread_id}{COLOR_RESET}: {COLOR_GREEN}put({key}, {val}){COLOR_RESET}")
        else:
            res = cache.get(key)
            color = COLOR_BLUE if res != -1 else COLOR_YELLOW
            print(f"{COLOR_CYAN}Thread {thread_id}{COLOR_RESET}: {color}get({key}) -> {res}{COLOR_RESET}")

        # Briefly sleep to simulate work and increase chance of context switching
        time.sleep(0.001)

def run_simulation():
    capacity = 10
    cache = LRUCache(capacity)
    num_threads = 5
    ops_per_thread = 100

    print(f"{COLOR_BOLD}{COLOR_BLUE}=== Starting LRU Cache Concurrent Simulation ==={COLOR_RESET}")
    print(f"Capacity: {capacity}, Threads: {num_threads}, Operations/Thread: {ops_per_thread}\n")

    threads = []
    for i in range(num_threads):
        t = threading.Thread(target=worker, args=(cache, i, ops_per_thread))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    print(f"\n{COLOR_BOLD}{COLOR_BLUE}=== Simulation Complete ==={COLOR_RESET}")
    print(f"Final cache state: {COLOR_CYAN}{cache}{COLOR_RESET}")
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

    print(f"{COLOR_BOLD}{COLOR_GREEN}✨ All checks passed! No corruption detected and eviction logic is working. ✨{COLOR_RESET}")

if __name__ == "__main__":
    run_simulation()
