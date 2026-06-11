---
description: Open this project's output/ folder in the file manager (Ubuntu)
argument-hint: "[subfolder]   e.g. pdfs"
allowed-tools: Bash(/home/artisan/code/prints-for-child/open-output.sh:*)
---

Open the project's generated `output/` folder in the file manager. This runs now:

!`/home/artisan/code/prints-for-child/open-output.sh $ARGUMENTS`

That is the entire task — just confirm to the user that the folder opened, then stop.
Do not read files, build, or do anything else. (A subfolder argument like `pdfs` opens
`output/pdfs/`.)
