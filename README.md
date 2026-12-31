# Structure and Bonding

The inorganic chemistry textbook at **https://inorganic.barrylab.ca**. Every push to `main` publishes it.

## Edit a page

Click a page, find the sentence with Ctrl+F, change the text between the tags, then press **Commit changes**. The live site updates in a minute or two.

- [Welcome page](https://github.com/seanbarry-chem/inorganic.barrylab.ca/edit/main/book/index.html)
- [1. Elements, Ions, and Oxidation States](https://github.com/seanbarry-chem/inorganic.barrylab.ca/edit/main/book/chapters/01-elements-and-ions.html)
- [2. Naming Coordination Compounds](https://github.com/seanbarry-chem/inorganic.barrylab.ca/edit/main/book/chapters/02-naming-complexes.html)
- [3. Electron Counting](https://github.com/seanbarry-chem/inorganic.barrylab.ca/edit/main/book/chapters/03-electron-counting.html)
- [4. Coordination Number and Geometry](https://github.com/seanbarry-chem/inorganic.barrylab.ca/edit/main/book/chapters/04-coordination-geometry.html)
- [5. Isomerism](https://github.com/seanbarry-chem/inorganic.barrylab.ca/edit/main/book/chapters/05-isomerism.html)
- [6. Thermodynamics of Complexes](https://github.com/seanbarry-chem/inorganic.barrylab.ca/edit/main/book/chapters/06-thermodynamics.html)
- [7. Symmetry and Point Groups](https://github.com/seanbarry-chem/inorganic.barrylab.ca/edit/main/book/chapters/07-symmetry.html)
- [8. Group Theory and Character Tables](https://github.com/seanbarry-chem/inorganic.barrylab.ca/edit/main/book/chapters/08-group-theory.html)
- [9. Crystal Field Theory](https://github.com/seanbarry-chem/inorganic.barrylab.ca/edit/main/book/chapters/09-crystal-field.html)
- [10. Building Molecular Orbital Diagrams](https://github.com/seanbarry-chem/inorganic.barrylab.ca/edit/main/book/chapters/13-mo-diagrams.html)
- [11. Molecular Orbitals of Metal Complexes](https://github.com/seanbarry-chem/inorganic.barrylab.ca/edit/main/book/chapters/14-mo-complexes.html)
- [12. Symmetry and Molecular Motion](https://github.com/seanbarry-chem/inorganic.barrylab.ca/edit/main/book/chapters/15-molecular-motion.html)
- [13. Microstates and Term Symbols](https://github.com/seanbarry-chem/inorganic.barrylab.ca/edit/main/book/chapters/16-term-symbols.html)
- [14. Ligand Field Spectroscopy](https://github.com/seanbarry-chem/inorganic.barrylab.ca/edit/main/book/chapters/17-ligand-field-spectroscopy.html)
- [References](https://github.com/seanbarry-chem/inorganic.barrylab.ca/edit/main/book/references.html)

If a page fails to build, the live site stays as it was. The [build log](https://github.com/seanbarry-chem/inorganic.barrylab.ca/actions) shows what went wrong.

## Where this copy came from

The pages in `book/` were taken from the rendered draft in [web-lab](https://github.com/seanbarry-chem/web-lab/tree/main/structure-and-bonding) (built 2026-12-28 from commit 22839e3), not from the original Quarto (`.qmd`) files. The wording can be edited here. The simulations' code is packed inside each page, so changing a simulation needs the original files.

To bring in a newer rendered draft, run `python3 tools/import_quarto.py <rendered-folder>`. It **overwrites** `book/`, including any edits made here.

## Layout

| Path | What it is |
|---|---|
| `book/` | the text of each page; `pages.json` holds the order, numbers and titles |
| `tools/build.py`, `tools/layout.html` | put each page in the Barry Lab layout, make the menu and the search index |
| `static/barrylab.css`, `static/brand/` | shared by every barrylab.ca site; use them unchanged |
| `static/book.css` | styles for this book only |
| `static/site_libs/`, `static/vendor/`, `static/runtime/` | code that runs the simulations, equations and self-checks |

Preview: `python3 tools/build.py`, then `python3 -m http.server -d _site`.

Chapter file names keep their original numbers (`13-mo-diagrams.html` is chapter 10), so that addresses don't change.
