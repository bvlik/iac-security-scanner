"""Tests for the CLI, including the normalized JSON output."""
import json
from pathlib import Path

from iacscan.cli import main, to_normalized
from iacscan.scanner import scan_text

EXAMPLES = Path(__file__).resolve().parents[1] / "examples"


def test_to_normalized_schema():
    findings = scan_text('  acl = "public-read"', path="main.tf")
    payload = to_normalized(findings)
    assert payload["source"] == "iac-security-scanner"
    assert payload["findings"]
    item = payload["findings"][0]
    assert set(item) == {"id", "severity", "message", "location"}
    assert item["id"] == "IAC001"
    assert item["location"] == "main.tf:1"


def test_to_normalized_empty():
    assert to_normalized([]) == {"source": "iac-security-scanner", "findings": []}


def test_cli_json_secure_example_exits_zero(capsys):
    rc = main(["--json", str(EXAMPLES / "secure.tf")])
    out = json.loads(capsys.readouterr().out)
    assert rc == 0
    assert out == {"source": "iac-security-scanner", "findings": []}


def test_cli_json_insecure_example_exits_one(capsys):
    rc = main(["--json", str(EXAMPLES / "insecure.tf")])
    out = json.loads(capsys.readouterr().out)
    assert rc == 1
    assert out["source"] == "iac-security-scanner"
    assert any(f["id"] == "IAC002" for f in out["findings"])
