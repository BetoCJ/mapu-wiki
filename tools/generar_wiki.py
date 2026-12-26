#!/usr/bin/env python3
"""Genera secciones de la wiki a partir de las configs locales de los plugins.

Reescribe SOLO lo que hay entre `<!-- AUTO:inicio nombre -->` y `<!-- AUTO:fin nombre -->`.
Si la pagina no tiene los marcadores, agrega la seccion al final. Es idempotente.

Uso:
    python generar_wiki.py                 # todo
    python generar_wiki.py --solo cajas    # cajas | crafteos | mercado | encantamientos | mascotas | battlepass | brewery | recompensas
    python generar_wiki.py --dry-run       # solo muestra que cambiaria
Nunca lee contrasenas ni tokens: solo cajas, recetas y precios.
"""
import argparse
import difflib
import gzip
import os
import re
import sqlite3
import struct
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import miniyaml  # noqa: E402

WIKI = AQUI.parent
RAIZ = WIKI.parent
PLUGINS = Path(os.environ['WIKI_PLUGINS']) if os.environ.get('WIKI_PLUGINS') else RAIZ / 'Towny-26-3' / 'plugins'

# ---------------------------------------------------------------- utilidades


def limpia(txt):
    """Quita codigos de color (&x, §x, <tags>) y espacios sobrantes."""
    if txt is None:
        return ''
    txt = str(txt)
    # texto ofuscado (§k + letras repetidas, solo decoracion)
    txt = re.sub(r'[§�]k([a-z])\1*(?=[§�\s]|$)', '', txt)
    txt = re.sub('(?:&[0-9a-fk-orA-FK-OR]|[§�].)', '', txt)
    txt = re.sub('<[^<>]{1,60}>', '', txt)
    return re.sub(r'\s+', ' ', txt).strip()


def titulo(clave):
    return clave.replace('minecraft:', '').replace('_', ' ').strip().title()


def num(x, dec=2):
    s = f'{x:.{dec}f}'.rstrip('0').rstrip('.')
    return s or '0'


def md(txt):
    return str(txt).replace('|', '\\|').replace('\n', ' ')


def inyecta(pagina, nombre, cuerpo, dry, titulo_si_falta=None):
    """Reemplaza el bloque AUTO `nombre` en `pagina` (o lo agrega al final)."""
    ini = f'<!-- AUTO:inicio {nombre} -->'
    fin = f'<!-- AUTO:fin {nombre} -->'
    bloque = f'{ini}\n{cuerpo.rstrip()}\n{fin}'
    viejo = pagina.read_text(encoding='utf-8') if pagina.exists() else None
    if viejo is None:
        nuevo = (titulo_si_falta or '') + bloque + '\n'
    elif ini in viejo and fin in viejo:
        a, b = viejo.index(ini), viejo.index(fin) + len(fin)
        nuevo = viejo[:a] + bloque + viejo[b:]
    else:
        nuevo = viejo.rstrip('\n') + '\n\n***\n\n' + bloque + '\n'
    cambia = nuevo != viejo
    try:
        rel = pagina.relative_to(WIKI).as_posix()
    except ValueError:
        rel = pagina.relative_to(RAIZ).as_posix()
    if dry:
        if cambia:
            diff = list(difflib.unified_diff((viejo or '').splitlines(), nuevo.splitlines(), rel, rel, lineterm='', n=0))
            print(f'[dry-run] {rel}: cambiaria ({len(diff)} lineas de diff)')
            for ln in diff[:12]:
                print('   ', ln[:140])
        else:
            print(f'[dry-run] {rel}: sin cambios')
    elif cambia:
        pagina.parent.mkdir(parents=True, exist_ok=True)
        pagina.write_text(nuevo, encoding='utf-8', newline='\n')
        print(f'escrito {rel} ({nuevo.count(chr(10))} lineas)')
    else:
        print(f'sin cambios {rel}')
    return cambia

# --------------------------------------------------------------------- cajas


def _snbt_bloque(s, i):
    """Devuelve el trozo SNBT equilibrado que empieza en s[i] ('{', '[' o comillas)."""
    if s[i] in '"\'':
        q = s[i]
        j = i + 1
        while j < len(s) and s[j] != q:
            j += 2 if s[j] == '\\' else 1
        return s[i:j + 1]
    abre = s[i]
    cierra = '}' if abre == '{' else ']'
    prof, j, q = 0, i, None
    while j < len(s):
        c = s[j]
        if q:
            if c == '\\':
                j += 1
            elif c == q:
                q = None
        elif c in '"\'':
            q = c
        elif c == abre:
            prof += 1
        elif c == cierra:
            prof -= 1
            if prof == 0:
                return s[i:j + 1]
        j += 1
    return s[i:]


def nombre_item(valor):
    """Saca nombre y cantidad de un SNBT de ExcellentCrates."""
    valor = str(valor or '')
    cant = re.search(r'count:(\d+)', valor)
    cant = int(cant.group(1)) if cant else 1
    ident = re.search(r'id:"([^"]+)"', valor)
    ident = ident.group(1) if ident else ''
    m = re.search(r'"minecraft:custom_name":', valor)
    nombre = ''
    if m:
        j = m.end()
        while j < len(valor) and valor[j] == ' ':
            j += 1
        trozo = _snbt_bloque(valor, j)
        textos = re.findall(r'text:"((?:[^"\\]|\\.)*)"', trozo)
        if not textos and trozo[:1] in '"\'':
            textos = [trozo[1:-1]]
        nombre = limpia(''.join(textos))
        nombre = re.sub(r"[^\w\s.,:()\-+/%'¡!¿?$⛃]", '', nombre).strip()
    if not nombre:
        nombre = titulo(ident) or '(sin nombre)'
    return nombre, cant


def nombre_premio(r, rid=''):
    if r.get('Name'):
        return limpia(r['Name']), 1
    pd = (r.get('PreviewData') or {}).get('Data') or {}
    n, c = nombre_item(pd.get('Value'))
    if n == 'Player Head' and rid:
        n = titulo(rid)
    if n == '(sin nombre)':
        for it in (r.get('ItemsData') or {}).values():
            n, c = nombre_item(((it or {}).get('Data') or {}).get('Value'))
            break
    return n, c


def _nombres_oraxen():
    """id de item de Oraxen -> nombre visible (items/**/*.yml). Vacio si no hay copia de Oraxen."""
    res = {}
    d = PLUGINS / 'Oraxen' / 'items'
    if not d.is_dir():
        return res
    for f in d.rglob('*.yml'):
        cur = None
        for ln in f.read_text(encoding='utf-8', errors='ignore').splitlines():
            m = re.match(r'^([A-Za-z0-9_.\-]+):\s*$', ln)
            if m:
                cur = m.group(1)
                continue
            if cur and cur not in res:
                m = re.match(r'^\s{1,4}(?:displayname|display_name|displayName):\s*(.+)$', ln)
                if m:
                    nom = limpia(m.group(1).strip().strip('\'"'))
                    if nom:
                        res[cur] = nom
    return res


