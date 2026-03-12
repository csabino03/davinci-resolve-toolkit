"""Core toolkit functionality"""
from pathlib import Path
from typing import List, Optional
import json


class Toolkit:
    """Main toolkit class"""
    
    def __init__(self, verbose: bool = False):
        self.verbose = verbose
        self._results = []
    
    def scan(self, directory: str) -> List[dict]:
        """Scan directory for files"""
        path = Path(directory)
        if not path.exists():
            raise FileNotFoundError(f"Not found: {directory}")
        
        results = []
        for file in path.rglob("*"):
            if file.is_file():
                results.append({
                    "name": file.name,
                    "path": str(file),
                    "size": file.stat().st_size,
                    "extension": file.suffix,
                })
        
        self._results = results
        return results
    
    def process(self) -> List[dict]:
        """Process scanned files"""
        return self._results
    
    def export(self, output_path: str, format: str = "json"):
        """Export results"""
        Path(output_path).write_text(
            json.dumps(self._results, indent=2)
        )
