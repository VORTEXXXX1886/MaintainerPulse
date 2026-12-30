# MaintainerPulse

A professional, open-source CLI tool that audits repositories for open-source readiness.

Designed to help maintainers prepare projects for programs like Codex for Open Source, GitHub Sponsors, and general community health by checking common best practices.

## Features

- Local repository audit (no API key required for basic checks)
- Checks for LICENSE, README quality, CONTRIBUTING.md, CODE_OF_CONDUCT.md
- Detects CI workflows, tests, and packaging files
- Generates a clear, professional Markdown report
- Zero external dependencies for the core auditor
- Clean, extensible Python codebase

## Installation

```bash
pip install -e .
# or
pip install maintainer-pulse  # once published to PyPI
```

## Usage

```bash
# Audit the current directory
maintainer-pulse

# Audit a specific path and save report
maintainer-pulse --path /path/to/repo --output report.md
```

## Example Report

```
# MaintainerPulse Report

**Repository:** /path/to/your/project
**Score:** 8/10

## Checks
- [x] LICENSE file present
- [x] README.md exists and has sufficient length
- [ ] CONTRIBUTING.md missing
- [x] CI workflow detected
...
```

## Why This Exists

Open-source maintainers do critical work. Tools that surface readiness gaps help projects become more professional, sustainable, and eligible for support programs.

## Development

```bash
git clone https://github.com/VORTEXXXX1886/MaintainerPulse.git
cd MaintainerPulse
pip install -e ".[dev]"
pytest
```

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). We welcome issues and pull requests that improve the audit rules or documentation.

## License

MIT
