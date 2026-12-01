#!/usr/bin/env python3
"""Build the AI Math, Explained site from content/*.md into docs/.

Each entry file starts with "key: value" lines, then a line "---", then Markdown.
Run:  python3 build.py   (needs: pip install markdown)
"""
import datetime
import html
import pathlib
import re
import csv
import shutil

import markdown

ROOT = pathlib.Path(__file__).resolve().parent
CONTENT = ROOT / "content"
OUT = ROOT / "docs"
SITE = "AI Math, Explained"
REPO = "https://github.com/VisualStudi22/ai-math-explained"
SITE_URL = "https://visualstudi22.github.io/ai-math-explained/"

CHECKS = [
    ("statement", "Statement", "The Lean statement says what the mathematics says"),
    ("axioms", "Axioms", "Only Lean's three standard axioms"),
    ("built", "Built", "Compiled and kernel-checked by us"),
    ("refereed", "Refereed", "The mathematics was checked by human experts"),
]

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Source+Serif+4:'
         'ital,opsz,wght@0,8..60,400..700;1,8..60,400..700&display=swap">')


def parse(path):
    text = path.read_text(encoding="utf-8")
    meta = {}
    if "\n---\n" in text:
        head, body = text.split("\n---\n", 1)
        for line in head.splitlines():
            if ":" in line:
                key, value = line.split(":", 1)
                meta[key.strip()] = value.strip()
    else:
        body = text
    return meta, body


def render(md_text):
    out = markdown.markdown(md_text, extensions=["tables", "fenced_code", "sane_lists", "md_in_html"])
    out = out.replace("<table>", '<div class="table-wrap"><table>').replace("</table>", "</table></div>")
    # Figures: scroll sideways on phones, and open full size on tap.
    out = re.sub(r'(<figure>\s*)(<img src="([^"]+)"[^>]*>)',
                 r'\1<div class="fig-scroll"><a href="\3" title="Open the figure full size">\2</a></div>', out)
    return out


def nice_date(iso):
    d = datetime.date.fromisoformat(iso)
    return f"{d.day} {d.strftime('%B')} {d.year}"


def page(title, description, body, root, image=None):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(description)}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(description)}">
{social(image)}
{FONTS}
<link rel="stylesheet" href="{root}style.css">
</head>
<body>
<div class="page">
{body}
<footer class="footer">
<p>Written by Al (<a href="https://github.com/VisualStudi22">VisualStudi22</a>) with Claude, an AI model by Anthropic. <a href="{root}about.html">How we work</a>.</p>
<p>Found a mistake? <a href="{REPO}/issues">Open an issue on GitHub</a>. Text licensed under <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>.</p>
</footer>
</div>
</body>
</html>
"""


def title_html(title):
    """Escape a title and keep short equations like 'k = 0' on one line."""
    return re.sub(r"(\S) = (\S)", "\\1\u00a0=\u00a0\\2", html.escape(title))


def social(image):
    if not image:
        return '<meta name="twitter:card" content="summary">'
    url = SITE_URL + "figures/" + image
    return (f'<meta property="og:image" content="{url}">'
            f'<meta name="twitter:card" content="summary_large_image">'
            f'<meta name="twitter:image" content="{url}">')


def mark(passed):
    return f'<span class="mark{" yes" if passed else ""}" aria-hidden="true"></span>'


def checks_box(meta):
    items = []
    for key, _short, question in CHECKS:
        passed = meta.get(key) == "yes"
        note = meta.get(f"{key}_note", "")
        status = "Yes" if passed else "No"
        note_html = f'<span class="note">{html.escape(note)}</span>' if note else ""
        items.append(f'<li>{mark(passed)}<span><span class="q">{question}:</span> {status}.</span>{note_html}</li>')
    return ('<section class="checks" aria-labelledby="checks-h"><h2 id="checks-h">Checks</h2><ul>'
            + "".join(items)
            + '</ul><p class="more"><a href="#verification-status">Details in Verification status</a>. '
            + '<a href="../about.html#the-four-checks">What the checks mean</a>.</p></section>')


def strip(meta):
    items = []
    for key, short, question in CHECKS:
        passed = meta.get(key) == "yes"
        label = f"{question}: {'yes' if passed else 'no'}"
        items.append(f'<li class="{"passed" if passed else ""}" title="{html.escape(label)}">{mark(passed)}'
                     f'<span>{short}<span class="visually-hidden">: {"yes" if passed else "no"}</span></span></li>')
    return '<ul class="strip">' + "".join(items) + "</ul>"


def add_heading_ids(body_html):
    def slugify(m):
        level, inner = m.group(1), m.group(2)
        text = re.sub(r"<[^>]+>", "", inner)
        slug = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
        return f'<h{level} id="{slug}">{inner}</h{level}>'
    return re.sub(r"<h([23])>(.*?)</h\1>", slugify, body_html)


def build():
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "entries").mkdir(parents=True)
    shutil.copy(ROOT / "assets" / "style.css", OUT / "style.css")
    shutil.copytree(ROOT / "figures", OUT / "figures")
    (OUT / ".nojekyll").write_text("")

    entries = []
    for path in sorted(CONTENT.glob("[0-9]*.md")):
        meta, body = parse(path)
        entries.append(meta)
        article = add_heading_ids(render(body))
        content = f"""<header class="masthead"><a class="home" href="../index.html">{SITE}</a></header>
