# Hypothesis-Driven Story

Use this reference when building the paper's central story, outline, title, abstract, Introduction, Results, or Discussion.

## Core Idea

A top-journal manuscript should feel hypothesis-driven even when the project started messily. Convert observations and results into a disciplined chain:

```text
Anomaly or gap -> hypothesis -> decisive test -> mechanism -> implication
```

Do not start from "we measured many things." Start from what the field did not understand.

## Story-Building Questions

Ask:

- What is the field's current assumption?
- What observation does not fit that assumption?
- What hypothesis explains the mismatch?
- What result would have disproved the hypothesis?
- Which experiment, analysis, simulation, or theory is decisive?
- What changes if readers believe this paper?
- Which claims are only speculative and must be labeled as such?

## One-Page Paper Design

Before drafting sections, fill this in:

```text
Working title:
Target journal/tier:
Audience:
Field assumption:
Unresolved gap:
Trigger observation:
Hypothesis:
Decisive evidence:
Mechanism:
Scope/generalization:
Main limitation:
Why now:
One-sentence central claim:
```

If any line is vague, fix it before writing polished prose.

## Central Claim Test

The central claim should be:

- Specific enough to be falsifiable.
- Broad enough to matter beyond one setup.
- Supported by the strongest evidence in the manuscript.
- Easy to restate in one sentence.

Weak central claim:

```text
We studied X and found several interesting properties.
```

Stronger central claim:

```text
X redirects Y through Z, revealing a controllable mechanism for W.
```

## Paper Arc

Use this default arc:

1. Field problem: name the important unsolved question.
2. Limitation: identify the assumption, bottleneck, or missing evidence.
3. Hypothesis: state what the authors suspected.
4. Approach: explain the decisive design, not every procedural detail.
5. Evidence: order results by claim strength.
6. Mechanism: show why the result happens.
7. Generality: show scope across models, systems, datasets, or conditions.
8. Implication: state what becomes possible or what must be revised.
9. Limitation: mark boundaries honestly.

## Section Order For Drafting

When starting from scratch:

1. Sketch figures and claim-evidence matrix.
2. Draft Results around the figures.
3. Draft Conclusion or final Discussion message.
4. Draft Introduction after the contribution is clear.
5. Draft Abstract last.

For some engineering or applied manuscripts, a practical order is:

```text
system/process description -> metrics -> Results and Discussion -> Conclusion -> Abstract -> Introduction refinement
```

Write one complete rough draft before over-polishing local paragraphs. A complete draft exposes story gaps better than a perfect first page.

## Abstract Protocol

Use six moves:

1. Name the field problem.
2. Identify the unresolved gap.
3. State the approach or decisive test.
4. Report the key finding.
5. Explain the mechanism or interpretation.
6. State the implication and boundary.

Bad Abstract symptoms:

- It lists methods before the question is clear.
- It says "significant" without saying what changed.
- It uses "first" without literature verification.
- It ends with a generic application claim.

## Results Protocol

For each Results subsection, require:

```text
Subsection claim:
Question answered:
Evidence shown:
Figure panel:
Control or comparison:
Interpretation:
Link to next subsection:
```

If the subsection cannot be expressed as a claim, it is probably a method description or supplementary result.

## Discussion Protocol

Use the first Discussion paragraph to state the answer to the paper's central question. Use later paragraphs to place it in the field.

Recommended sequence:

1. Main finding in restrained form.
2. Mechanism or explanatory model.
3. Comparison with existing work.
4. Generality and boundary.
5. Implication.
6. Limitation and next test.

## Introduction Ending

Use the final Introduction paragraphs to do four jobs:

- Define the unresolved gap.
- Explain why existing work cannot answer it.
- State the approach.
- Preview the contribution and paper structure.

Avoid a literature dump. Every citation cluster should move the reader toward the gap.

## Results Design

Each Results subsection should answer one question:

```text
Question -> experiment/analysis -> result -> interpretation -> next question
```

If a result does not support the central claim, move it to supplementary material, use it as a control, or remove it.

## Story Failure Modes

- The paper has several results but no central question.
- The title and Abstract imply a broader claim than the Results support.
- The Introduction promises a mechanism but Results only show association.
- The Discussion introduces applications that were never tested.
- The most decisive result is hidden in a later figure or supplement.
