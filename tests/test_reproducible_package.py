# -*- coding: utf-8 -*-
"""test_reproducible_package.py - checksum helpers used by the release package.

Author : Cwywwy
Purpose: verify that the package checksum list is self-consistent and that a
         tampered file is reported instead of being accepted.
Module: tests

Revision history
  2026-12-16  Initial version.
"""

from __future__ import annotations

from pathlib import Path

from scripts.package_reproducible import sha256_file
from scripts.verify_package import verify


def _write_sums(root: Path, names: list[str]) -> Path:
    lines = [f"{sha256_file(root / name)}  {name}" for name in names]
    path = root / "SHA256SUMS.txt"
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path


def test_verify_accepts_matching_checksums(tmp_path):
    (tmp_path / "a.txt").write_text("alpha\n", encoding="utf-8")
    (tmp_path / "b.txt").write_text("bravo\n", encoding="utf-8")
    _write_sums(tmp_path, ["a.txt", "b.txt"])

    result = verify(tmp_path)

    assert result["checked"] == ["a.txt", "b.txt"]
    assert result["missing"] == []
    assert result["mismatched"] == []
    assert result["unsafe"] == []


def test_verify_reports_tampering_and_missing_files(tmp_path):
    (tmp_path / "a.txt").write_text("alpha\n", encoding="utf-8")
    (tmp_path / "b.txt").write_text("bravo\n", encoding="utf-8")
    _write_sums(tmp_path, ["a.txt", "b.txt"])
    (tmp_path / "a.txt").write_text("changed\n", encoding="utf-8")
    (tmp_path / "b.txt").unlink()

    result = verify(tmp_path)

    assert result["checked"] == []
    assert result["mismatched"] == ["a.txt"]
    assert result["missing"] == ["b.txt"]
