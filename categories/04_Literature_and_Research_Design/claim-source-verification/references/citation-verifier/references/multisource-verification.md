# Multi-source reference verification (method reference)

Absorbed from `nature-ref-verifier` on 2026-10-20. The verification *action* is owned by
`claim-source-verification` (citation-verifier module); this file keeps the cross-source field-comparison method, so nothing is lost.
Load it only for a batch bibliography pass or when a field-level mismatch needs adjudication.

## Step 0 — cheat first: DOI resolvability

For every entry with a DOI, request `https://api.crossref.org/works/<DOI>` **before anything else**:

- request returns 404 → the DOI itself is wrong (highly suspicious number);
- request returns 200 → compare the returned title/authors/volume/issue/pages with the entry; a
  mismatch is "DOI points at a different paper".

One request catches the most common real error class: in a 35-entry audit, 7 of 9 errors were this
kind.

## Sources and coverage

| Source | Papers it covers | Typical coverage |
|---|---|---|
| **Crossref** | foreign journal articles with a DOI | ~70% (older IEEE, Chinese journals often missing) |
| **IEEE Xplore** | IEEE journals/conferences | fallback when an IEEE DOI 404s |
| **WebSearch (Bing/Google)** | entries with no DOI or no source | fallback |
| **CNKI / Wanfang** (kimi-datasource / webbridge) | Chinese journals, theses | required for Chinese sources |
| **Zotero local library** (zotero-mcp) | already-imported items | fast comparison with existing data |

Query strategy: DOI → Crossref first; on failure degrade to title+author web search.
Batch strategy: over 20 entries, split into groups of 10–15 for parallel subagents and merge. A
35-entry pass finished in one round-trip with 3 parallel subagents; serial is an order of magnitude
slower.

## Field comparison matrix

### Critical (must fix)

| Check | Description | Typical case |
|---|---|---|
| Author **name/order** mismatch | first author differs, order reversed, fabricated | Smogavec→Leckebusch; Vainikainen→Mikhnev |
| **Missing author** | entry lists fewer authors than the publisher record (common for 5+ author papers) | TGRS 2019 PCA paper misses 5th author Ge |
| **Page** difference ≥5 | pages do not match at all | Noon: 1309-1319→1444-1449 |
| **Article-number letter** misread | letter written as a look-alike digit (T/7, l/1, O/0) | SPIE 101880T read as 1018807 |
| **Title core terms** mismatch | beyond case/punctuation | Iwasaki T→Wu K H |
| **DOI points at another paper** | DOI resolves but title/author do not match | Abidi 1995: 10.1109/4.482157→10.1109/4.482187 |

### Warning (verify)

| Check | Description |
|---|---|
| **Volume-year ≠ DOI-year** | volume year differs from the year encoded in the DOI or online date |
| **Early-access metadata drift** | after Early Access → issue, volume/issue/pages/year change; **trust the current Crossref value** |
| Missing/extra middle initial | "Rabiner L" vs "Rabiner L R" |
| Missing issue number | volume present, issue absent |
| Page offset ≤4 | small difference |
| Publisher-name variant | "IET" vs "IEE" (historical rename) |

### Info (note only)

Title case vs sentence case; journal abbreviation vs full name; punctuation/conjunction
differences (`and` vs `&`).

## Confidence verdict per entry

| Verdict | Meaning |
|---|---|
| ✅ Verified | sources agree, no change |
| ⚠️ Check suggested | a Warning-level difference, needs human judgement |
| ❌ Needs fix | a Critical-level difference, must be corrected |
| ❓ Unverifiable | no source can confirm it (internal report, old thesis) |

## Output formats

Markdown summary:

`@markdown
## Verification result: 56 references

- ✅ Verified: 42
- ⚠️ Check suggested: 8
- ❌ Needs fix: 4
- ❓ Unverifiable: 2

### ❌ Must fix
| # | Problem | Current | Correct | Source |
|---|---------|---------|---------|--------|
| [6] | wrong author | Smogavec P | Leckebusch J | Wiley |

### ⚠️ Verify
| # | Problem | Detail |
|---|---------|--------|
| [18] | volume-year / DOI-year mismatch | volume 2025, DOI 2024 |
`@

Also supported: a corrected `.bib` (BibTeX patch), and a Zotero update instruction list.

## Zotero write paths

- **Zotero 7 local HTTP API (localhost:23119) is read-only** — writes return 501; zotero-mcp-style
  wrappers fail mostly here. Detect with a direct `curl --max-time` probe.
- **Batch writes: pyzotero in Web mode** (userID + API key, full CRUD, built-in 429 backoff).
- Without a key, the local `/connector/saveItems` endpoint can **add** items (cannot edit existing ones).
- Editing `zotero.sqlite` directly only with Zotero closed, and it needs manual multi-table maintenance —
  last resort.
- Before fixing, confirm the item exists in the library: an empty title search means the entry came
  from elsewhere (e.g. a reference-manager CSV) and Zotero needs no fix.

## Known limitations

| Limitation | Response |
|---|---|
| Chinese DOIs are not in Crossref | degrade to CNKI/Wanfang (webbridge or WebSearch) |
| Old IEEE DOIs return 404 | search IEEE Xplore directly |
| Theses have no DOI | verify title+author+year in CNKI/Wanfang/ProQuest |
| Product manuals/patents | do not verify metadata; confirm the source is reachable |
| Google Scholar misses some entries | switch engines (Bing, Baidu Scholar, Semantic Scholar) |

## Optional environment

`pyzotero[cli]` (recommended Zotero read/write channel), `zotero-cli`/`zotero-mcp` (local wrappers,
less stable), `kimi-datasource` (scholar), `kimi-webbridge` (logged-in CNKI), basic WebSearch/FetchURL
(general fallback).
