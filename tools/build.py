#!/usr/bin/env python3
"""Build the site: put each page in book/ into the Barry Lab layout. Usage: python3 tools/build.py  -> _site/"""
import html, json, re, shutil
from pathlib import Path

root = Path(__file__).resolve().parent.parent
out = root / "_site"
URL = "https://inorganic.barrylab.ca/"
BOOK = "Structure and Bonding"
DESC = "Structure and Bonding, a free, interactive inorganic chemistry textbook by Seán Barry, Carleton University."
pages = json.loads((root / "book/pages.json").read_text())
layout = (root / "tools/layout.html").read_text()
shutil.rmtree(out, ignore_errors=True)
shutil.copytree(root / "static", out)
strip = lambda s: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s))).strip()
esc = html.escape
index = []

def sections(body):
    return re.findall(r'<h2[^>]*data-anchor-id="([^"]+)"[^>]*>(?:<span class="header-section-number">([\d.]+)</span>\s*)?(.*?)</h2>', body, re.S)

def menu(cur, up, body):
    def item(p):
        here = p["file"] == cur
        n = f'<span class="n">{p["number"]}</span>' if p["number"] else ""
        label = "Welcome" if p["file"] == "index.html" else esc(p["title"])
        s = f'<li class="top"><a class="name" href="{up}{p["file"]}"{" aria-current=page" if here else ""}>{n}<span>{label}</span></a>'
        if here and p["number"]:
            s += '<ul class="in">' + "".join(f'<li><a href="#{i}">{num and num + " "}{t}</a></li>' for i, num, t in sections(body)) + "</ul>"
        return s + "</li>"
    ch = "".join(item(p) for p in pages if p["number"])
    front = "".join(item(p) for p in pages if p["file"] == "index.html")
    back = "".join(item(p) for p in pages if p["file"] == "references.html")
    find = f'<li class="top"><a class="name" href="{up}search.html"{" aria-current=page" if cur == "search.html" else ""}>Search</a></li>'
    return front + f'<li class="top"><span class="name">Chapters</span><ul class="sub">{ch}</ul></li>' + back + find

def write(file, title, number, body, scripts=""):
    up = "../" * file.count("/")
    order = [p["file"] for p in pages]
    nav = ""
    if file in order:
        i = order.index(file)
        link = lambda p, word: f'<a href="{up}{p["file"]}"><small>{word}</small>{str(p["number"]) + " " if p["number"] else ""}{"Welcome" if p["file"] == "index.html" else esc(p["title"])}</a>'
        nav = '<nav class="pager" aria-label="Previous and next page">' + (link(pages[i-1], "Previous") if i else "<span></span>") + (link(pages[i+1], "Next") if i + 1 < len(pages) else "") + "</nav>"
    head = title if title == BOOK else f"{number}. {title} – {BOOK}" if number else f"{title} – {BOOK}"
    h1 = (f'<span class="n">{number}</span> ' if number else "") + esc(title)
    if file == "index.html":
        h1 += '</h1><p class="role">A free, interactive textbook for everyday use, by Seán Barry'
        h1 = h1 + "</p>"
    else:
        h1 += "</h1>"
    code = ""
    if "ojs-module-contents" in body:
        code = (root / "tools/simulations.html").read_text()
    page = layout
    for k, v in {"head": esc(head), "desc": esc(DESC), "canonical": URL + ("" if file == "index.html" else file),
                 "menu": menu(file, up, body), "h1": h1, "body": body, "pager": nav, "scripts": code + scripts, "up": up}.items():
        page = page.replace("{{" + k + "}}", v)
    dest = out / file
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(page)

for p in pages:
    body = (root / "book" / p["file"]).read_text()
    write(p["file"], p["title"], p["number"], body)
    if p["file"] == "references.html":
        continue
    text = re.sub(r"<script.*?</script>", "", body, flags=re.S)
    parts = re.split(r'(<h[23][^>]*data-anchor-id="[^"]+".*?</h[23]>)', text, flags=re.S)
    name = (f'{p["number"]} ' if p["number"] else "") + ("Welcome" if p["file"] == "index.html" else p["title"])
    index.append({"u": p["file"], "c": name, "s": "", "t": strip(parts[0])})
    for h, t in zip(parts[1::2], parts[2::2]):
        index.append({"u": p["file"] + "#" + re.search(r'data-anchor-id="([^"]+)"', h).group(1), "c": name, "s": strip(h), "t": strip(t)})
(out / "search.json").write_text(json.dumps(index, ensure_ascii=False))
write("search.html", "Search", None, (root / "tools/search.html").read_text())
write("404.html", "Page not found", None, '<p>That page isn\'t here. Try the <a href="/">start of the book</a>.</p>')
p404 = out / "404.html"   # served from any address, so its links must start at the root
p404.write_text(re.sub(r'(href|src)="(?!https?:|/|#)', r'\1="/', p404.read_text()))
(out / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
    + "".join(f"<url><loc>{URL}{'' if p['file'] == 'index.html' else p['file']}</loc></url>" for p in pages) + "</urlset>\n")
print(len(pages), "pages,", len(index), "search entries")
