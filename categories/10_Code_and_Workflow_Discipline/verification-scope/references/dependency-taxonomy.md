# What counts as a dependency

Two skills in this category ask the same underlying question from opposite ends: *has anything this thing relies on changed?* [incremental-verification](../../incremental-verification/SKILL.md) asks it **after** a change, to decide what to re-run. [pre-run-consistency-check](../../pre-run-consistency-check/SKILL.md) asks it **before** a run, to decide whether the program still matches its world.

Both need the same answer to "relies on **what**?" This file is that answer, stated once.

## The five kinds

A dependency is anything the work relies on implicitly. The list is deliberately broader than imports.

* **Settings / configuration** — `settings.json`, `settings.local.json`, config files, `.env`, environment variables, permission or sandbox settings, model or endpoint config, tool config, agent config directories.
* **Memory / standing instructions** — `CLAUDE.md`, `AGENTS.md`, memory files, rules, output styles, skills, hooks. These change behaviour without touching the code.
* **Data and schema** — input formats, column names, key names, API response shape, database schema, file paths and locations.
* **Libraries and environment** — dependency versions, interpreters and runtimes, OS, hardware (core count, GPU), installed tools.
* **Neighbours** — shared modules imported, upstream scripts whose outputs are consumed, build config, Makefiles, path constants.

The change does **not** have to be in the file under consideration. It is enough that a relevant *setting elsewhere* changed. The point is to catch work written against an older world.

## Cheap staleness signals, in order

Stop as soon as you have an answer. Cost rises steeply down this list, and the first item settles most cases.

1. **Freshness by timestamp.** Compare the artifact's mtime against the mtime of its likely dependencies. One command, highest value.
   ```bash
   for dep in CLAUDE.md AGENTS.md .claude/settings.json .env config.yaml pyproject.toml requirements.txt package.json Makefile; do
     [ -e "$dep" ] && [ "$dep" -nt "$prog" ] && echo "NEWER: $dep"
   done
   ```
2. **Version-control state.** `git status --porcelain`, `git log --oneline -n 20`, and `git diff --name-only <last-touch>..HEAD` filtered to exclude the artifact itself. Look for changes in config, memory, and convention files — not for changes to the artifact.
3. **Session hints.** A change may already have been announced in this session: a settings edit, a memory update, a skill install, a dependency install, a "note that X changed" message. That is your signal; no scanning needed.
4. **Known staleness markers.** A lockfile, a `.stale` marker, a build artifact older than its sources, a checksum sidecar the project maintains.

**The highest-authority signal beats the cheapest one.** If a run-log or manifest records a content hash or input versions, use that rather than mtime. Timestamps are a proxy; a recorded hash is the fact.

## The trap in the other direction

Timestamp reasoning invites a specific error: treating *recently touched* as *current*. An artifact is current relative to the code and inputs that produce it, not to its own clock.

A three-day-old output that the present code would reproduce identically is **correct**. An output regenerated one minute ago from a now-superseded config is **stale**. The test is causal, not temporal.

## Canonical type names

Two numbering schemes are in circulation. They collide — both have a "3" — so use the canonical names above and map:

| Canonical | Also called |
| --- | --- |
| Settings / configuration | dependency class 1; "settings" |
| Memory / standing instructions | dependency class 2; "memory" |
| Data and schema | dependency class 3; "data" |
| Libraries and environment | dependency class 4; "environment" |
| Neighbours | dependency class 5; "code neighbours" |
