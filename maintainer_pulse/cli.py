"""Command-line interface for MaintainerPulse."""

import argparse
import sys
from pathlib import Path

from .auditor import RepoAuditor
from . import __version__


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Audit a repository for open-source readiness and maintainer best practices."
    )
    parser.add_argument(
        "--path",
        type=Path,
        default=Path("."),
        help="Path to the repository root (default: current directory)",
    )
    parser.add_argument(
        "--output",
        type=Path,
        help="Write the Markdown report to this file instead of stdout",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    args = parser.parse_args()

    if not args.path.is_dir():
        print(f"Error: {args.path} is not a directory", file=sys.stderr)
        sys.exit(1)

    auditor = RepoAuditor(args.path)
    result = auditor.run()
    report = auditor.to_markdown(result)

    if args.output:
        args.output.write_text(report, encoding="utf-8")
        print(f"Report written to {args.output}")
    else:
        print(report)

    # Exit with non-zero if score is low (useful in CI)
    if result["score"] < 6:
        sys.exit(2)


if __name__ == "__main__":
    main()
