## 2026-05-20 - CLI Accessibility and TTY-Awareness
**Learning:** CLI tools that use color to convey status must also include explicit text labels to be accessible to users with color vision deficiencies. Additionally, they should detect if they are running in a TTY before applying ANSI color codes to avoid polluting log files or piped output.
**Action:** Always use a helper like `color_print` that checks `sys.stdout.isatty()` and accompanies colors with text labels like `(HIT)` or `(MISS)`.

## 2026-05-20 - Thread-Safe Simulation Statistics
**Learning:** In multi-threaded Python simulations, a dedicated `Stats` class with a `threading.Lock` is an effective pattern for maintaining atomic counters without polluting the core logic of the system being tested.
**Action:** Implement a simple `Stats` class with `record_*` methods for thread-safe telemetry in CLI tools.

## 2026-06-28 - Thread-Safe State Visualization
**Learning:** When visualizing complex data structures (e.g., a doubly linked list) in multi-threaded CLI tools, implementing a thread-safe `__repr__` method that acquires the internal lock ensures that the output is consistent and prevents race conditions during string construction.
**Action:** Implement `__repr__` with `with self.lock:` for thread-safe internal state visualizations in Python data structures.
