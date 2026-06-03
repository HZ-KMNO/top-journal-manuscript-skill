---
name: top-journal-manuscript
description: Plan, draft, revise, and quality-check high-impact research manuscripts for top journals such as Nature, Science, Cell, PRL, discipline-leading journals, and strong review rounds. Use when working on paper ideas, manuscript structure, abstracts, introductions, results, discussions, figures, cover letters, reviewer responses, journal fit, novelty framing, claim-evidence checks, top-journal taste training, or polished scientific prose.
---

# Top Journal Manuscript

## Operating Principles

- Treat a top-journal paper as a claim-evidence story, not a pile of results.
- Build one central contribution before optimizing sections.
- Preserve uncertainty. Do not fabricate citations, data, experiments, reviewer opinions, or journal rules.
- If the task depends on current journal instructions, check the latest official author guidelines before giving concrete formatting or submission advice.
- Prefer concrete mechanisms, evidence, and limitations over generic praise such as "important", "novel", or "significant".
- Avoid AI-sounding scientific prose: keep sentences specific, falsifiable, and disciplined.

## Workflow Decision Tree

1. If the user asks whether an idea or result can reach a top journal, read `references/top-journal-taste-training.md`, then diagnose target-journal criteria, novelty class, audience, and missing evidence.
2. If the user provides papers or asks how to study top-journal examples, read `references/paper-reading-workflow.md`, then extract innovation, structure, reusable language, evaluation metrics, and figure logic.
3. If the user asks for paper story, structure, title, abstract, Introduction, Results, or Discussion, read `references/hypothesis-driven-story.md`, then build the central hypothesis, claim hierarchy, and section plan.
4. If the user provides claims, results, or a manuscript draft, read `references/claim-evidence-quality.md`, then run a claim-evidence audit before rewriting.
5. If the user asks about figures, graphical abstract, figure captions, or visual polish, read `references/figure-aesthetics.md`, then audit hierarchy, clarity, color, density, and figure-type rhythm.
6. If the user provides reviewer comments, decision letters, rebuttals, or asks about appeal/revision strategy, read `references/reviewer-response-playbook.md`, then classify reviewer signals and draft a response plan.

## Default Manuscript Workflow

Use this sequence unless the user asks for a narrow edit:

1. Establish field, target journal or journal tier, paper type, central result, data available, and constraints.
2. State the one-sentence central claim and the field-level gap it addresses.
3. Classify the contribution: new area/path, critical problem, high-impact method, unusual broad interest, mechanism, dataset, theory, or application.
4. Build a claim-evidence matrix. Use `scripts/claim_evidence_matrix.py` or `assets/claim-evidence-matrix.csv` when helpful.
5. Draft a paper story arc: context -> unresolved problem -> hypothesis -> approach -> decisive evidence -> mechanism -> implication -> limitation.
6. Allocate sections and figures so every major figure advances the central claim.
7. Write or revise section by section, keeping Introduction and Results/Discussion as the highest-effort sections.
8. Run quality checks using `scripts/manuscript_checklist.py` before finalizing.

## Section Guidance

- Title: make the object, mechanism, or contribution visible. Avoid cleverness when precision would carry more weight.
- Abstract: write after the paper story is stable. Include problem, gap, approach, key finding, mechanism, and implication.
- Introduction: end with the specific gap and the paper's contribution. Use the final paragraphs to tell the reader why this paper had to exist.
- Results: organize by claims, not chronology. Each subsection should answer a scientific question.
- Discussion: separate what was shown, what it changes, what remains uncertain, and what follows next.
- Methods: maximize reproducibility and trust. Do not bury assumptions that are essential to interpreting claims.
- Figures: make the main result legible without heroic effort. Captions should explain what to notice, not merely name panels.
- Cover letter: foreground fit, audience, contribution, and why the editor should send it out.
- Reviewer response: thank, classify, answer with evidence, revise visibly, and repeat positive reviewer signals where appropriate.

## Templates And Scripts

- Use `assets/manuscript-outline.md` for a first-pass paper structure.
- Use `assets/cover-letter-template.md` for submission letters.
- Use `assets/response-to-reviewers-template.md` for revision letters.
- Use `assets/claim-evidence-matrix.csv` or `scripts/claim_evidence_matrix.py` to structure claims and support.
- Use `scripts/manuscript_checklist.py` to generate a top-journal readiness checklist from a text draft.
- Use `scripts/reference_audit.py` to flag likely citation placeholders, missing citation markers, and risky reference claims.

## Response Style

- When revising text, first state the diagnosis in 3-6 bullets, then provide the revised version.
- When a claim is unsupported, say so plainly and propose evidence or a narrower claim.
- When the user's draft is not top-journal ready, explain the highest-leverage gap rather than only polishing language.
- When giving examples, mark speculative language as speculative and do not invent literature details.
