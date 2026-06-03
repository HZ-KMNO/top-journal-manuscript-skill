# Top-Journal Taste Training

Use this reference when judging whether a project is ready for a top journal, choosing a target journal, or training the user's editorial eye.

## Start With The Journal Standard

Do not treat "top journal" as a vague ambition. Identify the target journal or journal family, then check its official criteria when concrete submission advice is needed.

For broad top journals, test whether the work has:

- Field-level importance beyond a narrow technical improvement.
- A clean, memorable central claim.
- Evidence that changes how a reader understands a problem.
- A mechanism, theory, dataset, method, or phenomenon that others will reuse.
- A figure set that makes the contribution quickly legible.

For selective discipline journals, test whether the work:

- Solves or materially advances a recognized hard problem.
- Opens a new route within an established area.
- Introduces a method with substantial downstream impact.
- Has unusual intrinsic interest for the journal's readership.

## Novelty Classes

Classify the paper into one or more novelty classes:

1. New phenomenon or observation.
2. New mechanism explaining a known phenomenon.
3. New method, platform, or measurement capability.
4. New theory or unifying framework.
5. Critical problem solved or substantially advanced.
6. Counterintuitive result that overturns an assumption.
7. High-impact application enabled by a mechanism.
8. Generalizable dataset or resource.

If none apply, the project may still be publishable, but likely not as a top-journal story.

## Editorial Gate Model

Model the first editorial screen as four gates:

1. **Fit**: Does the manuscript belong to this journal's audience?
2. **Claim**: Is the main claim understandable in one sentence?
3. **Evidence**: Is there at least one decisive result that makes the claim believable?
4. **Stakes**: Would readers outside the immediate method or organism care?

If a project fails gate 1, suggest a better journal tier or audience. If it fails gate 2, fix the story before polishing. If it fails gate 3, recommend evidence. If it fails gate 4, narrow the target journal or broaden the implication with support.

## Journal Fit Matrix

Use this matrix for target selection:

```text
Journal/tier | Audience | Typical novelty | Evidence bar | Figure expectations | Likely desk-reject reason | Fit score
```

Scoring guide:

- 5: Direct fit; paper speaks to the journal's core audience and meets a recognizable novelty class.
- 4: Plausible fit; one weakness needs strengthening.
- 3: Risky fit; good science but audience or evidence may be too narrow.
- 2: Poor fit; specialty journal likely better.
- 1: Mismatch; target journal criteria do not match the manuscript.

## Top-Journal vs Good Specialty Journal

Use this distinction:

```text
Good specialty paper: solves a real problem for a defined community.
Top-journal paper: changes how a broader community thinks, measures, models, or acts.
```

Ask:

- Would someone outside the subfield cite this for the idea, not just the method?
- Does the paper challenge an assumption or open a path?
- Is there a figure or result that can be remembered?
- Is the contribution transferable?

## Taste Exercises

Use these exercises to train judgment:

- Paper marathon: collect 20-50 target-journal papers in the user's field and classify each by novelty class.
- Acceptance-criteria mapping: map each target-journal paper to one official criterion or editorial rationale.
- Blind abstract test: mix top-journal and strong non-top-journal abstracts with titles removed; ask the user or model to score likely journal tier, then compare with actual venue.
- Figure-first test: inspect only the figure set and captions, then infer the central claim; strong top-journal papers often pass this test.
- Rejection simulation: write the strongest editor rejection rationale, then identify what evidence or framing would answer it.

## Readiness Diagnosis

When judging a user's work, return:

```text
Target journal/tier:
Central claim:
Novelty class:
Best evidence:
Weakest link:
Likely editor question:
Likely reviewer concern:
Top-journal readiness: low / medium / high
Highest-leverage next move:
```

Be candid. Language polishing cannot compensate for an unclear contribution or missing evidence.

## Red-Team Exercise

Before recommending a top-journal submission, write the strongest possible rejection rationale:

```text
The manuscript is interesting, but it is not suitable for this journal because...
```

Then classify the rejection:

- not broad enough
- not novel enough
- evidence not decisive
- mechanism missing
- too incremental
- figures do not reveal the claim
- journal mismatch

Only after this red-team pass should the agent propose a submission strategy.
