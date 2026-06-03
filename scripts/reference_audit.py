#!/usr/bin/env python3
"""Flag citation placeholders and reference-risk patterns in a manuscript draft.

This script does not verify references online. It only detects local text risks.

Examples:
  python reference_audit.py manuscript.txt
  Get-Content manuscript.txt | python reference_audit.py -
"""

from __future__ import annotations

import argparse
import re
import sys


PATTERNS = {
    "placeholder": r"\b(TODO|TBD|REF|CITATION NEEDED|ADD CITATION|citation needed)\b|\?\?\?",
    "priority_claim": r"\b(first|novel|unprecedented|for the first time)\b",
    "broad_claim": r"\b(all|universal|always|never|general|generalizable|robust|widely)\b",
    "citation_like": r"\[(?:\d+(?:\s*[-,]\s*\d+)*)\]|\([A-Z][A-Za-z-]+(?: et al\.)?,? \d{4}\)",
    "doi_like": r"\b10\.\d{4,9}/[-._;()/:A-Z0-9]+\b",
}


def read_input(path: str) -> str:
    if path == "-":
        return sys.stdin.read()
    with open(path, "r", encoding="utf-8") as handle:
        return handle.read()


def line_hits(text: str, pattern: str) -> list[tuple[int, str]]:
    regex = re.compile(pattern, flags=re.IGNORECASE)
    hits = []
    for number, line in enumerate(text.splitlines(), 1):
        if regex.search(line):
            hits.append((number, line.strip()))
    return hits


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit manuscript text for citation and reference risks.")
    parser.add_argument("input", help="Text file path, or '-' for stdin.")
    args = parser.parse_args()

    text = read_input(args.input)
    print("# Reference And Citation Risk Audit")
    print()

    citation_count = len(re.findall(PATTERNS["citation_like"], text, flags=re.IGNORECASE))
    doi_count = len(re.findall(PATTERNS["doi_like"], text, flags=re.IGNORECASE))
    print(f"- Citation-like markers: {citation_count}")
    print(f"- DOI-like strings: {doi_count}")
    print()

    for label in ["placeholder", "priority_claim", "broad_claim"]:
        hits = line_hits(text, PATTERNS[label])
        print(f"## {label.replace('_', ' ').title()}")
        if not hits:
            print("- OK none detected")
        else:
            for number, line in hits[:20]:
                snippet = line if len(line) <= 180 else line[:177] + "..."
                print(f"- Line {number}: {snippet}")
            if len(hits) > 20:
                print(f"- ... {len(hits) - 20} more")
        print()

    print("## Reminder")
    print("- Verify 'first' and 'novel' claims against a real literature search.")
    print("- Add citations for field assumptions, methods, datasets, and comparison baselines.")
    print("- Do not rely on this script as reference verification.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