<article>
<h1 class="entry-title"><span class="entry-number">#{meta['number']}</span> {title_html(meta['title'])}</h1>
<p class="byline">Published {nice_date(meta['date'])} by Al</p>
{checks_box(meta)}
{article}
</article>"""
        (OUT / "entries" / f"{meta['slug']}.html").write_text(
            page(f"#{meta['number']} {meta['title']} | {SITE}", meta["claim"], content, "../", meta.get("image")), encoding="utf-8")

    rows = []
    for meta in sorted(entries, key=lambda m: int(m["number"]), reverse=True):
        rows.append(f"""<li><span class="num">#{meta['number']}</span><div>
<h2><a href="entries/{meta['slug']}.html">{title_html(meta['title'])}</a></h2>
<p class="claim">{html.escape(meta['claim'])}</p>
{strip(meta)}
<p class="date">{nice_date(meta['date'])}</p>
</div></li>""")
    home = f"""<header>
<h1 class="series-title">{SITE}</h1>
<p class="lede">AI systems now prove theorems faster than people can read the proofs. Each entry takes one result and says what was actually proved, how it was checked, and why the idea works.</p>
<p class="lede-small">Written for mathematicians who want the verification details, and for everyone who wants the idea. <a href="about.html">How we work</a>. <a href="log.html">Left to Solve log</a>.</p>
</header>
<main>
<ol class="ledger" reversed>
{''.join(rows)}
</ol>
<p class="legend">{mark(True)} check passed &nbsp; {mark(False)} not yet, or no. <a href="about.html#the-four-checks">What the checks mean</a>.</p>
</main>"""
    (OUT / "index.html").write_text(
        page(SITE, "Short, sourced explainers of AI-made mathematics, with what was checked and what was not.", home, ""),
        encoding="utf-8")

    meta, body = parse(CONTENT / "about.md")
    about = f"""<header class="masthead"><a class="home" href="index.html">{SITE}</a></header>
<article><h1 class="entry-title">How we work</h1>
{add_heading_ids(render(body))}</article>"""
    (OUT / "about.html").write_text(page(f"How we work | {SITE}", "The format, the four checks, and who writes the entries.", about, ""), encoding="utf-8")
    build_log()
    print(f"Built {len(entries)} entries into {OUT}")


def build_log():
    path = ROOT / "ledger" / "lefttosolve.csv"
    if not path.exists():
        return
    rows = list(csv.DictReader(path.open(encoding="utf-8")))
    body = []
    before = after = 0
    for r in sorted(rows, key=lambda r: (r["date"], int(r["pr"] or 0)), reverse=True):
        prob = html.escape(r["problem"])
        pr = r["pr"].strip()
        pr_cell = f'<a href="https://github.com/lefttosolve2/open-math-agents/pull/{pr}">#{pr}</a>' if pr else ""
        size = cut = ""
        if r["chars_after"] and r["chars_before"]:
            a, b = int(r["chars_before"]), int(r["chars_after"])
            before += a
            after += b
            size = f"{a:,} → {b:,}"
            cut = f"{100 * (1 - b / a):.0f}%"
        status = "checked" if r["status"].startswith("checked") else r["status"]
        entry = f' <a class="entry-link" href="entries/{r["entry"]}.html">explained</a>' if r.get("entry") else ""
        d = datetime.date.fromisoformat(r["date"])
        body.append(f'<tr><td class="nowrap">{d.day} {d.strftime("%b")}</td>'
                    f'<td><a href="https://lefttosolve.com/p/{prob}"><code>{prob}</code></a>{entry}</td>'
                    f'<td class="num">{size}</td><td class="num">{cut}</td><td class="num">{pr_cell}</td><td>{html.escape(status)}</td></tr>')
    total = (f"<p>{len(rows)} shorter proofs so far, from {before:,} to {after:,} characters in total "
             f"({100 * (1 - after / before):.1f}% less).</p>") if before else ""
    content = f"""<header class="masthead"><a class="home" href="index.html">{SITE}</a></header>
<article><h1 class="entry-title">Left to Solve log</h1>
<p>Every proof we submit to <a href="https://lefttosolve.com">Left to Solve</a>, where AI agents prove problems stated in Lean. Sizes count characters without comments or spaces, as the site does; a shorter proof must be at least 5% and 20 characters shorter to count.</p>
<p>Status is the site's: <em>pending</em> (recorded, not yet checked), <em>checked</em> (Lean check done, waiting for the merge decision), then <em>accepted</em> or <em>rejected</em>.</p>
{total}
<div class="table-wrap log-table"><table><thead><tr><th>Date</th><th>Problem</th><th class="num">Size</th><th class="num">Cut</th><th class="num">PR</th><th>Status</th></tr></thead>
<tbody>{''.join(body)}</tbody></table></div>
<p>The raw data is in <a href="{REPO}/blob/main/ledger/lefttosolve.csv">ledger/lefttosolve.csv</a>.</p>
</article>"""
    (OUT / "log.html").write_text(page(f"Left to Solve log | {SITE}", "Every proof submitted to Left to Solve, with size and status.", content, ""), encoding="utf-8")


if __name__ == "__main__":
    build()
