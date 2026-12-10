* Raw -> intermediate. Never edit files in data/raw in place.
* One block per source file; log row counts before and after each step.
use "$raw/<source>.dta", clear
* ... cleaning ...
save "$interim/<source>_clean.dta", replace
