## 2026-05-20 - CLI Accessibility and TTY-Awareness
**Learning:** CLI tools that use color to convey status must also include explicit text labels to be accessible to users with color vision deficiencies. Additionally, they should detect if they are running in a TTY before applying ANSI color codes to avoid polluting log files or piped output.
**Action:** Always use a helper like `color_print` that checks `sys.stdout.isatty()` and accompanies colors with text labels like `(HIT)` or `(MISS)`.

## 2026-05-20 - Thread-Safe Simulation Statistics
**Learning:** In multi-threaded Python simulations, a dedicated `Stats` class with a `threading.Lock` is an effective pattern for maintaining atomic counters without polluting the core logic of the system being tested.
**Action:** Implement a simple `Stats` class with `record_*` methods for thread-safe telemetry in CLI tools.

## 2026-06-15 - Visualizing Internal State in Simulations
**Learning:** Visualizing the internal state of a complex data structure (e.g., MRU-to-LRU in a cache) at the end of a simulation provides immediate visual confirmation of correctness that aggregate statistics cannot convey. This significantly improves the developer experience (DX) and trust in the system.
**Action:** Implement `__repr__` methods that provide a clear, human-readable representation of internal state for use in simulation summaries.
