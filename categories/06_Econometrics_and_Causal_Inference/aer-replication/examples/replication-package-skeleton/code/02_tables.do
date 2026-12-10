* Intermediate -> output/tables. One block per exhibit, named after the table number.
use "$interim/<source>_clean.dta", clear
* ... estimation ...
* esttab using "$tables/table1_main.tex", replace booktabs
