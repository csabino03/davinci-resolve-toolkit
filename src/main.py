"""
DaVinci Resolve for Windows Toolkit CLI
"""
import argparse
import sys
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(
        description="DaVinci Resolve for Windows Toolkit - File processing utilities"
    )
    
    subparsers = parser.add_subparsers(dest="command", help="Commands")
    
    # Scan command
    scan_parser = subparsers.add_parser("scan", help="Scan directory for files")
    scan_parser.add_argument("directory", help="Directory to scan")
    scan_parser.add_argument("-v", "--verbose", action="store_true")
    
    # Export command
    export_parser = subparsers.add_parser("export", help="Export results")
    export_parser.add_argument("-o", "--output", default="output.json")
    export_parser.add_argument("-f", "--format", choices=["json", "csv"], default="json")
    
    # Info command
    info_parser = subparsers.add_parser("info", help="Show file info")
    info_parser.add_argument("file", help="File to analyze")
    
    args = parser.parse_args()
    
    if args.command == "scan":
        from .core import Toolkit
        toolkit = Toolkit(verbose=args.verbose)
        results = toolkit.scan(args.directory)
        print(f"Found {len(results)} files")
        for r in results[:10]:
            print(f"  {r['name']}")
        if len(results) > 10:
            print(f"  ... and {len(results) - 10} more")
    
    elif args.command == "export":
        print(f"Exporting to {args.output}")
    
    elif args.command == "info":
        path = Path(args.file)
        if path.exists():
            stat = path.stat()
            print(f"File: {path.name}")
            print(f"Size: {stat.st_size} bytes")
            print(f"Type: {path.suffix}")
        else:
            print(f"File not found: {args.file}")
    
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
