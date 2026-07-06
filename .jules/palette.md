## 2026-05-20 - CLI Accessibility and TTY-Awareness
**Learning:** CLI tools that use color to convey status must also include explicit text labels to be accessible to users with color vision deficiencies. Additionally, they should detect if they are running in a TTY before applying ANSI color codes to avoid polluting log files or piped output.
**Action:** Always use a helper like `color_print` that checks `sys.stdout.isatty()` and accompanies colors with text labels like `(HIT)` or `(MISS)`.

## 2026-05-20 - Thread-Safe Simulation Statistics
**Learning:** In multi-threaded Python simulations, a dedicated `Stats` class with a `threading.Lock` is an effective pattern for maintaining atomic counters without polluting the core logic of the system being tested.
**Action:** Implement a simple `Stats` class with `record_*` methods for thread-safe telemetry in CLI tools.

## 2026-07-03 - Visualizing Cache State in CLI
**Learning:** When visualizing complex data structures (e.g., a doubly linked list) in CLI output, explicitly labeling the data flow or ordering (e.g., 'LRU -> MRU') significantly reduces cognitive load for developers and prevents ambiguity during debugging or simulation analysis.
**Action:** Always include a header or label indicating the direction of the state visualization (e.g., "LRU -> MRU") when implementing `__repr__` or custom display methods for caches or lists.
