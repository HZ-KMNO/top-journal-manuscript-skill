# Top Journal Manuscript Skill

<p align="center">
  <img src="assets/skill-icon.png" alt="Top Journal Manuscript Skill logo" width="220">
</p>

## Overview

🧭 This repository provides an AI-agent skill for planning, drafting, revising, and quality-checking research manuscripts aimed at top journals and field-leading venues.

🤖 Any AI agent that can read Markdown instructions can use this skill, and the repository also includes OpenAI/Codex-compatible metadata, reusable templates, and lightweight audit scripts.

🌐 The Chinese README is available at [README.zh-CN.md](README.zh-CN.md).

## Why This Exists

🎯 Many manuscript assistants polish sentences, but high-impact papers often fail earlier: the central claim is unclear, the novelty class is weak, the figure logic is crowded, the strongest evidence is hidden, or the reviewer-facing strategy is underdeveloped.

🧠 `top-journal-manuscript` helps an AI agent act more like a manuscript strategist than a surface-level language editor.

🔎 It helps identify the one-sentence central claim, classify novelty and journal fit, build a claim-evidence matrix, diagnose overclaiming and missing controls, structure manuscript sections, and train top-journal taste from accepted papers and journal criteria.

## Supported Agents

🧩 This skill is intentionally not limited to one product or one agent framework.

🤝 It can be used with OpenAI/Codex-compatible skill systems, local coding agents that read repository instructions, research-writing agents, custom LLM agents with file access, and manual prompt workflows where a human asks an AI model to read `SKILL.md`.

📌 Generic AI agents should start with [AGENTS.md](AGENTS.md) and [SKILL.md](SKILL.md), while OpenAI/Codex-compatible environments can additionally use [agents/openai.yaml](agents/openai.yaml) as optional UI metadata.

## What The Skill Does

🧭 Manuscript strategy: the skill evaluates whether a paper idea or result has top-journal potential, turns observations or anomalies into a hypothesis-driven paper story, separates field-level contribution from narrow technical improvement, and identifies the strongest rejection argument before submission.

✍️ Writing and structure: the skill designs paper arcs from problem to implication, drafts and revises titles, abstracts, introductions, results, discussions, methods, figure captions, and cover letters, and produces structured diagnoses before rewriting.

🧪 Evidence discipline: the skill builds claim-evidence matrices, flags unsupported causality, generality, priority, and application claims, suggests safer wording when evidence is weak, and recommends the next experiment, analysis, control, or narrowing move.

🎨 Figure and visual story: the skill audits figure hierarchy, density, color, caption clarity, and visual rhythm, checks whether the central story can be inferred from figures and captions alone, and helps convert crowded figure sets into editor-readable visual arguments.

📝 Review and revision: the skill classifies reviewer comments by type and severity, repeats accurate positive reviewer signals where the editor can see them, drafts evidence-grounded point-by-point responses, and distinguishes misunderstandings, scope creep, technical fixes, and fatal concerns.

## What The Skill Does Not Do

🛡️ This skill is strict about research integrity.

🚫 It does not fabricate citations, data, experiments, journal rules, reviewer opinions, or acceptance criteria.

🚫 It does not guarantee acceptance by any journal, replace real literature search, statistics, domain expert review, or ethics review, inflate weak evidence into top-journal language, or silently add claims unsupported by the user's data.

📚 If a task depends on current journal instructions, the agent should check the latest official journal guidelines before giving concrete formatting, declaration, data policy, or submission advice.

## Repository Structure

📁 The repository is organized around one operational skill file, one generic agent entry point, detailed references, reusable assets, and deterministic helper scripts.

```text
top-journal-manuscript/
|-- AGENTS.md
|-- SKILL.md
|-- README.md
|-- README.zh-CN.md
|-- LICENSE
|-- agents/
|   `-- openai.yaml
|-- assets/
|   |-- claim-evidence-matrix.csv
|   |-- cover-letter-template.md
|   |-- manuscript-outline.md
|   |-- response-to-reviewers-template.md
|   `-- skill-icon.png
|-- references/
|   |-- claim-evidence-quality.md
|   |-- figure-aesthetics.md
|   |-- hypothesis-driven-story.md
|   |-- paper-reading-workflow.md
|   |-- reviewer-response-playbook.md
|   `-- top-journal-taste-training.md
`-- scripts/
    |-- claim_evidence_matrix.py
    |-- manuscript_checklist.py
    `-- reference_audit.py
