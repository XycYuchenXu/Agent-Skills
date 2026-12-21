---
name: project-organization
description: '目录组织/新建项目/整合/收尾 Repo layout, consolidate docs/code · 任务收尾/证据交接/目录瘦身/文档合并'
license: CC-BY-NC-SA-4.0
---
# Project Organization

**适用范围** 决定项目里各内容的位置——从第一次提交起就适用：新建项目或新研究方向时、决定是否需要新文件/目录/模块/顶层目录时、新增第二个实验或第二种语言时、目录已经开始走样时、或布局与项目实际形态不再匹配时。涵盖默认形态、区分"归档习惯"与"有依赖的结构"、让每个东西停在其内容所描述的层级，以及修复已积累会话/轮次/阶段杂物的目录树。整理、清理及开发成果并入现有结构时均执行下列规则，合并和收尾细节见对应指南。

细分任务按需选读（下文的适用条件优先）　[任务收尾](references/task-closeout/guide.md) · [证据交接](references/task-closeout/references/evidence-handoff.md) · [目录瘦身](references/task-closeout/sections/lean-tree.md) · [文档合并](references/content-consolidation/references/merge-analysis.md)

正文未列出具体入口时，按任务检索 [参考目录](REFERENCE_INDEX.md)，只读相关文件，遵守下文的必读条件与限制。

Apply a compact, continuously maintained project. Organize by **topic and function**, not by agent session, round, date, or implementation history. Respect explicit project requirements over this default.

This is a **standing** discipline, not a rescue. You apply it when creating the first directory, when deciding whether something deserves a new file, when adding a second experiment — not only when a tree has become a mess. A tree that is organized as it grows never needs the large repair that the last section describes.

This skill decides **where things live**. For folding/consolidating overlapping docs or code, see [references/content-consolidation/guide.md](references/content-consolidation/guide.md); for wrapping up persistent-state tasks cleanly, see [references/task-closeout/guide.md](references/task-closeout/guide.md); for large destructive changes, see `safe-destructive-changes`.

## Cleanup and integration

- **Delete obsolete files by default.** On every reorganization or cleanup, including routine integration of finished development into the existing tree, follow affected dependencies from code and configuration through generated outputs, figures, tables, drafts and writeups. Merge useful material, redirect consumers, verify replacements, then delete all outdated, retired or superseded files in scope and prune empty directories. Skip backup copies and archive moves. Keep only items with a concrete current use, required evidence or an explicit retention obligation. Check uncertain dependencies before deleting.
- **Everything in development is revisable.** Revise decisions, protocols, code, results, prose and layout as needs change. Do not introduce or enforce locks, freeze flags, unlock steps or approval gates based on past status. Remove obsolete workflow gates during cleanup. When assumptions change, regenerate affected results and update claims so readers can tell which method produced each result.
- **Document the current project.** Update instructions, paths and substantive conclusions. Keep cleanup and other side-work details in the chat. Do not add execution reports, deletion inventories or lengthy process narratives to project files, including existing READMEs and topic notes. Include details only in necessary handoff or memory documents or when explicitly requested.

## The default shape

- A root README as the navigation and execution entrypoint.
- Independent research directions in named topic directories, each holding what it needs.
- Shared code once at project level, never copied into each topic.
- Documents named for their subject — `geometry.R`, `set_calibration.md` — not `round3`, `latest_final_v2`.
- Required archives consolidated by topic, one notes document per topic, flat scripts and results.
- Code: pure modules with one entrypoint, path resolution by name, no positional root arithmetic.

Do not create empty scaffolding, and do not introduce a parallel tree or a `core/` layer for a small project. A compact shared module is fine when it improves cohesion; do not force unrelated functions into one giant file.

## The decisions you make while a project is growing

Most bad structures are not caused by one bad restructuring. They are caused by a hundred small unremarkable choices, each locally reasonable. These are the ones that compound.

**A new session, round, or stage does not need a directory.** It is the most natural thing in the world to make one — "this is what I'm working on now" — and it is the single largest source of structure that encodes *when* rather than *what*. Put the new work into the topic directory it belongs to, and let its name say what it is.

