#!/usr/bin/env python3
"""Genera la wiki de MUNDO VIVO. Uso:  python wiki/_src/build.py
Escribe wiki/*.html a partir de wiki/_src/*.py y de DECISIONES.md, CHANGELOG.md,
TAREAS-CODEX.md y COSTES-3D.md (se leen en cada ejecución). [Claude]"""
import os, re, json, sys, datetime, html
HERE = os.path.dirname(os.path.abspath(__file__))
WIKI = os.path.dirname(HERE)
ROOT = os.path.dirname(WIKI)
sys.path.insert(0, HERE)
from helpers import *

def read(name):
    p = os.path.join(ROOT, name)
    return open(p, encoding='utf-8-sig').read() if os.path.exists(p) else ''

# ───────── lectores de los .md vivos ─────────
def parse_decisiones(md):
    dec = [(m.group(1), m.group(2).strip(), m.group(3).strip()) for m in re.finditer(r'^\|\s*(D-\d+)\s*\|(.*)\|\s*([^|]+?)\s*\|\s*$', md, re.M)]
    sec = lambda h: (re.search(r'^##\s+' + h + r'.*?\n(.*?)(?=^##\s|\Z)', md, re.M | re.S) or [None, ''])[1]
    abiertas = [re.sub(r'^\d+\.\s*', '', l).strip() for l in sec('Preguntas abiertas').splitlines() if re.match(r'\d+\.', l)]
    prop = [l[2:].strip() for l in sec('Propuestas aceptadas').splitlines() if l.startswith('- ')]
    return dec, abiertas, prop

def parse_changelog(md):
    out = []
    for m in re.finditer(r'^##\s+(\d{4}-\d\d-\d\d)\s*·\s*\[(\w+)\]\s*(.+?)\n(.*?)(?=^##\s+\d{4}-|\Z)', md, re.M | re.S):
        out.append(dict(date=m.group(1), mark=m.group(2), title=m.group(3).strip(), body=m.group(4).strip()))
    return out

def parse_tareas(md):
    out = []
    for m in re.finditer(r'^##\s+(T-\d+)\s*·\s*(.+?)\n(.*?)(?=^##\s|\Z)', md, re.M | re.S):
        b = m.group(3)
        g = lambda k: (re.search(r'\*\*' + k + r':\*\*\s*(.+)', b) or [None, ''])[1].strip()
        out.append(dict(id=m.group(1), title=m.group(2).strip(), estado=g('Estado'), dueno=g('Dueño'), objetivo=g('Objetivo') or g('Idea de Claude') or g('Entregar')))
    return out

def parse_costes(md):
    rows = [[c.strip() for c in l.strip().strip('|').split('|')] for l in md.splitlines() if l.startswith('|')]
    return [r for r in rows if r and not set(''.join(r)) <= set('-: ')]

CTX = dict(
    decisiones=parse_decisiones(read('DECISIONES.md')),
    changelog=parse_changelog(read('CHANGELOG.md')),
    tareas=parse_tareas(read('TAREAS-CODEX.md')),
    costes=parse_costes(read('COSTES-3D.md')),
    today=datetime.date.today().isoformat(),
)

# ───────── páginas ─────────
import content_world, content_design, content_prod, content_dev
SECTIONS = [('Descubre', content_world.DISCOVER), ('El mundo', content_world.WORLD), ('Diseño del juego', content_design.PAGES),
            ('Producción 3D', content_prod.PAGES), ('Desarrollo', content_dev.PAGES)]
PAGES = [dict(p, section=s) for s, ps in SECTIONS for p in ps]

LOGO = '''<svg viewBox="0 0 100 100" aria-hidden="true"><image href="../assets/mundo-vivo-emblema.png" width="100" height="100"/></svg>'''

def nav_html(cur):
    out = []
    for s, ps in SECTIONS:
        out.append(f'<h4>{s}</h4>')
        for p in ps:
            c = ' aria-current="page"' if p['slug'] == cur else ''
            out.append(f'<a href="{p["slug"]}.html"{c}><span class="ic">{p["icon"]}</span>{p["title"]}</a>')
    return '<nav class="wk-nav" aria-label="Secciones de la wiki">' + ''.join(out) + '</nav>'

def text_of(h): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', h, flags=re.S)))).strip()

def add_ids(body):
    used = set()
    def rep(m):
        if 'id=' in m.group(1): return m.group(0)
        t = text_of(m.group(2)); s = re.sub(r'[^a-z0-9]+', '-', t.lower().encode('ascii', 'ignore').decode()).strip('-') or 'seccion'
        while s in used: s += '-b'
        used.add(s); return f'<h2 id="{s}"{m.group(1)}>{m.group(2)}</h2>'
    return re.sub(r'<h2([^>]*)>(.*?)</h2>', rep, body, flags=re.S)

def page_html(p, body, index_js):
    sec = p['section']
    return f'''<!doctype html>
<html lang="es" data-mak-report="document" data-mak-theme="custom">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{p["title"]} · MUNDO VIVO wiki</title>
<link rel="stylesheet" href="../../_shared/report.css">
<link rel="stylesheet" href="_src/wiki.css">
<script defer src="../../_shared/report.js"></script>
<script defer src="_src/wiki-index.js"></script>
<script defer src="_src/wiki.js"></script>
{p.get("head","")}</head>
<body class="wk">
<div class="wk-shell">
<aside class="wk-side"><a class="wk-brand" href="index.html">{LOGO}<b>MUNDO VIVO</b><small>La wiki del juego</small></a>{nav_html(p["slug"])}
<div class="wk-side-foot">Wiki de trabajo, v1 · 13-dic-2026.<br>Pulsa <b>/</b> para buscar. Todas las imágenes se abren grandes.</div></aside>
<div class="wk-col">
<div class="wk-top"><button class="wk-burger" type="button" aria-label="Abrir el menú">☰</button>
<div class="wk-crumb"><a href="index.html">Wiki</a> / {sec} / <b>{p["title"]}</b></div>
<div class="wk-search"><input type="search" placeholder="Buscar en la wiki…" aria-label="Buscar en la wiki" autocomplete="off"><kbd>/</kbd><div class="wk-results" role="listbox"></div></div></div>
<div class="wk-body"><main class="wk-article">
{body}
<div class="wk-foot"><span>Página generada el {CTX["today"]} · escritor: [Claude]</span><span>Decisiones, DevLog y tablero de Codex se leen de los .md al reconstruir.</span><a href="index.html">↑ Inicio de la wiki</a></div>
</main><aside class="wk-toc"><h4>En esta página</h4><nav></nav></aside></div>
</div></div>
</body></html>'''

def main():
    index = []
    pages_out = {}
    for p in PAGES:
        body = add_ids(p['body'](CTX))
        pages_out[p['slug']] = (p, body)
        index.append(dict(u=p['slug'] + '.html', t=p['title'], i=p['icon'], d=p['desc'], x=text_of(body)[:5000]))
    os.makedirs(os.path.join(HERE), exist_ok=True)
    open(os.path.join(HERE, 'wiki-index.js'), 'w', encoding='utf-8').write('window.WIKI_INDEX=' + json.dumps(index, ensure_ascii=False) + ';')
    for slug, (p, body) in pages_out.items():
        open(os.path.join(WIKI, slug + '.html'), 'w', encoding='utf-8', newline='\n').write(page_html(p, body, None))
    print(f'{len(PAGES)} páginas escritas en {WIKI}')

if __name__ == '__main__': main()
