import json


def test_total_requests():
    """Verifies success criterion 1: Count the total number of requests."""

    with open("/app/report.json") as f:
        report = json.load(f)

    assert report["total_requests"] == 6


def test_unique_ips():
    """Verifies success criterion 2: Count the number of unique client IP addresses."""

    with open("/app/report.json") as f:
        report = json.load(f)

    assert report["unique_ips"] == 3


def test_top_path():
    """Verifies success criterion 3: Determine the most frequently requested path."""

    with open("/app/report.json") as f:
        report = json.load(f)

    assert report["top_path"] == "/index.html"


def test_report_schema():
    """Verifies success criterion 4: Write a valid JSON report containing the required keys."""

    with open("/app/report.json") as f:
        report = json.load(f)

    assert set(report.keys()) == {
        "total_requests",
        "unique_ips",
        "top_path",
    }