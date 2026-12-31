#!/usr/bin/env python3
"""One-off: take the text out of a rendered Quarto copy of the book and write it to book/.
Usage: python3 tools/import_quarto.py <rendered-folder>   (overwrites book/ and static/assets, vendor, runtime)"""
import html, json, re, shutil, sys
from pathlib import Path

src, root = Path(sys.argv[1]), Path(__file__).resolve().parent.parent
book = root / "book"
pages = []

def grab(path, out, number=None):
    s = path.read_text()
    main = re.search(r'<main[^>]*>(.*)</main>', s, re.S).group(1)
    title = re.search(r'<h1 class="title">(.*?)</h1>', main, re.S).group(1)
    title = re.sub(r'<span class="chapter-number">.*?</span>(&nbsp;|\s)*', '', title)
    title = html.unescape(re.sub(r'<[^>]+>', '', title)).strip()
    main = re.sub(r'<header id="title-block-header".*?</header>', '', main, count=1, flags=re.S)
    # hidden copies of the simulation code; the code that runs is in ojs-module-contents
    main = re.sub(r'<div class="sourceCode cell-code hidden".*?</code>.*?</pre></div>\n?', '', main, flags=re.S)
    # the draft site's own logo, not used under the Barry Lab brand rule
    main = re.sub(r'<script>\s*// Put the site logo.*?</script>\n?', '', main, flags=re.S)
    code = re.search(r'<script type="ojs-module-contents">.*?</script>', s, re.S)
    out.write_text(main.strip() + "\n" + (code.group(0) + "\n" if code else ""))
    pages.append({"file": str(out.relative_to(book)), "number": number, "title": title})

book.joinpath("chapters").mkdir(parents=True, exist_ok=True)
grab(src / "index.html", book / "index.html")
for f in sorted((src / "chapters").glob("*.html")):
    n = re.search(r'<h1 class="title"><span class="chapter-number">(\d+)', f.read_text()).group(1)
    grab(f, book / "chapters" / f.name, int(n))
grab(src / "references.html", book / "references.html")
(book / "pages.json").write_text(json.dumps(pages, indent=1, ensure_ascii=False) + "\n")

one = next((src / "chapters").glob("*.html")).read_text()
popups = re.search(r'<script id="quarto-html-after-body"[^>]*>(.*?)</script>', one, re.S).group(1)
st = root / "static"
(st / "runtime").mkdir(parents=True, exist_ok=True)
(st / "runtime/popups.js").write_text(popups.strip() + "\n")
quiz = re.search(r'<script>\s*(// Self-check quizzes.*?)</script>', one, re.S).group(1)
(st / "runtime/quiz.js").write_text(quiz)
for a, b in [("site_libs/quarto-html/popper.min.js",)*2, ("site_libs/quarto-html/tippy.umd.min.js",)*2,
             ("site_libs/quarto-html/tippy.css",)*2, ("site_libs/quarto-html/anchor.min.js",)*2,
             ("site_libs/clipboard/clipboard.min.js",)*2, ("site_libs/quarto-ojs/quarto-ojs-runtime.js",)*2,
             ("site_libs/quarto-ojs/quarto-ojs.css",)*2]:
    (st / b).parent.mkdir(parents=True, exist_ok=True)
    shutil.copy(src / a, st / b)
shutil.copytree(src / "vendor", st / "vendor", dirs_exist_ok=True)
shutil.copytree(src / "assets", st / "assets", dirs_exist_ok=True, ignore=shutil.ignore_patterns("logo.png", "quiz.css"))
