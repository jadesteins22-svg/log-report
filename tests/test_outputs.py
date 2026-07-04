import json
from pathlib import Path

REPORT = Path("/app/report.json")

def test_report_exists():
    """Success criterion 1: The agent writes /app/report.json."""
    assert REPORT.exists(), "no report.json found"

def test_report_schema():
    """Success criterion 2: /app/report.json is valid JSON with exactly the required keys."""
    data = json.loads(REPORT.read_text())
    assert set(data.keys()) == {"total_requests", "unique_ips", "top_path"}

def test_report_values():
    """Success criterion 3: /app/report.json contains the correct access-log summary values."""
    data = json.loads(REPORT.read_text())
    assert data["total_requests"] == 6
    assert data["unique_ips"] == 3
    assert data["top_path"] == "/index.html"
