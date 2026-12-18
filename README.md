# Harbor Log Analyzer

Containerized Apache-style access log analyzer and automated verification suite built with Python, Shell, and Docker.

## Overview

Parses raw HTTP access logs (`/app/access.log`) inside an isolated Docker container and generates a structured JSON summary report (`/app/report.json`) containing:

* **`total_requests`**: Total number of requests recorded in the log.
* **`unique_ips`**: Count of distinct client IP addresses.
* **`top_path`**: Most frequently requested URL path.

## Project Structure

```text
├── environment/
│   ├── Dockerfile       # Python 3.11 container image with pytest & access log
│   └── access.log       # Sample Apache-style HTTP access log
├── solution/
│   ├── solve.py         # Log parser & JSON report generator
│   └── solve.sh         # Runner script for solution execution
├── tests/
│   ├── test.sh          # Verifier entrypoint script
│   └── test_outputs.py  # Automated pytest assertions for report.json
├── instruction.md       # Report specification & expected output format
└── task.toml            # Environment & runtime configuration
```

## Tech Stack

* **Language:** Python 3.11, Shell (Bash)
* **Testing:** pytest, pytest-json-ctrf
* **Containerization:** Docker

## Running Locally

### 1. Build the Docker Image

```bash
docker build -t harbor-log-analyzer ./environment
```

### 2. Run the Analyzer

```bash
docker run --rm \
  -v "$(pwd)/solution:/solution" \
  harbor-log-analyzer \
  bash /solution/solve.sh
```

### 3. Run the Verification Tests

```bash
docker run --rm \
  -v "$(pwd)/solution:/solution" \
  -v "$(pwd)/tests:/tests" \
  harbor-log-analyzer \
  bash -c "bash /solution/solve.sh && pytest -v /tests/test_outputs.py"
```