**A new version is not a new file.** `DESIGN_v4.md` beside three others is history recorded as structure. Revise the document; if the change is worth explaining, explain it inside.

**A new experiment is a new topic directory only if it is a distinct study.** If it is a variation on an existing one, it belongs inside that study's `experiments/` or configuration. Ask what would be *lost* by putting it in the existing place — usually nothing.

**A second language needs a reason.** Two parallel trees (`R/` and `scripts/`) that do the same work are a fork in the project's identity, not a feature. Pick one as primary and say why the other exists.

**Shared code goes up, not sideways.** The first time you need a function in a second place, it earns a project-level home. Copying it into the second topic is how a project acquires five versions of the same helper.

**Parallel per-topic folders are a question to ask, not a layout to accept.** Once several topics each have their own `scripts/` and `src/`, ask the question directly: is there duplication between them, do they call each other, is any of it project-generic? Per-topic folders that hold *topic-specific* code are right. Per-topic folders that each re-implement the same helpers, or that both exist because two people started two ways, are a cross-topic consolidation waiting to happen — with the shared part lifted to the project level and only the genuinely topic-bound remainder left in place.

The same question applies to data and documents: content that several topics need is not really any one topic's, and belongs where they can all reach it.

**New output goes to the destination that already exists.** Not an "outputs from this session" folder. If there is no natural home, that is a finding about the project's structure — record it rather than inventing a location.

The test underneath all of these: **does this name describe what the thing is, or when/how it was made?** Structure that answers "what" survives; structure that answers "when" is a filing convention waiting to be flattened.

## Which folders are filing conventions, and which are the content

This judgement decides both whether to create a directory and whether to remove one, and getting it wrong in either direction is the expensive error.

Directories that exist only because a session, round, or date happened are **not organization**. Their content **re-homes by subject**, which is the point.

But some directory structure *is* the content:

- A package layout an import system depends on.
- A study directory whose name is the study's identity.
- A per-stage folder where each stage is a separately pre-registered protocol.

Distinguish "this folder is a filing convention" from "this folder is a scientific or engineering object". Do not create the first; preserve the second.

Corollary: **protocol identity distinguishes studies; round snapshots duplicate project state.** Keep non-colliding functional names and protocol/source identifiers for retained studies. Do not overwrite different evidence still needed for publication or active work; separately review obsolete nonpublication results for retirement.

## Keep things at the level their content describes

A good structure has every file sitting at exactly the level its content describes — no deeper, no shallower. Two opposite moves both serve this, and both are available to you while writing, not only during a repair:

- **Merging upward** — three stage reports that are really one experiment report.
- **Extracting and re-homing** — content only *loosely* about its current folder and squarely about a global topic (a shared theory note, a cross-cutting evidence table) belongs at the level it actually describes.

Organizing is one pass; settling is at least two. After the first pass, look again at what you produced: the first tends to leave one file per original topic, and the second asks whether those topics are themselves aspects of one larger thing.

## Code layout targets

A tree where every module is a script is a tree with no library. **From many executables to one.** Count the scaffolding before deciding:

- How many lines sit *inside* `main()` rather than in named functions?
- How many modules have an entry-point guard, and of those, how many does anything else import?
- If most `main()` bodies are the same ritual (locate output, load, aggregate, hash, save, print) with different column names, they are one program wearing many filenames.

The end state:

- **Every module is import-safe.** Importing it defines names and does nothing else.
- **One entry point** owns all dispatch, keyed by operation name. The name that used to be a filename becomes an argument: `summarize_anchor.py` → `main.py do summarize-anchor`.
- **Path resolution is centralised.** One module maps a project name to its root, so no module derives a root by counting `parents` from its own location. Depth arithmetic breaks the moment the tree moves; name lookup does not.
- **Executables remain executable only where the entry point is the interface**: a public CLI, a subprocess worker invoked by name, and test modules a runner discovers.
- **Never flatten a package that is imported as a package.** Count import sites per package name; dozens of `from <pkg>.<mod> import X` sites are the contract.
- **Rename last, and rename to the effect.** A prefix that no longer selects anything is noise; a prefix that does select something is a package, and packages stay directories.

