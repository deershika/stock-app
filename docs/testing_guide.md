# Testing Guide

> **Purpose:** Ensure consistent, reproducible, and meaningful testing across all codebases.

---

## 1. Test Levels and Timing

| Level | Timing | Purpose | Typical Trigger |
|-------|---------|----------|----------------|
| Unit | Before each commit | Validate isolated functions | Local edits |
| Integration | Before merging branches | Verify module interaction | Pull requests |
| E2E (End-to-End) | Before release or deployment | Validate workflows and data flow | Release candidate |

---

## 2. Fixtures and Data Setup

- All tests must use reproducible sample data and deterministic fixtures.  
- Use temporary directories or test databases created at runtime.  
- Reset or clean data before each run:  
    ```bash
    make reset-test-data
- Shared configuration or secrets for tests should be placed in .env.test or read from config.py.
    Example:
        Unit tests → use lightweight JSON/CSV fixtures.
        Integration tests → use mock APIs or small local DB snapshots.
        E2E tests → use realistic data copies with sensitive info removed.

## 3. Purpose Command Notes
| Purpose               | Command                   | Notes                     |
| --------------------- | ------------------------- | ------------------------- |
| Run all tests         | `uv run pytest -v`               | Verbose output            |
| Run only unit tests   | `uv run pytest -m "unit"`        | Fast checks before commit |
| Run integration tests | `uv run pytest -m "integration"` | Requires dependencies     |
| Run E2E tests         | `uv run pytest -m "e2e"`         | Simulates full pipeline   |
