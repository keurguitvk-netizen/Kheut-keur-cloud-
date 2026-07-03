## 2026-05-20 - CLI Accessibility and TTY-Awareness
**Learning:** CLI tools that use color to convey status must also include explicit text labels to be accessible to users with color vision deficiencies. Additionally, they should detect if they are running in a TTY before applying ANSI color codes to avoid polluting log files or piped output.
**Action:** Always use a helper like `color_print` that checks `sys.stdout.isatty()` and accompanies colors with text labels like `(HIT)` or `(MISS)`.

## 2026-05-20 - Thread-Safe Simulation Statistics
**Learning:** In multi-threaded Python simulations, a dedicated `Stats` class with a `threading.Lock` is an effective pattern for maintaining atomic counters without polluting the core logic of the system being tested.
**Action:** Implement a simple `Stats` class with `record_*` methods for thread-safe telemetry in CLI tools.

## 2026-07-03 - Data Flow Labeling in CLI Visualizations
**Learning:** When visualizing complex or ordered data structures (like a doubly linked list) in CLI output, explicitly labeling the data flow or ordering (e.g., 'LRU -> MRU') significantly reduces cognitive load and prevents ambiguity about the internal state.
**Action:** Always include a descriptive header or label (e.g., "Cache State (LRU -> MRU)") when printing internal data structures.
