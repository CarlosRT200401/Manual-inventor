# -*- coding: utf-8 -*-
"""Convierte index.html en Markdown para GitHub: README.md (portada + índice) y docs/NN_modulo.md.

Uso:  python fuente/build.py && python fuente/build_md.py
"""
import os, re, html
from html.parser import HTMLParser

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
SRC = os.path.join(ROOT, 'index.html')
DOCS = os.path.join(ROOT, 'docs')
VOID = {'img', 'br', 'hr', 'meta', 'link', 'input'}


class Node:
    def __init__(self, tag, attrs=None, parent=None):
        self.tag, self.attrs, self.parent, self.kids = tag, dict(attrs or {}), parent, []

    def cls(self):
        return self.attrs.get('class', '').split()

    def text(self):
        return ''.join(k if isinstance(k, str) else k.text() for k in self.kids)

    def find_all(self, tag=None, cls=None):
        for k in self.kids:
            if isinstance(k, Node):
                if (tag is None or k.tag == tag) and (cls is None or cls in k.cls()):
                    yield k
                yield from k.find_all(tag, cls)


class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node('root'); self.cur = self.root

    def handle_starttag(self, tag, attrs):
        n = Node(tag, attrs, self.cur); self.cur.kids.append(n)
        if tag not in VOID:
            self.cur = n

    def handle_endtag(self, tag):
        c = self.cur
        while c is not self.root and c.tag != tag:
            c = c.parent
        if c is not self.root:
            self.cur = c.parent

    def handle_data(self, d):
        self.cur.kids.append(d)


# ---------- mapa id -> archivo ----------
ID2FILE = {}


def link(href, here):
    if href.startswith('#'):
        f = ID2FILE.get(href[1:])
        if f is None:
            return href
        return (href if f == here else (f + href)) if here != 'README.md' else ('docs/' + f + href)
    return href


def inline(n, here):
    """Texto en línea con negrita, cursiva, código y enlaces."""
    if isinstance(n, str):
        return re.sub(r'\s+', ' ', n)
    t = n.tag
    inner = ''.join(inline(k, here) for k in n.kids)
    c = n.cls()
    if t in ('b', 'strong'):
        s = inner.strip()
        return f'**{s}**' if s else ''
    if t in ('i', 'em'):
        s = inner.strip()
        return f'*{s}*' if s else ''
    if t == 'code':
        return '`' + n.text().replace('`', "'") + '`'
    if t == 'a':
        return f'[{inner.strip()}]({link(n.attrs.get("href", ""), here)})'
    if t == 'br':
        return '<br>'
    if t == 'img':
        return img_md(n, here)
    if t == 'span' and 'path' in c:
        return f'**{inner.strip()}**'
    if t == 'span' and 'tag' in c:
        return f' `{inner.strip()}`'
    return inner


def img_md(n, here):
    src = n.attrs.get('src', '')
    pre = '../' if here != 'README.md' else ''
    return f'![{n.attrs.get("alt", "")}]({pre}{src})'


def clean(s):
    s = re.sub(r'[ \t]+', ' ', s)
    s = re.sub(r' +([,;:)]|\.(?=\s|$))', r'\1', s)
    return s.strip()


def tree_md(ul, here, depth=0):
    out = []
    for li in [k for k in ul.kids if isinstance(k, Node) and k.tag == 'li']:
        k = next((x for x in li.kids if isinstance(x, Node) and 'k' in x.cls()), None)
        d = next((x for x in li.kids if isinstance(x, Node) and 'd' in x.cls()), None)
        name = clean(inline(k, here)) if k else ''
        desc = clean(inline(d, here)) if d else ''
        mark = ['**', '**', '*'][min(depth, 2)]
        line = f'{"  " * depth}- {mark}{name}{mark}' + (f': {desc}' if desc else '')
        if depth == 1:
            line = f'{"  " * depth}- ↳ {mark}{name}{mark}' + (f': {desc}' if desc else '')
        elif depth >= 2:
            line = f'{"  " * depth}- ↳ {mark}{name}{mark}' + (f': {desc}' if desc else '')
        out.append(line)
        sub = next((x for x in li.kids if isinstance(x, Node) and x.tag == 'ul'), None)
        if sub:
            out.extend(tree_md(sub, here, depth + 1))
    return out


