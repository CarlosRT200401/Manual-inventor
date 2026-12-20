# -*- coding: utf-8 -*-
"""Genera manual/index.html a partir de tools/index_base.html + tools/contenido/*.txt

Bloques en los .txt:
  === intro section=ID            párrafos de "qué vas a poder hacer" (tras el lead de la sección)
  === tree after=ID title=Texto   árbol opción > parámetro > subparámetro (sangría de 2 espacios)
  === html after=ID | before=ID | end=SECCION   HTML tal cual
Línea de árbol:  Nombre :: descripción   (HTML permitido)
"""
import re, glob, os, html

ROOT = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.join(ROOT, 'index_base.html')
OUT = os.path.join(ROOT, '..', 'index.html')

CSS = r"""
.intro{background:var(--deep);color:#fff;border-radius:12px;padding:18px 22px;margin:18px 0 26px;max-width:900px}
.intro>b:first-child{display:block;font:700 13px/1 Inter;letter-spacing:.08em;text-transform:uppercase;color:var(--lime);margin-bottom:8px}
.intro p{margin:6px 0;max-width:none}.intro a{color:var(--lime)}
.intro ul{margin:6px 0;padding-left:20px}.intro li{max-width:none}
.tbox{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:14px 18px 10px;margin:18px 0;max-width:940px}
section.band .tbox{background:var(--bg)}
.tbox>h4{margin:0 0 8px;font-size:16px;display:flex;gap:8px;align-items:center}
.tbox>h4::before{content:"";width:10px;height:10px;border-radius:3px;background:var(--coral);flex:none}
.tree{--tl:light-dark(#9db5ad,#4b6560)}
.tree,.tree ul{list-style:none;margin:0;padding:0}
.tree ul{margin-left:9px;padding-left:20px;border-left:2px solid var(--tl)}
.tree li{position:relative;margin:4px 0;max-width:none;line-height:1.5}
.tree ul>li::before{content:"";position:absolute;left:-20px;top:.78em;width:15px;border-top:2px solid var(--tl)}
.tree .k{font-weight:700}
.tree>li>.k{color:var(--deep);font-size:16.5px}
.tree>li>ul>li>.k{color:#b23a26}
.tree>li>ul>li>ul .k{color:var(--mut);font-weight:600}
.tree .k::after{content:":";font-weight:400;color:var(--mut)}
.tree .k.nd::after{content:""}
.tree .d{color:var(--ink)}
:root[data-theme=dark] .tree>li>.k{color:var(--lime)}
:root[data-theme=dark] .tree>li>ul>li>.k{color:#ff9a87}
@media(prefers-color-scheme:dark){:root:not([data-theme=light]) .tree>li>.k{color:var(--lime)}:root:not([data-theme=light]) .tree>li>ul>li>.k{color:#ff9a87}}
.legend{display:flex;flex-wrap:wrap;gap:8px 18px;font-size:14px;margin:8px 0}
.legend span{display:inline-flex;gap:6px;align-items:center}
.legend i{width:12px;height:12px;border-radius:3px;display:inline-block}
.lvl{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,230px),1fr));gap:14px;margin:16px 0}
.lvl div{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:14px 16px}
.lvl b{font:700 18px "Inter Tight";display:block;margin-bottom:4px}
.lvl ul{padding-left:18px;margin:6px 0;font-size:15px}
.tag.new{background:#ffe9b8;color:#6b4a00}
"""

NAV = {'indice': 'Índice', 'ruta': 'Ruta de aprendizaje', 'preparacion': '0 Interfaz y preparación', 'piezas': '1 Piezas',
       'especiales': '2 Chapa y estructuras', 'ensambles': '3 Ensambles', 'automatizacion': '4 iLogic',
       'dibujo': '5 Planos 2D', 'datos': '6 Datos', 'fea-fund': '7 FEA base', 'tension': '8 Tensión',
       'malla': '9 Malla', 'nastran': '10 Nastran', 'dinamica': '11 Dinámica', 'optimizacion': '12 Optimización',
       'generativo': '13 Generativo', 'post': '14 Resultados', 'nuevas': '15 Tecnologías nuevas', 'anexos': 'Anexos'}


