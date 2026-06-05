# 📚 Top Journal Manuscript Skill

<p align="center">
  <img src="assets/skill-icon.png" alt="Top Journal Manuscript Skill logo" width="220">
</p>

💡 An **AI-agent skill** for planning, drafting, revising, and quality-checking research manuscripts aimed at top journals and field-leading venues.

💡 This repository can be used by any AI agent that can read Markdown instructions. It also includes OpenAI/Codex-compatible metadata, reusable templates, and lightweight audit scripts.

💡 Chinese documentation is available in [README.zh-CN.md](README.zh-CN.md).

## 💡 Why This Exists

💡 Many manuscript assistants polish sentences. That is useful, but it is not enough for high-impact publishing. Top-journal manuscripts usually fail earlier than language: the central claim is unclear, the novelty class is weak, the figure logic is crowded, the strongest evidence is not foregrounded, or the reviewer-facing strategy is underdeveloped.

💡 `top-journal-manuscript` is designed to help an AI agent act more like a manuscript strategist:

- ✅ identify the one-sentence central claim
- ✅ classify the novelty and target-journal fit
- ✅ build a claim-evidence matrix
- ✅ diagnose overclaiming and missing controls
- ✅ structure the Abstract, Introduction, Results, Discussion, Methods, figures, cover letter, and reviewer response
- ✅ train "top-journal taste" by comparing accepted papers and journal criteria

## 🤖 Supported Agents

💡 This skill is intentionally not limited to one product.

💡 Use it with:

- ✅ OpenAI/Codex-compatible skill systems
- ✅ local coding agents that read repository instructions
- ✅ research-writing agents
- ✅ custom LLM agents with file access
- ✅ manual prompt workflows where a human asks an AI model to read `SKILL.md`

💡 For generic AI agents, start with [AGENTS.md](AGENTS.md) and [SKILL.md](SKILL.md). For OpenAI/Codex-compatible environments, [agents/openai.yaml](agents/openai.yaml) provides optional UI metadata.

## 🎯 What The Skill Does

### 📌 Manuscript Strategy

- ✅ Evaluates whether a paper idea or result has top-journal potential.
- ✅ Turns observations, anomalies, or preliminary findings into a hypothesis-driven paper story.
- ✅ Separates field-level contribution from narrow technical improvement.
- ✅ Identifies the strongest rejection argument before submission.

### 🗂️ Writing And Structure

- ✅ Designs paper arcs from problem to implication.
- ✅ Drafts and revises titles, abstracts, introductions, results, discussions, methods, figure captions, and cover letters.
- ✅ Produces structured diagnoses before rewriting.
- ✅ Keeps prose precise, restrained, and evidence-matched.

### 📌 Evidence Discipline

- ✅ Builds claim-evidence matrices.
- ✅ Flags unsupported causality, generality, priority, and application claims.
- ✅ Suggests safer wording when evidence is weak.
- ✅ Recommends the next experiment, analysis, control, or narrowing move.

### 📌 Figure And Visual Story

- ✅ Audits figure hierarchy, density, color, caption clarity, and visual rhythm.
- ✅ Checks whether the central story can be inferred from figures and captions alone.
- ✅ Helps convert crowded figure sets into editor-readable visual arguments.

### 📌 Review And Revision

- ✅ Classifies reviewer comments by type and severity.
- ✅ Repeats accurate positive reviewer signals where the editor can see them.
- ✅ Drafts point-by-point responses grounded in evidence.
- ✅ Distinguishes misunderstandings, scope creep, technical fixes, and fatal concerns.

## 🎯 What The Skill Does Not Do

💡 This skill is strict about research integrity.

💡 It does not:

- ✅ fabricate citations, data, experiments, journal rules, or reviewer opinions
- ✅ guarantee acceptance by any journal
- ✅ replace real literature search, statistics, domain expert review, or ethics review
- ✅ inflate weak evidence into top-journal language
- ✅ silently add claims that the user's data do not support

💡 If a task depends on current journal instructions, the agent should check the latest official journal guidelines before giving concrete formatting, declaration, data policy, or submission advice.

## 🗂️ Repository Structure

