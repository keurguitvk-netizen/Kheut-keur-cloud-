## 2026-05-20 - CLI Accessibility and TTY-Awareness
**Learning:** CLI tools that use color to convey status must also include explicit text labels to be accessible to users with color vision deficiencies. Additionally, they should detect if they are running in a TTY before applying ANSI color codes to avoid polluting log files or piped output.
**Action:** Always use a helper like `color_print` that checks `sys.stdout.isatty()` and accompanies colors with text labels like `(HIT)` or `(MISS)`.

## 2026-05-20 - Thread-Safe Simulation Statistics
**Learning:** In multi-threaded Python simulations, a dedicated `Stats` class with a `threading.Lock` is an effective pattern for maintaining atomic counters without polluting the core logic of the system being tested.
**Action:** Implement a simple `Stats` class with `record_*` methods for thread-safe telemetry in CLI tools.

## 2026-05-21 - Thread-Safe State Visualization
**Learning:** Adding thread-safe `__repr__` methods to core data structures like LRU caches significantly improves DX by allowing real-time state inspection without risking simulation crashes due to race conditions.
**Action:** Implement `__repr__` using existing object locks and provide clear documentation on the orientation (e.g., MRU to LRU) of the visualized data.