def parse_blocks():
    blocks = []
    for f in sorted(glob.glob(os.path.join(ROOT, 'contenido', '*.txt'))):
        cur = None
        for line in open(f, encoding='utf-8').read().splitlines():
            m = re.match(r'^=== (\w+)\s*(.*)$', line)
            if m:
                attrs = dict(re.findall(r'(\w+)=("[^"]*"|\S+)', m.group(2)))
                attrs = {k: v.strip('"') for k, v in attrs.items()}
                cur = {'type': m.group(1), 'attrs': attrs, 'lines': [], 'src': os.path.basename(f)}
                blocks.append(cur)
            elif cur is not None:
                cur['lines'].append(line)
    return blocks


def tree_html(lines, title):
    items = []  # (depth, k, d)
    for ln in lines:
        if not ln.strip() or ln.lstrip().startswith('#'):
            continue
        depth = (len(ln) - len(ln.lstrip(' '))) // 2
        txt = ln.strip()
        if '::' in txt:
            k, d = txt.split('::', 1)
        else:
            k, d = txt, ''
        items.append((depth, k.strip(), d.strip()))
    out = ['<div class="tbox">']
    if title:
        out.append(f'<h4>{title}</h4>')
    out.append('<ul class="tree">')
    stack = [0]
    for i, (dep, k, d) in enumerate(items):
        nxt = items[i + 1][0] if i + 1 < len(items) else 0
        cls = 'k' if d else 'k nd'
        out.append(f'<li><span class="{cls}">{k}</span> <span class="d">{d}</span>')
        if nxt > dep:
            out.append('<ul>')
        else:
            out.append('</li>')
            for _ in range(dep - nxt):
                out.append('</ul></li>')
    out.append('</ul></div>')
    return '\n'.join(out)


def para_html(lines):
    txt = '\n'.join(lines).strip()
    parts = [p.strip() for p in re.split(r'\n\s*\n', txt) if p.strip()]
    res = []
    for p in parts:
        res.append(p if re.match(r'<(p|ul|ol|div|table|h\d|figure|pre)\b', p) else f'<p>{p}</p>')
    return '\n'.join(res)


