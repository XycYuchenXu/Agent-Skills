# Replication package: <paper title>

> Template. Fill every section; the AEA Data Editor rejects packages with an empty section.
> Delete the angle-bracket prompts, keep the headings.

## 1. Overview

- **Paper:** <authors, title, journal, year, DOI>
- **Replication scope:** <which tables/figures are reproduced>
- **Result:** <fully reproduced / partly reproduced — which exhibits differ>

## 2. Data availability

| Dataset | Source | Access | Notes |
|---|---|---|---|
| <name> | <provider / DOI> | <public / restricted / licensed> | <DUA, embargo, contact> |

## 3. Citations for data

<Full citation per dataset, with version and access date.>

## 4. Computational requirements

- **Software:** <Stata 18 / R 4.4.1 / Python 3.12>, packages pinned in <lockfile>
- **Runtime:** <approx. minutes on a 4-core laptop>
- **Storage:** <GB>

## 5. Instructions

1. Install <software + packages>.
2. Put raw data in data/raw/ exactly as delivered (no edits in place).
3. Run run_all.do from the package root; it writes to data/intermediate/, output/, logs/.

## 6. List of programs

| File | Purpose |
|---|---|
| run_all.do | master script: runs 00 -> 99 in order |
| code/00_setup.do | paths, package versions, seeds |
| code/01_clean.do | raw -> intermediate |
| code/02_tables.do | intermediate -> output/tables/ |
| code/03_figures.do | intermediate -> output/figures/ |

## 7. Results

| Exhibit | Produced by | Matches paper? |
|---|---|---|
| Table 1 | code/02_tables.do | yes |
| Figure 2 | code/03_figures.do | yes |

## 8. License

Code: see LICENSE. Data: governed by the source terms listed in Section 2.
