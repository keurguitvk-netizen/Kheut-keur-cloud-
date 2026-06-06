## 2026-05-20 - CLI Accessibility and TTY-Awareness
**Learning:** CLI tools that use color to convey status must also include explicit text labels to be accessible to users with color vision deficiencies. Additionally, they should detect if they are running in a TTY before applying ANSI color codes to avoid polluting log files or piped output.
**Action:** Always use a helper like `color_print` that checks `sys.stdout.isatty()` and accompanies colors with text labels like `(HIT)` or `(MISS)`.

## 2026-05-20 - Thread-Safe Simulation Statistics
**Learning:** In multi-threaded Python simulations, a dedicated `Stats` class with a `threading.Lock` is an effective pattern for maintaining atomic counters without polluting the core logic of the system being tested.
**Action:** Implement a simple `Stats` class with `record_*` methods for thread-safe telemetry in CLI tools.

## 2026-06-02 - State Visualization in Simulation Summaries
**Learning:** Providing a visual representation of a complex data structure's state (like an LRU Cache) in the simulation summary significantly improves DX. However, it is critical to explicitly label the orientation (e.g., MRU vs LRU) to avoid ambiguity, especially when internal implementations might vary.
**Action:** Implement `__repr__` for core data structures and include clear orientation labels in the CLI output.
