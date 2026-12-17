# Chengkai Huang | Academic homepage

This is the ready-to-serve English site for [chengkai-huang.github.io](https://chengkai-huang.github.io/). All fonts, graphics, scripts and public PDFs are local. The website works without a build step.

## Preview and deployment

Open `index.html` directly, or run `python3 -m http.server 8000` from this directory and visit <http://localhost:8000/>. Try a paper search and the student contact links.

The files in this directory belong at the root of the publishing branch of `Chengkai-Huang/Chengkai-Huang.github.io`. Keep `index.html`, `.nojekyll` and the entire `assets` directory together. Preserve Git metadata, custom domains and any unrelated repository files. The attached source used a Jekyll theme with a second demo site. This version replaces both with static HTML.

For a clean migration, review the changes in Git, remove superseded theme files such as `index.md`, the sample site and unused old CVs from the published tree, then commit the new tree. Updating published files leaves Git history intact. The intended GitHub Pages source is the root of the publishing branch.

## Editing

- **Home and news** live in `index.html`. The homepage introduces three research areas and features papers with a summary.
- **Recruitment** lives in `students.html`. Its permanent address once deployed is <https://chengkai-huang.github.io/students.html>. Review contact details and update the Graduate School prospectus for each new cycle.
- **Publication records** live in `tools/publications.json`. Keep years grouped in reverse chronological order. Use a unique lowercase ID, the venue, year, topic, title, author list and URL. The optional keys are `preprint`, `code`, `oral` and `summary`. Adding a summary also selects the paper for the homepage. Keep existing IDs stable so bookmarked links continue to work.
- **Rebuild the lists** with `python3 tools/build.py`. Only the blocks between the paper markers in `index.html` and `publications.html` are regenerated. Commit both updated HTML files. No Python runs on the live site.
- **CV and flyer** are the two PDFs in `assets/files/`. They can be replaced directly. To regenerate them from source, use Python 3 with ReportLab and the Inkscape command-line tool, edit `tools/documents.py` and run `python3 tools/documents.py`. The publication pages are sized for the current list. Check page breaks when expanding it.
- **Appointment** is written in the future tense for February 2027. After the appointment begins, update the title, biography, page descriptions, recruitment page and both PDFs. The displayed role never changes automatically.
- **Appearance** is in `assets/css/site.css`. Search and menu interactions are in `assets/js/site.js`. The custom shell mark and Zhuhai illustration are in `assets/img/`.

## Sources and credits

The archive links to official records, publisher DOIs, or public manuscripts. Titles and author lists follow the published records where available. The [BNBU Graduate School](https://gs.bnbu.edu.cn/) provides formal admissions information.

The original repository’s CC0 license is retained for the website template. Publications and other linked material remain subject to their respective rights. The bundled DM Sans and Lora fonts include their SIL Open Font License texts in `assets/fonts/`.
