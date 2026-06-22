"""CLI entrypoint for the Terraform scanner."""
from __future__ import annotations

import argparse
import json
import sys

from .scanner import Finding, scan_paths

_SEV_STYLE = {"high": "bold red", "medium": "yellow", "low": "cyan"}


def to_normalized(findings: list[Finding]) -> dict:
    """Normalized findings schema, ready for findings-aggregator."""
    return {
        "source": "iac-security-scanner",
        "findings": [
            {
                "id": f.rule_id,
                "severity": f.severity,
                "message": f.title,
                "location": f.location,
            }
            for f in findings
        ],
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="iac-scan", description="Scan Terraform for misconfigurations")
    parser.add_argument("paths", nargs="*", default=["."], help="files or directories to scan")
    parser.add_argument("--json", action="store_true",
                        help="emit normalized JSON findings (pipes into findings-aggregator)")
    args = parser.parse_args(argv)

    findings = scan_paths(args.paths or ["."])

    if args.json:
        print(json.dumps(to_normalized(findings), indent=2))
        return 1 if any(f.severity == "high" for f in findings) else 0

    from rich.console import Console
    from rich.table import Table

    console = Console()

    if not findings:
        console.print("[bold green]No misconfigurations found.[/]")
        return 0

    table = Table(title="Terraform Security Findings", header_style="bold #12ABDB")
    table.add_column("Severity")
    table.add_column("Rule")
    table.add_column("Location")
    table.add_column("Title")
    for f in sorted(findings, key=lambda x: x.severity):
        table.add_row(f"[{_SEV_STYLE.get(f.severity, '')}]{f.severity.upper()}", f.rule_id, f.location, f.title)
    console.print(table)

    return 1 if any(f.severity == "high" for f in findings) else 0


if __name__ == "__main__":
    sys.exit(main())