def _cajas_v7(base):
    """ExcellentCrates 7.x: objects/{crate,key,rarity,reward}. Devuelve (cajas, nom_rar, orden_rar)."""
    obj = base / 'objects'
    nombres_ox = _nombres_oraxen()
    rar = {}
    for f in (obj / 'rarity').glob('*.yml'):
        b = miniyaml.cargar(f).get('base') or {}
        rar[f.stem] = (limpia(b.get('name', f.stem)), float(b.get('weight', 0) or 0))
    base_orden = ['common', 'uncommon', 'rare', 'epic', 'legendary', 'mythic']
    orden_rar = [k for k in base_orden if k in rar] + sorted(k for k in rar if k not in base_orden)
    nom_rar = {k: rar[k][0] for k in orden_rar}
    llaves = {}
    for f in sorted((obj / 'key').glob('*.yml')):
        llaves[f.stem] = limpia((miniyaml.cargar(f).get('display') or {}).get('name', f.stem))
    cajas = []
    for f in sorted((obj / 'crate').glob('*.yml')):
        d = miniyaml.cargar(f)
        kid = next(iter(((d.get('key_requirements') or {}).get('keys')) or {}), None)
        ids = [(v or {}).get('reward_id') for v in (((d.get('rewards') or {}).get('reward_list')) or {}).values()]
        premios = []
        crudos = []
        for rid in ids:
            rf = obj / 'reward' / f.stem / f'{rid}.yml'
            if not rid or not rf.exists():
                continue
            r = miniyaml.cargar(rf)
            icon = (r.get('preview') or {}).get('icon') or {}
            dat = icon.get('Data') or {}
            nombre = limpia((r.get('preview') or {}).get('name', ''))
            cant = 1
            if nombre and nombre != 'Recompensa':
                pass
            elif icon.get('Provider') == 'oraxen':
                oid = str(dat.get('ID', rid))
                mp = re.match(r'(?:nm_plushie_|pokedoll_)(.+)$', oid)
                nombre = nombres_ox.get(oid) or (f'Peluche {titulo(mp.group(1))}' if mp else titulo(oid))
                cant = int(dat.get('Amount', 1) or 1)
            else:
                nombre, cant = nombre_item(dat.get('Value'))
                if nombre == 'Player Head':
                    nombre = titulo(rid)
            w = float((r.get('base') or {}).get('weight', 0) or 0)
            crudos.append((nombre, cant, str((r.get('Rarity') or {}).get('rarity_id', '')), w))
        total = sum(c[3] for c in crudos)
        for nombre, cant, ra, w in crudos:
            premios.append((nombre, cant, ra, w, (w / total * 100) if total else 0))
        cajas.append(dict(id=f.stem, nombre=limpia((d.get('display') or {}).get('name', f.stem)),
                          llave=llaves.get(kid, kid) if kid else None, premios=premios, total=total))
    return cajas, nom_rar, orden_rar


def gen_cajas():
    base = PLUGINS / 'ExcellentCrates'
    if (base / 'objects' / 'crate').is_dir():
        cajas, nom_rar, orden_rar = _cajas_v7(base)
        return _render_cajas(cajas, nom_rar, orden_rar)
    cfg = miniyaml.cargar(base / 'config.yml')
    rar = (cfg.get('Rewards') or {}).get('Rarities') or {}
    nom_rar = {k: limpia(v.get('Name', k)) for k, v in rar.items()}
    orden_rar = list(nom_rar)
    llaves = {}
    for f in sorted((base / 'keys').glob('*.yml')):
        llaves[f.stem] = limpia(miniyaml.cargar(f).get('Name', f.stem))
    cajas = []
    for f in sorted((base / 'crates').glob('*.yml')):
        d = miniyaml.cargar(f)
        lista = ((d.get('Rewards') or {}).get('List')) or {}
        costos = d.get('Costs') or {}
        kid = next((c.get('KeyId') for c in costos.values() if isinstance(c, dict) and c.get('KeyId')), None)
        premios = []
        total = sum(float(r.get('Weight', 0) or 0) for r in lista.values())
        for rid, r in lista.items():
            n, c = nombre_premio(r, rid)
            w = float(r.get('Weight', 0) or 0)
            premios.append((n, c, str(r.get('Rarity', '')), w, (w / total * 100) if total else 0))
        cajas.append(dict(id=f.stem, nombre=limpia(d.get('Name', f.stem)), llave=llaves.get(kid, kid) if kid else None,
                          premios=premios, total=total))
    return _render_cajas(cajas, nom_rar, orden_rar)


def _render_cajas(cajas, nom_rar, orden_rar):
    L = ['## 📊 Tablas completas de premios (generado)', '',
         '> Esta sección se genera automáticamente desde la configuración de las cajas. '
         'La probabilidad es el peso del premio dividido por el peso total de la caja. '
         'Para actualizarla: `python wiki/tools/generar_wiki.py --solo cajas`.', '',
         f'Cajas registradas: **{len(cajas)}**. Rarezas: ' + ' · '.join(nom_rar[k] for k in orden_rar) + '.', '']
    MAX = 60
    for c in cajas:
        L.append(f'### {c["nombre"]}')
        L.append('')
        L.append(f'Llave: **{c["llave"] or "—"}** · Premios: **{len(c["premios"])}**')
        L.append('')
        if not c['premios']:
            L += ['_Sin premios configurados._', '']
            continue
        resumen = {}
        for _, _, ra, w, p in c['premios']:
            n, s = resumen.get(ra, (0, 0))
            resumen[ra] = (n + 1, s + p)
        L += ['| Rareza | Premios | Probabilidad total |', '|---|---|---|']
        claves = sorted(resumen, key=lambda k: orden_rar.index(k) if k in orden_rar else 99)
        for k in claves:
            n, s = resumen[k]
            L.append(f'| {md(nom_rar.get(k, k or "—"))} | {n} | {num(s)}% |')
        L.append('')
        ordenados = sorted(c['premios'], key=lambda x: (x[3], x[0]))
        L += ['| Premio | Rareza | Probabilidad |', '|---|---|---|']
        for n, cant, ra, w, p in ordenados[:MAX]:
            etiqueta = md(n) + (f' x{cant}' if cant > 1 else '')
            L.append(f'| {etiqueta} | {md(nom_rar.get(ra, ra or "—"))} | {num(p)}% |')
        if len(ordenados) > MAX:
            L.append(f'| _… y {len(ordenados) - MAX} premios más (los más comunes)_ | | |')
        L.append('')
    return '\n'.join(L), dict(cajas=len(cajas), premios=sum(len(c['premios']) for c in cajas))

# ------------------------------------------------------------------ crafteos


def _cantidad(blob):
    try:
        d = gzip.decompress(blob)
    except Exception:
        return 1
    m = re.search(rb'\x03\x00\x05count(.{4})', d, re.S)
    return struct.unpack('>i', m.group(1))[0] if m else 1


