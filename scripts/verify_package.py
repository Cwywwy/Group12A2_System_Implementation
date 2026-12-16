# -*- coding: utf-8 -*-
"""verify_package.py - check a unpacked reproducible-code package against its SHA-256 list.

Author : Cwywwy
Module : release tooling (scripts/, not imported by the analysis pipeline)
Purpose: give a beginner a single command that proves the unpacked package is
         intact. Reads SHA256SUMS.txt from the package root and recomputes every
         listed file, refusing paths that escape the package.

Revision history
  2026-12-16  Initial version.
"""

from __future__ import annotations

import hashlib
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SUMS = PROJECT_ROOT / "SHA256SUMS.txt"


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest().upper()


def verify(root: Path = PROJECT_ROOT, sums_path: Path | None = None) -> dict[str, list[str]]:
    """Return {'checked': [...], 'missing': [...], 'mismatched': [...], 'unsafe': [...]}."""
    root = Path(root).resolve()
    sums_path = Path(sums_path) if sums_path is not None else root / "SHA256SUMS.txt"
    result: dict[str, list[str]] = {
        "checked": [],
        "missing": [],
        "mismatched": [],
        "unsafe": [],
    }
    if not sums_path.exists():
        raise FileNotFoundError(sums_path)

    for raw_line in sums_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line:
            continue
        digest, separator, relative = line.partition("  ")
        if not separator or len(digest) != 64:
            result["mismatched"].append(raw_line)
            continue
        candidate = Path(relative)
        if candidate.is_absolute() or ".." in candidate.parts:
            result["unsafe"].append(relative)
            continue
        target = (root / candidate).resolve()
        if root not in target.parents and target != root:
            result["unsafe"].append(relative)
            continue
        if not target.is_file():
            result["missing"].append(relative)
            continue
        actual = sha256_file(target)
        if actual.upper() != digest.upper():
            result["mismatched"].append(relative)
        else:
            result["checked"].append(relative)
    return result


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    if not DEFAULT_SUMS.exists():
        print("[verify] SHA256SUMS.txt not found; this copy was not built by scripts/package_reproducible.py.")
        return 2
    result = verify(PROJECT_ROOT, DEFAULT_SUMS)
    failed = result["missing"] + result["mismatched"] + result["unsafe"]
    print(f"[verify] checked: {len(result['checked'])} files")
    if failed:
        for label in ("missing", "mismatched", "unsafe"):
            for item in result[label]:
                print(f"[verify] {label}: {item}")
        print(f"[verify] FAILED: {len(failed)} problem(s)")
        return 1
    print("[verify] OK: all listed files match SHA-256SUMS.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
