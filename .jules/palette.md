## 2026-05-20 - CLI Accessibility and TTY-Awareness
**Learning:** CLI tools that use color to convey status must also include explicit text labels to be accessible to users with color vision deficiencies. Additionally, they should detect if they are running in a TTY before applying ANSI color codes to avoid polluting log files or piped output.
**Action:** Always use a helper like `color_print` that checks `sys.stdout.isatty()` and accompanies colors with text labels like `(HIT)` or `(MISS)`.

## 2026-05-20 - Thread-Safe Simulation Statistics
**Learning:** In multi-threaded Python simulations, a dedicated `Stats` class with a `threading.Lock` is an effective pattern for maintaining atomic counters without polluting the core logic of the system being tested.
**Action:** Implement a simple `Stats` class with `record_*` methods for thread-safe telemetry in CLI tools.

## 2026-06-15 - State Visualization for CLI Observability
**Learning:** Visualizing the internal state of a complex data structure (e.g., MRU-to-LRU in a cache) at the end of a simulation provides immediate visual confirmation of correctness that aggregate statistics cannot convey. It significantly improves the Developer Experience (DX) for those debugging or verifying the system.
**Action:** Implement `__repr__` methods for core data structures and use them in simulation summaries to provide clear, human-readable snapshots of the system state.
