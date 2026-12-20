# Pendientes de la wiki


La modalidad Skyblock se archivó el 2026-11-01: sus páginas están en `_archivo/skyblock/` (fuera del índice y de la web). Para recuperarla: `git mv _archivo/skyblock skyblock` y volver a agregar la sección al `SUMMARY.md` y a la portada.

## Guía de comandos

- La columna «permiso» vale `todos` salvo `/tf` (TownyFlight), `/premium` (cuenta premium), `/feed`, `/ender` y `/workbench` (rangos según `towny/rangos.md`) y `m!ciudad registrar` (alcalde). No se verificaron los permisos de LuckPerms comando por comando.
- Los comandos `/feed`, `/ender` y `/workbench` salen de `towny/rangos.md`, no de la guía original de Discord; confirmar nombres y esperas en el juego.

## Revisión de producción 2026-11-08 (confirmar en juego)

- **Cofre ender de Toki/Cacique/Ulmen/Especial:** los permisos de LuckPerms dan 6 filas a Toki (`purpur.enderchest.rows.six` en el grupo `toki`) y los demás lo heredan; Cacique y Ulmen solo definen 5, pero Purpur toma la mayor. La wiki antes decía 4/5/5. Si la intención era 4/5/5, hay que quitar `six` de `toki`.
- **Hogares de Toki:** el grupo define 7, pero hereda de `machife` (8); CMI toma el mayor, así que Toki = 8. Si no se quiere, quitar `machife` de sus padres (ojo: también heredaría ranuras de amuletos).
- **Warps que la wiki/menús mencionan pero no existen en `CMI/Saves/Warps.yml`:** `comercio` (también en los tutoriales de Nascraft y QuickShop del menú), `mercado`, `modelos` (MapuCore), `personalizados`, `BossSemanal`, `buildbattle`, `laberinto`, `predungeon` (menú de AdvancedEnchantments). Warps que existen: coliseo, preduels, koth, dungeons, tntrun, spleef, PropHunt, FallGuy, parkour, piñata, evento, Halloween, cumpleaños, Concierto, comunidad, casino, cajas, tops, cosmeticos, iglesia, juzgado, save, afk, Vehiculos (+ Carcel, sin menú).
- Parkours (`MapuParkours`): 4 parkours listos pero sin recompensas configuradas (`reward-items` y `reward-commands` vacíos, enfriamiento 24 h).

## Datos generados

- `towny/crafteos.md`: los ingredientes vanilla aparecen con su nombre en inglés (Netherite Scrap, Gold Block…) porque la base de CraftEnhance solo guarda el nombre del material. Los ítems custom salen con su nombre en español.
- `towny/economia/mercado.md`: los precios son los iniciales de Nascraft; los impuestos de compra/venta por ítem no se incluyen.
- `towny/cajas.md`: la sección generada convive con el texto manual de arriba, que ya no está sincronizado con la config (por ejemplo, el texto manual habla de 6 cajas de progresión y de probabilidades aproximadas). Revisar y, si se quiere, borrar lo manual que quede desactualizado.
- Rangos: no se generan (ver `README.md`).

## Temporada 2 (revisar al publicar)

- La versión de Minecraft (26.3), la fecha de apertura (24/10/2026, tomada de la configuración del portal) y la invitación de Discord (YDJKpgEU3m, la misma que usan las webs) se escribieron a partir de los archivos del servidor y las webs: confirmarlas.
- Las páginas towny/encantamientos.md, towny/mascotas.md y towny/battlepass.md tienen secciones generadas: tras cambiar esos plugins ejecuta los generadores (ver README.md).

## Auditoría de MyPet 2026-11-08 (solo lectura; no se cambió nada en el servidor)

