from pathlib import Path
import unicodedata


ALLOWED_DIRS = {"assets", "configs", "topics", "content", "templates"}

def root_dir() -> Path:
    return Path(__file__).resolve().parents[1]

def write(path: Path, content: str) -> None:
    path.write_text(content, encoding="utf-8")

def normalize_name(name: str) -> str:
    name = unicodedata.normalize('NFKD', name)
    name = name.encode('ASCII', 'ignore').decode('utf-8')
    name = name.lower()
    name = name.replace(' ', '_')
    
    return name

def delete(path: Path) -> None:
    if path.name.startswith("example_"):
        return 

    if "configs" in path.parts:
        return 
    
    if any(part in ALLOWED_DIRS for part in path.parts):
        path.unlink()