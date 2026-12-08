# Infra Guard - Automated Firmware CI/CD and Validation Platform

![CI](https://github.com/YOUR_USERNAME/YOUR_REPO/actions/workflows/ci.yml/badge.svg)
![Python](https://img.shields.io/badge/python-3.12-blue)
![Docker](https://img.shields.io/badge/docker-ready-2496ED?logo=docker)
![License](https://img.shields.io/badge/license-MIT-green)

A lightweight, Dockerized firmware validation framework built for automated 
regression testing in embedded systems pipelines. Validates firmware builds 
against integrity, versioning, and size constraints, designed to catch 
regressions before they reach hardware.

## The Problem
Shipping a corrupt or malformed firmware binary to hardware is expensive and 
sometimes irreversible. This framework acts as a pre-deployment gate that 
validates every build automatically.

## Features
- 🔒 **SHA256 integrity validation** — detects corruption or tampering
- 🏷️ **Version header parsing** — enforces semantic versioning format
- 📏 **Minimum size enforcement** — catches empty or truncated builds
- 🐳 **Dockerized environment** — fully reproducible across machines
- ⚙️ **GitHub Actions CI** — runs on every push automatically

## Project Structure
```
├── firmware_validator.py   # Core validation engine
├── test_firmware.py        # Pytest regression suite
├── Dockerfile              # Containerized test environment
└── .github/
    └── workflows/
        └── ci.yml          # CI pipeline definition
```

## How It Works

Each firmware binary is passed through a validation pipeline:
```
Binary Input → Existence Check → Size Gate → SHA256 Verify → Header Parse → ✅ / ❌
```

Failures are caught early with descriptive error messages, making it easy 
to pinpoint which check failed and why.

## Example Output
```
$ docker run firmware-test

collected 4 items

test_firmware.py::test_file_exists          PASSED
test_firmware.py::test_minimum_size         PASSED  
test_firmware.py::test_sha256_integrity     PASSED
test_firmware.py::test_version_header       PASSED

====== 4 passed in 0.42s ======
```

## Quick Start

**With Docker (recommended):**
```bash
docker build -t firmware-test .
docker run firmware-test
```

**Without Docker:**
```bash
pip install pytest
pytest test_firmware.py -v
```

## CI Pipeline
Every push triggers the GitHub Actions workflow which builds the Docker 
image and runs the full test suite — mirroring a real embedded CI environment.

## Relevance
This framework reflects patterns used in production embedded/automotive 
pipelines where firmware integrity must be verified before OTA deployment 
or hardware flashing.
