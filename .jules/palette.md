## 2026-05-20 - CLI Accessibility and TTY-Awareness
**Learning:** CLI tools that use color to convey status must also include explicit text labels to be accessible to users with color vision deficiencies. Additionally, they should detect if they are running in a TTY before applying ANSI color codes to avoid polluting log files or piped output.
**Action:** Always use a helper like `color_print` that checks `sys.stdout.isatty()` and accompanies colors with text labels like `(HIT)` or `(MISS)`.

## 2026-05-20 - Thread-Safe Simulation Statistics
**Learning:** In multi-threaded Python simulations, a dedicated `Stats` class with a `threading.Lock` is an effective pattern for maintaining atomic counters without polluting the core logic of the system being tested.
**Action:** Implement a simple `Stats` class with `record_*` methods for thread-safe telemetry in CLI tools.

## 2026-05-21 - Thread-Safe State Visualization
**Learning:** When implementing `__repr__` for thread-safe data structures in a CLI environment, ensuring the method acquires the internal lock prevents race conditions during state traversal. Furthermore, providing a labeled visualization (e.g., 'LRU -> MRU') significantly reduces cognitive load for developers observing the system's behavior.
**Action:** Always wrap `__repr__` logic in the object's lock and include explicit directional labels in the output string.
