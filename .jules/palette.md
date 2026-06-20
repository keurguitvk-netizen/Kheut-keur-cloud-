## 2026-05-20 - CLI Accessibility and TTY-Awareness
**Learning:** CLI tools that use color to convey status must also include explicit text labels to be accessible to users with color vision deficiencies. Additionally, they should detect if they are running in a TTY before applying ANSI color codes to avoid polluting log files or piped output.
**Action:** Always use a helper like `color_print` that checks `sys.stdout.isatty()` and accompanies colors with text labels like `(HIT)` or `(MISS)`.

## 2026-05-20 - Thread-Safe Simulation Statistics
**Learning:** In multi-threaded Python simulations, a dedicated `Stats` class with a `threading.Lock` is an effective pattern for maintaining atomic counters without polluting the core logic of the system being tested.
**Action:** Implement a simple `Stats` class with `record_*` methods for thread-safe telemetry in CLI tools.

## 2026-06-12 - State Visualization in CLI Simulations
**Learning:** Visualizing the internal state of a complex data structure (e.g., MRU-to-LRU in a cache) at the end of a simulation provides immediate visual confirmation of correctness that aggregate statistics cannot convey.
**Action:** Implement `__repr__` methods for data structures to enable thread-safe state visualization in simulation summaries.

## 2026-06-12 - Documenting Non-Standard Orientations
**Learning:** When implementing data structures with non-standard terminal roles (e.g., tail as MRU), providing explicit docstrings or inline comments in `__repr__` is critical to prevent reviewer confusion regarding the visualization order.
**Action:** Always include comments in `__repr__` clarifying the physical-to-logical mapping (e.g., "Start from MRU at tail").
