# -*- coding: utf-8 -*-
"""package_reproducible.py - build the reproducible code package and checksums.

Author : Cwywwy
Module : release tooling (scripts/, not imported by the analysis pipeline)
Purpose: assemble code, tests, derived analysis inputs, dictionaries, reference
         outputs and the bilingual tutorial into one ZIP that a beginner can
         unpack and verify. Presentation/defence materials, raw CSMAR exports
         and CNINFO PDFs are deliberately excluded; the tutorial explains where
         to obtain the licensed inputs.

Revision history
  2026-12-16  Initial version: staging tree, manifest, SHA-256 list and ZIP.
  2026-12-17  Remove slides, speech deliverables and tutorial exports from package.
"""

from __future__ import annotations

import argparse
import hashlib
import platform
import shutil
import subprocess
import sys
import zipfile
from datetime import date, datetime
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

PACKAGE_NAME = "Group12A2_Reproducible_Code_Package"
STAGING_ROOT = PROJECT_ROOT / "tmp" / "reproducible_package"

SKIP_DIRS = {"__pycache__", ".pytest_cache", ".mypy_cache", ".ipynb_checkpoints"}
SKIP_NAMES = {".DS_Store", "Thumbs.db", "desktop.ini"}
SKIP_SUFFIXES = {".pyc", ".pyo"}

SOURCE_DIRS = {
    "src": "src",
    "scripts": "scripts",
    "tests": "tests",
    "docs": "docs",
    "data/external": "data/external",
    "data/processed": "data/processed",
    "data/archive_v0.1": "data/archive_v0.1",
    "outputs/tables": "outputs/tables",
    "outputs/figures": "outputs/figures",
    "outputs/reports": "outputs/reports",
    "outputs/branches": "outputs/branches",
    "outputs/archive_v0.1": "outputs/archive_v0.1",
    "outputs/manuscript": "outputs/manuscript",
}

SOURCE_FILES = {
    "README.md": "README.md",
    "GUIDE.md": "GUIDE.md",
    "CHANGELOG.md": "CHANGELOG.md",
    "requirements.txt": "requirements.txt",
    "pytest.ini": "pytest.ini",
    ".gitignore": ".gitignore",
    "outputs/Group12A2_Results_Summary.xlsx": "outputs/Group12A2_Results_Summary.xlsx",
    "outputs/Group12A2_Results_Summary_EN.xlsx": "outputs/Group12A2_Results_Summary_EN.xlsx",
}

RAW_READMES = {
    "data/raw/README.md": "data/raw/README.md",
    "data/raw/csmar/README.md": "data/raw/csmar/README.md",
    "data/raw/csmar_events/README.md": "data/raw/csmar_events/README.md",
    "data/raw/cninfo/README.md": "data/raw/cninfo/README.md",
}


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest().upper()


def _skip(path: Path) -> bool:
    return (
        any(part in SKIP_DIRS for part in path.parts)
        or path.name in SKIP_NAMES
        or path.suffix in SKIP_SUFFIXES
    )


def _copy_file(source: Path, target: Path) -> None:
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source, target)


def _copy_tree(source: Path, target: Path) -> int:
    count = 0
    for item in sorted(source.rglob("*")):
        if not item.is_file() or _skip(item.relative_to(source)):
            continue
        _copy_file(item, target / item.relative_to(source))
        count += 1
    return count


def _copy_raw_readmes(target_root: Path) -> int:
    count = 0
    for source_relative, target_relative in RAW_READMES.items():
        source = PROJECT_ROOT / source_relative
        if not source.exists():
            raise FileNotFoundError(f"raw-data README missing: {source}")
        _copy_file(source, target_root / target_relative)
        count += 1
    return count


def _git_commit() -> str:
    try:
        completed = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=PROJECT_ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
    except OSError:
        return "unknown"
    return completed.stdout.strip() or "unknown"


