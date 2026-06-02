## 2026-05-20 - CLI Accessibility and TTY-Awareness
**Learning:** CLI tools that use color to convey status must also include explicit text labels to be accessible to users with color vision deficiencies. Additionally, they should detect if they are running in a TTY before applying ANSI color codes to avoid polluting log files or piped output.
**Action:** Always use a helper like `color_print` that checks `sys.stdout.isatty()` and accompanies colors with text labels like `(HIT)` or `(MISS)`.

## 2026-05-20 - Thread-Safe Simulation Statistics
**Learning:** In multi-threaded Python simulations, a dedicated `Stats` class with a `threading.Lock` is an effective pattern for maintaining atomic counters without polluting the core logic of the system being tested.
**Action:** Implement a simple `Stats` class with `record_*` methods for thread-safe telemetry in CLI tools.

## 2026-06-02 - State Visualization in Simulation Summaries
**Learning:** Including a human-readable representation of the internal state (e.g., MRU-to-LRU cache order) in a simulation summary significantly improves DX by providing immediate visual confirmation of the system's behavior and consistency, making debugging and verification much faster.
**Action:** Implement thread-safe `__repr__` methods for core data structures and leverage them in simulation outputs to provide high-level state snapshots.
