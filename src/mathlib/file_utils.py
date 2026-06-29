"""File operation utilities."""

import csv
import json
import os


def read_text(filepath):
    """Read and return the entire contents of a text file."""
    with open(filepath, "r", encoding="utf-8") as f:
        return f.read()


def write_text(filepath, content):
    """Write content to a text file, creating directories if needed."""
    os.makedirs(os.path.dirname(filepath) or ".", exist_ok=True)
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)


def append_text(filepath, content):
    """Append content to a text file."""
    with open(filepath, "a", encoding="utf-8") as f:
        f.write(content)


def read_json(filepath):
    """Read and parse a JSON file."""
    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)


def write_json(filepath, data, indent=2):
    """Write data to a JSON file."""
    os.makedirs(os.path.dirname(filepath) or ".", exist_ok=True)
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=indent)


def read_csv(filepath):
    """Read a CSV file and return a list of dictionaries."""
    with open(filepath, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        return list(reader)


def write_csv(filepath, data, fieldnames=None):
    """Write a list of dictionaries to a CSV file."""
    if not data:
        return
    if fieldnames is None:
        fieldnames = list(data[0].keys())
    os.makedirs(os.path.dirname(filepath) or ".", exist_ok=True)
    with open(filepath, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)


def file_exists(filepath):
    """Return True if the file exists."""
    return os.path.isfile(filepath)


def file_size(filepath):
    """Return the file size in bytes. Raises FileNotFoundError if missing."""
    if not os.path.isfile(filepath):
        raise FileNotFoundError(f"File not found: {filepath}")
    return os.path.getsize(filepath)


def list_files(directory, extension=None):
    """List files in a directory, optionally filtering by extension."""
    if not os.path.isdir(directory):
        raise NotADirectoryError(f"Not a directory: {directory}")
    files = []
    for entry in os.listdir(directory):
        full_path = os.path.join(directory, entry)
        if os.path.isfile(full_path):
            if extension is None or entry.endswith(extension):
                files.append(entry)
    return sorted(files)


def ensure_directory(path):
    """Create the directory (and parents) if it doesn't exist."""
    os.makedirs(path, exist_ok=True)
