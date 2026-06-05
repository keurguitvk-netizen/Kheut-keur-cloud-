## 2026-05-20 - CLI Accessibility and TTY-Awareness
**Learning:** CLI tools that use color to convey status must also include explicit text labels to be accessible to users with color vision deficiencies. Additionally, they should detect if they are running in a TTY before applying ANSI color codes to avoid polluting log files or piped output.
**Action:** Always use a helper like `color_print` that checks `sys.stdout.isatty()` and accompanies colors with text labels like `(HIT)` or `(MISS)`.

## 2026-06-02 - DX via State Visualization in Simulation Summaries
**Learning:** For simulation tools, providing a visual representation of the final state (e.g., a cache's MRU-to-LRU order) alongside aggregated statistics significantly improves the developer experience. It allows for immediate visual verification of logic that statistics alone might hide.
**Action:** Implement thread-safe `__repr__` methods for core data structures to facilitate easy state visualization in CLI tool summaries.

## 2026-05-20 - Thread-Safe Simulation Statistics
**Learning:** In multi-threaded Python simulations, a dedicated `Stats` class with a `threading.Lock` is an effective pattern for maintaining atomic counters without polluting the core logic of the system being tested.
**Action:** Implement a simple `Stats` class with `record_*` methods for thread-safe telemetry in CLI tools.
