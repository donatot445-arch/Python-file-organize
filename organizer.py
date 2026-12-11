import argparse
import shutil
from pathlib import Path


EXTENSION_GROUPS = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg"},
    "Documents": {".pdf", ".doc", ".docx", ".txt", ".md", ".rtf"},
    "Spreadsheets": {".csv", ".xlsx", ".xls"},
    "Archives": {".zip", ".rar", ".7z", ".tar", ".gz"},
    "Code_Scripts": {".py", ".js", ".html", ".css", ".json", ".sql"},
}


def get_category(extension: str) -> str:
    """Return the destination folder category for a file extension."""
    ext = extension.lower()
    for category, extensions in EXTENSION_GROUPS.items():
        if ext in extensions:
            return category
    return "Other"


def build_unique_destination(target_dir: Path, filename: str) -> Path:
    """Avoid overwriting existing files by appending a numeric suffix if needed."""
    candidate = target_dir / filename
    if not candidate.exists():
        return candidate

    stem = candidate.stem
    suffix = candidate.suffix
    counter = 1
    while True:
        next_candidate = target_dir / f"{stem}_{counter}{suffix}"
        if not next_candidate.exists():
            return next_candidate
        counter += 1


def organize_folder(target_folder: Path, dry_run: bool = False) -> tuple[int, int]:
    """Organize files inside target_folder into category subfolders."""
    if not target_folder.exists() or not target_folder.is_dir():
        raise NotADirectoryError(f"Folder not found: {target_folder}")

    moved_count = 0
    skipped_count = 0

    for item in target_folder.iterdir():
        if not item.is_file():
            continue
        if item.name.startswith("."):
            skipped_count += 1
            continue

        category = get_category(item.suffix)
        category_dir = target_folder / category
        destination = build_unique_destination(category_dir, item.name)

        if dry_run:
            print(f"[DRY-RUN] {item.name} -> {category}/{destination.name}")
        else:
            category_dir.mkdir(parents=True, exist_ok=True)
            shutil.move(str(item), str(destination))
            print(f"[MOVED] {item.name} -> {category}/{destination.name}")

        moved_count += 1

    return moved_count, skipped_count


def main() -> None:
    parser = argparse.ArgumentParser(description="Organize files in a folder by type.")
    parser.add_argument("--target", required=True, help="Path to the folder to organize")
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview changes without moving any files",
    )
    args = parser.parse_args()

    moved, skipped = organize_folder(Path(args.target), dry_run=args.dry_run)
    print(f"Summary -> Processed files: {moved} | Hidden/skipped: {skipped}")


if __name__ == "__main__":
    main()
