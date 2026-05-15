## 2025-05-15 - CLI User Experience Enhancements
**Learning:** CLI tools can be made significantly more pleasant and professional by using ANSI colors for status differentiation (e.g., successes vs. misses) and handling `SIGPIPE` to prevent stack traces when piped. Additionally, ensuring these features are cross-platform and TTY-aware is crucial for robust DX.
**Action:** Always guard `SIGPIPE` with `sys.platform != 'win32'` and check `sys.stdout.isatty()` before applying ANSI escape codes.
