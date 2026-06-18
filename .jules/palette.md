## 2026-05-20 - CLI Accessibility and TTY-Awareness
**Learning:** CLI tools that use color to convey status must also include explicit text labels to be accessible to users with color vision deficiencies. Additionally, they should detect if they are running in a TTY before applying ANSI color codes to avoid polluting log files or piped output.
**Action:** Always use a helper like `color_print` that checks `sys.stdout.isatty()` and accompanies colors with text labels like `(HIT)` or `(MISS)`.

## 2026-05-20 - Thread-Safe Simulation Statistics
**Learning:** In multi-threaded Python simulations, a dedicated `Stats` class with a `threading.Lock` is an effective pattern for maintaining atomic counters without polluting the core logic of the system being tested.
**Action:** Implement a simple `Stats` class with `record_*` methods for thread-safe telemetry in CLI tools.

## 2026-06-15 - State Visualization for Debugging and Delight
**Learning:** Providing a visual representation of internal data structures (e.g., MRU-to-LRU in a cache) at the end of a simulation gives immediate feedback on correctness and enhances the developer experience. Using a 'Starting...' message with an emoji like 🚀 helps manage user expectations during long-running tasks.
**Action:** Implement `__repr__` for core data structures and use them in simulation summaries along with progress-indicating start messages.