def list_md(n, here, depth=0):
    out, i = [], 1
    for li in [k for k in n.kids if isinstance(k, Node) and k.tag == 'li']:
        txt = clean(''.join(inline(k, here) for k in li.kids if not (isinstance(k, Node) and k.tag in ('ul', 'ol'))))
        bullet = f'{i}.' if n.tag == 'ol' else '-'
        out.append(f'{"   " * depth}{bullet} {txt}')
        i += 1
        for sub in [k for k in li.kids if isinstance(k, Node) and k.tag in ('ul', 'ol')]:
            out.extend(list_md(sub, here, depth + 1))
    return out


def table_md(t, here):
    rows = []
    for tr in t.find_all('tr'):
        cells = [clean(inline(c, here)).replace('|', '\\|') for c in tr.kids if isinstance(c, Node) and c.tag in ('th', 'td')]
        rows.append(cells)
    if not rows:
        return []
    w = max(len(r) for r in rows)
    rows = [r + [''] * (w - len(r)) for r in rows]
    out = ['| ' + ' | '.join(rows[0]) + ' |', '|' + '---|' * w]
    out += ['| ' + ' | '.join(r) + ' |' for r in rows[1:]]
    return out


def quote(lines, kind=None):
    res = [f'> [!{kind}]'] if kind else []
    for l in lines:
        res.append('> ' + l if l else '>')
    return res


def block(n, here):
    """Devuelve lista de líneas Markdown para un nodo de bloque."""
    if isinstance(n, str):
        s = clean(n)
        return [s] if s else []
    t, c = n.tag, n.cls()
    if t in ('h2', 'h3', 'h4'):
        lvl = {'h2': '#', 'h3': '##', 'h4': '###'}[t]
        anchor = f'<a id="{n.attrs["id"]}"></a>\n\n' if 'id' in n.attrs else ''
        return ['', anchor + f'{lvl} {clean(inline(n, here))}', '']
    if t == 'p':
        return ['', clean(inline(n, here)), '']
    if t in ('ul', 'ol'):
        if 'tree' in c:
            return [''] + tree_md(n, here) + ['']
        if 'toc' in c:
            return []
        return [''] + list_md(n, here) + ['']
    if t == 'figure':
        im = next(n.find_all('img'), None)
        cap = next(n.find_all('figcaption'), None)
        out = ['']
        if im:
            out.append(img_md(im, here))
        if cap:
            out += ['', f'*{clean(inline(cap, here))}*']
        return out + ['']
    if t == 'img':
        return ['', img_md(n, here), '']
    if t == 'table':
        return [''] + table_md(n, here) + ['']
    if t == 'pre':
        code = n.text().rstrip()
        lang = 'vb' if ('Parameter' in code or 'iProperties' in code or 'ThisDoc' in code) else ''
        return ['', f'```{lang}', code, '```', '']
    if t == 'button':
        return []
    if t == 'div':
        if 'intro' in c:
            inner = []
            for k in n.kids:
                if isinstance(k, Node) and k.tag == 'b' and k is next((x for x in n.kids if isinstance(x, Node)), None):
                    inner += [f'**{clean(k.text())}**', '']
                else:
                    inner += [l for l in block(k, here)]
            return [''] + quote(squeeze(inner), 'NOTE') + ['']
        if 'tip' in c or 'warn' in c:
            inner = []
            first = next((x for x in n.kids if isinstance(x, Node)), None)
            title = ''
            rest = []
            for k in n.kids:
                if k is first and isinstance(k, Node) and k.tag == 'b':
                    title = clean(k.text())
                else:
                    rest.append(k)
            body = clean(''.join(inline(k, here) for k in rest))
            inner = [f'**{title}**', ''] if title else []
            inner.append(body)
            return [''] + quote(inner, 'TIP' if 'tip' in c else 'WARNING') + ['']
        if 'tbox' in c:
            h = next(n.find_all('h4'), None)
            ul = next(n.find_all('ul', 'tree'), None)
            out = ['', f'#### 🌳 {clean(inline(h, here))}' if h else '', '']
            if ul:
                out += tree_md(ul, here)
            return out + ['']
        if 'legend' in c:
            return ['', '**Opción / comando** → ↳ **parámetro** → ↳ *subparámetro*', '']
        if 'lvl' in c:
            out = ['', '| Nivel | Qué logras | Temas | Ejercicio |', '|---|---|---|---|']
            for d in [k for k in n.kids if isinstance(k, Node) and k.tag == 'div']:
                b = next(d.find_all('b'), None)
                ul = next(d.find_all('ul'), None)
                ex = next(d.find_all('i'), None)
                desc = ''
                for k in d.kids:
                    if isinstance(k, str):
                        if k.strip():
                            desc = k.strip(); break
                temas = '<br>'.join(clean(inline(li, here)) for li in ul.find_all('li')) if ul else ''
                ejercicio = ''
                if ex is not None:
                    idx = d.kids.index(ex)
                    ejercicio = clean(''.join(inline(k, here) for k in d.kids[idx + 1:]))
                out.append(f'| **{clean(b.text())}** | {desc} | {temas} | {ejercicio} |')
            return out + ['']
    # contenedores genéricos
    out = []
    for k in n.kids:
        out += block(k, here)
    return out


