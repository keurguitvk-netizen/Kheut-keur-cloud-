import threading

class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None

    def __repr__(self):
        return f"{self.key}:{self.value}"

class LRUCache:
    def __init__(self, capacity: int):
        if capacity <= 0:
            raise ValueError("Capacity must be positive")
        self.capacity = capacity
        self.cache = {}  # key -> Node
        # Dummy nodes to simplify add/remove logic
        self.head = Node(0, 0)
        self.tail = Node(0, 0)
        self.head.next = self.tail
        self.tail.prev = self.head
        self.lock = threading.Lock()

    def _remove(self, node: Node):
        """Removes a node from the doubly linked list."""
        prev_node = node.prev
        next_node = node.next
        prev_node.next = next_node
        next_node.prev = prev_node

    def _add(self, node: Node):
        """Adds a node to the end of the doubly linked list (MRU position)."""
        last_node = self.tail.prev
        last_node.next = node
        node.prev = last_node
        node.next = self.tail
        self.tail.prev = node

    def get(self, key):
        """Returns the value for the key if it exists, else -1."""
        with self.lock:
            if key in self.cache:
                node = self.cache[key]
                self._remove(node)
                self._add(node)
                return node.value
            return -1

    def put(self, key, value):
        """Updates or inserts the value for the key. Evicts LRU if capacity is exceeded."""
        with self.lock:
            if key in self.cache:
                node = self.cache[key]
                node.value = value
                self._remove(node)
                self._add(node)
            else:
                new_node = Node(key, value)
                self._add(new_node)
                self.cache[key] = new_node

            if len(self.cache) > self.capacity:
                # Evict the least recently used node (at the head of the list)
                lru_node = self.head.next
                self._remove(lru_node)
                del self.cache[lru_node.key]

    def __len__(self):
        """Returns the current number of items in the cache."""
        with self.lock:
            return len(self.cache)

    def __repr__(self):
        """Returns a technical representation of the cache."""
        with self.lock:
            return f"LRUCache(capacity={self.capacity}, size={len(self.cache)})"

    def __str__(self):
        """Returns a thread-safe string representation of the cache (MRU -> LRU)."""
        with self.lock:
            if not self.cache:
                return "Empty"
            nodes = []
            curr = self.tail.prev
            while curr != self.head:
                nodes.append(repr(curr))
                curr = curr.prev
            return " -> ".join(nodes)
