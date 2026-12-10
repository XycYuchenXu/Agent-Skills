* Intermediate -> output/figures. Each figure must be reproducible from the intermediate files alone.
use "$interim/<source>_clean.dta", clear
* ... plot ...
* graph export "$figures/figure2_main.pdf", replace