def squeeze(lines):
    res = []
    for l in lines:
        if l == '' and (not res or res[-1] == ''):
            continue
        res.append(l)
    while res and res[-1] == '':
        res.pop()
    return res


def main():
    p = P(); p.feed(open(SRC, encoding='utf-8').read())
    sections = [s for s in p.root.find_all('section') if s.attrs.get('id') != 'indice']
    files = []
    for i, s in enumerate(sections):
        sid = s.attrs['id']
        h2 = next(s.find_all('h2'))
        title = clean(re.sub(r'`.*?`', '', inline(h2, 'x'))).strip()
        fname = f'{i:02d}_{sid}.md'
        files.append((sid, fname, title, s))
        ID2FILE[sid] = fname
        for n in s.find_all():
            if 'id' in n.attrs:
                ID2FILE[n.attrs['id']] = fname

    os.makedirs(DOCS, exist_ok=True)
    for f in os.listdir(DOCS):
        if f.endswith('.md'):
            os.remove(os.path.join(DOCS, f))
    for i, (sid, fname, title, s) in enumerate(files):
        prev = files[i - 1] if i > 0 else None
        nxt = files[i + 1] if i + 1 < len(files) else None
        navl = ['[🏠 Índice](../README.md)']
        if prev:
            navl.insert(0, f'[← {prev[2]}]({prev[1]})')
        if nxt:
            navl.append(f'[{nxt[2]} →]({nxt[1]})')
        nav = ' · '.join(navl)
        body = squeeze(block(s, fname))
        # índice del módulo
        h3 = [(n.attrs['id'], clean(inline(n, fname))) for n in s.find_all('h3') if 'id' in n.attrs]
        mini = []
        if len(h3) > 1:
            mini = ['', '**En este módulo:** ' + ' · '.join(f'[{t}](#{a})' for a, t in h3), '']
        # insertar mini índice tras el título
        out = [nav, '', f'<a id="{sid}"></a>', ''] + body[:1] + mini + body[1:] + ['', '---', '', nav, '']
        txt = '\n'.join(out)
        txt = re.sub(r'\n{3,}', '\n\n', txt)
        txt = txt.replace('un recuadro verde que resume', 'un recuadro de nota que resume').replace('Las secciones con pasos numerados (círculos verdes)', 'Las secciones con pasos numerados')
        open(os.path.join(DOCS, fname), 'w', encoding='utf-8').write(txt)

    # ---------- README ----------
    hero = next(p.root.find_all('header'))
    h1 = clean(next(hero.find_all('h1')).text())
    desc = clean(next(hero.find_all('p')).text())
    kp = [(clean(k.find_all('b').__next__().text()), clean(k.find_all('span').__next__().text()))
          for k in next(hero.find_all('div', 'kpis')).kids if isinstance(k, Node)]
    R = [f'# {h1}', '', f'<p align="center"><img src="img/06_02_ensamble_restringido.jpg" width="820" alt="Ensamble del proyecto modelo"></p>', '',
         desc, '', ' · '.join(f'**{a}** {b}' for a, b in kp), '',
         '> [!TIP]', '> **¿Prefieres la versión web?** Descarga el repositorio y abre `index.html`, o actívala con GitHub Pages (Settings › Pages › Deploy from a branch › main / root). Tiene barra de navegación fija, imágenes que se amplían al hacer clic y botón para copiar el código.', '',
         '## 📚 Índice', '',
         '| # | Módulo | Qué aprendes |', '|---|---|---|']
    for sid, fname, title, s in files:
        intro = next(s.find_all('div', 'intro'), None)
        first = ''
        if intro:
            pp = next(intro.find_all('p'), None)
            first = clean(re.sub(r'\*\*', '', inline(pp, 'README.md'))) if pp else ''
            first = re.split(r'(?<=\.)\s', first)[0]
        else:
            lead = next(s.find_all('p', 'lead'), None)
            first = re.split(r'(?<=\.)\s', clean(re.sub(r'\*\*', '', inline(lead, 'README.md'))))[0] if lead else ''
            if not first:
                first = ', '.join(re.sub(r'`.*?`', '', clean(inline(n, 'README.md'))).strip() for n in s.find_all('h3'))
        num = re.match(r'^(\d+)\.', title)
        n = num.group(1) if num else '–'
        name = re.sub(r'^\d+\.\s*', '', title)
        R.append(f'| {n} | [{name}](docs/{fname}) | {first} |')
    R += ['', '## 🔎 Índice detallado', '']
    for sid, fname, title, s in files:
        R.append(f'<details><summary><b>{html.escape(title)}</b></summary>\n')
        for n in s.find_all('h3'):
            if 'id' in n.attrs:
                R.append(f'- [{clean(inline(n, "README.md"))}](docs/{fname}#{n.attrs["id"]})')
        R.append('\n</details>\n')
    R += ['## 🧩 Cómo leer los árboles de opciones', '',
          'Cada comando de Inventor se explica así:', '',
          '- **Opción (botón de la cinta)**: qué hace el comando y cuándo usarlo.',
          '  - ↳ **Parámetro**: un campo o casilla del cuadro de diálogo.',
          '    - ↳ *Subparámetro*: una opción dentro de ese campo.', '',
          'Los nombres van en español como en Inventor 2024 y, entre paréntesis, en inglés. Las etiquetas `probado` marcan lo que se construyó de verdad en el proyecto modelo; `no instalado`, módulos que se explican sin capturas.', '',
          '## 📁 Contenido del repositorio', '',
          '| Carpeta / archivo | Qué es |', '|---|---|',
          '| [`docs/`](docs/) | El manual en Markdown, un archivo por módulo (lo que ves en GitHub) |',
          '| [`index.html`](index.html) | El mismo manual como página web única |',
          '| [`img/`](img/) | Capturas optimizadas que usa el manual |',
          '| [`modelo/`](modelo/) | Archivos de Inventor del proyecto: piezas, ensambles, plano, Excel de parámetros, PDF, STEP y DXF |',
          '| [`capturas_originales/`](capturas_originales/) | Capturas en PNG a resolución completa (respaldo) |',
          '| [`fuente/`](fuente/) | Generadores (`build.py` → HTML, `build_md.py` → Markdown), textos de los árboles y scripts que construyeron el modelo vía la API de Inventor |', '',
          '## 🛠️ Abrir el proyecto modelo en Inventor', '',
          '1. Cierra todos los archivos en Inventor.',
          '2. **Archivo › Gestionar › Proyectos › Nuevo › Nuevo proyecto de usuario único**, con la carpeta `modelo/` como espacio de trabajo.',
          '3. Activa el proyecto (doble clic) y abre `MR-100_Reductor.iam`. Si pide resolver un vínculo, apunta a `modelo/`.', '',
          '## ✏️ Editar el manual', '',
          '1. Cambia los textos en `fuente/contenido/*.txt` (resúmenes, árboles, secciones) o los pasos en `fuente/index_base.html`.',
          '2. Regenera las dos versiones:', '',
          '```', 'python fuente/build.py', 'python fuente/build_md.py', '```', '',
          'Formato de los bloques de `fuente/contenido/*.txt`:', '',
          '```', '=== intro section=ID_SECCION', 'Párrafo de "qué vas a poder hacer".', '',
          '=== tree after=ID_TITULO title="Título del árbol"', 'Opción :: qué hace', '  Parámetro :: qué hace', '    Subparámetro :: qué hace', '',
          '=== html after=ID | before=ID | end=ID_SECCION', '<h3 id="...">HTML tal cual</h3>', '```', '',
          '## Notas', '',
          '- Inventor Nastran y Vault no estaban instalados en el equipo donde se hizo el manual: esas secciones se explican sin capturas.',
          '- Los scripts de `fuente/scripts_inventor/` son de referencia y contienen rutas absolutas del equipo original.', '']
    open(os.path.join(ROOT, 'README.md'), 'w', encoding='utf-8').write('\n'.join(R))
    print(f'OK README + {len(files)} módulos en docs/')


if __name__ == '__main__':
    main()
