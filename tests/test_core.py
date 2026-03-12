"""Tests for davinci_resolve_toolkit"""
import pytest
from pathlib import Path
import tempfile
import os


class TestToolkit:
    """Test core functionality"""
    
    def test_import(self):
        """Test module imports"""
        from src import __version__
        assert __version__ == "0.1.0"
    
    def test_scan_directory(self):
        """Test directory scanning"""
        with tempfile.TemporaryDirectory() as tmpdir:
            # Create test files
            (Path(tmpdir) / "test1.txt").write_text("test")
            (Path(tmpdir) / "test2.txt").write_text("test")
            
            from src.utils import scan_files
            files = scan_files(tmpdir)
            assert len(files) == 2
    
    def test_scan_nonexistent(self):
        """Test scanning non-existent directory"""
        from src.core import Toolkit
        toolkit = Toolkit()
        
        with pytest.raises(FileNotFoundError):
            toolkit.scan("/nonexistent/path")


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
