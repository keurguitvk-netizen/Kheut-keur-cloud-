## 2026-05-20 - CLI Accessibility and TTY-Awareness
**Learning:** CLI tools that use color to convey status must also include explicit text labels to be accessible to users with color vision deficiencies. Additionally, they should detect if they are running in a TTY before applying ANSI color codes to avoid polluting log files or piped output.
**Action:** Always use a helper like `color_print` that checks `sys.stdout.isatty()` and accompanies colors with text labels like `(HIT)` or `(MISS)`.

## 2026-05-20 - Thread-Safe Simulation Statistics
**Learning:** In multi-threaded Python simulations, a dedicated `Stats` class with a `threading.Lock` is an effective pattern for maintaining atomic counters without polluting the core logic of the system being tested.
**Action:** Implement a simple `Stats` class with `record_*` methods for thread-safe telemetry in CLI tools.

## 2026-05-21 - Visual Feedback with Emojis in CLI
**Learning:** Emojis provide immediate, scannable visual cues in dense CLI logs, significantly improving the "glanceability" of multi-threaded operations. They should be used alongside descriptive text labels to maintain accessibility.
**Action:** Use emojis like 📥, ✅, and ❌ for operation status and 📊, ✨ for summaries to delight users and improve information density.
