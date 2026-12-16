---
name: code-review
description: '代码审查/极简代码/内存泄漏 PR/diff bugs, edge cases, Karpathy minimal edits · 过度工程/越界错误/useEffect'
triggers:
- review (my |the |this )?code
- code review
- audit (my |the |this )?code
- look for bugs
allowed-tools: Read, Grep, Glob, Bash
license: CC-BY-NC-SA-4.0
---
> 🌐 **Language:** All user-facing output must match the user's language. Code, paths, and commands stay in English.

**适用范围** 资深工程师级代码审查与架构重构建议：针对代码可读性、边界异常处理、内存泄漏与安全漏洞提供落地改进方案。 适用场景与触发词：代码审查, code review, 代码异味排查, 架构设计评审, 潜在bug审查。

细分任务按需选读（下文的适用条件优先）　[Karpathy/过度工程](references/karpathy-guidelines.md) · [越界错误/useEffect](checklist.md)

Perform a technical code review focused on finding real bugs and issues. For minimal-diff, anti-overengineering discipline when writing or refactoring code, see [references/karpathy-guidelines.md](references/karpathy-guidelines.md).

## Step 1: Load Context

Read `CLAUDE.md` or `AGENTS.md` to understand project standards and patterns.

If `.agents/guides/` exists, read any guides relevant to the files being reviewed (e.g. `@.agents/guides/api-guide.md` when reviewing API changes). These guides define the expected patterns for specific task types.

If `.agents/guides/review-checklist.md` exists, read it and apply the project-specific checks it defines in addition to the standard checks. Project-specific checklists cover framework gotchas and domain anti-patterns unique to the project (e.g., grid stale closures, route ordering).

## Step 2: Identify Changed Files

```bash
git diff --stat HEAD
git diff HEAD
git ls-files --others --exclude-standard
```

Cover each changed or new source file beyond the diff, reading large files in sections. Respect project exclusions and state any unreviewed scope.

## Step 3: Analyze for Issues

Apply the full checklist in `checklist.md` (same directory). It covers:

1. Logic errors (stale closures, unhandled rejections, missing deps)
2. Security (secrets, injection, input validation, multi-tenant auth)
3. Performance (N+1, re-renders, memory leaks)
4. Code quality (DRY, naming, types)
5. Pattern adherence (project conventions)
6. Route & middleware ordering

Read `checklist.md` before reviewing so you apply every category.

## Step 4: Verify Issues Are Real

Before reporting, confirm each issue is legitimate:
- Run relevant tests if applicable
- Check if the pattern is intentional based on context

## Step 5: Output Report

For a read-only review, return findings inline. For a requested file, use the specified destination or default to `.agents/code-reviews/[descriptive-name].md`.

**Format for each issue:**

```
severity: critical | high | medium | low
file: path/to/file.ts
line: 42
issue: [one-line description]
detail: [why this is a problem]
suggestion: [how to fix it]
```

If no issues found: "Code review passed. No technical issues detected."

**Rules:**

- Be specific — line numbers, not vague complaints
- Focus on real bugs, not style preferences (linting handles that)
- Flag security issues as `critical`
- Suggest fixes, don't just identify problems

## Next Step

Report a saved path only after checking the file exists. The example below applies only to a saved review in a host with the named external integrations installed. Otherwise give the applicable next step directly.

> "Code review saved to `.agents/code-reviews/[name].md`. If issues were found, run `/hopla:code-review-fix .agents/code-reviews/[name].md` to fix them. If the review passed clean, proceed to the `execution-report` skill."
