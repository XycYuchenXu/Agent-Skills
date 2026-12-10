* Paths, package versions, and seeds. Nothing here produces results.
global raw       "$root/data/raw"
global interim   "$root/data/intermediate"
global tables    "$root/output/tables"
global figures   "$root/output/figures"
global logs      "$root/logs"

* Seeds: set every random seed the pipeline uses, in one place.
global seed 20260101
set seed $seed

* Packages: pin versions in a lockfile and assert them here.
* ssc install reghdfe, replace
* which reghdfe
