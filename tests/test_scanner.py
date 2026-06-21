"""Tests for the Terraform scanner."""
from pathlib import Path

from iacscan.scanner import scan_file, scan_text

EXAMPLES = Path(__file__).resolve().parents[1] / "examples"


def _ids(text):
    return {f.rule_id for f in scan_text(text)}


def test_insecure_example_triggers_high_findings():
    ids = {f.rule_id for f in scan_file(str(EXAMPLES / "insecure.tf"))}
    assert {"IAC001", "IAC002", "IAC003", "IAC004"} <= ids


def test_secure_example_is_clean():
    assert scan_file(str(EXAMPLES / "secure.tf")) == []


def test_public_acl_detected():
    assert "IAC001" in _ids('  acl = "public-read"')


def test_open_ingress_detected():
    assert "IAC002" in _ids('  cidr_blocks = ["0.0.0.0/0"]')


def test_variable_reference_is_not_hardcoded():
    assert "IAC004" not in _ids("  password = var.db_password")


def test_comment_lines_are_ignored():
    assert scan_text('# acl = "public-read"') == []
