## 2026-05-20 - CLI Accessibility and TTY-Awareness
**Learning:** CLI tools that use color to convey status must also include explicit text labels to be accessible to users with color vision deficiencies. Additionally, they should detect if they are running in a TTY before applying ANSI color codes to avoid polluting log files or piped output.
**Action:** Always use a helper like `color_print` that checks `sys.stdout.isatty()` and accompanies colors with text labels like `(HIT)` or `(MISS)`.

## 2026-05-20 - Thread-Safe Simulation Statistics
**Learning:** In multi-threaded Python simulations, a dedicated `Stats` class with a `threading.Lock` is an effective pattern for maintaining atomic counters without polluting the core logic of the system being tested.
**Action:** Implement a simple `Stats` class with `record_*` methods for thread-safe telemetry in CLI tools.

## 2026-06-02 - CLI Simulation Responsiveness and State Visualization
**Learning:** CLI simulations using multiple threads can become "stuck" and ignore Ctrl+C if using blocking `join()`. Using daemon threads and a polling loop with `join(timeout)` inside a `try/except KeyboardInterrupt` block ensures the tool remains responsive. Additionally, visualizing the internal state (MRU-to-LRU) provides instant verification of logic that aggregate stats miss.
**Action:** Use the responsive join loop pattern and include state visualization in simulation summaries.
