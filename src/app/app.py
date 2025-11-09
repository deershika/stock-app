# File: src/app.py
# What: Entry wiring for the Streamlit stock application.
# Why: Keeps app-level configuration accessible when importing the package.

from pathlib import Path
import sys
if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from app.config import Settings

cfg = Settings()
