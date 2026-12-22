#!/usr/bin/env python3
"""Check, preview and publish article drafts. Standard library only.

  articles.py list                 drafts waiting for approval
  articles.py check SLUG           test a draft against the writing guide
  articles.py preview SLUG OUT     build one self-contained HTML file to read
  articles.py publish SLUG         build SLUG.html and add it to articles.html

A draft is _automation/drafts/SLUG.html: a JSON comment, then the article body.
This folder starts with an underscore, so GitHub Pages does not put it online.
"""
import html, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DRAFTS = ROOT / '_automation' / 'drafts'
CATEGORIES = ('Technology', 'Business', 'Psychology', 'Cognition')


def load(slug):
    if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', slug):
        sys.exit('Bad slug: ' + slug)
    m = re.match(r'<!--(\{.*?\})-->\n(.*)', (DRAFTS / (slug + '.html')).read_text(), re.S)
    if not m:
        sys.exit('A draft must start with <!--{...json...}-->')
    return json.loads(m[1]), m[2]


def words(body):
    body = re.sub(r'<(style|script|svg|ol class="refs").*?</(style|script|svg|ol)>', '', body, flags=re.S)
    return len(re.sub(r'<[^>]+>', ' ', body).split())


def minutes(body):
    return max(1, round(words(body) / 220))


def check(slug):
    meta, body = load(slug)
    bad = []
    for k in ('title', 'dek', 'category', 'art'):
        if not meta.get(k):
            bad.append('missing ' + k)
    if meta.get('category') not in CATEGORIES:
        bad.append('category must be one of ' + ', '.join(CATEGORIES))
    if not 600 <= words(body) <= 1800:
        bad.append(f'{words(body)} words, expected 600 to 1800')
    ids = set(re.findall(r'id="(r\d+)"', body))
    cited = set(re.findall(r'href="#(r\d+)"', body))
    if len(ids) < 3:
        bad.append('needs at least 3 sources')
    if ids != cited:
        bad.append('sources and citations differ: ' + ', '.join(sorted(ids ^ cited)))
    for li in re.findall(r'<li id="r\d+">.*?</li>', body, re.S):
        if 'href="https://' not in li:
            bad.append('source without a link: ' + li[:60])
    if '<script' in body or '<h1' in body or re.search(r'\bon\w+="', body):
        bad.append('no scripts, h1 or event handlers in a draft')
    for t in ('article', 'div', 'figure', 'ul', 'ol', 'table'):
        if len(re.findall(f'<{t}[ >]', body)) != body.count(f'</{t}>'):
            bad.append(f'unbalanced <{t}>')
    if (ROOT / (slug + '.html')).exists():
        bad.append(slug + '.html is already published')
    return bad


def page(slug):
    meta, body = load(slug)
    listing = (ROOT / 'articles.html').read_text()
    icon = re.search(r'<link rel="icon".*?/>', listing, re.S)[0]
    fonts = re.search(r'<link href="[^"]*fonts.*?>', (ROOT / 'hallucination.html').read_text(), re.S)[0]
    footer = re.search(r'<footer>.*?</footer>', listing, re.S)[0]
    t, d = html.escape(meta['title']), html.escape(meta['dek'])
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title>
<meta name="description" content="{d}">
<meta name="theme-color" content="#e7e4db">
<link rel="canonical" href="https://esraspages.github.io/{slug}.html">
{icon}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
{fonts}
<link rel="stylesheet" href="article.css">
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>

<nav class="nav" aria-label="Primary">
  <a class="nav-brand" href="index.html">Esra <span>Arslan</span></a>
  <a class="back" href="articles.html">← Articles</a>
</nav>

<main id="main">
<article class="wrap">
  <h1>{t}</h1>
  <p class="dek">{d}</p>
  <p class="byline">By Esra Arslan · {minutes(body)} min read<br>Written with AI assistance</p>
</article>

{body.strip()}
</main>

{footer}

</body>
</html>
'''


def publish(slug):
    meta, body = load(slug)
    listing = ROOT / 'articles.html'
    s = listing.read_text()
    mark = '<ul class="entries">\n'
    assert s.count(mark) == 1
    t, d = html.escape(meta['title']), html.escape(meta['dek'])
    entry = f'''            <li data-category="{meta['category']}">
                <a class="entry" href="{slug}.html">
                    <span class="entry-art">
                        <svg viewBox="0 0 240 160" fill="none" stroke="#2f585d" stroke-width="2" aria-hidden="true">{meta['art']}</svg>
                    </span>
                    <span class="entry-text">
                        <span class="entry-meta">{meta['category']} · {minutes(body)} min read</span>
                        <span class="entry-title">{t}</span>
                        <span class="entry-desc">{d}</span>
                    </span>
                </a>
            </li>
'''
    (ROOT / (slug + '.html')).write_text(page(slug))
    listing.write_text(s.replace(mark, mark + entry))
    (DRAFTS / (slug + '.html')).unlink()


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['list']:
        for f in sorted(DRAFTS.glob('*.html')):
            print(f.stem, '|', load(f.stem)[0]['title'])
    elif len(a) >= 2 and a[0] in ('check', 'preview', 'publish'):
        problems = check(a[1])
        if problems:
            sys.exit('\n'.join(problems))
        if a[0] == 'preview':
            css = (ROOT / 'article.css').read_text()
            Path(a[2]).write_text(page(a[1]).replace('<link rel="stylesheet" href="article.css">', '<style>\n' + css + '</style>'))
        elif a[0] == 'publish':
            publish(a[1])
        print(a[0], 'ok:', a[1])
    else:
        sys.exit(__doc__)
