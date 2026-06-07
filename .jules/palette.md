## 2026-05-20 - CLI Accessibility and TTY-Awareness
**Learning:** CLI tools that use color to convey status must also include explicit text labels to be accessible to users with color vision deficiencies. Additionally, they should detect if they are running in a TTY before applying ANSI color codes to avoid polluting log files or piped output.
**Action:** Always use a helper like `color_print` that checks `sys.stdout.isatty()` and accompanies colors with text labels like `(HIT)` or `(MISS)`.

## 2026-05-20 - Thread-Safe Simulation Statistics
**Learning:** In multi-threaded Python simulations, a dedicated `Stats` class with a `threading.Lock` is an effective pattern for maintaining atomic counters without polluting the core logic of the system being tested.
**Action:** Implement a simple `Stats` class with `record_*` methods for thread-safe telemetry in CLI tools.

## 2026-06-02 - Simulation State Visualization for DX
**Learning:** For systems with complex internal states (like an LRU Cache), providing a clear, order-aware visualization (e.g., MRU to LRU) in the final simulation summary significantly improves the developer experience (DX) and makes it easier to verify correctness at a glance.
**Action:** Implement thread-safe `__repr__` methods on core data structures to facilitate easy state visualization in CLI output.
