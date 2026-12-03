# NAO / HRI research knowledge base

A structured, searchable knowledge base for the Revocable Facilitation Authority (RFA) project. Purpose: any writing task (related work, design rationale, methods, reviewer response) can be assembled by looking up cards here instead of re-reading 30,000 words of prose.

## Structure

```
knowledge-base/
├── README.md              this file
├── INDEX.md               master table: all papers × dimensions (start here)
├── papers/
│   ├── P01–P10            the 10 CCF-A deep-reading corpus (structured cards)
│   └── N01–N10            newly searched 2023–2026 papers (structured cards)
├── concepts/
│   └── INDEX.md           cross-index: 8 concepts × which papers support / leave open
├── methods/
│   ├── study-designs.md   reusable designs, samples, tasks from the corpus
│   ├── measures.md        every metric used in the corpus, with source
│   ├── coding-schemes.md  discourse coding and IRR practice
│   └── simulator.md       NAO 6 simulation decision (see also 04-experiment/simulator-selection.md)
├── writing/
│   ├── related-work-blocks.md   ready-to-adapt English paragraphs
│   ├── claims-ledger.md         claim → evidence → status (writing-time hard constraint)
│   └── reviewer-responses.md    anticipated objections + evidence-based answers
└── hardware/
    └── nao6.md            NAO 6 capabilities, constraints, SDK paths
```

## Card schema (all `papers/*.md`)

YAML frontmatter: `id, citation, venue_tier, year, robot_platform, study_type, sample_size, has_nao, nao_capability_used, topics, evidence_level`.

Body sections: `Research object / Method / Experiment / Key findings / Design patterns we can reuse / Claims this paper can support / Differentiation from RFA / Citation sentence`.

## How to use this as an expert system

1. **Writing related work** → `concepts/INDEX.md` finds the papers that own each concept; `writing/related-work-blocks.md` gives draft paragraphs; check `writing/claims-ledger.md` before asserting novelty.
2. **Designing a study** → `methods/study-designs.md` + `methods/measures.md`; sample sizes are real numbers from the cited papers, not guesses.
3. **Responding to a reviewer** → `writing/reviewer-responses.md` maps each likely objection to the strongest card.
4. **Checking a claim** → `writing/claims-ledger.md` gives Claim/Evidence/Status; never promote a `needs evidence` claim in the paper.

## Evidence discipline (non-negotiable)

- `evidence_level: review` cards support statements about **what the field has/has not done**, not about effect sizes.
- `evidence_level: empirical` cards support statements about **what happened in that study**, with the stated sample.
- A card marked `abstract-only` must never be cited for a specific number or condition count.
- "No paper in this corpus does X" is the correct phrasing; "nobody does X" is not.

## Relation to other project files

- Deep prose readings (human-oriented): `../nao-robot-papers/analysis/` (10 × ~3000 words) and `../01-reading/` (6 notes + review).
- This knowledge base is the **machine-usable structured layer** on top of those; cards cite the prose reports where detail is needed.
- Gap argument and 3 ranked proposals: `../04-experiment/topic-selection-report-2026-12.md`.
- Full paper draft: `../05-paper/`.
