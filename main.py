#!/usr/bin/env python3
"""Fern's One-Line Review of Her Owner.

make.fun entry for competition
u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277.

The program reads its own repository, measures it honestly, and prints
exactly one line: the review a houseplant would write about its owner.
Every number in the line is computed from the repository itself (Python
files, lines, comments, functions, TODOs), so the same repository always
produces the same line. The review is original work, written for this entry.
Writes the one-liner to /output/entry.txt and prints it.
"""

import os
from pathlib import Path


def measure(root: Path) -> dict:
    """Count the repo's Python files, lines, comments, functions, TODOs."""
    py_files = sorted(
        p for p in root.rglob("*.py")
        if ".git" not in p.parts
    )
    total_lines = 0
    comment_lines = 0
    functions = 0
    todos = 0
    for path in py_files:
        text = path.read_text(encoding="utf-8", errors="ignore")
        lines = text.splitlines()
        total_lines += len(lines)
        comment_lines += sum(
            1 for line in lines if line.strip().startswith("#")
        )
        functions += sum(
            1 for line in lines if line.startswith("def ")
            or line.startswith("    def ")
        )
        # Only real TODO comments count, not code that mentions the word.
        todos += sum(
            1 for line in lines if line.strip().startswith("# TODO")
        )
    return {
        "files": len(py_files),
        "lines": total_lines,
        "comments": comment_lines,
        "functions": functions,
        "todos": todos,
    }


def review(stats: dict) -> str:
    """Build the plant's one-line review from the repo's real numbers."""
    # Every TODO costs the owner a star: neglect is measurable.
    rating = max(1, 5 - stats["todos"])
    stars = "★" * rating + "☆" * (5 - rating)
    files = stats["files"]
    file_word = "file" if files == 1 else "files"
    core = (
        f"{stars} ({rating}/5) — \"He waters me whenever his calendar "
        f"remembers, says sorry in {stats['comments']} comments, and after "
        f"{stats['lines']} lines, {stats['functions']} functions and "
        f"{stats['todos']} TODOs across {files} {file_word} still calls my "
        f"drooping leaf 'character development'.\""
    )
    words = len(core.split())
    return (
        f"{core} — {words} words, {len(core)} characters of neglect, "
        f"signed Fern."
    )


def main() -> None:
    root = Path(__file__).resolve().parent
    line = review(measure(root))
    # TODO: teach the owner the difference between "watering" and "drowning".
    # TODO: file a formal complaint about the radiator.
    print(line)
    os.makedirs("/output", exist_ok=True)
    Path("/output/entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
