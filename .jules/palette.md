# Palette's Journal - CLI UX & Accessibility

## 2026-03-24 - Accessible Color-Coded CLI Output
**Learning:** When using color codes to indicate status in CLI tools (e.g., green for hits, yellow for misses), it's crucial to also include explicit text labels (like '(HIT)' or '(MISS)'). This ensures the information is accessible to users with color vision deficiencies and remains clear even when colors are stripped (e.g., when piped to a non-TTY).
**Action:** Always accompany color-coded status indicators with text-based labels in CLI tools.
