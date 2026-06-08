## 2026-05-20 - CLI Accessibility and TTY-Awareness
**Learning:** CLI tools that use color to convey status must also include explicit text labels to be accessible to users with color vision deficiencies. Additionally, they should detect if they are running in a TTY before applying ANSI color codes to avoid polluting log files or piped output.
**Action:** Always use a helper like `color_print` that checks `sys.stdout.isatty()` and accompanies colors with text labels like `(HIT)` or `(MISS)`.

## 2026-05-20 - Thread-Safe Simulation Statistics
**Learning:** In multi-threaded Python simulations, a dedicated `Stats` class with a `threading.Lock` is an effective pattern for maintaining atomic counters without polluting the core logic of the system being tested.
**Action:** Implement a simple `Stats` class with `record_*` methods for thread-safe telemetry in CLI tools.

## 2026-06-02 - Developer Experience (DX) via State Visualization
**Learning:** Providing a human-readable representation of internal state (like an LRU cache order) in simulation summaries significantly improves the observability and "delight" of a CLI tool. When implementing these, it's crucial to explicitly document the internal orientation (e.g., MRU to LRU) to avoid ambiguity.
**Action:** Add `__repr__` methods to core data structures to enable effortless state visualization in CLI outputs.
