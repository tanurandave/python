"""
File Organizer: moves files in a directory into subfolders by extension.

Usage:
    python file_organizer.py --path "C:\path\to\folder"
"""
import argparse
import shutil
from pathlib import Path

EXT_MAP = {
    'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff'],
    'Documents': ['.pdf', '.doc', '.docx', '.txt', '.xls', '.xlsx', '.ppt', '.pptx'],
    'Archives': ['.zip', '.tar', '.gz', '.rar', '.7z'],
    'Audio': ['.mp3', '.wav', '.flac', '.aac'],
    'Video': ['.mp4', '.mkv', '.avi', '.mov'],
}


def categorize(file_path: Path):
    ext = file_path.suffix.lower()
    for folder, exts in EXT_MAP.items():
        if ext in exts:
            return folder
    return 'Others'


def organize(target_path: Path, dry_run=False):
    if not target_path.exists():
        raise FileNotFoundError(target_path)
    moved = []
    for p in target_path.iterdir():
        if p.is_file():
            folder = categorize(p)
            dest = target_path / folder
            dest.mkdir(exist_ok=True)
            new_path = dest / p.name
            if not dry_run:
                shutil.move(str(p), str(new_path))
            moved.append((str(p), str(new_path)))
    return moved


def main():
    parser = argparse.ArgumentParser(description='Organize files in a folder by type')
    parser.add_argument('--path', default='.', help='Target folder (default current)')
    parser.add_argument('--dry-run', action='store_true', help='Show what would be moved without moving')
    args = parser.parse_args()
    moved = organize(Path(args.path), dry_run=args.dry_run)
    if not moved:
        print('No files to move.')
        return
    for src, dst in moved:
        print(f'{src} -> {dst}')


if __name__ == '__main__':
    main()
