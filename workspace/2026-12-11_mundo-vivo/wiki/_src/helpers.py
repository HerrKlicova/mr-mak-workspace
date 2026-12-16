"""Piezas HTML pequeñas para la wiki de MUNDO VIVO. [Claude]"""
import html as _h, re

def esc(s): return _h.escape(str(s), quote=True)
def A(p): return '../assets/' + p

def chip(text, tone=''): return f'<span class="chip {tone}">{text}</span>'
def chips(items):  # items: [(text,tone)] o str
    return '<div class="chips">' + ''.join(chip(*(i if isinstance(i, tuple) else (i, ''))) for i in items) + '</div>'

def hero(img, eyebrow, title, lead, chip_items=None, alt=''):
    c = chips(chip_items) if chip_items else ''
    return (f'<header class="hero"><img src="{A(img) if not img.startswith(("../", "http")) else img}" alt="{esc(alt or title)}" loading="eager">'
            '<div class="embers"><i></i><i></i><i></i><i></i><i></i><i></i></div>'
            f'<div class="hero-in"><div class="eyebrow">{eyebrow}</div><h1>{title}</h1><p class="lead">{lead}</p>{c}</div></header>')

def callout(body, kind='', title=''):
    t = f'<b class="t">{title}</b>' if title else ''
    return f'<div class="callout {kind}">{t}{body}</div>'

def card(title, body, tone='', icon='', tags=None, href=None):
    ic = f'<span class="ic">{icon}</span>' if icon else ''
    tg = chips(tags) if tags else ''
    inner = f'{tg}<h3>{ic}{title}</h3>{body}'
    if href: return f'<a class="card {tone}" href="{href}">{inner}</a>'
    return f'<div class="card {tone}">{inner}</div>'

def grid(items, cols=''): return f'<div class="grid {cols}">' + ''.join(items) + '</div>'

def pic_card(img, title, text, href=None, tags=None):
    tg = chips(tags) if tags else ''
    inner = f'<div class="pic-img"><img src="{A(img) if not img.startswith("../") else img}" alt="{esc(title)}" loading="lazy"></div><div class="pic-body">{tg}<h3>{title}</h3><p>{text}</p></div>'
    if href: return f'<a class="card pic" href="{href}">{inner}</a>'
    return f'<div class="card pic">{inner}</div>'

def shot(img, cap, cat='', alt=''):
    src = A(img) if not img.startswith(('../', 'http')) else img
    c = f' data-cat="{cat}"' if cat else ''
    return f'<figure class="shot"{c}><img src="{src}" alt="{esc(alt or re.sub("<[^>]+>", "", cap))}" loading="lazy"><figcaption>{cap}</figcaption></figure>'

def gallery(items, big=False, gid='', cls=''):
    i = f' id="{gid}"' if gid else ''
    return f'<div class="gallery{" big" if big else ""}{(" " + cls) if cls else ""}"{i}>' + ''.join(items) + '</div>'

def stats(items):  # [(num,label)]
    return '<div class="stats">' + ''.join(f'<div class="stat"><b>{n}</b><small>{l}</small></div>' for n, l in items) + '</div>'

def table(head, rows):
    th = ''.join(f'<th>{h}</th>' for h in head)
    tr = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows)
    return f'<div class="tbl"><table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'

def steps(items):  # [(titulo, texto, quien)]
    out = []
    for it in items:
        t, x = it[0], it[1]; who = f'<span class="who">{it[2]}</span>' if len(it) > 2 and it[2] else ''
        out.append(f'<li><b>{t}</b>{x}{("<br>" + who) if who else ""}</li>')
    return '<ol class="steps">' + ''.join(out) + '</ol>'

def timeline(items):  # [(estado, cuando, titulo, texto)]  estado: done|now|''
    out = []
    for st, when, t, x in items:
        out.append(f'<li class="{st}"><span class="when">{when}</span><h3>{t}</h3><div>{x}</div></li>')
    return '<ul class="timeline">' + ''.join(out) + '</ul>'

def tabs(items):  # [(label, html)]
    nav = ''.join(f'<button type="button" role="tab">{l}</button>' for l, _ in items)
    panes = ''.join(f'<div class="tabs-pane" role="tabpanel">{b}</div>' for _, b in items)
    return f'<div class="tabs"><div class="tabs-nav" role="tablist">{nav}</div>{panes}</div>'

def chain(items):
    return '<div class="chain">' + '<span class="a">→</span>'.join(f'<span class="n">{i}</span>' for i in items) + '</div>'

def flow(items):  # [(titulo, texto)]
    return '<div class="flow">' + ''.join(f'<div class="node"><b>{t}</b>{x}</div>' for t, x in items) + '</div>'

def details(summary, body, open_=False):
    return f'<details{" open" if open_ else ""}><summary>{summary}</summary><div>{body}</div></details>'

def quote(text, who=''):
    return f'<blockquote class="quote">{text}<small>{who}</small></blockquote>'

def filters(target_id, cats):  # cats: [(clave, etiqueta)]
    b = '<button type="button" data-f="*" aria-pressed="true">Todo</button>' + ''.join(f'<button type="button" data-f="{k}" aria-pressed="false">{l}</button>' for k, l in cats)
    return f'<div class="filters" data-filters="#{target_id}">{b}</div>'

def kv(pairs): return '<dl class="kv">' + ''.join(f'<dt>{k}</dt><dd>{v}</dd>' for k, v in pairs) + '</dl>'

def ul(items): return '<ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'

def inline_md(s):
    s = esc(s)
    s = re.sub(r'`([^`]+)`', r'<code>\1</code>', s)
    s = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', lambda m: f'<a href="{m.group(2)}">{m.group(1)}</a>', s)
    return s
