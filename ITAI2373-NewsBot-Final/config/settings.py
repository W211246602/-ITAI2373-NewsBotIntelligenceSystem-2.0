import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
DEBUG = os.environ.get("DEBUG", "True") == "True"
SECRET_KEY = os.environ.get("SECRET_KEY", "replace-me")
DATA_DIR = os.environ.get("DATA_DIR", str(BASE_DIR / "data"))
MODELS_DIR = os.environ.get("MODELS_DIR", str(BASE_DIR / "data" / "models"))
