# ⚔️ KOTH — MapuKoth

_Actualizado el 29/11/2026._

El **MapuKoth** (King of the Hill) es un evento PvP donde los jugadores compiten por acumular la mayor cantidad de puntos controlando una zona. ¡El que más tiempo aguante en el punto, gana!

***

## ⚙️ ¿Cómo funciona?

El KOTH usa el modo **Score**: cada segundo que pasas dentro de la zona sumas un punto. Al terminar el tiempo, los jugadores con más puntos se llevan las recompensas.

1. El evento se anuncia automáticamente en el chat global
2. Usa `/warp koth` para ir directamente a la zona
3. Entra al punto marcado y mantente dentro para acumular puntos
4. Si te sacan del punto, dejas de sumar — ¡defiéndete!
5. Al terminar el tiempo, se entregan las recompensas según posición

Durante el evento, la barra de jefe y el marcador lateral muestran en tiempo real quién va primero y cuánto tiempo queda.

***

## ℹ️ Información del evento

| | |
|---|---|
| **Frecuencia** | Cada 4 horas |
| **Duración máxima** | 10 minutos |
| **Mínimo de jugadores** | 5 |
| **Mundo** | dungeons |
| **Warp** | `/warp koth` |
| **Modo** | Score (puntos por tiempo en zona) |

***

## 🎁 Recompensas

| Posición | Recompensa |
|---|---|
| 🥇 1° lugar | 1x Llave MapuKoth |
| 🥈 2° lugar | 1x Llave MapuKoth |
| 🥉 3° lugar | 1x Llave Netherite |

Las llaves se usan en las cajas de recompensas del servidor para obtener ítems exclusivos.

***

## 🆕 KOTH renovado: AxKoth 3.0 *(29 de noviembre)*

El KOTH se actualizó a la versión **3.0** de su plugin, con estos cambios para ti:

* **Premios renovados**, con mensajes más claros.
* **Premios guardados:** si estabas desconectado cuando terminó la ronda, tu premio **queda guardado hasta 7 días** para que lo cobres al volver.
* Al ganar se **anuncia al último jugador que realmente capturó** por su equipo y se muestra la **tabla de posiciones** de la ronda.
* **Menos errores** al capturar la zona.
* El equilibrio del **KOTH justo** (penalizaciones por victorias y rachas, más abajo) se mantiene igual.

***

## ⚖️ KOTH justo *(desde el 12 de noviembre)*

Para que no ganen siempre los mismos, el KOTH tiene reglas de equilibrio. Al entrar a la zona con penalizaciones te llega un aviso; usa `/kothjusto` para ver el detalle de las tuyas.

**Penalizaciones** (debilidad, lentitud, ceguera u otros efectos, menos vida máxima, menos daño hecho y más daño recibido, y **menos puntos** por segundo):

| Motivo | Cuándo |
|---|---|
| 🛡️ **Equipo muy fuerte** | Según el material y los encantamientos de tu armadura y armas (netherita y diamante encantados pesan más) |
| 🏆 **Victorias recientes** | Desde 3, 6 y 10 victorias en los últimos 14 días |
| 🔥 **Racha** | Desde 2, 3 y 4 victorias seguidas (las más fuertes) |

* Quien ganó la ronda anterior **no suma puntos los primeros 60 segundos** de la siguiente.
* **Remontada:** si vas muy por detrás del primero, sumas puntos más rápido.
* Las penalizaciones nunca te dejan con menos de 3 corazones de vida máxima, y se quitan al salir de la zona.

**Límites dentro y cerca de la zona** (25 bloques):

| | |
|---|---|
| Perlas de ender y cargas de viento | Bloqueadas |
| Tótems de la inmortalidad | No funcionan |
| Pociones (normales y arrojadizas) | Máximo 3 de cada tipo por ronda; las persistentes, ninguna |
| Manzanas doradas | Máximo 3 por ronda; las encantadas, ninguna |
| Escudo y tridente | Con enfriamiento extra |

### 🎁 Premio de participación

Si estuviste al menos **60 segundos** en la ronda participando de verdad (sin quedarte quieto) y no quedaste en el top 3, recibes **1 llave aleatoria** (Diaria, Decoración, Peluches, Muebles, Glow o Llave Aleatoria). Hace falta un mínimo de 3 participantes.

***

## 📜 Comandos

| Comando | Descripción |
|---|---|
| `/warp koth` | Teleportarte a la zona del evento |
| `/axkoth` | Ver información del KOTH activo |
| `/kothjusto` | Ver tus penalizaciones en el KOTH |

***

{% hint style="warning" %}
El KOTH tiene PvP habilitado. ¡Ven con buen equipo y listo para combatir!
{% endhint %}
