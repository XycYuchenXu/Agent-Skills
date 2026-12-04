# LaTeX Templates & Compilation Guide for ML/AI Conferences

> **Important**: Never reuse a prior year's `.sty` / `.bst` template files (which can cause desk rejection). Always download the target edition's official author kit from the venue's website or official repository before preparing a submission.

## Official Template Portals & Retrieval Channels

| Conference | Official Portal / Git Repo | Recommended Search / Retrieval Channel | Typical Style Package Pattern |
|---|---|---|---|
| **ICML** | https://icml.cc/ | Search `site:icml.cc "<YYYY>" "AuthorInstructions" OR "style files"` or Overleaf official ICML template | `icml<YYYY>` (`\usepackage{icml<YYYY>}` / `[accepted]`) |
| **ICLR** | https://iclr.cc/ · https://github.com/ICLR/Master-Template | Clone/download target `<YYYY>` branch or release from `ICLR/Master-Template`, or search `site:iclr.cc "<YYYY>" "AuthorGuide"` | `iclr<YYYY>_conference` (`[submission]` / `[final]`) |
| **NeurIPS** | https://neurips.cc/ | Search `site:neurips.cc "<YYYY>" "PaperInformation/StyleFiles"` or Overleaf official NeurIPS template | `neurips_<YYYY>` (`\usepackage{neurips_<YYYY>}` / `[final]`) |
| **ACL / EMNLP / NAACL** | https://github.com/acl-org/acl-style-files · https://aclrollingreview.org/ | Clone or download latest `main` directly from `acl-org/acl-style-files` (rolling evergreen repo) | `acl` (`\usepackage[review]{acl}` / `\usepackage{acl}`) |
| **AAAI** | https://aaai.org/ | Search `site:aaai.org "Author Kit" "<YYYY>"` (AAAI enforces strict layout/package rules; read the Author Kit README carefully) | `aaai<YYYY>` (`\usepackage[submission]{aaai<YYYY>}` / `\usepackage{aaai<YYYY>}`) |
| **COLM** | https://colmweb.org/ · https://github.com/COLM-org/Template | Check latest release/edition directory in `COLM-org/Template` | `colm<YYYY>_conference` (`[submission]` / `[final]`) |

### Template Verification Checklist After Download

1. Confirm the `.sty` running header/footer matches the **target edition year** (never submit with a prior year's header);
2. Confirm submission vs camera-ready package option (`[submission]` / `[review]` / `[final]` / `[accepted]`);
3. Check the target edition's CFP for newly added or modified mandatory sections (paper checklist, LLM disclosure, broader impact, limitations, ethics);
4. Smoke-compile the official template's sample `.tex` (`latexmk -pdf`) before migrating manuscript sections.

## Typical Page Limits Summary

> Typical recurring limits are shown below; always verify the exact page limit, camera-ready allowance, and mandatory sections (e.g., checklist, broader impact, limitations, LLM disclosure) against the target edition's Call for Papers (CFP).

| Conference | Typical Submission | Typical Camera-Ready | Notes |
|---|---|---|---|
| **ICML** | 8 pages | 9 pages | Unlimited refs/appendix |
| **ICLR** | 9 pages | 10 pages | Unlimited refs/appendix |
| **NeurIPS** | 9 pages | 9 pages | Checklist outside limit |
| **ACL** | 8 pages (long) | varies | Limitations section mandatory; unlimited refs/appendix |
| **AAAI** | 7 pages | 8 pages | Strict style compliance; unlimited refs/appendix |
| **COLM** | 9 pages | 10 pages | Unlimited refs/appendix |

## Compiling LaTeX to PDF

### Option 1: VS Code with LaTeX Workshop (Recommended)

1. Install [TeX Live](https://www.tug.org/texlive/) (full distribution recommended):
   - macOS: `brew install --cask mactex`
   - Ubuntu: `sudo apt install texlive-full`
   - Windows: Download from [tug.org/texlive](https://www.tug.org/texlive/)
2. Install VS Code extension: **LaTeX Workshop** by James Yu.
3. Open any `.tex` file, save (`Cmd/Ctrl+S`) or build (`Cmd/Ctrl+Alt+B`), and preview (`Cmd/Ctrl+Alt+V`).

**Settings** (add to VS Code `settings.json`):
```json
{
  "latex-workshop.latex.autoBuild.run": "onSave",
  "latex-workshop.view.pdf.viewer": "tab",
  "latex-workshop.latex.recipes": [
    {
      "name": "pdflatex → bibtex → pdflatex × 2",
      "tools": ["pdflatex", "bibtex", "pdflatex", "pdflatex"]
    }
  ]
}
```

### Option 2: Command Line

```bash
# Basic compilation
pdflatex main.tex

# With bibliography (full workflow)
pdflatex main.tex
bibtex main
pdflatex main.tex
pdflatex main.tex

# Using latexmk (handles dependencies automatically)
latexmk -pdf main.tex

# Continuous compilation (watches for changes)
latexmk -pdf -pvc main.tex
```

### Option 3: Overleaf (Online)

1. Go to [overleaf.com](https://www.overleaf.com)
2. New Project → Upload Project → Upload the downloaded official template folder as ZIP
3. Edit online with real-time PDF preview

### Option 4: Other IDEs

| IDE | Extension/Plugin | Notes |
|---|---|---|
| **Cursor** | LaTeX Workshop | Same as VS Code |
| **Sublime Text** | LaTeXTools | Popular, well-maintained |
| **Vim/Neovim** | VimTeX | Powerful, keyboard-driven |
| **Emacs** | AUCTeX | Comprehensive LaTeX environment |
| **TeXstudio** | Built-in | Dedicated LaTeX IDE |
| **Texmaker** | Built-in | Cross-platform LaTeX editor |

## Common Issues & Anonymization

### Compilation Errors
1. **File not found**: Run `pdflatex` / `latexmk` inside the extracted official template directory containing `.sty` and `.bst`.
2. **Bibliography not appearing**: Run `pdflatex` → `bibtex` → `pdflatex` × 2.
3. **Missing packages**: Install via `tlmgr install <package-name>` or install full TeX Live.
4. **Font warnings**: Install `cm-super` or use `\usepackage{lmodern}`.

### Anonymization Checklist
- No author names in `\author{}`
- No acknowledgments section
- No grant numbers
- Use anonymous repositories
- Cite own work in third person