def gen_crafteos():
    # MapuCrafteos (desde 2026-11-02) reemplaza a CraftEnhance: misma base SQLite, categorias en categorias.yml
    nuevo = (PLUGINS / 'MapuCrafteos' / 'recipes.db').exists()
    ruta = PLUGINS / ('MapuCrafteos' if nuevo else 'CraftEnhance') / 'recipes.db'
    con = sqlite3.connect(f'file:{ruta.as_posix()}?mode=ro', uri=True)
    cats = {}
    if nuevo:
        txt = (PLUGINS / 'MapuCrafteos' / 'categorias.yml').read_text(encoding='utf-8')
        for m in re.finditer(r'^  (\S+):\s*\n\s+nombre:\s*(.+)$', txt, re.M):
            cats[m.group(1)] = limpia(m.group(2).strip('\'"'))
    else:
        txt = (PLUGINS / 'CraftEnhance' / 'categorys.yml').read_text(encoding='utf-8')
        for m in re.finditer(r'display_name:\s*(.+)\n\s+name:\s*(\S+)', txt):
            cats[m.group(2)] = limpia(m.group(1).strip('\'"'))
    recetas = con.execute('select id,category,shapeless,hidden from recipes').fetchall()
    items = {}
    for rid, slot, name, blob, tipo in con.execute('select recipe_id,slot,name,item_nbt,type from items'):
        items.setdefault(rid, {})[slot] = (limpia(name), _cantidad(blob), tipo)
    mundos = {}
    for rid, w in con.execute('select recipe_id,world from allowed_worlds'):
        mundos.setdefault(rid, []).append(w)

    def legible(n):
        if n.upper() == 'AIR':
            return '—'
        return titulo(n) if re.fullmatch(r'[A-Z0-9_]+', n) else n

    por_cat = {}
    for rid, cat, shapeless, hidden in recetas:
        it = items.get(rid, {})
        res = it.get(9)
        if not res:
            continue
        por_cat.setdefault(cat, []).append((rid, res, it, bool(shapeless), bool(hidden)))
    L = ['## 📜 Recetas del servidor (generado)', '',
         '> Esta sección se genera automáticamente desde MapuCrafteos. Cada receta muestra la cuadrícula de '
         'la mesa de crafteo fila por fila (de arriba hacia abajo); `—` es una casilla vacía. '
         'Los ingredientes con nombre propio son ítems custom del servidor. '
         'Para actualizarla: `python wiki/tools/generar_wiki.py --solo crafteos`.', '',
         f'Total de recetas: **{sum(len(v) for v in por_cat.values())}** en **{len(por_cat)}** categorías.', '']
    for cat in sorted(por_cat, key=lambda c: (c == 'default', cats.get(c, c).lower())):
        rs = sorted(por_cat[cat], key=lambda r: (r[1][0].lower(), r[0]))
        L.append(f'### {md(cats.get(cat, cat.title()))} ({len(rs)})')
        L.append('')
        for rid, res, it, shapeless, hidden in rs:
            nombre = md(legible(res[0]))
            cant = f' x{res[1]}' if res[1] > 1 else ''
            filas = []
            for r in range(3):
                celdas = []
                for c in range(3):
                    g = it.get(r * 3 + c)
                    if not g or g[0].upper() == 'AIR':
                        celdas.append('—')
                    else:
                        celdas.append(md(legible(g[0])) + (f' x{g[1]}' if g[1] > 1 else ''))
                filas.append(celdas)
            filas = [f for f in filas if any(x != '—' for x in f)]
            forma = ' / '.join(' · '.join(f) for f in filas) if filas else '—'
            extra = ''
            if mundos.get(rid):
                extra = f' _(solo en {", ".join(sorted(mundos[rid]))})_'
            L.append(f'- **{nombre}**{cant}{extra}: {forma}')
        L.append('')
    return '\n'.join(L), dict(recetas=sum(len(v) for v in por_cat.values()), categorias=len(por_cat))

# ------------------------------------------------------------------ mercado


def gen_mercado():
    base = PLUGINS / 'Nascraft'
    items = miniyaml.cargar(base / 'items.yml').get('items') or {}
    cats = miniyaml.cargar(base / 'categories.yml').get('categories') or {}
    precio, alias, hijos = {}, {}, {}
    for k, v in items.items():
        v = v or {}
        precio[k] = float(v.get('initial-price', 0) or 0)
        alias[k] = v.get('alias')
        for hk, hv in (v.get('child') or {}).items():
            hv = hv or {}
            precio[hk] = precio[k] * float(hv.get('multiplier', 1) or 1)
            alias[hk] = hv.get('alias')
            hijos.setdefault(k, []).append(hk)

    def nom(k):
        return limpia(alias.get(k)) or titulo(k)

    def fmt(p):
        return '$' + (f'{p:,.2f}' if p < 100 else f'{p:,.0f}')

    usados = set()
    L = ['## 💹 Precios base por categoría (generado)', '',
         '> Esta sección se genera automáticamente desde Nascraft. Son los precios **iniciales**; '
         'el precio real sube o baja según la oferta y la demanda (ver `/market`). '
         'Las variantes (losas, escaleras, etc.) se derivan del ítem principal. '
         'Para actualizarla: `python wiki/tools/generar_wiki.py --solo mercado`.', '']
    total_items = 0
    for cid in sorted(cats, key=lambda x: int(x) if str(x).isdigit() else 999):
        c = cats[cid] or {}
        lista = [i for i in (c.get('items') or []) if i in precio]
        if not lista:
            continue
        L.append(f'### {md(limpia(c.get("display-name", cid)))}')
        L += ['', '| Ítem | Precio base |', '|---|---|']
        for k in lista:
            usados.add(k)
            L.append(f'| {md(nom(k))} | {fmt(precio[k])} |')
            total_items += 1
            for h in hijos.get(k, []):
                usados.add(h)
                L.append(f'| ↳ {md(nom(h))} | {fmt(precio[h])} |')
                total_items += 1
        L.append('')
    resto = [k for k in items if k not in usados]
    if resto:
        L += ['### Otros', '', '| Ítem | Precio base |', '|---|---|']
        for k in resto:
            L.append(f'| {md(nom(k))} | {fmt(precio[k])} |')
            total_items += 1
            for h in hijos.get(k, []):
                if h not in usados:
                    usados.add(h)
                    L.append(f'| ↳ {md(nom(h))} | {fmt(precio[h])} |')
                    total_items += 1
        L.append('')
    return '\n'.join(L), dict(items=total_items, categorias=len(cats))

# ------------------------------------------------------------ encantamientos

# (clave AE, titulo, resumen, pagina de detalle)
GRUPOS_AE = [
    ('SIMPLE', '⚪ Simple', 'Básicos de utilidad y combate menor.', 'encantamientos-simple'),
    ('UNIQUE', '🟢 Único', 'Efectos moderados y debuffs.', 'encantamientos-unico'),
    ('ELITE', '🔵 Elite', 'Habilidades de combate especializadas.', 'encantamientos-elite'),
    ('ULTIMATE', '🟣 Ultimate', 'Poderosos, con efectos de área.', 'encantamientos-ultimate'),
    ('LEGENDARY', '🟡 Legendario', 'Raros y muy fuertes.', 'encantamientos-legendario'),
    ('FABLED', '🔴 Fabled', 'Los más poderosos del servidor. No salen de la mesa de encantamientos.', 'encantamientos-fabled'),
]
NOVEDADES_AE = {'kullkull', 'trapial', 'rewe', 'namku', 'mollfun', 'waiki', 'palin', 'shumpall', 'kaikai',
                'degun', 'nuyun', 'ketran', 'poni', 'tukukan'}
_FICHAS_AE = []


def _fichas_ae():
    """El texto de cada nivel sale del mismo traductor que la guia en PDF (guia-encantamientos/generar.py)."""
    if not _FICHAS_AE:
        sys.path.insert(0, str(RAIZ / 'guia-encantamientos'))
        import generar
        d = miniyaml.cargar(PLUGINS / 'AdvancedEnchantments' / 'enchantments.yml')
        _FICHAS_AE.extend(generar.construir(d))
    return _FICHAS_AE


