# 🎨 Mis texturas no cargan (modos ligero, débil y 3D)

_Actualizado el 19/12/2026._

Algunas tarjetas gráficas o drivers antiguos (por ejemplo AMD o Intel viejos en Windows, y algunos equipos con Linux) no pueden dibujar las **armaduras 3D** de Mapucraft. Cuando eso pasa, Minecraft descarta **todo** el paquete de texturas del servidor y se ve vanilla: mobs raros, ítems sin textura, menús sin íconos.

Para eso existe el **modo texturas ligero**: las armaduras personalizadas se ven **planas**, pero **el resto de las texturas funciona normal**.

## Tres modos de texturas

| Modo | Para quién | Comando |
|---|---|---|
| **Completo** | Equipos normales | `/texturasligero completo` |
| **3D** | Quien quiere las armaduras personalizadas con volumen y su equipo lo aguanta | `/armaduras3d` |
| **Ligero** | Tarjetas gráficas o drivers viejos que no dibujan las armaduras 3D | `/texturasligero` |
| **Débil** | PC con **poca memoria de video (VRAM)** o poca RAM, donde el juego se congela o te desconecta al cargar el paquete | `/texturasdebil` |

Los modos **3D, ligero y débil son excluyentes**: no puedes tener dos a la vez; al activar uno se desactiva el otro.

## ¿Se activa solo?
Sí. Si tu equipo falla al cargar las texturas, el servidor lo detecta y te reenvía el paquete en modo ligero. En computadores lentos puede tardar unos minutos en terminar de cargar: espera con la pantalla de carga.

## Comandos
| Comando | Qué hace |
|---|---|
| `/texturasligero ligero` (o `/modoligero ligero`) | Activa el modo ligero a mano. |
| `/texturasligero completo` | Vuelve al modo completo con armaduras 3D. |
| `/texturasligero estado` | Te dice en qué modo estás. |
| `/texturas` | Vuelve a pedir el paquete de texturas del servidor. |

Cada cambio de modo recarga tus texturas, así que hay una pequeña espera entre uno y otro.

## 🪫 Modo débil (`/texturasdebil`)

Pensado para **PC con poca memoria de video**. Baja el uso de VRAM del paquete de texturas (no reduce la descarga, reduce lo que ocupa en tu tarjeta gráfica al armarse). Si el juego se te congela unos segundos al entrar y el servidor te desconecta por tiempo de espera, pruébalo.

| Comando | Qué hace |
|---|---|
| `/texturasdebil activar` | Activa el modo débil |
| `/texturasdebil desactivar` | Vuelve al paquete normal |
| `/texturasdebil estado` | Te dice si lo tienes activo |

No se puede usar junto con el **modo 3D** ni con **`/texturasligero`**. Si la recarga falla, el servidor te saca solo del modo débil y te reenvía el paquete base. Además puedes jugar sin shaders y darle menos RAM a Java (por ejemplo, 3 GB) para evitar el congelón.

## 🛡️ Modo 3D (`/armaduras3d`)

| Comando | Qué hace |
|---|---|
| `/armaduras3d activar` | Activa las armaduras personalizadas en 3D |
| `/armaduras3d desactivar` | Vuelve a la versión plana |
| `/armaduras3d estado` | Te dice en qué modo estás |

Si tu equipo no lo soporta, el servidor te devuelve al paquete base y no pierdes nada.

## Si sigue sin cargar
1. Actualiza el driver de tu tarjeta gráfica (AMD, Intel o NVIDIA) desde la página del fabricante. En Linux, actualiza Mesa/tu distribución.
2. Prueba `/texturasligero ligero` (o `/texturasdebil activar` si tu problema es la memoria de video) y reentra al servidor.
   - Si juegas con **Iris/shaders** (por ejemplo Complementary), desactiva el shaderpack mientras cargan las texturas: compilar los shaders bloquea el juego varios segundos y el servidor puede desconectarte por tiempo de espera.
   - Es normal que el primer ingreso tarde varios minutos en equipos lentos; si te desconecta, vuelve a entrar y el servidor te activa el modo ligero solo.
3. Abre un ticket en el [Discord](https://discord.gg/YDJKpgEU3m) y adjunta el archivo `logs/latest.log` de **la sesión en que entraste al servidor** (si cerraste el juego y lo abriste de nuevo, usa el archivo con fecha de esa sesión dentro de `logs`).

## Por qué a veces tarda en cargar el paquete

Tras un **reinicio**, el servidor tarda unos **5 minutos** en publicar el paquete de texturas; quien entra antes no lo recibe a tiempo. Por eso los reinicios quedan a las **07:30**, cuando casi nadie está conectado. Si entraste justo después de un reinicio y ves todo vanilla, espera unos minutos y usa `/texturas` para pedirlo de nuevo.

## Preguntas frecuentes
- **¿Pierdo algo en modo ligero?** Solo el efecto 3D de las armaduras personalizadas; se ven en versión plana. Todo lo demás es igual.
- **¿Afecta a Bedrock?** No: en Bedrock las texturas van por otro camino y no necesitas esto.
- **¿Lo puedo desactivar?** Sí, con `/texturasligero completo`.
