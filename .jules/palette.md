## 2026-05-20 - CLI Accessibility and TTY-Awareness
**Learning:** CLI tools that use color to convey status must also include explicit text labels to be accessible to users with color vision deficiencies. Additionally, they should detect if they are running in a TTY before applying ANSI color codes to avoid polluting log files or piped output.
**Action:** Always use a helper like `color_print` that checks `sys.stdout.isatty()` and accompanies colors with text labels like `(HIT)` or `(MISS)`.

## 2026-05-20 - Thread-Safe Simulation Statistics
**Learning:** In multi-threaded Python simulations, a dedicated `Stats` class with a `threading.Lock` is an effective pattern for maintaining atomic counters without polluting the core logic of the system being tested.
**Action:** Implement a simple `Stats` class with `record_*` methods for thread-safe telemetry in CLI tools.

## 2026-05-20 - Thread-Safe State Visualization
**Learning:** For thread-safe data structures, implementing a `__repr__` method that acquires the internal lock allows for safe and consistent visualization of the object's state in CLI tools or logs, which is invaluable for debugging concurrent behavior.
**Action:** Always wrap state traversal in `__repr__` with the same synchronization primitive (e.g., `self.lock`) used for mutations.
