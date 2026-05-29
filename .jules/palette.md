## 2026-05-20 - CLI Accessibility and TTY-Awareness
**Learning:** CLI tools that use color to convey status must also include explicit text labels to be accessible to users with color vision deficiencies. Additionally, they should detect if they are running in a TTY before applying ANSI color codes to avoid polluting log files or piped output.
**Action:** Always use a helper like `color_print` that checks `sys.stdout.isatty()` and accompanies colors with text labels like `(HIT)` or `(MISS)`.

## 2026-05-20 - Thread-Safe Simulation Statistics
**Learning:** In multi-threaded Python simulations, a dedicated `Stats` class with a `threading.Lock` is an effective pattern for maintaining atomic counters without polluting the core logic of the system being tested.
**Action:** Implement a simple `Stats` class with `record_*` methods for thread-safe telemetry in CLI tools.

## 2026-05-29 - Enhanced CLI Observability with State Visualization
**Learning:** For simulation and data-processing CLI tools, providing a structured summary (Statistics, Duration) and a visual representation of the final internal state (e.g., via `__repr__`) significantly improves the developer experience and makes results easier to verify at a glance.
**Action:** Always implement `__repr__` on core data structures and include a summary section with emojis and key metrics (Hits/Misses/Duration) in simulation scripts.