def main():
    src = open(BASE, encoding='utf-8').read()
    src = src.replace('</style>', CSS + '</style>', 1)
    src = src.replace('<b>14</b><span>módulos</span>', '<b>15</b><span>módulos</span>')
    src = src.replace('<b>100+</b><span>capturas reales</span>', '<b>100+</b><span>capturas reales</span></div><div><b>200+</b><span>opciones explicadas</span>')
    blocks = parse_blocks()
    after, before, end, intro, hafter = {}, {}, {}, {}, {}
    for b in blocks:
        t, a = b['type'], b['attrs']
        if t == 'intro':
            body = para_html(b['lines'])
            intro.setdefault(a['section'], []).append(f'<div class="intro"><b>{a.get("title", "Qué vas a poder hacer con este tema")}</b>\n{body}\n</div>')
            continue
        if t == 'tree':
            h = tree_html(b['lines'], a.get('title', ''))
        elif t == 'html':
            h = '\n'.join(b['lines']).strip()
        else:
            raise SystemExit(f'tipo desconocido {t} en {b["src"]}')
        if 'after' in a:
            (hafter if t == 'html' else after).setdefault(a['after'], []).append(h)
        elif 'before' in a:
            before.setdefault(a['before'], []).append(h)
        elif 'end' in a:
            end.setdefault(a['end'], []).append(h)
        else:
            raise SystemExit(f'bloque sin destino en {b["src"]}')

    # ids automáticos en h3 sin id
    seen = set(re.findall(r'id="([^"]+)"', src))
    def slug(t):
        s = re.sub(r'<[^>]+>', '', t).lower()
        for a, b in zip('áéíóúñü', 'aeiounu'):
            s = s.replace(a, b)
        s = re.sub(r'[^a-z0-9]+', '-', s).strip('-')[:40]
        base, n = s, 2
        while s in seen:
            s = f'{base}-{n}'; n += 1
        seen.add(s)
        return s
    src = re.sub(r'<h3>(.*?)</h3>', lambda m: f'<h3 id="{slug(m.group(1))}">{m.group(1)}</h3>', src)

    used = set()
    def apply(text, phase):
        lines = text.split('\n')
        out = []
        cur_sec, pend = None, None
        for i, ln in enumerate(lines):
            m = re.search(r'id="([^"]+)"', ln)
            aid = m.group(1) if m else None
            if ln.startswith('<section'):
                cur_sec = aid
                pend = aid
            if phase == 1:
                if aid and aid in before and ('b', aid) not in used:
                    out.extend(before[aid]); used.add(('b', aid))
                if ln.strip() == '</div>' and i + 1 < len(lines) and lines[i + 1].startswith('</section>') and cur_sec in end:
                    out.extend(end[cur_sec]); used.add(('e', cur_sec))
                out.append(ln)
                if pend and ('<h2' in ln or 'class="lead"' in ln):
                    nxt = next((l for l in lines[i + 1:i + 3] if l.strip()), '')
                    if 'class="lead"' in ln or 'class="lead"' not in nxt:
                        out.extend(hafter.get(pend, [])); used.add(('h', pend)); pend = None
                elif aid and aid in hafter and '<h3' in ln:
                    out.extend(hafter[aid]); used.add(('h', aid))
                continue
            out.append(ln)
            if pend and '<h2' in ln:
                nxt = next((l for l in lines[i + 1:i + 3] if l.strip()), '')
                if 'class="lead"' not in nxt:
                    out.extend(intro.get(pend, [])); out.extend(after.get(pend, []))
                    used.add(('i', pend)); used.add(('a', pend)); pend = None
            elif pend and 'class="lead"' in ln:
                out.extend(intro.get(pend, [])); out.extend(after.get(pend, []))
                used.add(('i', pend)); used.add(('a', pend)); pend = None
            elif aid and aid in after and '<h3' in ln:
                out.extend(after[aid]); used.add(('a', aid))
        return '\n'.join(out)
    out = [apply(apply(src, 1), 2)]
    res = '\n'.join(out)
    # anclas faltantes
    miss = [k for k in after if ('a', k) not in used] + [k for k in before if ('b', k) not in used] + \
           [k for k in end if ('e', k) not in used] + [k for k in hafter if ('h', k) not in used] + [k for k in intro if ('i', k) not in used]
    if miss:
        print('AVISO anclas no encontradas:', miss)

    res = re.sub(r'<h3>(.*?)</h3>', lambda m: f'<h3 id="{slug(m.group(1))}">{m.group(1)}</h3>', res)
    # índice y navegación regenerados
    secs = re.findall(r'<section id="([^"]+)"[^>]*>(.*?)</section>', res, flags=re.S)
    clean = lambda t: html.unescape(re.sub(r'<[^>]+>', '', t)).replace('&', '&amp;').strip()
    toc = ['<ul class="toc">']
    for sid, body in secs:
        if sid == 'indice':
            continue
        h2 = re.search(r'<h2[^>]*>(.*?)</h2>', body, flags=re.S)
        h3s = re.findall(r'<h3 id="([^"]+)">(.*?)</h3>', body, flags=re.S)
        toc.append(f'      <li><a href="#{sid}">{clean(h2.group(1)) if h2 else sid}</a>')
        if h3s:
            toc.append('<ul>' + ''.join(f'<li><a href="#{a}">{clean(t)}</a></li>' for a, t in h3s) + '</ul>')
        toc.append('</li>')
    toc.append('    </ul>')
    res = re.sub(r'<ul class="toc">.*?\n    </ul>', lambda m: '\n'.join(toc), res, count=1, flags=re.S)
    nav = ''.join(f'<a href="#{sid}">{NAV.get(sid, sid)}</a>' for sid, _ in secs)
    res = re.sub(r'(<nav class="top"[^>]*>\s*<div class="scroll">\s*).*?(\s*</div>)', lambda m: m.group(1) + nav + m.group(2), res, count=1, flags=re.S)

    open(OUT, 'w', encoding='utf-8').write(res)
    n_tree = res.count('class="tree"'); n_k = res.count('class="k')
    print(f'OK {len(res)//1024} KB, árboles={n_tree}, opciones={n_k}, secciones={len(secs)}')


if __name__ == '__main__':
    main()
