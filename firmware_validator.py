import os
import hashlib


def calculate_sha256(filename):
    sha256 = hashlib.sha256()
    with open(filename, "rb") as f:
        while chunk := f.read(4096):
            sha256.update(chunk)
    return sha256.hexdigest()


def extract_version(filename):
    with open(filename, "r") as f:
        first_line = f.readline().strip()
        if first_line.startswith("VERSION:"):
            return first_line.split(":")[1]
    return None


def validate_firmware(filename, expected_hash=None, min_size=10):
    if not os.path.exists(filename):
        return False

    if os.path.getsize(filename) < min_size:
        return False

    if expected_hash:
        actual_hash = calculate_sha256(filename)
        if actual_hash != expected_hash:
            return False

    version = extract_version(filename)
    if version is None:
        return False

    return True