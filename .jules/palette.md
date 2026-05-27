## 2026-05-20 - CLI Accessibility and Readability
**Learning:** In CLI tools, color-coding alone is insufficient for accessibility. Always accompany color-coded status indicators (hits/misses) with explicit text labels (e.g., '(HIT)', '(MISS)') to ensure readability for users with color vision deficiencies.
**Action:** Use a `color_print` helper that handles TTY checks and always include descriptive text labels alongside ANSI colors.
