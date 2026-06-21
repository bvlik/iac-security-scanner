"""Scan Terraform files for misconfigurations."""
from __future__ import annotations

import os
from dataclasses import dataclass
from typing import Iterable, Iterator

from .rules import RULES


@dataclass
class Finding:
    rule_id: str
    title: str
    severity: str
    location: str  # file:line
    remediation: str

    def __str__(self) -> str:
        return f"{self.location}: [{self.severity}] {self.rule_id} {self.title}"


def scan_text(text: str, path: str = "<stdin>") -> list[Finding]:
    findings: list[Finding] = []
    for line_no, line in enumerate(text.splitlines(), start=1):
        if line.lstrip().startswith("#") or line.lstrip().startswith("//"):
            continue
        for rule in RULES:
            if rule.pattern.search(line):
                findings.append(
                    Finding(rule.id, rule.title, rule.severity, f"{path}:{line_no}", rule.remediation)
                )
    return findings


def scan_file(path: str) -> list[Finding]:
    try:
        with open(path, encoding="utf-8", errors="ignore") as fh:
            return scan_text(fh.read(), path)
    except OSError:
        return []


def iter_tf_files(paths: Iterable[str]) -> Iterator[str]:
    for p in paths:
        if os.path.isfile(p) and p.endswith((".tf", ".tf.json")):
            yield p
        elif os.path.isdir(p):
            for root, _, files in os.walk(p):
                for f in files:
                    if f.endswith((".tf", ".tf.json")):
                        yield os.path.join(root, f)


def scan_paths(paths: Iterable[str]) -> list[Finding]:
    findings: list[Finding] = []
    for file_path in iter_tf_files(paths):
        findings.extend(scan_file(file_path))
    return findings
