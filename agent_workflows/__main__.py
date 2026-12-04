import argparse
import json
from pathlib import Path
from typing import Optional, Sequence

from .workflow import critique, handoff


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Trace a fictional creative workflow.")
    commands = parser.add_subparsers(dest="command", required=True)
    single = commands.add_parser("critique", help="Run the independent review step.")
    single.add_argument("--version", choices=("v1", "v2"), default="v1")
    full = commands.add_parser("handoff", help="Run the full role handoff.")
    full.add_argument("--approve-delivery", choices=("v1", "v2"))
    full.add_argument("--grant-reference-reuse", choices=("v1", "v2"))
    args = parser.parse_args(argv)

    fixture = Path(__file__).resolve().parents[1] / "examples" / "atlas-mini" / "project.json"
    project = json.loads(fixture.read_text(encoding="utf-8"))
    try:
        if args.command == "critique":
            result = critique(project["brief"], project["observations"][args.version])
            print(f"Critique [{args.version}]: {result.verdict}")
            for finding in result.findings:
                print(f"  Revision: {finding}")
        else:
            print("\n".join(handoff(project, args.approve_delivery, args.grant_reference_reuse)))
    except ValueError as error:
        parser.exit(2, f"Workflow stopped: {error}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
