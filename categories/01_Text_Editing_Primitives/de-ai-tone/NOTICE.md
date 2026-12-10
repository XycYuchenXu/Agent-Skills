# Third-party notice

This skill directory holds the evidence layer of the text-editing family. The
rewrite rules themselves live in the sibling atomic skills; each of those records
its own sources. Licences differ per portion.

## 1. Rule set and measurement code — MIT

`references/rules-zh.md` reproduces the body of the upstream `SKILL.md`
byte-for-byte (a provenance comment and one blank line are prepended). `references/RESEARCH.md` is
the upstream research write-up. `references/research-method.md` condenses it. The
three scripts under `scripts/` are upstream files, unmodified.

Source: [lieflat-less-ai-tone](https://github.com/larashero3-dotcom/lieflat-less-ai-tone)
Copyright (c) 2026 shiujan — MIT. Full text: `LICENSE`.

## 2. English pattern material — CC BY-SA 4.0 and MIT

The former local `writing-anti-ai` reference files were merged and then split by
object across `lexicon-deflation`, `rhetoric-repair`, `sentence-syntax-repair`,
`sentence-chain-repair`, `punctuation-discipline`, `heading-and-list-hygiene`,
`stance-and-posture-repair` and `register-conversion`. That material derives from:

- Wikipedia, *Signs of AI writing* (WikiProject AI Cleanup) — CC BY-SA 4.0.
  Share-alike applies to derived text.
- [skill-deslop](https://github.com/stephenturner/skill-deslop), Stephen D. Turner — MIT.
- [stop-slop](https://github.com/hardikpandya/stop-slop), Hardik Pandya — attributed.
- [tropes.fyi](https://tropes.fyi/), Ossama Hassanein — attributed.

Keep the CC BY-SA attribution when those portions are redistributed or adapted.

## 3. Chinese detection vocabulary — MIT Non-Commercial

`references/detection-scoring-zh.md` incorporates material derived from
[humanize-chinese](https://github.com/voidborne-d/humanize-chinese),
Copyright (c) 2026 voidborne-d (sway), licensed **MIT Non-Commercial**: personal,
academic, educational and non-commercial open-source use only; derivative works
must retain the restriction. **Do not use this file in a commercial product**
without clearing it with the original author.

The register table derived from the same source now lives in
`register-conversion/SKILL.md`; the same restriction applies to it.

The upstream licence is preserved next to this file as
`references/LICENSE-humanize-chinese.txt`; the Non-Commercial restriction travels with it.
(The upstream README was dropped from this repository to avoid shipping upstream prose;
see the upstream repository for the original text.)

## 4. What the rebuild changed

Nothing in §1 was edited. In §2 the material was deduplicated, labelled
`[tell]` / `[preference]` / `[register-dependent]`, and split by text object; claims
contradicted by the corpus study were reclassified rather than repeated. In §3 the
source's detector scores and rewrite advice that conflict with the corpus evidence
were rejected, and each rejection is recorded in the file itself.