- Las 190 mascotas de la tienda tienen tipo en `pet-config.yml`, vida y velocidad propias y entre 4 y 9 árboles; los 171 árboles se pueden alcanzar (sin requisitos ni herencias rotas). Nombres, rarezas y precios coinciden entre la tienda de DeluxeMenus y el catálogo web.
- 14 árboles citan tipos que no existen en `pet-config.yml` (`Chameleon` en 8 y `Capybara` en 6): MyPet los ignora; se pueden quitar de los `MobTypes`.
- Cinco descripciones genéricas se repiten en 25 mascotas («Una criatura voladora legendaria», «Una criatura voladora», «Un globito que te sigue», «Un gólem de piedra mágica», «Un zorro de nueve colas»).
- 63 mascotas no pueden usarse de montura en ningún árbol (los 6 Globos, los Cubee dulces, etc.) y 41 no tienen habilidad de daño (mascotas de apoyo). Es decisión de diseño; confirmar que es lo que se quiere.
- Cómo regenerar: `python tools/mypet_datos.py <plugins> <servidor-web>/public/assets/mascotas/detalle.json` y `generar_wiki.py --solo fichas --solo arboles`.

## Revisión 29/11/2026 (confirmar en juego o con el dueño)

- **MapuFootball:** premios (ganadores, MVP, participación) vienen apagados por defecto en el plugin; confirmar si en producción están activos y cuánto dan. Meta de 10 goles / 250 s de la cancha `beto` (importada de BlockBall, 1 tiempo, sin probar con jugadores ni en Bedrock). No se escribió ningún warp de la cancha.
- **Piñatas:** las probabilidades por tipo (clásica 77 %, oro 14 %, netherite 3 %, gigante 6 %; en diciembre navideña 19 %) y los premios de oro/netherite/gigante son los valores de arranque del plugin (estimación); ajustar la tabla de `towny/eventos/pinata.md` si el staff los cambia. No se publicó la tienda de piñata especial (Tebex sigue en la clásica).
- **Grinch:** sin spawn de prueba en producción; habilidades y botín tomados de la config. Confirmar que sigue en 100 votos y que el botín lleva `navidad`.
- **KOTH (AxKoth 3.0):** no se verificó la tabla de premios por puesto tras la migración (la página conserva la anterior).
- **Amigo Secreto:** probado solo con pruebas automáticas; el plazo de entrega de regalos sigue siendo 20/12 y la entrega 24/12.
- **Mercado:** el generador se corrió con la foto de producción del 28/11 más los cambios de Nascraft del 29/11 (piedra del End 1,5 y vara del End 5, a mano); los precios de ladrillos/losas/escaleras/muros de piedra del End no se conocen (se dice «ver /market»).
- **Cajas:** `towny/cajas.md` sigue generada desde el formato de la foto del 17/11 (la foto del 28/11 trae solo las cajas, sin llaves ni premios, y el generador no la puede leer): el conteo de la caja de muebles y los pesos de fly de D4/D5 pueden estar desfasados.
- **Crafteos / encantamientos:** no se regeneraron (la copia local `Towny-26-3` está desactualizada: 259 recetas vs 347 de la página).
- **`towny/mascotas-beacon.md`:** datos del 8/11, antes del rediseño de MyPet; lleva un aviso. Conviene regenerarla o borrarla.
- **`towny/permisos-rangos.md`:** sigue sin estar en SUMMARY ni en git a propósito.
- **AFK:** regla de 60 min seguidos probada solo por revisión de código (no con un jugador).

## Revisión 19/12/2026 (ver contexto/historial/changelogs/WIKI-ACTUALIZACION-2026-12-19.md)

- `towny/cajas.md`: se quitó a mano la Caja y la Llave de Muebles (retiradas el 17/12) dentro de la sección generada; si se vuelve a ejecutar `generar_wiki.py --solo cajas` con datos viejos, reaparecen. Regenerar solo con una foto fresca de producción.
- `bot/GUIA_TOWNY.md` y `bot/servidor-towny/comandos.json` NO se regeneraron tras agregar comandos a `comandos.yml`; ejecutar `generar_comandos.py` cuando se quiera sincronizar el bot.
- `towny/wallmapu.md`: porcentajes del buff del 19/12 tomados del pedido del dueño (la copia local de MythicMobs es anterior al buff); Lágrima del Pillán en élites cerca/medio no publicada.
- `towny/skills.md`: el comentario HTML `PRESTIGIO-PREPARADO` marca dónde irá la sección de nuevos prestigios cuando se despliegue el plan del 19/12.

