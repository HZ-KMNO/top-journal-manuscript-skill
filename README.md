# Top Journal Manuscript Skill

<p align="center">
  <img src="assets/skill-icon.png" alt="Top Journal Manuscript Skill logo" width="220">
</p>

This repository is a **Codex skill** for planning, drafting, revising, and quality-checking research manuscripts aimed at top journals.

It is designed for researchers who want help turning a research idea, results package, manuscript draft, figure set, cover letter, or reviewer-response round into a stronger top-journal submission strategy. The skill focuses on scientific story, evidence discipline, journal fit, figure clarity, and reviewer-facing revision strategy rather than generic language polishing.

Chinese documentation is available in [README.zh-CN.md](README.zh-CN.md).

## What This Skill Does

`top-journal-manuscript` helps Codex act like a manuscript strategy editor and quality-control reviewer for high-impact academic writing. It can help with:

- Evaluating whether an idea or result has top-journal potential.
- Turning observations or unusual results into a hypothesis-driven paper story.
- Building a central claim, novelty class, and claim-evidence matrix.
- Planning manuscript structure across Abstract, Introduction, Results, Discussion, Methods, figures, cover letter, and reviewer response.
- Auditing claims for overstatement, missing evidence, weak generality, and speculative applications.
- Improving figure logic, visual hierarchy, captions, and scientific aesthetics.
- Studying target-journal papers to develop "editorial taste" for what counts as a top-journal contribution.
- Drafting and revising point-by-point responses to reviewers.

The skill is especially useful for manuscripts targeting journals such as Nature-family journals, Science-family journals, Cell-family journals, PRL-style selective discipline journals, and other field-leading venues.

## What This Skill Does Not Do

This skill is intentionally strict about research integrity.

It does not:

- Fabricate citations, reviewer opinions, data, experiments, or journal rules.
- Pretend unsupported claims are ready for a top journal.
- Replace a real literature search, statistical analysis, or domain expert review.
- Guarantee acceptance by any journal.
- Encourage inflated language when the evidence only supports a narrower claim.

If a task depends on current journal instructions, Codex should check the latest official author guidelines before giving concrete formatting or submission advice.

## Repository Structure

```text
top-journal-manuscript/
├── SKILL.md
├── README.md
├── README.zh-CN.md
├── LICENSE
├── agents/
│   └── openai.yaml
├── assets/
│   ├── claim-evidence-matrix.csv
│   ├── cover-letter-template.md
│   ├── manuscript-outline.md
│   ├── response-to-reviewers-template.md
│   └── skill-icon.png
├── references/
│   ├── claim-evidence-quality.md
│   ├── figure-aesthetics.md
│   ├── hypothesis-driven-story.md
│   ├── paper-reading-workflow.md
│   ├── reviewer-response-playbook.md
│   └── top-journal-taste-training.md
└── scripts/
    ├── claim_evidence_matrix.py
    ├── manuscript_checklist.py
    └── reference_audit.py
```

## Core Workflows

### 1. Top-Journal Readiness Diagnosis

Use the skill when you have a paper idea, preliminary results, or a draft and want to know whether the story is strong enough for a top journal.

The skill checks:

- Target journal or journal tier.
- Central claim.
- Novelty class.
- Best evidence.
- Weakest link.
- Likely editor question.
- Likely reviewer concern.
- Highest-leverage next move.

### 2. Hypothesis-Driven Story Building

Top-journal papers usually do not read like a list of experiments. They read like a disciplined claim-evidence story:

```text
Anomaly or gap -> hypothesis -> decisive test -> mechanism -> implication
```

The skill helps convert messy research progress into a manuscript arc:

- What is the field's current assumption?
- What observation does not fit?
- What hypothesis explains the mismatch?
- What result would disprove the hypothesis?
- Which evidence is decisive?
- What changes if readers believe the paper?

### 3. Claim-Evidence Matrix

The skill treats every major manuscript claim as something that must be supported, narrowed, or removed.

The included template and script help map:

```text
Claim | Evidence | Figure/Table | Strength | Missing control | Risk | Safer wording
```

This is useful before writing an abstract, cover letter, response letter, or high-stakes revision.

### 4. Literature Reading And Taste Training

The skill includes a structured reading workflow for learning from top-journal papers:

1. Read the abstract as the compressed paper.
2. Read the conclusion to identify what the authors think they proved.
3. Read the final Introduction paragraphs to find the gap and contribution.
4. Inspect figures and captions to reconstruct the claim chain.
5. Extract innovation, structure, reusable language, metrics, and figure logic.

It also supports "top-journal taste" exercises, such as blind abstract classification and target-journal criteria mapping.

### 5. Figure Aesthetics Audit

For top journals, figures are not decoration. They are the fastest path to editorial understanding.

The skill audits:

- Main-panel hierarchy.
- Color restraint.
- Plot density.
- White space.
- Figure-type rhythm.
- Caption clarity.
- Whether the central claim is visible from figures alone.

### 6. Reviewer Response Strategy

The skill helps classify reviewer comments into:

- Positive signals.
- Technical fixes.
- Evidence requests.
- Framing concerns.
- Misunderstandings.
- Scope challenges.
- Fatal concerns.

It then helps draft calm, evidence-based, editor-readable responses.

## Installation

Clone this repository into your Codex skills directory.

### Windows PowerShell

```powershell
git clone https://github.com/HZ-KMNO/top-journal-manuscript-skill "$env:USERPROFILE\.codex\skills\top-journal-manuscript"
```

### macOS or Linux

```bash
git clone https://github.com/HZ-KMNO/top-journal-manuscript-skill ~/.codex/skills/top-journal-manuscript
```

If you use a custom `CODEX_HOME`, place the repository at:

```text
$CODEX_HOME/skills/top-journal-manuscript
```

## Usage

Invoke the skill explicitly:

```text
Use $top-journal-manuscript to evaluate whether this paper idea has top-journal potential.
```

Example prompts:

```text
Use $top-journal-manuscript to build a claim-evidence matrix from my Results section.
```

```text
Use $top-journal-manuscript to rewrite this abstract for a high-impact journal without overclaiming.
```

```text
Use $top-journal-manuscript to audit my figures and captions for top-journal readability.
```

```text
Use $top-journal-manuscript to draft a response strategy for these reviewer comments.
```

## Included Scripts

The scripts are lightweight helpers. They do not modify your manuscript unless you redirect their output.

### Claim-Evidence Matrix

```bash
python scripts/claim_evidence_matrix.py claims.txt
```

Input format:

```text
claim | evidence | figure
```

### Manuscript Checklist

```bash
python scripts/manuscript_checklist.py manuscript.txt
```

This checks for section presence, figure mentions, citation-like markers, story signals, and common overclaim terms.

### Reference Audit

```bash
python scripts/reference_audit.py manuscript.txt
```

This flags placeholders, broad claims, priority claims, and citation-risk patterns. It does not verify references online.

## Validation

The skill has been validated with the official skill validator:

```text
Skill is valid!
```

The included scripts have also been smoke-tested with sample inputs.

## Development Notes

This repository is intended to remain a skill, not a large documentation project. The main instruction file, `SKILL.md`, stays concise. Detailed workflows live in `references/`, reusable templates live in `assets/`, and deterministic helpers live in `scripts/`.

## License

This project is released under the MIT License. See [LICENSE](LICENSE).