def _nombre_ae(f):
    return md(f['nombre']) + (' 🆕' if f['id'] in NOVEDADES_AE else '')


def _extremos(filas, campo):
    vals = list(dict.fromkeys([filas[0][campo], filas[-1][campo]]))
    if len(vals) == 1:
        return vals[0]
    a, b = vals
    if '—' in vals:
        return ' a '.join(vals)
    return a.replace(' %', '').replace(' s', '') + '–' + b


def _marcas_almas(f):
    texto = ' '.join(t for x in f['filas'] for t in x['efectos'] + x['conds'])
    m = re.search(r'(?:Gasta|Coste:) (\d+) almas', texto)
    out = [f'👻 gasta {m.group(1)} almas'] if m else []
    if 'alma(s) al objeto' in texto:
        out.append('👻 genera almas')
    return out


def gen_encantamientos():
    fichas = _fichas_ae()
    L = [f'Hay **{len(fichas)} encantamientos personalizados** en total. Cada rareza tiene su página con el detalle '
         'nivel por nivel. **Prob.** es la probabilidad de activarse y **Espera** el enfriamiento (del nivel 1 al máximo). '
         '🆕 marca los más recientes.', '']
    L += ['| Rareza | Encantamientos |', '|---|---:|']
    for g, nombre, _, pag in GRUPOS_AE:
        L.append(f'| [{nombre}]({pag}.md) | {sum(1 for f in fichas if f["grupo"] == g)} |')
    L.append('')
    for g, nombre, desc, pag in GRUPOS_AE:
        L += [f'### {nombre}', '', f'{desc} → [Ver el detalle por nivel]({pag}.md)', '',
              '| Encantamiento | Aplica a | Niv. | Prob. | Espera | Qué hace |', '|---|---|---:|---:|---:|---|']
        for f in fichas:
            if f['grupo'] != g:
                continue
            extra = ''.join(f' · {m}' for m in _marcas_almas(f))
            if f['off']:
                extra = ' · ⛔ **Desactivado**'
            elif f['oculto']:
                extra += ' · 🎁 solo por eventos o admin'
            L.append(f'| **{_nombre_ae(f)}** | {md(f["objetos"])} | {len(f["filas"])} | {_extremos(f["filas"], "prob")} | '
                     f'{_extremos(f["filas"], "cd")} | {md(f["desc"])}{extra} |')
        L.append('')
    L += ['### ⛔ Incompatibilidades', '',
          'Estos encantamientos **no se pueden tener juntos** en el mismo objeto:', '']
    vistos = set()
    for f in fichas:
        for otro in f['incompat']:
            par = frozenset([f['nombre'], otro])
            if par not in vistos:
                vistos.add(par)
                L.append(f'- **{md(f["nombre"])}** ✕ {md(otro)}')
    L.append('')
    return '\n'.join(L), dict(encantamientos=len(fichas))


def gen_encantamientos_rareza(grupo):
    L = []
    for f in _fichas_ae():
        if f['grupo'] != grupo:
            continue
        L += [f'### {_nombre_ae(f)}', '',
              f'**Se pone en:** {f["objetos"]} · **Se activa:** {f["cuando"]} · **Niveles:** {len(f["filas"])}', '',
              f'_{f["desc"]}_', '']
        if f['off']:
            L += ['{% hint style="warning" %}', f['off'], '{% endhint %}', '']
            continue
        comunes = [c for c in f['filas'][0]['conds'] if all(c in x['conds'] for x in f['filas'])]
        if comunes:
            L += [f'**Condiciones:** {". ".join(comunes)}.', '']
        L += ['| Nivel | Prob. | Espera | Qué hace |', '|---:|---:|---:|---|']
        for x in f['filas']:
            texto = [t for t in x['efectos']]
            propias = [c for c in x['conds'] if c not in comunes]
            cada = f' _(cada {x["cada"]} s)_' if x['cada'] else ''
            cola = f' _({"; ".join(propias)})_' if propias else ''
            L.append(f'| {x["n"]} | {x["prob"]} | {x["cd"]} | {md(" · ".join(texto))}{md(cola)}{cada} |')
        L.append('')
        if f['incompat']:
            L += [f'⛔ **No se combina con:** {", ".join(f["incompat"])}.', '']
        if f['oculto']:
            L += ['🎁 No sale en `/enchanter`: solo por eventos o administración.', '']
    return '\n'.join(L)


# ----------------------------------------------------------------- mascotas

RAREZAS_PET = {1: ('🟢 Comunes', 'Común'), 2: ('🔵 Raras', 'Rara'), 3: ('🟣 Épicas', 'Épica'), 4: ('🟡 Legendarias', 'Legendaria')}


PAG_HABILIDADES = '''# 🧬 Habilidades de las mascotas

Tu mascota sube de nivel y desbloquea **habilidades** a través de su **árbol de habilidades** (`/petchooseskilltree`).

1. **Nivel 1:** elige un rol (combate, utilidad o movilidad).
2. **Nivel 20:** asciende gratis al árbol de **firma ✦** de su familia o a la continuación de su rol.
3. **Nivel 50:** las mascotas **legendarias** de ciertas familias pueden ascender a su versión **mítica**.

Además, las mascotas más raras tienen **más vida base** y todas muestran su **nivel** sobre la cabeza.

***

## 🧬 Familias

'''

def gen_mascotas():
    por = {1: [], 2: [], 3: [], 4: []}
    paginas = sorted((PLUGINS / 'DeluxeMenus' / 'gui_menus').glob('mascotas_especiales_*.yml'), key=lambda f: int(re.search(r'_(\d+)', f.name).group(1)))
    for pagina in paginas:
        m = miniyaml.cargar(pagina)
        for k, v in (m.get('items') or {}).items():
            cmds = v.get('left_click_commands') or []
            if not any('petadmin create' in str(c) for c in cmds):
                continue
            precio = next((int(str(c).split()[-1]) for c in cmds if 'points take' in str(c)), 0)
            lore = v.get('lore') or []
            por[{120: 1, 250: 2, 450: 3, 800: 4}.get(precio, 1)].append((limpia(v.get('display_name')), limpia(lore[0]) if lore else '', precio))
    total = sum(len(x) for x in por.values())
    L = [f'Hay **{total} mascotas especiales** a la venta. Cada una se compra con **MapuPoints** en `/mascotasespeciales` '
         'y se puede ver girando en 3D en [servidor.mapucraft.com/mascotas](https://servidor.mapucraft.com/mascotas).', '']
    L += ['| Rareza | Precio | Mascotas |', '|---|---:|---:|']
    for n in (1, 2, 3, 4):
        precio = por[n][0][2] if por[n] else 0
        L.append(f'| {RAREZAS_PET[n][0]} | {precio} MapuPoints | {len(por[n])} |')
    L.append('')
    for n in (1, 2, 3, 4):
        if not por[n]:
            continue
        L += [f'### {RAREZAS_PET[n][0]} · {por[n][0][2]} MapuPoints', '', '| Mascota | Descripción |', '|---|---|']
        for nom, desc, _ in sorted(por[n], key=lambda x: x[0].lower()):
            L.append(f'| **{md(nom)}** | {md(desc)} |')
        L.append('')
    return '\n'.join(L), dict(mascotas=total)



