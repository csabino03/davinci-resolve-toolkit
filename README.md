# DaVinci Resolve Toolkit

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![PyPI version](https://img.shields.io/pypi/v/davinci-resolve-toolkit.svg)](https://pypi.org/project/davinci-resolve-toolkit/)
[![Build Status](https://img.shields.io/github/actions/workflow/status/your-org/davinci-resolve-toolkit/tests.yml?branch=main)](https://github.com/your-org/davinci-resolve-toolkit)

A Python toolkit for automating and programmatically working with DaVinci Resolve projects on Windows. Parse project files, extract timeline data, manage media assets, and generate metadata reports without manual intervention.

## Features

- **Project File Parsing** - Read and parse DaVinci Resolve project files (.drp) with complete metadata extraction
- **Timeline Analysis** - Extract clip information, effects, color grades, and transitions from timelines
- **Asset Management** - Organize, validate, and track media files referenced in projects
- **Batch Operations** - Process multiple projects efficiently with built-in queue management
- **Metadata Export** - Generate JSON, CSV, and XML reports of project structure and assets
- **Clip Detection** - Identify missing media, offline clips, and asset dependencies
- **Windows-Native Support** - Optimized for DaVinci Resolve installations on Windows with proper path handling

## Requirements

| Requirement | Version | Notes |
|---|---|---|
| Python | 3.8+ | 3.11+ recommended for best performance |
| DaVinci Resolve | 18.0+ | Tested with versions 18.x through 20.x |
| Windows OS | 10/11 | 64-bit required |
| lxml | 4.9+ | XML parsing library |
| pydantic | 2.0+ | Data validation |
| requests | 2.28+ | HTTP utilities |

## Installation

### Via pip (Recommended)

```bash
pip install davinci-resolve-toolkit
```

### From Source

```bash
git clone https://github.com/your-org/davinci-resolve-toolkit.git
cd davinci-resolve-toolkit
pip install -e .
```

### Development Installation

```bash
git clone https://github.com/your-org/davinci-resolve-toolkit.git
cd davinci-resolve-toolkit
pip install -e ".[dev]"
```

## Quick Start

```python
from davinci_toolkit import DaVinciProject

# Load a DaVinci Resolve project
project = DaVinciProject(r"C:\Users\VideoEditor\Documents\MyProject.drp")

# Get basic project information
print(f"Project: {project.name}")
print(f"Frame rate: {project.frame_rate}")
print(f"Resolution: {project.resolution}")

# Extract all timelines
timelines = project.get_timelines()
for timeline in timelines:
    print(f"\nTimeline: {timeline.name}")
    print(f"Duration: {timeline.duration_frames} frames")
    print(f"Clips: {len(timeline.clips)}")
```

## Usage Examples

### Parse Project Metadata

```python
from davinci_toolkit import DaVinciProject

# Load project
project = DaVinciProject(r"D:\Projects\Documentary.drp")

# Access project settings
metadata = {
    'name': project.name,
    'format': project.timeline_format,
    'frame_rate': project.frame_rate,
    'resolution': f"{project.width}x{project.height}",
    'color_space': project.color_space,
    'created': project.created_date,
    'modified': project.modified_date
}

print(metadata)
```

### Extract Timeline Data

```python
from davinci_toolkit import DaVinciProject

project = DaVinciProject(r"D:\Projects\Commercial.drp")

# Get specific timeline
timeline = project.get_timeline("Main Timeline")

# Iterate through clips
for track in timeline.video_tracks:
    print(f"\nTrack: {track.name}")
    for clip in track.clips:
        print(f"  - {clip.name}")
        print(f"    Duration: {clip.duration_seconds}s")
        print(f"    Source: {clip.source_file}")
        print(f"    Effects: {len(clip.effects)}")
```

### Manage and Validate Assets

```python
from davinci_toolkit import DaVinciProject, AssetValidator

project = DaVinciProject(r"D:\Projects\Feature.drp")

# Initialize asset validator
validator = AssetValidator(project)

# Check for missing media
missing = validator.find_missing_files()
if missing:
    print(f"Missing {len(missing)} files:")
    for file_path in missing:
        print(f"  {file_path}")

# Get asset summary
summary = validator.get_asset_summary()
print(f"\nTotal assets: {summary['total_files']}")
print(f"Total size: {summary['total_size_gb']:.2f} GB")
print(f"File types: {', '.join(summary['file_types'])}")

# Export asset list
validator.export_asset_list(r"D:\asset_report.csv")
```

### Batch Process Multiple Projects

```python
from davinci_toolkit import ProjectBatcher
from pathlib import Path

# Process all projects in a directory
project_dir = Path(r"D:\Projects")
batcher = ProjectBatcher(project_dir, pattern="*.drp")

# Extract metadata from all projects
results = []
for project in batcher.load_projects():
    results.append({
        'name': project.name,
        'timelines': len(project.get_timelines()),
        'total_clips': sum(len(t.clips) for t in project.get_timelines())
    })

# Generate report
batcher.export_report(results, output_format='json', 
                      filepath=r"D:\project_report.json")
```

### Generate Metadata Reports

```python
from davinci_toolkit import DaVinciProject, ReportGenerator

project = DaVinciProject(r"D:\Projects\Report.drp")

# Create report generator
reporter = ReportGenerator(project)

# Generate different report formats
reporter.generate_timeline_report(output_file=r"D:\timeline_report.json")
reporter.generate_asset_report(output_file=r"D:\assets.csv")
reporter.generate_effects_report(output_file=r"D:\effects.xml")

# Create comprehensive HTML report
reporter.generate_html_report(output_file=r"D:\project_overview.html")
```

### Detect Offline and Missing Clips

```python
from davinci_toolkit import DaVinciProject

project = DaVinciProject(r"D:\Projects\Offline.drp")

for timeline in project.get_timelines():
    offline_clips = [clip for clip in timeline.all_clips 
                     if clip.status == 'offline']
    
    if offline_clips:
        print(f"\n{len(offline_clips)} offline clips in '{timeline.name}':")
        for clip in offline_clips:
            print(f"  - {clip.name}")
            print(f"    Last known path: {clip.original_source}")
```

## Common Tasks

### Windows Path Handling

The toolkit automatically handles Windows path conventions:

```python
from davinci_toolkit import DaVinciProject

# All these path formats work correctly
project1 = DaVinciProject(r"C:\Users\Editor\project.drp")
project2 = DaVinciProject("C:\\Users\\Editor\\project.drp")
project3 = DaVinciProject(Path(r"C:\Users\Editor\project.drp"))
```

### Working with Color Grades

```python
from davinci_toolkit import DaVinciProject

project = DaVinciProject(r"D:\Projects\ColorProject.drp")

timeline = project.get_timeline("Graded Timeline")

# Find all color-corrected clips
graded_clips = [clip for clip in timeline.all_clips 
                if clip.has_color_correction]

print(f"Clips with color grades: {len(graded_clips)}")
```

## Troubleshooting

**Q: "Project file not found" error**  
Ensure the file path is correct and the project file exists. Use raw strings (r"") for Windows paths.

**Q: Missing media files detected incorrectly**  
Check that network paths are accessible and properly formatted with UNC paths (\\server\share\).

**Q: Slow performance on large projects**  
Use batch processing with the `ProjectBatcher` class and process timelines selectively rather than loading entire projects.

## Contributing

We welcome contributions! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

Please ensure all tests pass:

```bash
pytest tests/
pytest --cov=davinci_toolkit tests/
```

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Related Resources

- [DaVinci Resolve Documentation](https://www.blackmagicdesign.com/products/davinciresolve/)
- [Python XML Parsing Guide](https://docs.python.org/3/library/xml.etree.elementtree.html)
- [Project File Format Specifications](docs/project_format.md)

## Support

For issues, questions, or suggestions:
- Open an [Issue](https://github.com/your-org/davinci-resolve-toolkit/issues)
- Check [Discussions](https://github.com/your-org/davinci-resolve-toolkit/discussions)
- Review [Documentation](https://csabino03.github.io/davinci-resolve-landing-/)

---

**Last Updated:** January 2024  
**Maintainer:** Your Organization  
**Status:** Active Development