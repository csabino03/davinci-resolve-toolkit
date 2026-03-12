"""Utility functions"""
from pathlib import Path
from typing import List
import json


def scan_files(directory: str, extensions: List[str] = None) -> List[Path]:
    """Scan directory for files"""
    path = Path(directory)
    if extensions:
        files = []
        for ext in extensions:
            files.extend(path.rglob(f"*{ext}"))
        return sorted(files)
    return sorted(path.rglob("*"))


def export_data(data, output_path: str):
    """Export data to file"""
    Path(output_path).write_text(json.dumps(data, indent=2, default=str))