def gen_mascotas_habilidades():
    """Familias de mascotas con arbol de habilidades propio (MyPet/skilltrees, Order >= 300)."""
    import json as _json
    nombres, rareza = {}, {}
    for pagina in (PLUGINS / 'DeluxeMenus' / 'gui_menus').glob('mascotas_especiales_*.yml'):
        m = miniyaml.cargar(pagina)
        for k, v in (m.get('items') or {}).items():
            for c in (v.get('left_command' if False else 'left_click_commands') or []):
                if 'petadmin create' in str(c):
                    pid = str(c).split('mypet:')[-1].strip().lower()
                    nombres[pid] = limpia(v.get('display_name'))
                    rareza[pid] = 0
    arboles = {}
    for f in sorted((PLUGINS / 'MyPet' / 'skilltrees').glob('*.st.json')):
        d = _json.loads(f.read_text(encoding='utf-8'))
        if d.get('Order', 0) >= 300:
            arboles[d['ID']] = d
    L = ['Cada familia tiene un **árbol de habilidades de firma** (✦) que se elige al llegar al **nivel 20**. '
         'Las mascotas **legendarias** de algunas familias pueden ascender otra vez al **nivel 50** a una versión mítica.', '']
    L += ['| Familia | Mascotas | Habilidad mítica (nv. 50) |', '|---|---|---|']
    familias = [(k, v) for k, v in arboles.items() if not k.endswith('Mitico')]
    for k, v in sorted(familias, key=lambda kv: kv[1]['Order']):
        mit = arboles.get(k + 'Mitico')
        pets = sorted({nombres.get(p.lower(), p) for p in v['MobTypes']}, key=str.lower)
        L.append(f"| **{md(limpia(v['Name']))}** | {md(', '.join(pets))} | {md(limpia(mit['Name'])) if mit else '—'} |")
    L.append('')
    for k, v in sorted(familias, key=lambda kv: kv[1]['Order']):
        L += [f"### {md(limpia(v['Name']))}", '']
        for ln in v['Description']:
            ln = re.sub(r'<bold>(.*?)</bold>\s*<reset>', r'**'+chr(92)+'1**: ', ln)
            L.append(f"- {md(limpia(ln)).lstrip('- ').strip()}")
        mit = arboles.get(k + 'Mitico')
        if mit:
            leg = sorted({nombres.get(p.lower(), p) for p in mit['MobTypes']}, key=str.lower)
            L.append(f"- 🟡 **{md(limpia(mit['Name']))}** (nivel 50, solo legendarias): {md(', '.join(leg))}")
        L.append('')
    return chr(10).join(L), dict(familias=len(familias))

# --------------------------------------------------------------- battlepass

def gen_battlepass():
    bp = PLUGINS / 'BattlePass'
    rew = miniyaml.cargar(bp / 'rewards.yml')
    libre = miniyaml.cargar(bp / 'passes' / 'free.yml')['tiers']
    prem = miniyaml.cargar(bp / 'passes' / 'premium.yml')['tiers']
    st = miniyaml.cargar(bp / 'settings.yml')

    def r_txt(rids):
        partes = []
        for r in rids or []:
            for ln in (rew.get(r, {}).get('lore-addon') or []):
                t = limpia(ln).lstrip('✦➠>').strip()
                t = t.replace('(MapuCore)', '').strip()
                partes.append(t)
        return ' + '.join(partes) or '—'

    ini = st['current-season']['start-date']
    # La temporada se configura a las 23:05 del dia anterior; se anuncia (y cuenta) como el dia siguiente.
    try:
        import datetime as _dt
        _h = int(str(st['current-season'].get('start-time', '00:00')).split(':')[0])
        if _h >= 18:
            _d = _dt.datetime.strptime(str(ini), '%d/%m/%Y') + _dt.timedelta(days=1)
            ini = _d.strftime('%d/%m/%Y')
    except (ValueError, TypeError):
        pass
    L = [f'Temporada actual: inicia el **{ini}** · **{len(prem)} niveles** (gratis y premium).', '',
         '| Nivel | Puntos del nivel | Total | 🆓 Gratis | 💎 Premium |', '|---:|---:|---:|---|---|']
    acum = 0
    for n in sorted(prem, key=lambda x: int(x)):
        pts = int(prem[n].get('required-points', 0))
        acum += pts
        f = libre.get(n) or {}
        hito = '⭐ ' if (('locked-tier-item' in prem[n]) or ('locked-tier-item' in f)) else ''
        L.append(f'| {hito}**{n}** | {pts} | {acum} | {md(r_txt(f.get("rewards")))} | {md(r_txt(prem[n].get("rewards")))} |')
    L += ['', '> ⭐ = nivel destacado: tiene un ícono propio en el menú del pase.', '']
    return '\n'.join(L), dict(niveles=len(prem))


def gen_bp_misiones():
    bp = PLUGINS / 'BattlePass' / 'quests'
    L = ['### 🗓️ Misiones semanales', '', '| Semana | 🆓 Gratis | 💎 Premium |', '|---:|---|---|']
    for n in range(1, 11):
        f = bp / f'week-{n}-quests.yml'
        if not f.exists():
            continue
        q = miniyaml.cargar(f).get('quests') or {}
        gr = [limpia(v.get('name')).title() for v in q.values() if v.get('exclusive') != 'premium']
        pr = [limpia(v.get('name')).title() for v in q.values() if v.get('exclusive') == 'premium']
        L.append(f'| **{n}** | {md(", ".join(gr))} | {md(", ".join(pr))} |')
    eventos = sorted(bp.glob('event-*-quests.yml'))
    if eventos:
        L += ['', '### 🎉 Eventos del pase', '', '| Evento | Fechas | Misiones |', '|---|---|---:|']
        for f in eventos:
            d = miniyaml.cargar(f)
            c = d.get('category') or {}
            L.append(f'| {md(limpia(c.get("name")))} | {c.get("start", {}).get("date")} → {c.get("end", {}).get("date")} | {len(d.get("quests") or {})} |')
    dq = miniyaml.cargar(bp / 'daily-quests.yml').get('quests') or {}
    L += ['', f'Las **misiones diarias** salen de un grupo de **{len(dq)}** misiones y se reparten por dificultad: 2 fáciles, 2 normales y 1 difícil cada día.', '']
    return '\n'.join(L), dict(diarias=len(dq))


# ------------------------------------------------------------------ brewery

