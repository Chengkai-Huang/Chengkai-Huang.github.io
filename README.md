# Chengkai Huang

This directory contains the English homepage for [chengkai-huang.github.io](https://chengkai-huang.github.io/). Open `index.html` directly to preview it. All three pages, both PDFs and the bibliography are ready to publish. No build step or server-side code is required.

## GitHub Pages

Place the contents of this directory in the root of the publishing branch of `Chengkai-Huang/Chengkai-Huang.github.io`. Keep the hidden `.nojekyll` file and the entire `assets` directory. Review the changes in Git before committing. Check for superseded Jekyll files, such as `index.md`, the sample site and any obsolete public CVs in the old checkout. Preserve the Git metadata, custom domain settings and unrelated files.

## Portrait

The original photograph is in `assets/img/portrait.webp`. The homepage shows a close view using the `.portrait img` style in `assets/css/site.css`. Publishing this directory makes the entire photo accessible.

To replace it, use the same filename or replace it with `portrait.jpg`, `portrait.jpeg` or `portrait.png`. Keep one photo. Run `python3 tools/build.py` after changing its filename or removing the photograph. For an already cropped headshot, replace the `.portrait img` rule with the following.

```css
.portrait img{display:block;width:100%;height:100%;object-fit:cover;object-position:center}
```

## Updates

- Edit the biography, news, teaching and service in `index.html`. Check that news links still point to the right papers when changing the homepage selections.
- Edit the note for students in `students.html`. Update the [BNBU Graduate School](https://gs.bnbu.edu.cn/) prospectus for each admissions cycle.
- In February 2027, after the appointment begins, revise the position, biography, page descriptions and recruitment text. Update both PDFs as well. The wording stays as written until you change it.
- Keep preprint records in `tools/preprints.json`. Give each item a stable lowercase ID, title, author list, area and arXiv number. Use the existing records as examples. The optional integer `selected` determines the order on the homepage.
- Keep published papers, accepted papers and tutorials in `tools/publications.json`. Group entries by year, most recent first. To move a preprint to the publications list, keep its ID, use the publisher page as `url`, add the venue and year, and change the `arxiv` number into a full arXiv abstract URL under `preprint`. Remove its old preprint record.
- Run `python3 tools/build.py` with Python 3.9 or newer to regenerate the marked HTML blocks and `assets/files/preprints.bib`. Check for any old links to the paper when unselecting an entry. The script uses the Python standard library.
- The public CV and recruitment announcement are in `assets/files/`. Either replace the PDFs directly or edit `tools/documents.py` and run `python3 tools/documents.py` with ReportLab installed. The current CV uses fixed page groups. Review the page breaks and paper references after editing.
- Styles are in `assets/css/site.css`. The optional search and research area filters are in `assets/js/site.js`. Every entry is readable with JavaScript disabled.

The original CC0 template license is retained. Publications and photographs have their own rights. The PDF fonts DM Sans and Lora include their SIL Open Font License texts in `assets/fonts/`.
