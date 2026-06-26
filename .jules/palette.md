## 2026-05-20 - CLI Accessibility and TTY-Awareness
**Learning:** CLI tools that use color to convey status must also include explicit text labels to be accessible to users with color vision deficiencies. Additionally, they should detect if they are running in a TTY before applying ANSI color codes to avoid polluting log files or piped output.
**Action:** Always use a helper like `color_print` that checks `sys.stdout.isatty()` and accompanies colors with text labels like `(HIT)` or `(MISS)`.

## 2026-05-20 - Thread-Safe Simulation Statistics
**Learning:** In multi-threaded Python simulations, a dedicated `Stats` class with a `threading.Lock` is an effective pattern for maintaining atomic counters without polluting the core logic of the system being tested.
**Action:** Implement a simple `Stats` class with `record_*` methods for thread-safe telemetry in CLI tools.

## 2026-06-05 - Thread-Safe State Visualization in CLIs
**Learning:** Visualizing the internal state of a complex data structure (like an LRU cache) at the end of a simulation provides immediate visual confirmation of correctness that aggregate statistics alone cannot convey. Implementing this via `__repr__` must be done thread-safely by acquiring the structure's internal lock.
**Action:** When implementing data structures for simulations, always include a thread-safe `__repr__` for real-time or post-simulation state inspection.
