# Python File Organizer

A clean Python script to sort files into organized folders by file extension with safe conflict handling.

## Features
- Groups files into categories such as images, documents, spreadsheets, archives, and scripts
- Supports `--dry-run` mode to preview changes before moving files
- Prevents overwriting existing files by adding a numeric suffix

## Usage
```bash
python organizer.py --target ./messy_folder --dry-run
python organizer.py --target ./messy_folder
