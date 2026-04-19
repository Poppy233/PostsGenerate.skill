#!/usr/bin/env python3
"""Package the posts-generate skill directory as a .skill archive."""

from __future__ import annotations

import sys
import zipfile
from pathlib import Path


def main() -> int:
    repo_root = Path(__file__).resolve().parent.parent
    skill_dir = repo_root / "posts-generate"
    output_dir = repo_root / "dist"
    archive_path = output_dir / "posts-generate.skill"

    if not skill_dir.is_dir():
        print(f"[ERROR] Skill directory not found: {skill_dir}")
        return 1

    output_dir.mkdir(parents=True, exist_ok=True)

    if archive_path.exists():
        archive_path.unlink()

    with zipfile.ZipFile(archive_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for path in sorted(skill_dir.rglob("*")):
            if path.is_dir():
                continue
            arcname = path.relative_to(repo_root).as_posix()
            zf.write(path, arcname=arcname)

    print(f"[OK] Created {archive_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
