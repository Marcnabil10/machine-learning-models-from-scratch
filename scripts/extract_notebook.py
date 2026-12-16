from gzip import open as gzip_open
from pathlib import Path
from shutil import copyfileobj

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "notebooks" / "machine_learning_models_from_scratch.ipynb.gz"
DESTINATION = ROOT / "notebooks" / "machine_learning_models_from_scratch.ipynb"

with gzip_open(SOURCE, "rb") as compressed, DESTINATION.open("wb") as notebook:
    copyfileobj(compressed, notebook)

print(f"Notebook extracted to: {DESTINATION}")
