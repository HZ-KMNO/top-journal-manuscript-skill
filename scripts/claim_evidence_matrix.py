#!/usr/bin/env python3
"""Create or audit a claim-evidence matrix for a manuscript.

Input format:
  One claim per line, optionally using:
    claim | evidence | figure

Examples:
  python claim_evidence_matrix.py claims.txt
  Get-Content claims.txt | python claim_evidence_matrix.py -
"""

from __future__ import annotations

import argparse
import csv
import re
import sys
from dataclasses import dataclass
from typing import Iterable


RISK_TERMS = {
    "prove": "Avoid 'prove' unless evidence is decisive.",
    "first": "Verify the literature before claiming priority.",
    "universal": "Broad generality requires broad tests.",
    "robust": "State the tested range or conditions.",
    "mechanism": "Mechanistic claims need causal or explanatory evidence.",
    "causes": "Causal language requires causal evidence.",
    "drives": "Causal language requires causal evidence.",
    "generalizable": "Generality requires multiple systems or conditions.",
    "clinical": "Application claims need application evidence.",
    "real-world": "Real-world claims need real-world validation.",
    "paradigm": "Prestige claims invite editorial skepticism.",
}


@dataclass
class Row:
    claim: str
    evidence: str = ""
    figure: str = ""


def read_input(path: str) -> str:
    if path == "-":
        return sys.stdin.read()
    with open(path, "r", encoding="utf-8") as handle:
        return handle.read()


def parse_rows(text: str) -> list[Row]:
    rows: list[Row] = []
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        line = re.sub(r"^\s*[-*]\s+", "", line)
        parts = [part.strip() for part in line.split("|")]
        rows.append(Row(
            claim=parts[0] if len(parts) > 0 else "",
            evidence=parts[1] if len(parts) > 1 else "",
            figure=parts[2] if len(parts) > 2 else "",
        ))
    return rows


def strength_for(row: Row) -> str:
    evidence = row.evidence.lower()
    if not evidence:
        return "weak"
    strong_markers = ["replicat", "control", "experiment", "simulation", "derivation", "multi", "independent"]
    if sum(marker in evidence for marker in strong_markers) >= 2:
        return "strong"
    if any(marker in evidence for marker in strong_markers):
        return "moderate"
    return "weak"


def risks_for(claim: str) -> str:
    lower = claim.lower()
    risks = [message for term, message in RISK_TERMS.items() if term in lower]
    return " ".join(risks)


def safer_wording(claim: str) -> str:
    lower = claim.lower()
    if "prove" in lower or "universal" in lower:
        return "Under the tested conditions, the evidence supports this claim."
    if "first" in lower:
        return "To our knowledge, this is among the first demonstrations, pending literature verification."
    if "cause" in lower:
        return "The results are consistent with an association between the tested variables."
    if risks_for(claim):
        return "Under the tested conditions, " + claim[0].lower() + claim[1:]
    return claim


def next_step(row: Row) -> str:
    claim = row.claim.lower()
    evidence = row.evidence.lower()
    if not row.evidence:
        return "Add direct evidence or narrow the claim."
    if any(term in claim for term in ["mechanism", "cause", "causes", "drives"]):
        return "Add perturbation, control, or alternative-explanation test."
    if any(term in claim for term in ["universal", "general", "generalizable", "robust"]):
        return "Test additional systems, conditions, datasets, or parameter ranges."
    if any(term in claim for term in ["clinical", "real-world", "application"]):
        return "Add application-relevant validation or move to Discussion as speculation."
    if "control" not in evidence:
        return "Identify the key control or comparison."
    return "State boundary conditions and connect to the main figure."


def write_csv(rows: Iterable[Row]) -> None:
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow([
        "Claim",
        "Evidence",
        "Figure/Table",
        "Strength",
        "Missing control",
        "Risk",
        "Safer wording",
        "Next experiment or analysis",
    ])
    for row in rows:
        writer.writerow([
            row.claim,
            row.evidence,
            row.figure,
            strength_for(row),
            "" if row.evidence else "Add direct evidence, control, or narrower wording.",
            risks_for(row.claim),
            safer_wording(row.claim),
            next_step(row),
        ])


def main() -> int:
    parser = argparse.ArgumentParser(description="Create a claim-evidence matrix from plain-text claims.")
    parser.add_argument("input", help="Text file path, or '-' for stdin.")
    args = parser.parse_args()
    rows = parse_rows(read_input(args.input))
    if not rows:
        print("No claims found. Provide one claim per line.", file=sys.stderr)
        return 1
    write_csv(rows)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