```

## Quick Start

🚀 For generic AI-agent use, clone or download this repository and ask the agent to read `AGENTS.md` and `SKILL.md` before loading only the relevant reference file for the manuscript task.

```text
Read AGENTS.md and SKILL.md in this repository. Use the top-journal-manuscript skill to evaluate my manuscript task. Load only the relevant reference file before answering.
```

💡 A typical diagnosis prompt asks the skill to assess whether a paper idea has top-journal potential and return the central claim, novelty class, weakest evidence, likely reviewer objection, and highest-leverage next move.

```text
Use the top-journal-manuscript skill to assess whether this paper idea has top-journal potential. Return the central claim, novelty class, weakest evidence, likely reviewer objection, and highest-leverage next move.
```

## OpenAI/Codex-Compatible Installation

🪟 On Windows PowerShell, clone the repository into the local skill directory.

```powershell
git clone https://github.com/HZ-KMNO/top-journal-manuscript-skill "$env:USERPROFILE\.codex\skills\top-journal-manuscript"
```

💻 On macOS or Linux, clone the repository into the local skill directory.

```bash
git clone https://github.com/HZ-KMNO/top-journal-manuscript-skill ~/.codex/skills/top-journal-manuscript
```

📦 If you use a custom skill home, place the repository under `$SKILL_HOME/top-journal-manuscript`.

```text
$SKILL_HOME/top-journal-manuscript
```

🧰 For Codex-style systems, the skill path is often `$CODEX_HOME/skills/top-journal-manuscript`.

```text
$CODEX_HOME/skills/top-journal-manuscript
```

## Example Prompts

🧪 Use this prompt to evaluate a paper idea for a broad top journal with strict attention to evidence and novelty.

```text
Use $top-journal-manuscript to evaluate this idea for a broad top journal. Be strict about evidence and novelty.
```

✍️ Use this prompt to rewrite an abstract without overclaiming after diagnosing the central claim and evidence gap.

```text
Use the top-journal-manuscript skill to rewrite this abstract without overclaiming. First diagnose the central claim and evidence gap.
```

🧾 Use this prompt to build a claim-evidence matrix from a Results section.

```text
Use this skill to build a claim-evidence matrix from my Results section.
```

🎨 Use this prompt to audit figures and captions for top-journal readability.

```text
Use this skill to audit my figures and captions for top-journal readability.
```

📝 Use this prompt to draft a reviewer-response strategy that repeats accurate positive reviewer signals for the editor.

```text
Use this skill to draft a response strategy for these reviewer comments. Repeat positive reviewer signals accurately for the editor.
```

📚 Use this prompt to train top-journal taste from a paper set by classifying novelty classes and acceptance rationale.

```text
Use this skill to train my top-journal taste from these 30 papers. Classify their novelty classes and acceptance rationale.
```

## Core Workflows

🧭 Top-journal readiness diagnosis returns the central claim, novelty class, target-journal fit, best evidence, weakest evidence, likely editor question, likely reviewer objection, readiness level, and highest-leverage next move.

```text
Central claim:
Novelty class:
Target-journal fit:
Best evidence:
Weakest evidence:
Likely editor question:
Likely reviewer objection:
Top-journal readiness:
Highest-leverage next move:
```

🧠 Hypothesis-driven story uses a default paper arc that prevents the manuscript from becoming a chronological list of experiments.

```text
Anomaly or gap -> hypothesis -> decisive test -> mechanism -> implication -> limitation
```

🧾 Claim-evidence audit treats every major claim as something that must be supported, narrowed, or removed.

```text
Claim | Evidence | Figure/Table | Strength | Missing control | Risk | Safer wording
```

🎨 Figure-first audit checks whether the central claim is visible from figures and captions, whether the decisive panel is visually dominant, whether colors are restrained and consistent, whether plots are crowded, and whether captions explain what to notice.

📝 Reviewer-response strategy classifies comments before drafting calm, evidence-based, editor-readable responses.

```text
positive signal | technical fix | evidence request | framing concern | misunderstanding | scope challenge | fatal concern
```

## Included Scripts

🧰 The scripts are optional helpers and do not modify your manuscript unless you redirect their output.

🧾 `claim_evidence_matrix.py` creates a claim-evidence matrix from a text file.

```bash
python scripts/claim_evidence_matrix.py claims.txt
```

📥 The input format for the claim-evidence script is one claim per line with optional evidence and figure fields.

```text
claim | evidence | figure
```

📋 `manuscript_checklist.py` checks section presence, figure mentions, citation-like markers, story signals, limitation language, and common overclaim terms.

```bash
python scripts/manuscript_checklist.py manuscript.txt
```

🔎 `reference_audit.py` flags placeholders, broad claims, priority claims, and citation-risk patterns, but it does not verify references online.

```bash
python scripts/reference_audit.py manuscript.txt
```

## Development And Validation

✅ In a compatible environment, run the official skill validator against the repository path.

```bash
python path/to/quick_validate.py path/to/top-journal-manuscript
```

🧪 A small smoke test can pipe a sample claim into the claim-evidence script.

```bash
echo "We show a mechanism | experiment and simulation with controls | Fig. 2" | python scripts/claim_evidence_matrix.py -
```

## Design Principles

🧠 `SKILL.md` is the operational agent instruction.

🤖 `AGENTS.md` is the generic entry point for AI agents.

📚 `references/` contains detailed workflows loaded on demand.

🧩 `assets/` contains reusable templates and the skill logo.

🛠️ `scripts/` contains deterministic checks.

🧬 `agents/openai.yaml` is optional OpenAI/Codex UI metadata.

## License

📄 This project is released under the MIT License; see [LICENSE](LICENSE).
