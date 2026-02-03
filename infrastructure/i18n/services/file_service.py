from pathlib import Path


ROOT_DIR = Path(__file__).resolve().parents[1]

def root_dir() -> Path:
    return ROOT_DIR

def locales():
    return ROOT_DIR / "locales"