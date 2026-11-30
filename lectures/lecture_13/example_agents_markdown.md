# Project Conventions & Agent Rules

## Tech Stack & Style
- Python 3.11+ using standard library modules only (no `pandas` or external CSV libraries).
- Use full type hints (`list[str]`, `dict[str, float]`, `| None`) on all function signatures.
- Follow PEP 8 and keep functions small, pure, and readable.

## Testing & Verification Rules
- Always run `pytest` via the terminal to verify changes before finishing.
- **CRITICAL:** Never modify, delete, or skip existing assertions in `tests/` unless explicitly instructed by the user. Fix the implementation in `gradebook.py` to satisfy the tests.
- Keep `git diff` minimal; do not reformat untouched functions or alter the public function signatures.