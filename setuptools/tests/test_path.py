from pathlib import Path

import pytest

from setuptools._path import ensure_directory


@pytest.mark.parametrize("path", ["plainfile.txt", Path("plainfile.txt")])
def test_ensure_directory_with_bare_filename(path, tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    ensure_directory(path)

    assert not list(tmp_path.iterdir())


def test_ensure_directory_creates_parent_for_nested_path(tmp_path):
    path = tmp_path / "nested" / "file.txt"

    ensure_directory(path)

    assert path.parent.is_dir()
