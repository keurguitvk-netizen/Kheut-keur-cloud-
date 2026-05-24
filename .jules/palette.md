## 2025-05-14 - Enhanced CLI Simulation UX
**Learning:** Providing real-time visual feedback using standard color-coding (Blue for writes, Green for hits, Yellow for misses) significantly improves the readability of concurrent process logs. Additionally, an aggregate summary at the end of a simulation provides immediate, actionable insights without requiring manual log analysis.
**Action:** Use the `color_print` helper and `Stats` tracking pattern for all future CLI-based simulations and tools in this repository to ensure consistent and accessible UX.
