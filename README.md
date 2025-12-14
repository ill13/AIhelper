# AIhelper

Created: 2025-12-13

## Setup

This project uses VSCode Dev Containers for isolated development.

1. Open in VSCode: `code .`
2. Click "Reopen in Container" when prompted
3. Wait for container build (first time: ~3-4 min)

## Stack

- Python 3.11 (slim) with uv
- Selenium (Chromium + Firefox drivers)
- BeautifulSoup4 + lxml for HTML parsing
- Pre-installed: pypdf, Pillow, numpy, matplotlib, ImageMagick, ffmpeg
- Database tools: PostgreSQL client, SQLite3
- Build tools: gcc, g++, cmake, pkg-config

## Testing

Run example test:
```bash
python test_example.py
```

## Development

The container includes:
- Chromium + Firefox with Selenium drivers
- BeautifulSoup4 for HTML parsing
- Common Python data science libraries
- Image/video processing tools (ImageMagick, ffmpeg)
- Database clients (psql, sqlite3)
- Build essentials for compiling C extensions

## Rebuilding Container

If you update .devcontainer/Dockerfile:
- Cmd+Shift+P → "Dev Containers: Rebuild Container"

## File Access from Windows

Access project files from Windows Explorer:
```
\\wsl$\Debian\home\ill13\github\AIhelper
```