def _write_environment(path: Path) -> None:
    lines = [
        "Group 12A2 reproducible code package - environment snapshot",
        f"generated       : {datetime.now():%Y-%m-%d %H:%M:%S}",
        f"python          : {sys.version.split()[0]}",
        f"platform        : {platform.platform()}",
        f"machine         : {platform.machine()}",
        "",
        "The tested environment is Python 3.12.14 on Windows 11 (x64).",
        "Pinned third-party versions are in requirements.txt.",
        "No GPU and no PyTorch are required; the autoencoder uses scikit-learn.",
        "",
    ]
    for module in ("pandas", "numpy", "scikit-learn", "shap", "matplotlib", "jieba", "pypdf"):
        try:
            from importlib.metadata import version

            lines.append(f"{module:<16}: {version(module)}")
        except Exception:  # noqa: BLE001 - optional diagnostic only
            lines.append(f"{module:<16}: (not installed in the builder environment)")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def _write_start_here(path: Path) -> None:
    lines = [
        "Group 12A2 - Reproducible Code Package",
        "========================================",
        "",
        "Start with docs/reproduction_tutorial_en_zh.md.",
        "The tutorial is written in English first and then in Chinese in the same file.",
        "",
        "Fast route (no CSMAR login needed):",
        "  Windows PowerShell:",
        "    py -3.12 -m venv .venv",
        "    .\\.venv\\Scripts\\Activate.ps1",
        "    python -m pip install -r requirements.txt",
        "    python scripts\\verify_package.py",
        "    python -m pytest -q",
        "    python scripts\\run_07_experiment.py",
        "",
        "Raw CSMAR exports and CNINFO annual-report PDFs are NOT included.",
        "Section 3 of the tutorial explains where to obtain them and where to put them.",
        "",
        "Check integrity: python scripts\\verify_package.py",
    ]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def _write_manifest_and_sums(root: Path) -> tuple[int, int]:
    files = sorted(
        item for item in root.rglob("*") if item.is_file() and item.name not in {"MANIFEST.txt", "SHA256SUMS.txt"}
    )
    rows = []
    total = 0
    for item in files:
        size = item.stat().st_size
        total += size
        rows.append((item.relative_to(root).as_posix(), size, sha256_file(item)))
    header = [
        "Group 12A2 Reproducible Code Package",
        f"Built            : {datetime.now():%Y-%m-%d %H:%M:%S}",
        f"Source commit    : {_git_commit()}",
        f"Files            : {len(rows)}",
        f"Uncompressed size: {total / 1024 / 1024:.1f} MB",
        "",
        "Raw CSMAR exports and CNINFO annual-report PDFs are deliberately NOT included.",
        "See docs/reproduction_tutorial_en_zh.md for how to obtain them.",
        "",
        f"{'PATH':<72} {'BYTES':>12}  SHA-256",
        "-" * 150,
    ]
    lines = header + [f"{path:<72} {size:>12}  {digest}" for path, size, digest in rows]
    (root / "MANIFEST.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")

    sums_files = sorted(
        item for item in root.rglob("*") if item.is_file() and item.name != "SHA256SUMS.txt"
    )
    checksums = [f"{sha256_file(item)}  {item.relative_to(root).as_posix()}" for item in sums_files]
    (root / "SHA256SUMS.txt").write_text("\n".join(checksums) + "\n", encoding="utf-8")
    return len(sums_files), total


def _zip_tree(root: Path, archive: Path) -> None:
    archive.parent.mkdir(parents=True, exist_ok=True)
    if archive.exists():
        archive.unlink()
    with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as bundle:
        for item in sorted(root.rglob("*")):
            if item.is_file():
                bundle.write(item, f"{root.name}/{item.relative_to(root).as_posix()}")


def build_package(day: str | None = None, make_zip: bool = True) -> Path:
    """Assemble the package; return the ZIP path (or staging root when make_zip=False)."""
    day = day or date.today().isoformat()
    staging = STAGING_ROOT / PACKAGE_NAME
    if staging.exists():
        shutil.rmtree(staging)
    staging.mkdir(parents=True)

    copied = 0
    for source_relative, target_relative in SOURCE_DIRS.items():
        source = PROJECT_ROOT / source_relative
        if not source.exists():
            raise FileNotFoundError(f"missing source directory: {source}")
        copied += _copy_tree(source, staging / target_relative)
    for source_relative, target_relative in SOURCE_FILES.items():
        source = PROJECT_ROOT / source_relative
        if not source.exists():
            raise FileNotFoundError(f"missing source file: {source}")
        _copy_file(source, staging / target_relative)
        copied += 1
    copied += _copy_raw_readmes(staging)

    _write_environment(staging / "environment.txt")
    _write_start_here(staging / "START_HERE.txt")
    (staging / "SOURCE_COMMIT.txt").write_text(_git_commit() + "\n", encoding="utf-8")

    checksum_count, total = _write_manifest_and_sums(staging)
    print(f"[package] staged {copied} source files plus manifest; {checksum_count} files in SHA256SUMS.txt")
    print(f"[package] uncompressed size: {total / 1024 / 1024:.1f} MB")

    if not make_zip:
        return staging
    archive = PROJECT_ROOT / f"{PACKAGE_NAME}_{day}.zip"
    _zip_tree(staging, archive)
    print(f"[package] archive: {archive} ({archive.stat().st_size / 1024 / 1024:.1f} MB)")
    return archive


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--date", default=date.today().isoformat(), help="archive date suffix (YYYY-MM-DD)")
    parser.add_argument("--no-zip", action="store_true", help="only build the staging directory")
    args = parser.parse_args()
    try:
        result = build_package(day=args.date, make_zip=not args.no_zip)
    except FileNotFoundError as exc:
        print(f"[package] {exc}")
        return 2
    print(f"[package] done: {result}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
