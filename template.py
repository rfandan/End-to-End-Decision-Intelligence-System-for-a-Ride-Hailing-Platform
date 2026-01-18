import logging
import os
from pathlib import Path

# Configure logging to see output in terminal
logging.basicConfig(level=logging.INFO, format='[%(asctime)s]: %(message)s:')

while True:
    project_name = input("Enter the project name: ").strip()
    if project_name:
        break

list_of_files = [
    f"src/{project_name}/__init__.py",
    f"src/{project_name}/components/__init__.py",
    f"src/{project_name}/config/__init__.py",
    f"src/{project_name}/entity/__init__.py",
    f"src/{project_name}/exceptions/__init__.py",
    f"src/{project_name}/logger/__init__.py",
    f"src/{project_name}/pipeline/__init__.py",
    f"src/{project_name}/utils/__init__.py",
    "config/config.yaml",
    "params.yaml",
    "schema.yaml",
    "app.py",
    "main.py",
    "pyproject.toml",
    ".python-version",
    "setup.py",
    "research/trials.ipynb",
    "data/raw/.gitkeep",
    "data/processed/.gitkeep"
]

for filepath in list_of_files:
    filepath = Path(filepath)
    filedir = filepath.parent

    if filedir != Path("."):
        filedir.mkdir(parents=True, exist_ok=True)
        logging.info(f"Created directory: {filedir}")

    if not filepath.exists() or filepath.stat().st_size == 0:
        with open(filepath, "w") as f:
            pass
        logging.info(f"Created empty file: {filepath}")
    else:
        logging.info(f"File already exists and is not empty: {filepath}")