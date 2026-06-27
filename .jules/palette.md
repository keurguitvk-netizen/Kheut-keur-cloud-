## 2026-05-20 - CLI Accessibility and TTY-Awareness
**Learning:** CLI tools that use color to convey status must also include explicit text labels to be accessible to users with color vision deficiencies. Additionally, they should detect if they are running in a TTY before applying ANSI color codes to avoid polluting log files or piped output.
**Action:** Always use a helper like `color_print` that checks `sys.stdout.isatty()` and accompanies colors with text labels like `(HIT)` or `(MISS)`.

## 2026-05-20 - Thread-Safe Simulation Statistics
**Learning:** In multi-threaded Python simulations, a dedicated `Stats` class with a `threading.Lock` is an effective pattern for maintaining atomic counters without polluting the core logic of the system being tested.
**Action:** Implement a simple `Stats` class with `record_*` methods for thread-safe telemetry in CLI tools.

## 2026-06-27 - Enhanced CLI Observability with Thread-Safe Visualizations
**Learning:** Providing a visual state of internal data structures (like an LRU cache) at the end of a simulation significantly improves developer experience and debugging. These visualizations must be thread-safe even if called at the end of a script to prevent potential issues during active simulation.
**Action:** Implement `__repr__` with lock acquisition for thread-safe data structures and use it to provide "at-a-glance" state summaries in CLI tools.
