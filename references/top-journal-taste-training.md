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
