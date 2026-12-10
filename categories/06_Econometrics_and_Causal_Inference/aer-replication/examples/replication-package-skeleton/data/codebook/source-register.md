# Source register

> One row per raw file. data/raw/ must be byte-identical to what the provider delivered.

| File in data/raw/ | Original name | Provider | Version / date | Retrieved | License / DUA | Checksum (sha256) | Used by |
|---|---|---|---|---|---|---|---|
| <file> | <name> | <provider> | <version> | <YYYY-MM-DD> | <terms> | <hash> | code/01_clean.do |

## Transforms

| Raw file | Intermediate file | Transform | Row counts (in -> out) |
|---|---|---|---|
| <file> | <file>_clean | <merge / filter / recode> | <N -> M> |