MAT_ES = {
    'Wheat': 'Trigo', 'Sugar': 'Azúcar', 'Sugar_Cane': 'Caña de azúcar', 'Sweet_Berries': 'Bayas dulces', 'Apple': 'Manzana',
    'Potato': 'Papa', 'Cocoa_Beans': 'Cacao', 'Milk_Bucket': 'Balde de leche', 'Egg': 'Huevo', 'Fern': 'Helecho',
    'Snowball': 'Bola de nieve', 'Cactus': 'Cactus', 'Honey_Bottle': 'Botella de miel', 'Melon_Slice': 'Rodaja de melón',
    'Kelp': 'Algas', 'Blaze_Powder': 'Polvo de blaze', 'Gold_Nugget': 'Pepita de oro', 'Poisonous_Potato': 'Papa venenosa',
    'Red_Mushroom': 'Champiñón rojo', 'Brown_Mushroom': 'Champiñón marrón', 'Beetroot': 'Remolacha', 'Dandelion': 'Diente de león',
    'Poppy': 'Amapola', 'Bamboo': 'Bambú', 'Nether_Wart': 'Verruga del Nether', 'Magma_Cream': 'Crema de magma',
    'Chorus_Fruit': 'Fruto de chorus', 'Ender_Pearl': 'Perla de ender', 'Spider_Eye': 'Ojo de araña',
    'Fermented_Spider_Eye': 'Ojo de araña fermentado', 'Slime_Ball': 'Bola de slime', 'Lapis_Lazuli': 'Lapislázuli',
    'Carrot': 'Zanahoria', 'Sponge': 'Esponja', 'Red_Dye': 'Tinte rojo', 'Yellow_Dye': 'Tinte amarillo',
    'Iron_Nugget': 'Pepita de hierro', 'Charcoal': 'Carbón vegetal', 'Pumpkin': 'Calabaza', 'blue-flowers': 'Flores azules',
}
WOOD_ES = {0: 'cualquiera', 1: 'abedul', 2: 'roble', 3: 'jungla', 4: 'abeto', 5: 'acacia', 6: 'roble oscuro', 7: 'carmesí', 8: 'distorsionado',
           9: 'manglar', 10: 'cerezo', 11: 'bambú', 12: 'cobre cortado', 13: 'roble pálido'}
EFF_ES = {'SPEED': 'Velocidad', 'REGENERATION': 'Regeneración', 'ABSORPTION': 'Absorción', 'FIRE_RESISTANCE': 'Resist. al fuego',
          'SATURATION': 'Saturación', 'WATER_BREATHING': 'Resp. acuática', 'NIGHT_VISION': 'Visión nocturna', 'STRENGTH': 'Fuerza',
          'JUMP_BOOST': 'Salto', 'HASTE': 'Prisa', 'RESISTANCE': 'Resistencia', 'HEALTH_BOOST': 'Salud extra',
          'INVISIBILITY': 'Invisibilidad', 'POISON': 'Veneno', 'WEAKNESS': 'Debilidad', 'NAUSEA': 'Náusea', 'BLINDNESS': 'Ceguera',
          'SLOWNESS': 'Lentitud', 'INSTANT_HEALTH': 'Curación', 'INSTANT_DAMAGE': 'Daño'}


BX_ESPECIALES = ['nether_brew', 'end_elixir', 'witch_brew']
BX_CHILENAS = ['pisco_sour', 'terremoto', 'cola_de_mono', 'piscola', 'vaina', 'araucano', 'mote_con_huesillo', 'borgona', 'melvin', 'jote',
               'serena_libre', 'pihuelo', 'pajarete', 'enguindado', 'candola', 'chuflay', 'navegado', 'mango_sour', 'ruso_blanco_cl',
               'chicha', 'chicha_uva', 'clery']
BX_CERVEZAS = ['wheatbeer', 'beer', 'darkbeer', 'pumpkin_beer', 'honey_beer', 'ginger_beer', 'escudo', 'cristal', 'baltica', 'becker', 'royal_guard', 'kross']
BX_VINOS = ['wine', 'white_wine', 'apple_wine', 'berry_wine', 'champagne', 'sangria', 'tinto_de_verano', 'rebujito', 'kalimotxo', 'cidre',
            'sake', 'umeshu', 'pulque', 'mead', 'ap_mead', 'berry_mead']
BX_DESTILADOS = ['whiskey', 'fire_whiskey', 'bourbon', 'rum', 'cachaza', 'vodka', 'g_vodka', 'melon_vodka', 'shroom_vodka', 'gin', 'tequila',
                 'absinthe', 'gr_absinthe', 'brandy', 'cognac', 'grappa', 'apple_liquor', 'shochu', 'moonshine', 'beetroot_spirit']
BX_LICORES = ['dandelion_liquor', 'poppy_liquor', 'bamboo_liquor', 'amaretto', 'cherry_liquor', 'coffee_liquor', 'limoncello', 'eggnog']

def gen_brewery():
    ruta = PLUGINS / 'BreweryX' / 'recipes.yml'
    rec = miniyaml.cargar(ruta)['recipes']

    def categoria(rid, v):
        # misma clasificacion que se uso al ordenar recipes.yml (el plugin puede borrar los comentarios del archivo)
        if rid in BX_ESPECIALES:
            return 'Especiales (Nether, End y brujería)'
        if rid in BX_CHILENAS:
            return 'Bebidas chilenas y latinoamericanas'
        if v.get('alcohol') in (None, 0) or int(v['alcohol']) <= 0:
            return 'Sin alcohol y refrescos'
        for nombre, lst in (('Cervezas', BX_CERVEZAS), ('Vinos, fermentados e hidromieles', BX_VINOS), ('Destilados', BX_DESTILADOS), ('Licores', BX_LICORES)):
            if rid in lst:
                return nombre
        return 'Cócteles'

    secc = {rid: categoria(rid, v) for rid, v in rec.items()}
    orden = ['Especiales (Nether, End y brujería)', 'Bebidas chilenas y latinoamericanas', 'Cervezas', 'Vinos, fermentados e hidromieles',
             'Destilados', 'Licores', 'Cócteles', 'Sin alcohol y refrescos']
    cfg = miniyaml.cargar(PLUGINS / 'BreweryX' / 'config.yml')
    min_ano = int(cfg.get('agingYearDuration', 20))

    def mat(i):
        nombre, _, cant = str(i).partition('/')
        return f'{MAT_ES.get(nombre, titulo(nombre))} ×{cant or 1}'

    def efecto(e):
        p = str(e).split('/')
        return EFF_ES.get(p[0], titulo(p[0]))

    def cap(s):
        return s

    L = [f'Hay **{len(rec)} bebidas** en {len(orden)} categorías. Esta lista se genera sola desde el archivo de recetas, así que siempre coincide con el servidor. '
         f'**Cocción** son minutos reales en el caldero; **Destilar** es el número de destilaciones; **Barril** es la madera y los años de añejado '
         f'(1 año = {min_ano} minutos reales); **Alc.** es el alcohol que sube al beberla perfecta.', '']
    L += ['| Categoría | Bebidas |', '|---|---:|']
    for s in orden:
        L.append(f'| {md(cap(s))} | {sum(1 for r in rec if secc.get(r) == s)} |')
    L.append('')
    for s in orden:
        ids = [r for r in rec if secc.get(r) == s]
        if not ids:
            continue
        L += [f'### {md(cap(s))}', '',
              '| Bebida | Ingredientes | Cocción | Destilar | Barril | Alc. | Efectos |', '|---|---|---:|---:|---|---:|---|']
        for r in ids:
            v = rec[r]
            nombres = str(v.get('name')).split('/')
            nom = limpia(nombres[1] if len(nombres) == 3 else nombres[-1])
            wood, age = v.get('wood'), v.get('age')
            barril = f'{WOOD_ES.get(int(wood or 0), "cualquiera")}, {age} años' if age else '—'
            runs = v.get('distillruns')
            alc = v.get('alcohol')
            efs = ', '.join(dict.fromkeys(efecto(e) for e in (v.get('effects') or [])))
            ings = ', '.join(mat(i) for i in v.get('ingredients') or [])
            L.append(f'| **{md(nom)}** | {md(ings)} | {v.get("cookingtime")} min | {runs if runs else "—"} | {barril} | '
                     f'{alc if alc else "—"} | {md(efs) if efs else "—"} |')
        L.append('')
    return '\n'.join(L), dict(recetas=len(rec), categorias=len(orden))


