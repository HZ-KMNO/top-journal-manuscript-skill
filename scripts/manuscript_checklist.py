#!/usr/bin/env python3
"""Generate a top-journal manuscript readiness checklist from a text draft.

Examples:
  python manuscript_checklist.py manuscript.txt
  Get-Content manuscript.txt | python manuscript_checklist.py -
"""

from __future__ import annotations

import argparse
import re
import sys


SECTION_PATTERNS = {
    "abstract": r"\babstract\b",
    "introduction": r"\bintroduction\b",
    "results": r"\bresults?\b",
    "discussion": r"\bdiscussion\b",
    "methods": r"\bmethods?\b|materials and methods",
    "conclusion": r"\bconclusions?\b",
}

OVERCLAIM_TERMS = [
    "prove",
    "first",
    "universal",
    "paradigm",
    "breakthrough",
    "revolutionary",
    "robust",
    "generalizable",
    "drives",
    "clinical",
    "real-world",
]

STORY_TERMS = [
    "hypothesis",
    "mechanism",
    "we show",
    "we demonstrate",
    "we find",
    "suggest",
    "consistent with",
    "field",
    "gap",
]

JOURNAL_FIT_TERMS = [
    "journal",
    "editor",
    "audience",
    "broad interest",
    "significance",
    "impact",
]


def read_input(path: str) -> str:
    if path == "-":
        return sys.stdin.read()
    with open(path, "r", encoding="utf-8") as handle:
        return handle.read()


def sentences(text: str) -> list[str]:
    return [s.strip() for s in re.split(r"(?<=[.!?。！？])\s+", text) if s.strip()]


def count(pattern: str, text: str) -> int:
    return len(re.findall(pattern, text, flags=re.IGNORECASE))


def status(ok: bool) -> str:
    return "OK" if ok else "CHECK"


def main() -> int:
    parser = argparse.ArgumentParser(description="Check a manuscript draft for top-journal readiness signals.")
    parser.add_argument("input", help="Text file path, or '-' for stdin.")
    args = parser.parse_args()

    text = read_input(args.input)
    lower = text.lower()
    sents = sentences(text)
    words = re.findall(r"\b[\w'-]+\b", text)
    figure_mentions = count(r"\bfig(?:ure)?\.?\s*\d+|\bfigures?\b", text)
    citation_mentions = count(r"\[[0-9, -]+\]|\([A-Z][A-Za-z-]+(?: et al\.)?,? \d{4}\)", text)
    overclaims = [term for term in OVERCLAIM_TERMS if re.search(rf"\b{re.escape(term)}\b", lower)]
    story_hits = [term for term in STORY_TERMS if term in lower]
    journal_hits = [term for term in JOURNAL_FIT_TERMS if term in lower]

    print("# Top-Journal Manuscript Checklist")
    print()
    print(f"- Word count: {len(words)}")
    print(f"- Sentence count: {len(sents)}")
    print(f"- Figure mentions: {figure_mentions}")
    print(f"- Citation-like mentions: {citation_mentions}")
    print()

    print("## Section Presence")
    for name, pattern in SECTION_PATTERNS.items():
        present = count(pattern, text) > 0
        print(f"- {status(present)} {name}")
    print()

    print("## Story Signals")
    print(f"- {status(bool(story_hits))} Mechanism/hypothesis language: {', '.join(story_hits) if story_hits else 'none detected'}")
    print(f"- {status(bool(journal_hits))} Journal/audience language: {', '.join(journal_hits) if journal_hits else 'none detected'}")
    print(f"- {status(figure_mentions >= 3)} Figures appear integrated with the text")
    print(f"- {status(citation_mentions >= 3)} Citations appear in the draft")
    print()

    print("## Risk Flags")
    if overclaims:
        for term in overclaims:
            print(f"- CHECK overclaim term: {term}")
    else:
        print("- OK no common overclaim terms detected")
    if len(words) > 0 and figure_mentions == 0:
        print("- CHECK no figure references detected; top-journal stories usually need strong figure logic")
    if "limitation" not in lower and "limitations" not in lower:
        print("- CHECK no explicit limitation language detected")
    print()

    print("## Next Actions")
    print("- State the one-sentence central claim.")
    print("- Build or update the claim-evidence matrix.")
    print("- Check whether each main figure answers one scientific question.")
    print("- Identify the target journal audience and likely editor objection.")
    print("- Narrow any claim whose evidence is indirect or single-system only.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
