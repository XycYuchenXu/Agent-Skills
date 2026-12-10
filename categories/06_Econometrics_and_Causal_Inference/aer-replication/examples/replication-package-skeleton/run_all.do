* Master script: runs the whole pipeline from the package root.
* Keep it boring: one line per stage, no hidden state, no interactive prompts.
clear all
set more off

global root "`c(pwd)'"
do "$root/code/00_setup.do"

do "$root/code/01_clean.do"
do "$root/code/02_tables.do"
do "$root/code/03_figures.do"

di "Done. See output/ for exhibits and logs/ for the run log."
