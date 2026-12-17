#!/usr/bin/env python3
"""Sprint 1 gates. Run: python3 tests/test_sprint1.py"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
KIT = ("box", "chair", "table", "ball", "ramp")


def _read(rel: str) -> str:
    p = ROOT / rel
    assert p.is_file(), f"missing {rel}"
    return p.read_text(encoding="utf-8").lower()


def test_closed_kit_in_mvp() -> None:
    mvp = _read("docs/mvp.md")
    for name in KIT:
        assert name in mvp, f"mvp.md missing kit class {name}"
    assert "closed" in mvp


def test_not_shipping_anything_as_mvp() -> None:
    mvp = _read("docs/mvp.md")
    assert "not in mvp" in mvp or "out of mvp" in mvp


def test_humans_and_readme_ban_model_ideas() -> None:
    blob = _read("README.md") + _read("docs/humans.md") + _read("AGENTS.md")
    assert "does not invent" in blob or "do not invent" in blob
    assert "kanban" in blob
    assert "want" in blob


def test_want_evidence_exists() -> None:
    text = _read("docs/want-evidence.md")
    assert "unproven" in text or "w1" in text


def test_constitution_present() -> None:
    for rel in ("CONSTITUTION.md", "docs/humans.md", "AGENTS.md", "docs/kanban.md"):
        assert (ROOT / rel).is_file(), rel


def test_gitignore_covers_promo_secrets() -> None:
    gi = _read(".gitignore")
    assert "fill-me-promotion.env" in gi
    assert "original.md" in gi
    assert ".env" in gi


def test_promo_fill_file_not_tracked_if_git() -> None:
    git_dir = ROOT / ".git"
    if not git_dir.exists():
        return
    out = subprocess.check_output(
        ["git", "-C", str(ROOT), "ls-files"],
        text=True,
    )
    tracked = {line.strip() for line in out.splitlines()}
    banned = {
        "FILL-ME-PROMOTION.env",
        "secrets/PROMOTION.tokens.env",
        "ORIGINAL.md",
    }
    assert tracked.isdisjoint(banned), f"secret file tracked: {tracked & banned}"


def main() -> int:
    tests = [
        test_closed_kit_in_mvp,
        test_not_shipping_anything_as_mvp,
        test_humans_and_readme_ban_model_ideas,
        test_want_evidence_exists,
        test_constitution_present,
        test_gitignore_covers_promo_secrets,
        test_promo_fill_file_not_tracked_if_git,
    ]
    failed = 0
    for fn in tests:
        try:
            fn()
            print(f"PASS {fn.__name__}")
        except Exception as e:
            failed += 1
            print(f"FAIL {fn.__name__}: {e}")
    print(f"{len(tests) - failed}/{len(tests)} passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
