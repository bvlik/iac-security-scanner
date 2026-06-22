<div align="center">

# 🏗️ iac-security-scanner

**Catch insecure infrastructure before it's deployed.**
A lightweight, pattern-based scanner for Terraform (`.tf`) that flags common misconfigurations — public buckets, management ports open to the Internet, unencrypted resources, hardcoded credentials — with severity and remediation.

[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
![Python](https://img.shields.io/badge/Python-3.10+-0A1929?style=for-the-badge&logo=python&logoColor=12ABDB)
![Terraform](https://img.shields.io/badge/Terraform-scan-0A1929?style=for-the-badge&logo=terraform&logoColor=12ABDB)

</div>

---

## Why

Most cloud breaches start in the IaC: a bucket left public, `0.0.0.0/0` on port 22, a disabled encryption flag. This tool gives you a fast, **shift-left** check you can run locally or in CI before `terraform apply`.

## Rules (v0)

| ID | Rule | Severity |
|----|------|----------|
| `IAC001` | S3 bucket grants a public ACL | High |
| `IAC002` | Ingress open to the Internet (`0.0.0.0/0`) | High |
| `IAC003` | Resource explicitly unencrypted | High |
| `IAC004` | Hardcoded credential in IaC | High |
| `IAC005` | Public access block disabled | Medium |

## Use it

```bash
pip install .
iac-scan examples/            # scan a directory of .tf files
iac-scan main.tf              # scan a single file
iac-scan --json examples/     # normalized JSON findings
```

Exit code is non-zero when a High finding is present — drop it in CI to gate `terraform apply`.

```bash
iac-scan examples/insecure.tf   # -> findings
iac-scan examples/secure.tf     # -> clean
```

### Plays nicely with the toolkit

`--json` emits the normalized findings schema (`{"source", "findings":[{id,severity,message,location}]}`),
so it pipes straight into [findings-aggregator](https://github.com/bvlik/findings-aggregator):

```bash
iac-scan --json . > iac.json
findings-agg iac.json gha.json --html report.html
```

## Roadmap
- [x] Normalized JSON output (feeds findings-aggregator)
- [ ] Full HCL parsing (python-hcl2) for block-aware rules
- [ ] Bicep / CloudFormation support
- [ ] CIS / Terraform best-practice rule packs
- [ ] SARIF output for code scanning
