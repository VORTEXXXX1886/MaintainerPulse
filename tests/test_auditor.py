"""Tests for the auditor."""

from pathlib import Path
import tempfile
import pytest

from maintainer_pulse.auditor import RepoAuditor


def test_auditor_detects_missing_files():
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp)
        auditor = RepoAuditor(path)
        result = auditor.run()
        assert result["score"] < 5
        assert result["total"] >= 7


def test_auditor_scores_well_prepared_repo():
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp)
        (path / "LICENSE").write_text("MIT")
        (path / "README.md").write_text("# Project\n" + "This is a substantial README with enough content to pass the size check. " * 5)
        (path / "CONTRIBUTING.md").write_text("# Contributing")
        (path / "CODE_OF_CONDUCT.md").write_text("# Code of Conduct")
        (path / ".gitignore").write_text("__pycache__/")
        (path / "pyproject.toml").write_text("[project]\nname = 'test'")
        (path / "tests").mkdir()
        (path / ".github" / "workflows").mkdir(parents=True)
        (path / ".github" / "workflows" / "ci.yml").write_text("name: CI")

        auditor = RepoAuditor(path)
        result = auditor.run()
        assert result["score"] >= 8
        assert result["passed"] >= 7
