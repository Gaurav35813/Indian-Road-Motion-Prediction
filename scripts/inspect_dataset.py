"""Read-only inventory of a dataset directory.

This script does not rename, move, delete, decode, or modify dataset files.
"""
from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path
from typing import Any

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}
VIDEO_EXTENSIONS = {".mp4", ".avi", ".mov", ".mkv"}
ANNOTATION_EXTENSIONS = {".json", ".xml", ".txt", ".csv", ".yaml", ".yml"}


def inventory(root: Path, top_dirs: int = 30) -> dict[str, Any]:
    root = root.expanduser().resolve()
    if not root.exists():
        raise FileNotFoundError(f"Dataset directory does not exist: {root}")
    if not root.is_dir():
        raise NotADirectoryError(f"Expected a directory: {root}")

    extensions: Counter[str] = Counter()
    directory_counts: Counter[str] = Counter()
    examples: dict[str, list[str]] = {}
    total_files = 0
    total_bytes = 0
    image_count = video_count = annotation_count = 0

    for path in root.rglob("*"):
        if not path.is_file():
            continue
        total_files += 1
        try:
            size = path.stat().st_size
        except OSError:
            size = 0
        total_bytes += size
        ext = path.suffix.lower() or "[no extension]"
        extensions[ext] += 1
        directory_counts[str(path.parent.relative_to(root))] += 1

        if ext in IMAGE_EXTENSIONS:
            image_count += 1
        if ext in VIDEO_EXTENSIONS:
            video_count += 1
        if ext in ANNOTATION_EXTENSIONS:
            annotation_count += 1

        if len(examples.setdefault(ext, [])) < 5:
            examples[ext].append(str(path.relative_to(root)))

    likely_sequences = [
        {"directory": directory, "files": count}
        for directory, count in directory_counts.most_common(top_dirs)
    ]

    return {
        "root": str(root),
        "total_files": total_files,
        "total_size_bytes": total_bytes,
        "image_files": image_count,
        "video_files": video_count,
        "possible_annotation_files": annotation_count,
        "extension_counts": dict(extensions.most_common()),
        "largest_file_directories": likely_sequences,
        "example_files_by_extension": examples,
        "notes": [
            "Directory counts are descriptive only; they do not prove temporal sequence boundaries.",
            "Annotation extensions are candidates only; inspect schemas before parsing.",
            "No persistent object identity or trajectory supervision is inferred by this script.",
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Inventory an extracted dataset directory.")
    parser.add_argument("--root", required=True, type=Path, help="Root directory to inspect.")
    parser.add_argument("--output", type=Path, default=None, help="Optional JSON output path.")
    parser.add_argument("--top-dirs", type=int, default=30)
    args = parser.parse_args()

    report = inventory(args.root, top_dirs=max(1, args.top_dirs))
    rendered = json.dumps(report, indent=2)
    print(rendered)

    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered + "\n", encoding="utf-8")
        print(f"\nInventory written to: {args.output.resolve()}")


if __name__ == "__main__":
    main()
