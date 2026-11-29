# Herramientas de la wiki

Generadores en Python (solo librería estándar, no necesitan PyYAML: traen un parser YAML mínimo en `miniyaml.py`) que mantienen al día partes de la wiki a partir de los datos reales del servidor.

Solo reescriben lo que está entre estos marcadores; todo el texto escrito a mano alrededor se conserva:

```
<!-- AUTO:inicio nombre -->
...contenido generado...
<!-- AUTO:fin nombre -->
```

Si la página no tiene los marcadores, la sección se agrega al final. Son idempotentes: ejecutarlos dos veces seguidas no cambia nada la segunda vez. **Nunca se leen contraseñas, tokens ni webhooks**: solo cajas, recetas y precios.

## Cómo ejecutarlos

Desde la carpeta `MAPUCRAFT`:

```
bot\.venv\Scripts\python.exe wiki\tools\generar_wiki.py --dry-run     # ver qué cambiaría, sin escribir
bot\.venv\Scripts\python.exe wiki\tools\generar_wiki.py               # escribir todo
bot\.venv\Scripts\python.exe wiki\tools\generar_wiki.py --solo cajas  # cajas | crafteos | mercado | encantamientos | mascotas | habilidades | battlepass
bot\.venv\Scripts\python.exe wiki\tools\generar_comandos.py           # guía de comandos
```

Cualquier Python 3.8+ sirve. Los scripts leen la copia local `Towny-26-3\plugins` (solo lectura) o, si defines la variable de entorno `WIKI_PLUGINS`, la carpeta `plugins` que indiques (p. ej. una foto fresca de producción como `Towny-produccion-2026-11-08\plugins`). Desde el 2026-11-08 `cajas` lee el formato de ExcellentCrates 7.x (`objects/crate|key|rarity|reward`; usa también `Oraxen/items` para los nombres) y `crafteos` lee `MapuCrafteos/recipes.db` + `categorias.yml` (con respaldo a CraftEnhance).

## Cuándo ejecutarlos

| Cambiaste... | Descarga la carpeta del plugin y ejecuta | Páginas que se actualizan |
|---|---|---|
| Cajas, llaves o premios (ExcellentCrates) | `generar_wiki.py --solo cajas` | `towny/cajas.md` (sección `cajas`) |
| Recetas (CraftEnhance, `recipes.db`) | `generar_wiki.py --solo crafteos` | `towny/crafteos.md` (sección `crafteos`) |
| Precios o ítems del mercado (Nascraft) | `generar_wiki.py --solo mercado` | `towny/economia/mercado.md` (sección `mercado`) |
| Encantamientos (AdvancedEnchantments, `enchantments.yml`) | `generar_wiki.py --solo encantamientos` | `towny/encantamientos.md` (sección `encantamientos`: lista por rareza, incompatibilidades) |
| Mascotas o sus precios (DeluxeMenus, `mascotas_especiales_*.yml`) | `generar_wiki.py --solo mascotas` | `towny/mascotas.md` (sección `mascotas`) |
| Árboles de habilidades de las mascotas (MyPet, `skilltrees/*.st.json` con `Order` ≥ 300) | `generar_wiki.py --solo habilidades` | `towny/mascotas-habilidades.md` (sección `mascotas-habilidades`) |
| Recetas de Brewery (BreweryX, recipes.yml) | generar_wiki.py --solo brewery | towny/brewery.md (sección brewery: todas las bebidas por categoría) |
| Recompensas diarias, semanales y mensuales (DailyRewards, config.yml) | generar_wiki.py --solo recompensas | towny/misiones-y-recompensas.md (sección recompensas-sesion) |
| Pase de batalla (BattlePass: niveles, recompensas, misiones, eventos) | `generar_wiki.py --solo battlepass` | `towny/battlepass.md` (secciones `battlepass-niveles` y `battlepass-misiones`) |
| Un comando nuevo o cambiado | editar `comandos.yml` y ejecutar `generar_comandos.py` | `el-servidor/comandos.md`, `bot/GUIA_TOWNY.md`, `bot/servidor-towny/comandos.json` |

Si la copia local `Towny-26-3\plugins` está vieja, arma una carpeta con las configs frescas (foto de producción) y apunta `WIKI_PLUGINS` a ella; para los plugins que no estén en la foto puedes crear enlaces (junction) a las carpetas locales. Ejemplo en PowerShell: `$env:WIKI_PLUGINS='C:\ruta\plugins'; bot\.venv\Scripts\python.exe wiki\tools\generar_wiki.py --solo mercado`.
uta\plugins'; bot\.venv\Scripts\python.exe wiki	ools\generar_wiki.py --solo mercado`.
uta\plugins'; bot\.venv\Scripts\python.exe wiki	ools\generar_wiki.py --solo mercado`.

Flujo recomendado después de cambiar un plugin: bajar la carpeta actualizada a `Towny-26-3\plugins`, ejecutar con `--dry-run`, revisar el diff y ejecutar de verdad.

## Guía de comandos (`comandos.yml`)

Es la **fuente única** de los comandos. Cada comando tiene `name` (único, es lo que se muestra), `descripcion`, `permiso` (rango o permiso necesario, `todos` si no pide nada), `modo` (`towny`, `skyblock`, `ambos` o `discord`) y opcionalmente `alias`. El generador valida que los nombres no se repitan, que los campos existan y que cada embed respete los límites de Discord (4096 en descripción, 1024 por campo, 6000 en total).

Para actualizar el canal de Discord, `bot/servidor-towny/guia_comandos.js` lee `comandos.json` (no hay textos duplicados en el JS). `SOLO_REVISAR=1 node guia_comandos.js <carpeta-del-bot>` solo comprueba los límites sin publicar.

## Qué no se genera

- **Rangos**: LuckPerms solo guarda los grupos y sus permisos, y no hay menú de rangos en DeluxeMenus; los requisitos de `/rankup` no están en los archivos locales. `towny/rangos.md` sigue siendo manual.

## Archivos

| Archivo | Para qué sirve |
|---|---|
| `generar_wiki.py` | Cajas, crafteos y mercado |
| `generar_comandos.py` | Guía de comandos (wiki, `GUIA_TOWNY.md` y JSON del bot) |
| `comandos.yml` | Fuente única de comandos |
| `miniyaml.py` | Parser YAML mínimo (usa PyYAML si está instalado) |
| `PENDIENTES.md` | Revisiones pendientes |
