# 📋 Misiones y Recompensas Diarias

Mapucraft cuenta con dos sistemas independientes de recompensas por actividad diaria: las **Misiones Diarias** y las **Recompensas de Inicio de Sesión**. Ambos se renuevan periódicamente y son una fuente constante de dinero, llaves y recursos.

***

## 📋 Misiones Diarias — /misiones

El sistema de **Misiones Diarias** (ODailyQuests) asigna cada día **3 misiones** a cada jugador: una **fácil**, una **media** y una **difícil**. Completarlas otorga dinero y experiencia directamente.

Las misiones se renuevan todos los días a la **medianoche (00:00)**.

### 🗂️ Tipos de misiones

Las misiones cubren una amplia variedad de actividades del servidor:

| Categoría | Ejemplos |
|---|---|
| ⛏️ **Minería** | Minar piedra, granito, diorita, menas de hierro, oro, diamantes... |
| 🌾 **Agricultura** | Cosechar trigo, zanahorias, patatas, remolacha, calabaza... |
| 🏹 **Combate** | Matar zombies, esqueletos, arañas, creepers, mobs del Nether... |
| 🎣 **Pesca** | Pescar cierta cantidad de peces |
| 🪵 **Tala** | Talar distintos tipos de madera |
| 🔨 **Fabricación** | Craftear ítems específicos |
| 🔥 **Fundición** | Fundir materiales en hornos |
| 🍳 **Cocina** | Cocinar carnes y alimentos |
| ✨ **Encantamiento** | Encantar objetos en la mesa |
| 🐄 **Crianza** | Criar animales del servidor |

### 🎁 Recompensas

Cada misión da dinero del servidor y experiencia según su dificultad:

| Dificultad | Dinero | Experiencia |
|---|---:|---:|
| 🟢 Fácil | $175 - $250 | 150 - 200 |
| 🟡 Media | $325 - $450 | 275 - 400 |
| 🔴 Difícil | $550 - $700 | 475 - 600 |

Si completas **las 3 del día** recibes un bono extra de **$250 y 600 de experiencia**. Además hay premios por el total de misiones completadas (10, 25, 50, 100 y 200).

### 📜 Comandos

| Comando | Descripción |
|---|---|
| `/misiones` | Abrir el menú de misiones diarias |

***

## 🗳️ Votar — /vote

Votar por el servidor en sitios externos activa la **Caja Diaria** y es la principal forma de obtener MapuPoints para cosméticos.

Cada vez que votas recibes automáticamente:

| Recompensa | Cantidad |
|---|---|
| 🗝️ Llave Diaria | 2x |
| 🗝️ Llave VoteParty | 2x |
| 🗝️ Llave Netherite | 1x |
| 💰 Dinero | $500 |
| ⭐ MapuPoints | 1 |

Con `/vote` se abren los enlaces a los sitios de votación. Acumular votos también activa el evento **Piñata** al llegar a 40 votos.

### 📜 Comandos

| Comando | Descripción |
|---|---|
| `/vote` | Ver sitios donde votar y tu progreso |

***

## ⏱️ Recompensas de Sesión — /rewards

El sistema de **Recompensas de Inicio de Sesión** (DailyRewards) permite reclamar recompensas periódicas simplemente conectándose al servidor. Hay tres tipos según la frecuencia: **diaria**, **semanal** y **mensual**.

Los jugadores con **rango** (Weichafe o superior) reciben recompensas **premium**, con más llaves, dinero y MapuPoints en cada categoría.

- Debes haber jugado **30 minutos** en el servidor antes de poder reclamar tu primera recompensa.
- Las recompensas **no se acumulan**: reclama la del período actual antes de que se renueve.
- Si tu inventario está lleno no podrás reclamarlas: libera espacio primero.
- La **diaria y la semanal** están disponibles desde tu primer ingreso (tras los 30 minutos); la **mensual** se habilita al cumplirse el mes.

<!-- AUTO:inicio recompensas-sesion -->
### ☀️ Recompensa diaria

Se puede reclamar **cada 24 horas**.

| | Normal | Premium |
|---|---:|---:|
| 🗝️ Llave Diaria | 1x | 2x |
| 💰 Dinero | $500 | $1.000 |
| 💠 MapuPoints | 1x | 2x |

### 📅 Recompensa semanal

Se puede reclamar **cada 7 días**.

| | Normal | Premium |
|---|---:|---:|
| 🗝️ Llave Diaria | 3x | 5x |
| 🗝️ Llave Piñata | 2x | 4x |
| 🎲 Llave Aleatoria | 1x | 2x |
| 💰 Dinero | $2.000 | $4.000 |
| 💠 MapuPoints | 5x | 10x |

### 🗓️ Recompensa mensual

Se puede reclamar **cada 30 días**.

| | Normal | Premium |
|---|---:|---:|
| 🗝️ Llave Diaria | 10x | 15x |
| 🗝️ Llave Piñata | 6x | 10x |
| 🧸 Sobre de Peluches ([`/sobres`](cajas.md#sobres-de-peluches)) | 2x | 4x |
| 🎲 Llave Aleatoria | 3x | 6x |
| 💰 Dinero | $15.000 | $30.000 |
| 💠 MapuPoints | 30x | 60x |
<!-- AUTO:fin recompensas-sesion -->

### 📜 Comandos

| Comando | Descripción |
|---|---|
| `/rewards` | Abrir el menú de recompensas de sesión |
