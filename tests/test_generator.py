"""Tests for Commit Generator"""

from smartcommit.generator import CommitGenerator


def test_generator():
    gen = CommitGenerator()
    msg = gen.generate("diff --git a/file.py b/file.py")
    assert "feat:" in msg