# ------------------------------------------------------------ recompensas de sesion (DailyRewards)

KEYS_DR = {'diaria': 'Llave Diaria', 'pinata': 'Llave Piñata', 'peluches': 'Llave Peluches', 'muebles': 'Llave Muebles'}


def _accion_dr(a):
    a = str(a)
    m = re.match(r'\[console\] (?:crate key|cratekey) give %player% (\S+) (\d+)', a)
    if m:
        return ('🗝️ ' + KEYS_DR.get(m.group(1), titulo(m.group(1))), int(m.group(2)), 0)
    m = re.match(r'\[console\] ei give %player% llavealeatorea (\d+)', a)
    if m:
        return ('🎲 Llave Aleatoria', int(m.group(1)), 1)
    m = re.match(r'\[console\] cmi money give %player% (\d+)', a)
    if m:
        return ('💰 Dinero', int(m.group(1)), 2)
    m = re.match(r'\[console\] points give %player% (\d+)', a)
    if m:
        return ('💠 MapuPoints', int(m.group(1)), 3)
    return None


def gen_dailyrewards():
    cfg = miniyaml.cargar(PLUGINS / 'DailyRewards' / 'config.yml')['config']
    NL = chr(10)
    L = []
    for per, titulo_, horas_key in (('daily', '☀️ Recompensa diaria', 'daily-cooldown'), ('weekly', '📅 Recompensa semanal', 'weekly-cooldown'),
                                    ('monthly', '🗓️ Recompensa mensual', 'monthly-cooldown')):
        horas = int(cfg.get(horas_key, 0))
        cada = f'{horas} horas' if horas < 48 else f'{horas // 24} días'
        normal = {n: (c, o) for n, c, o in filter(None, (_accion_dr(a) for a in cfg.get(f'{per}-rewards') or []))}
        premium = {n: (c, o) for n, c, o in filter(None, (_accion_dr(a) for a in cfg.get(f'{per}-premium-rewards') or []))}
        L += [f'### {titulo_}', '', f'Se puede reclamar **cada {cada}**.', '', '| | Normal | Premium |', '|---|---:|---:|']
        for n in list(dict.fromkeys(list(normal) + list(premium))):
            def f(d):
                if n not in d:
                    return '—'
                c = d[n][0]
                return '$' + f'{c:,}'.replace(',', '.') if n.endswith('Dinero') else f'{c}x'
            L.append(f'| {n} | {f(normal)} | {f(premium)} |')
        L.append('')
    return NL.join(L), dict(periodos=3)


# --------------------------------------------------------------------- main


PAG_MERCADO = """# 💹 Mercado Global

El **mercado global** de Mapucraft funciona con precios que se mueven según la oferta y la demanda: si muchos jugadores venden un ítem, su precio baja; si lo compran, sube. Ábrelo con `/market`.

Abajo tienes el precio **base** de cada ítem. Úsalo como referencia: el precio del momento puede ser distinto.

***

"""


# ------------------------------------------------------------ mascotas: fichas y arboles (MyPet)

PAG_FICHAS = """# 📋 Fichas de las mascotas

Estadísticas base de **todas las mascotas especiales** de la tienda (`/mascotasespeciales`), tomadas de la configuración real de MyPet.

* **Vida:** puntos de vida base (2 puntos = 1 corazón). Sube con las habilidades de *vida extra* al ganar niveles.
* **Velocidad:** velocidad de movimiento base (más alto = más rápida).
* **Árbol inicial:** al empezar eliges uno; define cómo va a crecer tu mascota. Con los niveles (hasta el **100**) gana habilidades.
* **Ascensiones:** al nivel **20** puedes ascender a un árbol más fuerte; las ✦ de firma son propias de la familia de la mascota y sus versiones **míticas** se abren al nivel **50**.

Para ver qué hace cada árbol (daño, vida, faro, montura, mochila…) con sus números exactos, mira [Árboles de habilidades](mascotas-arboles.md). La lista con descripciones y precios está en [Mascotas](mascotas.md) y puedes verlas en 3D en [servidor.mapucraft.com/mascotas](https://servidor.mapucraft.com/mascotas).

***

"""

PAG_ARBOLES = """# 🌳 Árboles de habilidades de las mascotas

Cada mascota crece por un **árbol de habilidades** (MyPet). Esta página lista **todos** los árboles del servidor con lo que da cada uno **al nivel máximo (100)**. Las ascensiones incluyen todo lo del árbol que mejoran, así que sus números son totales.

* **Árbol inicial:** se elige al empezar (nivel 1).
* **Ascensión estándar:** al nivel 20, mejora un árbol inicial.
* **✦ Ascensión de firma:** al nivel 20, habilidades propias de una familia de mascotas.
* **✦ Ascensión mítica:** al nivel 50, la evolución final de una ascensión de firma.

Las probabilidades se muestran con tope de 100 %. Mira las estadísticas de cada mascota en [Fichas de las mascotas](mascotas-fichas.md).

***

"""


def _datos_mypet():
    import mypet_datos
    d = mypet_datos.cargar(PLUGINS)
    return mypet_datos.construir(d), d


PLURAL_RAREZA = {'Común': 'Comunes', 'Rara': 'Raras', 'Épica': 'Épicas', 'Legendaria': 'Legendarias'}


def gen_mascotas_fichas():
    res, _ = _datos_mypet()
    M, A = res['mascotas'], res['arboles']
    orden = ['Común', 'Rara', 'Épica', 'Legendaria']
    L = [f'Hay **{len(M)} mascotas especiales** a la venta.', '']
    for r in orden:
        ms = sorted((m for m in M.values() if m['rareza'] == r), key=lambda m: m['nombre'].lower())
        if not ms:
            continue
        hps = [m['hp'] for m in ms if m['hp'] is not None]
        L += [f'## {PLURAL_RAREZA.get(r, r + "s")} · {ms[0]["precio"]} MapuPoints ({len(ms)})', '',
              f'Vida base de {num(min(hps))} a {num(max(hps))} puntos.' if hps else '', '',
              '| Mascota | Vida | Velocidad | Vuela | Come | Árbol inicial | Ascensiones |', '|---|---:|---:|:---:|---|---|---|']
        for m in ms:
            ar = [A[i] for i in m['arboles'] if i in A]
            base = ' / '.join(a['n'] for a in ar if a['t'] == 'base')
            asc = [a['n'] for a in ar if a['t'] == 'ascension']
            fir = ['✦ ' + a['n'] for a in ar if a['t'] == 'firma']
            mit = ['✦ ' + a['n'] + ' (nv. 50)' for a in ar if a['t'] == 'mitico']
            partes = []
            if asc:
                partes.append(', '.join(asc))
            if fir:
                partes.append(', '.join(fir))
            if mit:
                partes.append(', '.join(mit))
            L.append(f'| **{md(m["nombre"])}** | {num(m["hp"]) if m["hp"] is not None else "—"} | '
                     f'{num(m["vel"]) if m["vel"] is not None else "—"} | {"Sí" if m["vuela"] else "No"} | '
                     f'{md(", ".join(m["comida"]) or "—")} | {md(base or "—")} | {md(" · ".join(partes) or "—")} |')
        L.append('')
    return '\n'.join(L), dict(mascotas=len(M))


