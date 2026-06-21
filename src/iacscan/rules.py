"""Terraform misconfiguration rules (line/pattern based)."""
from __future__ import annotations

import re
from dataclasses import dataclass


@dataclass(frozen=True)
class IaCRule:
    id: str
    title: str
    severity: str
    pattern: re.Pattern
    remediation: str


RULES: list[IaCRule] = [
    IaCRule(
        "IAC001", "S3 bucket grants a public ACL", "high",
        re.compile(r'acl\s*=\s*"public-read(-write)?"'),
        "Remove the public ACL; keep the bucket private and use a bucket policy / OAC.",
    ),
    IaCRule(
        "IAC002", "Ingress open to the Internet (0.0.0.0/0)", "high",
        re.compile(r'cidr_blocks\s*=\s*\[\s*"0\.0\.0\.0/0"'),
        "Restrict CIDR ranges; never expose management ports to 0.0.0.0/0.",
    ),
    IaCRule(
        "IAC003", "Resource explicitly unencrypted", "high",
        re.compile(r"encrypted\s*=\s*false"),
        "Set encrypted = true (or enable server-side encryption).",
    ),
    IaCRule(
        "IAC004", "Hardcoded credential in IaC", "high",
        re.compile(r'(?i)(password|secret|access_key|private_key)\s*=\s*"[^"]{6,}"'),
        "Use input variables or a secrets manager; never hardcode credentials.",
    ),
    IaCRule(
        "IAC005", "Public access block disabled", "medium",
        re.compile(r"block_public_acls\s*=\s*false"),
        "Set block_public_acls = true on the public access block.",
    ),
]
