# Honest reporting

Operational detail for [../guide.md](../guide.md). The four-question handoff format lives in `project-organization`; this file covers what makes the *content* of those answers trustworthy.

## The baseline that makes "nothing was lost" checkable

To report "nothing was lost" and "nothing changed unexpectedly", you need something to compare against. Capture, before the work:

- **Inventory** — every affected path with its content digest.
- **Behaviour** — pass/fail **and count** for each check you will re-run.
- **Known-bad list** — what was already failing, stale, or unsatisfiable.

The third item is the one people skip and the one that saves them. Without it, a pre-existing stale pin looks like new damage, and a real regression can hide inside a list of things you assumed were always broken.

Then report:

- **Absences**, itemised, each with its reason. Anything absent and not on the list is a real loss.
- **Changes**, enumerated exhaustively rather than sampled. "Nine files differ, all by design" with a table is a verification; "the important files are unchanged" is not.
- **Counts reconciled old → new**, per destination, summing to the original total.

## Keeping evidence honest

**Do not fabricate or imply provenance.** No invented hashes; no implication that old results came from new code. Verify a digest or omit it.

**Preserve valid failures and negative results.** A failed gate, an empty result, and an inconclusive study are evidence. Marking them passed — or removing them because they are unflattering — is the most serious reporting failure there is.

**Mark superseded interpretations with their correction reason.** A reader must be able to tell a claim that was withdrawn from one that was never made, and why.

**Separate the three kinds of claim**: proof, numerical evidence, and unresolved hypothesis. Keep the boundaries visible.

**Invalidate derived outputs, or label them.** When an input, method, parameter, or code change invalidates a computation, either re-run it within scope or mark the output explicitly stale and unverified. A stale number presented as current is worse than a missing one.

**Keep frozen protocols and source labels intact.** Use a distinct study identity for materially changed experiments instead of overwriting evidence, and do not rewrite an old manifest to make old outputs look like they came from new code.

## Known-unfixable and pre-existing items

Two categories that must be stated rather than silently absorbed:

- **Sealed records that can never re-pass.** A manifest that hashes the directory it writes itself into is permanently unsatisfiable. Label it a sealed snapshot record; do not present it as a live gate, and do not present it as newly broken.
- **Pre-existing defects.** Things already stale or failing before the work. State them so they are not read as damage you caused — and so they are not quietly forgotten.

## Reporting limits

State, in the handoff:

- What was verified, by which command, and what the observed result was.
- What was **not** verified, and why.
- Whether the verification was independent. The agent that performed the work is **not** a second pair of eyes, however well scripted the checks.
- Known-failing and known-stale items, so they are not mistaken for new damage or new health.
- That a semantic merge is not line-reconstructible: a reader wanting an exact historical wording must consult the preserved original, because the merged document is a rewrite.
- If a removal would have required rewriting a sealed manifest, that you did not do it and why.