def gen_mascotas_arboles():
    res, crudo = _datos_mypet()
    M, A = res['mascotas'], res['arboles']
    usan = {}
    for m in M.values():
        for i in m['arboles']:
            usan.setdefault(i, []).append(m['nombre'])
    grupos = [
        ('base', '🌱 Árboles iniciales', lambda a: True),
        ('ascension', '⬆️ Ascensiones estándar (nivel 20)', lambda a: True),
        ('firma', '✦ Ascensiones de firma de las mascotas especiales (nivel 20)', lambda a: a['id'] in usan),
        ('mitico', '✦ Ascensiones míticas (nivel 50)', lambda a: True),
    ]
    L = []
    hechos = set()
    for tipo, titulo, filtro in grupos:
        arbs = sorted((a for a in A.values() if a['t'] == tipo and filtro(a)), key=lambda a: (a['orden'], a['n']))
        if not arbs:
            continue
        L += [f'## {titulo} ({len(arbs)})', '']
        for a in arbs:
            hechos.add(a['id'])
            L.append(f'### {md(a["n"])}')
            L.append('')
            meta = [f'nivel {a["nv"]}']
            if a['desde'] and tipo != 'base':
                nombres = [A[i]['n'] for i in a['desde'] if i in A]
                meta.append('desde: ' + ', '.join(dict.fromkeys(nombres)))
            nm = sorted(set(usan.get(a['id'], [])), key=str.lower)
            if nm:
                meta.append(f'lo usan {len(nm)} mascota(s): ' + ', '.join(nm[:12]) + (f' y {len(nm) - 12} más' if len(nm) > 12 else ''))
            L.append('_' + md(' · '.join(meta)) + '_')
            L.append('')
            if a['d']:
                L.append('*' + md(a['d'][0]) + '*')
                L.append('')
                L += [f'* {md(x.lstrip("- ").strip())}' for x in a['d'][1:]]
                L.append('')
            if a['h']:
                L += ['**Habilidades al nivel 100:**', '']
            for h in a['h']:
                L.append(f'* **{h["n"]}:** {md(h["t"])}' + (f' _(desde nv. {h["nv"]})_' if h['nv'] > 1 else ''))
            L.append('')
    # firmas de mobs vanilla (mascotas normales domesticadas)
    resto = sorted((a for a in A.values() if a['t'] == 'firma' and a['id'] not in hechos), key=lambda a: (a['orden'], a['n']))
    if resto:
        L += [f'## ✦ Ascensiones de firma de mobs vanilla ({len(resto)})', '',
              'Para mascotas normales (mobs domesticados) y no para las de la tienda; cada una es propia de un mob.', '']
        for a in resto:
            tipos = [t for t in (crudo['arboles'][a['id']].get('MobTypes') or [])]
            hab = '; '.join(f'{h["n"]}: {h["t"]}' for h in a['h'])
            L.append(f'* **{md(a["n"])}** ({md(", ".join(tipos))}): {md(hab)}')
        L.append('')
    return '\n'.join(L), dict(arboles=len(A))


def main():
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--dry-run', action='store_true', help='no escribe, solo muestra los cambios')
    ap.add_argument('--solo', choices=['cajas', 'crafteos', 'mercado', 'encantamientos', 'mascotas', 'battlepass', 'brewery', 'recompensas', 'habilidades', 'fichas', 'arboles'], action='append')
    a = ap.parse_args()
    quiere = set(a.solo or ['cajas', 'crafteos', 'mercado', 'encantamientos', 'mascotas', 'battlepass', 'brewery', 'recompensas', 'habilidades', 'fichas', 'arboles'])
    if 'fichas' in quiere:
        cuerpo, st = gen_mascotas_fichas()
        inyecta(WIKI / 'towny' / 'mascotas-fichas.md', 'mascotas-fichas', cuerpo, a.dry_run, PAG_FICHAS)
        print('  ', st)
    if 'arboles' in quiere:
        cuerpo, st = gen_mascotas_arboles()
        inyecta(WIKI / 'towny' / 'mascotas-arboles.md', 'mascotas-arboles', cuerpo, a.dry_run, PAG_ARBOLES)
        print('  ', st)
    if 'cajas' in quiere:
        cuerpo, st = gen_cajas()
        inyecta(WIKI / 'towny' / 'cajas.md', 'cajas', cuerpo, a.dry_run)
        print('  ', st)
    if 'crafteos' in quiere:
        cuerpo, st = gen_crafteos()
        inyecta(WIKI / 'towny' / 'crafteos.md', 'crafteos', cuerpo, a.dry_run)
        print('  ', st)
    if 'mercado' in quiere:
        cuerpo, st = gen_mercado()
        inyecta(WIKI / 'towny' / 'economia' / 'mercado.md', 'mercado', cuerpo, a.dry_run, PAG_MERCADO)
        print('  ', st)
    if 'encantamientos' in quiere:
        cuerpo, st = gen_encantamientos()
        inyecta(WIKI / 'towny' / 'encantamientos.md', 'encantamientos', cuerpo, a.dry_run)
        print('  ', st)
        for g, nombre, desc, pag in GRUPOS_AE:
            cab = (f'# {nombre}\n\n{desc} → [Volver a Encantamientos](encantamientos.md)\n\n'
                   '{% hint style="info" %}\n**Espera** es el enfriamiento antes de que pueda activarse otra vez. '
                   '2 puntos de vida o daño = 1 corazón. Los disparos con arco o ballesta piden tensar al máximo.\n'
                   '{% endhint %}\n\n')
            inyecta(WIKI / 'towny' / f'{pag}.md', f'encantamientos-{g.lower()}', gen_encantamientos_rareza(g), a.dry_run, cab)
    if 'mascotas' in quiere:
        cuerpo, st = gen_mascotas()
        inyecta(WIKI / 'towny' / 'mascotas.md', 'mascotas', cuerpo, a.dry_run)
        print('  ', st)
    if 'habilidades' in quiere:
        cuerpo, st = gen_mascotas_habilidades()
        inyecta(WIKI / 'towny' / 'mascotas-habilidades.md', 'mascotas-habilidades', cuerpo, a.dry_run, PAG_HABILIDADES)
        print('  ', st)
    if 'battlepass' in quiere:
        cuerpo, st = gen_battlepass()
        inyecta(WIKI / 'towny' / 'battlepass.md', 'battlepass-niveles', cuerpo, a.dry_run)
        print('  ', st)
        cuerpo, st = gen_bp_misiones()
        inyecta(WIKI / 'towny' / 'battlepass.md', 'battlepass-misiones', cuerpo, a.dry_run)
        print('  ', st)
    if 'brewery' in quiere:
        cuerpo, st = gen_brewery()
        inyecta(WIKI / 'towny' / 'brewery.md', 'brewery', cuerpo, a.dry_run)
        print('  ', st)
    if 'recompensas' in quiere:
        cuerpo, st = gen_dailyrewards()
        inyecta(WIKI / 'towny' / 'misiones-y-recompensas.md', 'recompensas-sesion', cuerpo, a.dry_run)
        print('  ', st)
    # Rangos: LuckPerms no guarda los requisitos y no hay menu de rangos en DeluxeMenus -> se omite.


if __name__ == '__main__':
    main()
