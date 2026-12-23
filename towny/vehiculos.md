# 🚗 Vehículos

En Mapucraft hay vehículos que puedes conducir. Hoy se consiguen en la [Caja de Vehículos](cajas.md), y pronto también podrás **fabricarlos pieza por pieza** en el Taller de vehículos.

{% hint style="warning" %}
🛠️ **El Taller todavía no está abierto.** Hasta que el staff abra el primer taller no se venden planos, no aparecen los componentes raros y tampoco se pueden crear talleres de ciudad. Lo avisaremos en [Novedades](novedades.md). Lo que ya puedes usar es el taxi (más abajo).
{% endhint %}

***

## 🔧 Cómo funcionará el Taller

1. **Junta materiales y componentes** jugando.
2. **Fabrica las piezas** en la mesa de crafteo (aparecen en el libro de recetas).
3. En el taller, haz **clic derecho** para abrir el menú, **compra el plano** y empieza la obra.
4. Pulsa **«Aportar piezas de mi inventario»**.
5. Cuando estén todas las piezas de la etapa, cierra el menú y haz **clic derecho varias veces** en el taller: verás el vehículo armarse pieza por pieza.
6. Al terminar, pulsa **«Recoger vehículo»**. Recibes un generador: haz clic derecho en el suelo para sacar tu vehículo.

Si mientras tienes las piezas completas quieres abrir el menú, haz **agachado + clic derecho**. Con `/mapuv` ves cómo va tu obra, y con `/mapuv cancelar confirmar` la cancelas y recuperas piezas, materiales y plano.

***

## ⚙️ Piezas

Se fabrican en la mesa de crafteo. Cada fila de la receta se lee de arriba hacia abajo (`·` es un espacio vacío).

| Pieza | Fila 1 | Fila 2 | Fila 3 | Materiales |
|---|---|---|---|---|
| Chasis de acero | `I I I` | `· I ·` | `I I I` | I = lingote de hierro |
| Bloque motor | `I R I` | `I F I` | `I R I` | I = hierro, R = redstone, F = horno |
| Rueda todoterreno | `· K ·` | `K I K` | `· K ·` | K = alga seca, I = hierro |
| Panel de carrocería | `C G C` | `C C C` | | C = cobre, G = panel de cristal |
| Tapizado | `S L S` | `L S L` | | S = hilo, L = cuero |
| Cableado eléctrico | `R G R` | `C C C` | | R = redstone, G = oro, C = cobre |
| Cuaderna de casco | `P · P` | `P I P` | `P P P` | P = tablones de roble, I = hierro |
| Kit de mantenimiento | `· I ·` | `S L S` | `· I ·` | I = hierro, S = hilo, L = cuero |

### Componentes raros

No se fabrican: aparecen jugando en supervivencia, con un tope diario, y **solo cuando haya un taller abierto**.

| Componente | Cómo sale |
|---|---|
| Engranaje forjado | Minando menas (sin Toque de seda) |
| Lona encerada | Cosechando cultivos maduros |
| Resina marina | Pescando |
| Núcleo de combate | Derrotando monstruos (no los de spawner) |

***

## 🚘 Vehículos que se podrán fabricar

| Vehículo | Plano | Componentes raros |
|---|---:|---|
| Moto | $10.000 | 2 engranajes, 2 núcleos |
| Cuatriciclo | $15.000 | 3 engranajes, 3 núcleos |
| Bote pesquero | $15.000 | 3 engranajes, 5 resinas |
| Citycar | $18.000 | 3 engranajes, 3 lonas |
| Coche | $25.000 | 4 engranajes, 4 lonas |
| Grúa horquilla | $25.000 | 7 engranajes |
| Coche clásico | $30.000 | 6 engranajes, 6 lonas |
| Tractor | $30.000 | 5 engranajes, 8 lonas |
| Coche grande | $35.000 | 5 engranajes, 5 lonas |
| Buggy del desierto | $35.000 | 6 engranajes, 6 núcleos |
| Camión | $45.000 | 8 engranajes, 6 núcleos |

El menú del taller muestra, etapa por etapa, cuántas piezas y materiales pide cada uno.

***

## 🩹 Desgaste y reparación

Solo se desgastan los vehículos **fabricados en el Taller**; los de cajas no.

* Al conducir baja la **condición** (la ves sobre la barra de objetos, junto al combustible).
* Con **30 %** o menos echa humo y gasta más combustible.
* Con **0 %** queda averiado y no se puede conducir.
* Para repararlo, ten un **kit de mantenimiento** en la mano y haz **clic derecho** en el vehículo.

***

## 🚕 Taxi

Si conduces un vehículo y llevas pasajeros, puedes cobrarles el viaje.

1. Con tus pasajeros ya sentados, escribe `/mapuv taxi`.
2. Cada pasajero pulsa **[Aceptar]**. Para aceptar necesita tener al menos **$2.000**, aunque solo paga lo recorrido.
3. Se cobra al terminar el viaje: **$2 por bloque**, con un máximo de **$2.000**. Los viajes de menos de 50 bloques no se cobran.

***

## 🧰 Más adelante

Cuando haya talleres, rutas y circuitos preparados:

* **Contratos** de carga, mensajería y bote: entregas pagadas de un punto a otro (`/mapuv contrato`).
* **Mecánico:** repara con tu kit el vehículo de taller de otro jugador y cóbrale (`/mapuv mecanico <jugador> <precio>`).
* **Contrarreloj:** circuitos cronometrados con clasificación, sin premio en dinero (`/mapuv carrera`).
* **Taller de ciudad:** el alcalde o un asistente podrá crear uno mirando una mesa de herrería de su pueblo (`/mapuv taller ciudad`, cuesta $50.000 y no se devuelve).

***

## 🌍 Dónde no funciona

* En **warps** y **mapucraft** no salen componentes ni funcionan los servicios (taxi, contratos, mecánico).
* En **dimensionmp**, **dungeons**, **jumbo** y **vacio** tampoco se puede usar el taller.

***

## 📜 Comandos

| Comando | Para qué sirve |
|---|---|
| `/mapuv` | Ver tu obra en el taller |
| `/mapuv cancelar confirmar` | Cancelar la obra y recuperar todo |
| `/mapuv taxi` | Ofrecer el viaje a tus pasajeros |
| `/mapuv aceptar` | Aceptar una oferta (también con el botón del chat) |
| `/warp Vehiculos` | Garaje y transporte |