Write it this way from the start. A tree that begins with one entry point and import-safe modules never needs the "many executables to one" migration.

## Retain results for publication or a current use

A result is not permanent merely because it is valid, independent, negative, or listed in a manifest. During authorized cleanup, identify its actual role in the current manuscript, supplements, reproducibility bundle, or an explicit active dependency. A mention in historical notes is not a publication commitment.

- **Protect publication evidence.** Retain the complete evidence needed to reproduce claims, figures and tables actually cited or selected for the manuscript or supplements: necessary inputs, parameters used/protocols, code/source provenance, and complete relevant outcomes. Do not remove inconvenient observations or rewrite scientific criteria. Distinguish a selected supplement from a vague promise to put all history there.
- **Retain active work temporarily.** Keep data still needed for a specific repair, comparison or decision, with a stated purpose and reassessment trigger. One or two recent exploratory batches can be a useful working buffer, not a universal minimum or a new round directory structure.
- **Retire nonpublication results on substantive review.** Both successful and failed studies may be deleted when no longer selected for publication or needed by active work. Independent findings and informative failures can lose their current purpose. Preserve only a concise explanation that still helps the maintained topic notes; do not recreate every retired table as an archive or summary.
- **Use cadence as a prompt, not a command.** Reassessment after two substantive research updates is one reasonable option. Do not turn an illustrative two-round window into automatic deletion, mandatory waiting, invented version counters, or permission to remove cited evidence. Review sooner when a study is abandoned or superseded, and again when publication scope or an active dependency changes.
- **Keep maintenance output small.** Normally retain the latest useful audit/control result per check family. Delete superseded green receipts, execution logs, unused plots and redundant derived output unless needed for publication, regression diagnosis or an explicit provenance obligation. A successful audit is not itself a scientific finding.
- **Resolve dependencies honestly.** Update required provenance for retained runs. Exact duplicates require byte equality; nonpublication retirement is deliberate disposal, not numerical equivalence or lossless preservation. Update consumers, links, reports and export tools together.
- **Verify the protected scope.** Compare retained evidence against the pre-change baseline, confirm intended deletions and repaired readers, and rerun affected checks. A historical summary verifies a review record, not a fresh execution. If a retired study later enters a paper, regenerate and validate its full evidence before citing it. Do not rerun unchanged simulations just to justify removing clutter.

## When a tree has already drifted

Everything above is preventive. This section is the recovery mode, for a tree that already accumulated session, round, or stage clutter — and it is deliberately last, because reaching it is a signal that the standing discipline was not applied.

Recovering is a **bulk, hard-to-reverse operation**, not a routine edit. Three consequences:

- The rules in `safe-destructive-changes` bind: baseline before the first move, prove each removal safe in one sentence, build alongside then remove, decide the rollback first.
- **Read everything in scope before changing anything.** Layout decisions made from filenames or headings are the main cause of content loss.
- **Grep for the literal name of every directory you rename**, not just its importers. A directory name used as a string in code is a hidden dependency.

Two invariants hold in every mode:

- **A structural change expires the previous verification.** Re-run the invalidated subset and report commands, exit codes, and observed counts — not a reference to an earlier green. See `verification-discipline` for scope and `verification-discipline` for whether the result means anything.
- **Protect needed evidence and honest provenance.** Sealed paths and independent findings are not permanent retention commands. Apply the publication/current-use review above, summarize deletions in chat, and never claim deleted research remains reproducible from a historical note alone.

## Reference material

| File | Contents |
| --- | --- |
| [references/research-defaults.md](references/research-defaults.md) | Worked example layout, R-first scientific defaults, language-migration discipline |

## Finish

Update loaders, paths, commands, document links, output consumers, and provenance mappings together. After intermediate edits and before handoff, rerun only the stages and checks needed to refresh affected outputs and verify the changes. Reuse still-valid results without locking them. Run the full pipeline only when necessary or explicitly requested. Verify retained evidence is still accessible. Remove abandoned scaffolding and redundant copies only after references are repaired. Report the actual structure and the validation limits.

For end-of-task maintenance, use `project-organization`. For merge decisions, use `project-organization`. For baseline, removals, staging, and rollback, use `safe-destructive-changes`.
