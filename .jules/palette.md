## 2026-05-20 - CLI Accessibility and TTY-Awareness
**Learning:** CLI tools that use color to convey status must also include explicit text labels to be accessible to users with color vision deficiencies. Additionally, they should detect if they are running in a TTY before applying ANSI color codes to avoid polluting log files or piped output.
**Action:** Always use a helper like `color_print` that checks `sys.stdout.isatty()` and accompanies colors with text labels like `(HIT)` or `(MISS)`.

## 2026-05-20 - Thread-Safe Simulation Statistics
**Learning:** In multi-threaded Python simulations, a dedicated `Stats` class with a `threading.Lock` is an effective pattern for maintaining atomic counters without polluting the core logic of the system being tested.
**Action:** Implement a simple `Stats` class with `record_*` methods for thread-safe telemetry in CLI tools.

## 2026-05-20 - High-Signal Simulation Summaries
**Learning:** Simulation tools should provide a concise, high-signal summary at the end of execution. This includes execution duration, key performance metrics (e.g., hit rate), and a clear visualization of the final system state (e.g., cache contents). Using visual indicators like checkmarks (✅) provides immediate feedback on success or consistency.
**Action:** Include execution duration tracking and state-visualization methods (like `__repr__`) to provide actionable feedback in CLI simulation summaries.
