## 2026-05-20 - CLI Accessibility and TTY-Awareness
**Learning:** CLI tools that use color to convey status must also include explicit text labels to be accessible to users with color vision deficiencies. Additionally, they should detect if they are running in a TTY before applying ANSI color codes to avoid polluting log files or piped output.
**Action:** Always use a helper like `color_print` that checks `sys.stdout.isatty()` and accompanies colors with text labels like `(HIT)` or `(MISS)`.

## 2026-05-20 - Thread-Safe Simulation Statistics
**Learning:** In multi-threaded Python simulations, a dedicated `Stats` class with a `threading.Lock` is an effective pattern for maintaining atomic counters without polluting the core logic of the system being tested.
**Action:** Implement a simple `Stats` class with `record_*` methods for thread-safe telemetry in CLI tools.

## 2026-06-15 - Visualizing Internal State for Complex Logic
**Learning:** For simulations of complex data structures (like LRU caches), providing a visual representation of the internal state (e.g., MRU-to-LRU) in the final summary offers immediate visual confirmation of correctness that aggregate statistics alone cannot provide.
**Action:** Always implement a thread-safe `__repr__` for core data structures and include it in simulation summaries using the 📦 emoji.