```text
top-journal-manuscript/
├── AGENTS.md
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

## 🚀 Quick Start

### 🚀 Generic AI-Agent Use

💡 Clone or download this repository, then give your agent this instruction:

```text
Read AGENTS.md and SKILL.md in this repository. Use the top-journal-manuscript skill to evaluate my manuscript task. Load only the relevant reference file before answering.
```

💡 Example:

```text
Use the top-journal-manuscript skill to assess whether this paper idea has top-journal potential. Return the central claim, novelty class, weakest evidence, likely reviewer objection, and highest-leverage next move.
```

### 🚀 OpenAI/Codex-Compatible Installation

💡 Windows PowerShell:

```powershell
git clone https://github.com/HZ-KMNO/top-journal-manuscript-skill "$env:USERPROFILE\.codex\skills\top-journal-manuscript"
```

💡 macOS or Linux:

```bash
git clone https://github.com/HZ-KMNO/top-journal-manuscript-skill ~/.codex/skills/top-journal-manuscript
```

💡 If you use a custom skill home, place the repository under:

```text
$SKILL_HOME/top-journal-manuscript
```

💡 For Codex-style systems, that is often:

```text
$CODEX_HOME/skills/top-journal-manuscript
```

## 💬 Example Prompts

```text
Use $top-journal-manuscript to evaluate this idea for a broad top journal. Be strict about evidence and novelty.
```

```text
Use the top-journal-manuscript skill to rewrite this abstract without overclaiming. First diagnose the central claim and evidence gap.
```

```text
Use this skill to build a claim-evidence matrix from my Results section.
```

```text
Use this skill to audit my figures and captions for top-journal readability.
```

```text
Use this skill to draft a response strategy for these reviewer comments. Repeat positive reviewer signals accurately for the editor.
```

```text
Use this skill to train my top-journal taste from these 30 papers. Classify their novelty classes and acceptance rationale.
```

## 🔁 Core Workflows

### 📌 1. Top-Journal Readiness Diagnosis

💡 The skill returns:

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

### 📌 2. Hypothesis-Driven Story

💡 The default paper arc is:

```text
Anomaly or gap -> hypothesis -> decisive test -> mechanism -> implication -> limitation
```

💡 This keeps the manuscript from becoming a chronological list of experiments.

### 📌 3. Claim-Evidence Audit

💡 The skill treats every major claim as something that must be supported, narrowed, or removed.

```text
Claim | Evidence | Figure/Table | Strength | Missing control | Risk | Safer wording
```

### 📌 4. Figure-First Audit

💡 For top journals, figures are often the fastest editorial filter. The skill checks:

- ✅ whether the central claim is visible from figures and captions
- ✅ whether the decisive panel is visually dominant
- ✅ whether colors are restrained and consistent
- ✅ whether plots are crowded
- ✅ whether captions explain what to notice

### 📌 5. Reviewer Response Strategy

💡 Reviewer comments are classified as:

```text
positive signal | technical fix | evidence request | framing concern | misunderstanding | scope challenge | fatal concern
```

💡 The skill then drafts responses that are calm, evidence-based, and editor-readable.

## 🧰 Included Scripts

💡 The scripts are optional helpers. They do not modify your manuscript unless you redirect their output.

### 📌 Claim-Evidence Matrix

```bash
python scripts/claim_evidence_matrix.py claims.txt
```

💡 Input:

```text
claim | evidence | figure
```

### 📌 Manuscript Checklist

```bash
python scripts/manuscript_checklist.py manuscript.txt
```

💡 This checks section presence, figure mentions, citation-like markers, story signals, limitation language, and common overclaim terms.

### 📌 Reference Audit

```bash
python scripts/reference_audit.py manuscript.txt
```

💡 This flags placeholders, broad claims, priority claims, and citation-risk patterns. It does not verify references online.

## ✅ Development And Validation

💡 Run the official skill validator in a compatible environment:

```bash
python path/to/quick_validate.py path/to/top-journal-manuscript
```

💡 Smoke-test scripts with small inputs:

```bash
echo "We show a mechanism | experiment and simulation with controls | Fig. 2" | python scripts/claim_evidence_matrix.py -
```

## 🧩 Design Principles

- ✅ `SKILL.md` is the operational agent instruction.
- ✅ `AGENTS.md` is the generic entry point for AI agents.
- ✅ `references/` contains detailed workflows loaded on demand.
- ✅ `assets/` contains reusable templates and the skill logo.
- ✅ `scripts/` contains deterministic checks.
- ✅ `agents/openai.yaml` is optional OpenAI/Codex UI metadata.

## 📜 License

💡 MIT License. See [LICENSE](LICENSE).
