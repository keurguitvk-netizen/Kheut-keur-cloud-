## 2026-05-20 - CLI Accessibility and TTY-Awareness
**Learning:** CLI tools that use color to convey status must also include explicit text labels to be accessible to users with color vision deficiencies. Additionally, they should detect if they are running in a TTY before applying ANSI color codes to avoid polluting log files or piped output.
**Action:** Always use a helper like `color_print` that checks `sys.stdout.isatty()` and accompanies colors with text labels like `(HIT)` or `(MISS)`.

## 2026-05-20 - Thread-Safe Simulation Statistics
**Learning:** In multi-threaded Python simulations, a dedicated `Stats` class with a `threading.Lock` is an effective pattern for maintaining atomic counters without polluting the core logic of the system being tested.
**Action:** Implement a simple `Stats` class with `record_*` methods for thread-safe telemetry in CLI tools.

## 2026-06-02 - Visualizing Internal State in CLI Tools
**Learning:** Visualizing the internal state of a complex data structure (like the MRU-to-LRU order in a cache) at the end of a simulation provides immediate visual confirmation of correctness that aggregate statistics cannot convey. This improves the developer experience (DX) and makes debugging much more intuitive.
**Action:** Implement `__repr__` methods that offer a semantic, human-readable view of the data structure's state and use them in simulation summaries.

## 2026-06-02 - Responsive Multi-Threaded CLI UX
**Learning:** CLI tools that spawn threads can feel "stuck" if they don't explicitly handle termination signals. Using daemon threads combined with a periodic `join(timeout)` loop in the main thread allows the process to remain responsive to `KeyboardInterrupt` (Ctrl+C), providing a smoother and more controlled user experience.
**Action:** For multi-threaded simulations, prefer `daemon=True` for threads and a `while any(t.is_alive() for t in threads): t.join(0.1)` loop wrapped in a `try/except KeyboardInterrupt` block.
