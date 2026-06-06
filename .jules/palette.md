## 2026-05-20 - CLI Accessibility and TTY-Awareness
**Learning:** CLI tools that use color to convey status must also include explicit text labels to be accessible to users with color vision deficiencies. Additionally, they should detect if they are running in a TTY before applying ANSI color codes to avoid polluting log files or piped output.
**Action:** Always use a helper like `color_print` that checks `sys.stdout.isatty()` and accompanies colors with text labels like `(HIT)` or `(MISS)`.

## 2026-05-20 - Thread-Safe Simulation Statistics
**Learning:** In multi-threaded Python simulations, a dedicated `Stats` class with a `threading.Lock` is an effective pattern for maintaining atomic counters without polluting the core logic of the system being tested.
**Action:** Implement a simple `Stats` class with `record_*` methods for thread-safe telemetry in CLI tools.

## 2026-06-02 - State Visualization for CLI DX
**Learning:** Providing a clear, human-readable string representation of internal state (e.g., `__repr__` for a cache) in CLI summaries significantly improves the developer experience. It allows for immediate visual verification of complex logic like LRU eviction without needing to inspect internal data structures manually.
**Action:** Always implement `__repr__` for core data structures and include the state in CLI simulation summaries. Ensure orientation (e.g., MRU vs LRU) is explicitly labeled and commented.
