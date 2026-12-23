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
| Chasis de acero | `I I I` | `· B ·` | `I I I` | I = lingote de hierro, B = bloque de hierro |
| Bloque motor | `I R I` | `P F P` | `I R I` | I = lingote de hierro, R = redstone, P = pistón, F = alto horno |
| Rueda todoterreno | `· K ·` | `K I K` | `· K ·` | K = bloque de algas secas, I = lingote de hierro |
| Panel de carrocería | `C G C` | `C B C` | | C = lingote de cobre, G = panel de cristal, B = bloque de cobre |
| Tapizado | `L S L` | `S L S` | `L S L` | S = hilo, L = cuero |
| Cableado eléctrico | `R G R` | `C Q C` | | R = redstone, G = lingote de oro, C = lingote de cobre, Q = comparador |
| Cuaderna de casco | `P · P` | `P I P` | `P P P` | P = tablones de roble, I = lingote de hierro |
| Kit de mantenimiento | `I I I` | `S L S` | `I I I` | I = lingote de hierro, S = hilo, L = cuero |

### Componentes raros

No se fabrican: aparecen jugando en supervivencia, con un tope diario por jugador, y **solo cuando haya un taller abierto**.

| Componente | Cómo sale | Tope diario |
|---|---|---:|
| Engranaje forjado | Minando menas (sin Toque de seda) | 4 |
| Lona encerada | Cosechando cultivos maduros | 4 |
| Resina marina | Pescando | 3 |
| Núcleo de combate | Derrotando monstruos (no los de spawner) | 3 |

***

## 🚘 Vehículos que se podrán fabricar

Los vehículos se desbloquean **en escalera**: para empezar uno, antes tienes que haber **fabricado en el taller** los que pide. Los que consigas en cajas o de otra forma no cuentan, y tener el plano no salta el requisito.

1. **Moto** → Cuatriciclo → Citycar → **Coche**.
2. Desde el **Coche** se abren: Coche clásico, Coche grande, Buggy del desierto, Tractor y Grúa horquilla.
3. El **Camión** pide dos: Coche grande **y** Grúa horquilla.
4. El **Bote pesquero** solo pide la Moto.

| Vehículo | Antes debes fabricar | Plano | Componentes raros |
|---|---|---:|---|
| Moto | — | $15.000 | 6 engranajes, 4 núcleos |
| Cuatriciclo | Moto | $22.000 | 10 engranajes, 6 núcleos |
| Bote pesquero | Moto | $25.000 | 6 engranajes, 8 resinas |
| Citycar | Cuatriciclo | $30.000 | 10 engranajes, 9 lonas |
| Coche | Citycar | $45.000 | 14 engranajes, 12 lonas |
| Grúa horquilla | Coche | $50.000 | 20 engranajes, 9 núcleos |
| Coche clásico | Coche | $55.000 | 16 engranajes, 20 lonas |
| Tractor | Coche | $55.000 | 14 engranajes, 20 lonas |
| Coche grande | Coche | $65.000 | 18 engranajes, 16 lonas, 6 núcleos |
| Buggy del desierto | Coche | $65.000 | 16 engranajes, 15 núcleos |
| Camión | Coche grande y Grúa horquilla | $100.000 | 30 engranajes, 12 lonas, 18 núcleos |

### Piezas y materiales de cada uno

| Vehículo | Chasis | Motor | Rueda | Panel | Tapizado | Cableado | Otros materiales |
|---|---:|---:|---:|---:|---:|---:|---|
| Moto | 1 | 1 | 2 | 2 | 1 | 1 | 24 lingotes de hierro, 2 pistones, 32 redstone |
| Cuatriciclo | 2 | 2 | 4 | 4 | 2 | 2 | 4 bloques de hierro, 3 pistones, 12 lingotes de oro |
| Citycar | 3 | 2 | 4 | 6 | 3 | 2 | 8 bloques de hierro, 4 pistones, 8 bolas de slime, 24 lingotes de oro |
| Coche | 4 | 3 | 4 | 8 | 4 | 3 | 12 bloques de hierro, 8 varas de blaze, 16 bolas de slime, 8 diamantes |
| Coche clásico | 4 | 2 | 4 | 10 | 8 | 2 | 12 bloques de hierro, 8 varas de blaze, 6 bloques de oro, 12 diamantes, 64 cuarzo |
| Coche grande | 5 | 3 | 4 | 10 | 6 | 3 | 16 bloques de hierro, 12 varas de blaze, 8 bloques de redstone, 16 diamantes, 1 chatarra de netherita |
| Buggy del desierto | 4 | 3 | 6 | 6 | 3 | 4 | 12 bloques de hierro, 12 varas de blaze, 24 bolas de slime, 14 diamantes, 1 chatarra de netherita |
| Tractor | 5 | 3 | 6 | 6 | 3 | 2 | 14 bloques de hierro, 10 varas de blaze, 24 bolas de slime, 12 diamantes |
| Grúa horquilla | 5 | 3 | 4 | 6 | 2 | 4 | 16 bloques de hierro, 10 varas de blaze, 12 bloques de redstone, 12 diamantes |
| Camión | 8 | 4 | 8 | 14 | 6 | 6 | 32 bloques de hierro, 16 obsidiana, 20 varas de blaze, 16 bloques de redstone, 32 diamantes, 4 chatarras de netherita |

El **Bote pesquero** pide 8 cuadernas de casco, 2 bloques motor, 4 tapizados, 128 troncos de roble, 2 bloques de hierro, 8 bloques de cobre, 2 pistones, 64 hilos y 32 sacos de tinta, además de sus componentes raros.

El menú del taller muestra, etapa por etapa, cuánto pide cada uno.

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

* **Contratos** de carga, mensajería y bote: entregas pagadas de un punto a otro (`/mapuv contrato`). Ver la tabla de abajo.
* **Mecánico:** repara con tu kit el vehículo de taller de otro jugador y cóbrale (`/mapuv mecanico <jugador> <precio>`).
* **Contrarreloj:** circuitos cronometrados con clasificación, sin premio en dinero (`/mapuv carrera`).
* **Taller de ciudad:** el alcalde o un asistente podrá crear uno mirando una mesa de herrería de su pueblo (`/mapuv taller ciudad`, cuesta $50.000 y no se devuelve).

### 📦 Contratos

| Tipo | Vehículos que sirven | Paga por entrega |
|---|---|---|
| Carga | Camión, Coche grande, Tractor, Grúa horquilla, Buggy del desierto | $80 + $0,30 por bloque, máximo $450 |
| Mensajería | Moto, Cuatriciclo, Citycar, Coche, Coche clásico | $60 + $0,25 por bloque, máximo $350 |
| Bote | Bote pesquero | $80 + $0,30 por bloque, máximo $450 |

Cada jugador puede hacer hasta **6 entregas** y ganar hasta **$1.500 al día**. Cada entrega tiene **15 minutos** de límite y hay que hacerla al volante.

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
