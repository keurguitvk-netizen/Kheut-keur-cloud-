import threading, random, time, sys, signal
from lru_cache import LRUCache

class Stats:
    def __init__(self):
        self.h = self.m = self.p = 0
        self.l = threading.Lock()
    def rec(self, k):
        with self.l:
            if k == 'p': self.p += 1
            elif k == 'h': self.h += 1
            else: self.m += 1
    def __str__(self):
        t = self.h + self.m
        return f"{self.p} Puts, {self.h} Hits, {self.m} Misses (Hit Rate: {(self.h/t*100 if t else 0):.1f}%)"

def worker(cache, stats, thread_id, num_ops):
    for i in range(num_ops):
        key, val = random.randint(1, 20), random.randint(1, 100)
        if random.random() < 0.7:
            cache.put(key, val)
            stats.rec('p')
            m = f"Thread {thread_id}: put({key}, {val})"
            print(f"\033[34m{m}\033[0m" if sys.stdout.isatty() else m)
        else:
            res = cache.get(key)
            stats.rec('h' if res != -1 else 'm')
            lbl, clr = ("(HIT)", "32") if res != -1 else ("(MISS)", "33")
            m = f"Thread {thread_id}: get({key}) -> {res} {lbl}"
            print(f"\033[{clr}m{m}\033[0m" if sys.stdout.isatty() else m)

        # Briefly sleep to simulate work and increase chance of context switching
        time.sleep(0.001)

def run_simulation():
    capacity, num_threads, ops_per_thread = 10, 5, 100
    cache, stats = LRUCache(capacity), Stats()
    threads = [threading.Thread(target=worker, args=(cache, stats, i, ops_per_thread)) for i in range(num_threads)]
    for t in threads: t.start()

    for t in threads:
        t.join()

    print(f"\nSimulation complete. Final size: {len(cache)}")
    print(f"Stats: {stats}")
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
    if sys.platform != 'win32': signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    run_simulation()
