# # File: src/app/tests/conftest.py
# # Ensures app package is importable during pytest runs executed from repository root.

# import sys
# from pathlib import Path

# ROOT = Path(__file__).resolve().parents[2]
# SRC = ROOT / "src"

# if str(SRC) not in sys.path:
#     sys.path.insert(0, str(SRC))
