import os
import hashlib
from firmware_validator import validate_firmware, calculate_sha256


def create_test_firmware(filename, version="1.0.0", content="firmwaredata"):
    with open(filename, "w") as f:
        f.write(f"VERSION:{version}\n")
        f.write(content)


def test_valid_firmware():
    filename = "valid.bin"
    create_test_firmware(filename)
    expected_hash = calculate_sha256(filename)

    assert validate_firmware(filename, expected_hash=expected_hash)

    os.remove(filename)


def test_invalid_hash():
    filename = "invalid_hash.bin"
    create_test_firmware(filename)

    wrong_hash = "12345"
    assert not validate_firmware(filename, expected_hash=wrong_hash)

    os.remove(filename)


def test_missing_file():
    assert not validate_firmware("nonexistent.bin")


def test_small_file():
    filename = "small.bin"
    with open(filename, "w") as f:
        f.write("tiny")

    assert not validate_firmware(filename)

    os.remove(filename)