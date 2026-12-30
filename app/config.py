"""Application configuration; the database may be overridden for tests."""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DB_PATH = Path(os.environ.get("SHAADI_DB_PATH", str(ROOT / "data" / "wedding.db")))
FRONTEND = ROOT / "frontend"
