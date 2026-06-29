"""Comprehensive tests for the file_utils module."""

import json
import os

import pytest

from src.mathlib.file_utils import (
    append_text,
    ensure_directory,
    file_exists,
    file_size,
    list_files,
    read_csv,
    read_json,
    read_text,
    write_csv,
    write_json,
    write_text,
)


@pytest.fixture
def tmp_dir(tmp_path):
    """Provide a temporary directory for file tests."""
    return tmp_path


class TestReadWriteText:
    def test_write_and_read(self, tmp_dir):
        path = str(tmp_dir / "test.txt")
        write_text(path, "hello world")
        assert read_text(path) == "hello world"

    def test_overwrite(self, tmp_dir):
        path = str(tmp_dir / "test.txt")
        write_text(path, "first")
        write_text(path, "second")
        assert read_text(path) == "second"

    def test_creates_directories(self, tmp_dir):
        path = str(tmp_dir / "sub" / "dir" / "test.txt")
        write_text(path, "nested")
        assert read_text(path) == "nested"

    def test_read_nonexistent_raises(self, tmp_dir):
        with pytest.raises(FileNotFoundError):
            read_text(str(tmp_dir / "missing.txt"))


class TestAppendText:
    def test_append(self, tmp_dir):
        path = str(tmp_dir / "test.txt")
        write_text(path, "hello")
        append_text(path, " world")
        assert read_text(path) == "hello world"


class TestReadWriteJson:
    def test_write_and_read(self, tmp_dir):
        path = str(tmp_dir / "data.json")
        data = {"key": "value", "number": 42}
        write_json(path, data)
        result = read_json(path)
        assert result == data

    def test_list_data(self, tmp_dir):
        path = str(tmp_dir / "list.json")
        data = [1, 2, 3]
        write_json(path, data)
        assert read_json(path) == data

    def test_creates_directories(self, tmp_dir):
        path = str(tmp_dir / "nested" / "data.json")
        write_json(path, {"a": 1})
        assert read_json(path) == {"a": 1}

    def test_custom_indent(self, tmp_dir):
        path = str(tmp_dir / "pretty.json")
        write_json(path, {"a": 1}, indent=4)
        content = read_text(path)
        assert "    " in content


class TestReadWriteCsv:
    def test_write_and_read(self, tmp_dir):
        path = str(tmp_dir / "data.csv")
        data = [
            {"name": "Alice", "age": "30"},
            {"name": "Bob", "age": "25"},
        ]
        write_csv(path, data)
        result = read_csv(path)
        assert result == data

    def test_custom_fieldnames(self, tmp_dir):
        path = str(tmp_dir / "data.csv")
        data = [{"name": "Alice", "age": "30"}]
        write_csv(path, data, fieldnames=["age", "name"])
        content = read_text(path)
        assert content.startswith("age,name")

    def test_write_empty_data(self, tmp_dir):
        path = str(tmp_dir / "empty.csv")
        write_csv(path, [])
        assert not os.path.exists(path)

    def test_creates_directories(self, tmp_dir):
        path = str(tmp_dir / "sub" / "data.csv")
        data = [{"x": "1"}]
        write_csv(path, data)
        assert read_csv(path) == data


class TestFileExists:
    def test_existing_file(self, tmp_dir):
        path = str(tmp_dir / "exists.txt")
        write_text(path, "content")
        assert file_exists(path) is True

    def test_nonexistent_file(self, tmp_dir):
        assert file_exists(str(tmp_dir / "nope.txt")) is False

    def test_directory_returns_false(self, tmp_dir):
        assert file_exists(str(tmp_dir)) is False


class TestFileSize:
    def test_file_size(self, tmp_dir):
        path = str(tmp_dir / "sized.txt")
        write_text(path, "12345")
        assert file_size(path) == 5

    def test_nonexistent_raises(self, tmp_dir):
        with pytest.raises(FileNotFoundError):
            file_size(str(tmp_dir / "missing.txt"))


class TestListFiles:
    def test_list_all(self, tmp_dir):
        write_text(str(tmp_dir / "a.txt"), "a")
        write_text(str(tmp_dir / "b.py"), "b")
        result = list_files(str(tmp_dir))
        assert "a.txt" in result
        assert "b.py" in result

    def test_filter_extension(self, tmp_dir):
        write_text(str(tmp_dir / "a.txt"), "a")
        write_text(str(tmp_dir / "b.py"), "b")
        result = list_files(str(tmp_dir), extension=".txt")
        assert result == ["a.txt"]

    def test_not_a_directory(self, tmp_dir):
        with pytest.raises(NotADirectoryError):
            list_files(str(tmp_dir / "nonexistent"))

    def test_sorted_output(self, tmp_dir):
        write_text(str(tmp_dir / "c.txt"), "c")
        write_text(str(tmp_dir / "a.txt"), "a")
        write_text(str(tmp_dir / "b.txt"), "b")
        result = list_files(str(tmp_dir), extension=".txt")
        assert result == ["a.txt", "b.txt", "c.txt"]


class TestEnsureDirectory:
    def test_creates_new(self, tmp_dir):
        path = str(tmp_dir / "new_dir" / "sub_dir")
        ensure_directory(path)
        assert os.path.isdir(path)

    def test_existing_no_error(self, tmp_dir):
        path = str(tmp_dir)
        ensure_directory(path)  # should not raise
        assert os.path.isdir(path)
