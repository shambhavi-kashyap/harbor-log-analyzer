import json
from pathlib import Path
import pytest


@pytest.fixture
def report_data():
    """Helper fixture to load the JSON report."""
    report_path = Path("/app/report.json")
    assert report_path.exists(), "report.json was not created"
    with open(report_path, "r") as f:
        return json.load(f)


def test_total_requests(report_data):
    """1. Calculate the total number of requests and save it under the key `total_requests`."""
    assert "total_requests" in report_data, "Key 'total_requests' missing in report.json"
    assert report_data["total_requests"] == 6, f"Expected 6 total requests, got {report_data.get('total_requests')}"


def test_unique_ips(report_data):
    """2. Calculate the total number of unique client IPs and save it under the key `unique_ips`."""
    assert "unique_ips" in report_data, "Key 'unique_ips' missing in report.json"
    assert report_data["unique_ips"] == 3, f"Expected 3 unique IPs, got {report_data.get('unique_ips')}"


def test_top_path(report_data):
    """3. Identify the single most popular requested path and save it under the key `top_path`."""
    assert "top_path" in report_data, "Key 'top_path' missing in report.json"
    assert report_data["top_path"] == "/index.html", f"Expected top_path to be '/index.html', got {report_data.get('top_path')}"