# ✨ Encantamientos Personalizados

{% hint style="info" %}
🗓️ **Disponible desde el 7 de noviembre** (semana 3, sistema renovado). → [Hoja de ruta](hoja-de-ruta.md)
{% endhint %}

Mapucraft usa un sistema de encantamientos completamente personalizado con **235 encantamientos** adicionales a los vanilla. Todos funcionan con el mismo equipo de siempre y tienen libros con **texturas personalizadas** segun su rareza.

{% hint style="success" %}
🆕 **Temporada 2:** 9 encantamientos nuevos (Mawida, Rayen, Lawen, Weichafe, Kintu, Perforante, Raíz, Ruka y Lafken), Gears pasa a 2 niveles y se rebalancearon varias habilidades.

**Desde el reinicio del 26 de diciembre:** 14 encantamientos más (Kull Kull, Trapial y Rewe para el escudo, y nuevos para ballesta, lanza, tridente, mazo y azada), rebalanceo general y descripciones corregidas. Soulbound y Bait están desactivados.
{% endhint %}

---

## 🔍 Como obtenerlos

### 🪄 Enchanter (`/enchanter`)

El metodo principal. Abre el menu del encantador y compra libros de encantamiento gastando **experiencia** o **dinero**.

![](<../.gitbook/assets/ae_enchanter.png>)

El menu muestra los **8 tipos de libros** disponibles segun su rareza: Simple, Unico, Elite, Ultimate, Legendario, Fabled, y libros especiales de Arma, Armadura, Herramienta y Aleatorio. Al hacer clic en uno se abre una confirmacion de compra antes de efectuar la transaccion. Los botones del fondo permiten filtrar por categoria, resetear filtros o cerrar el menu.

### 📖 Mesa de Encantamiento

Al encantar objetos en la mesa vanilla hay un **45% de probabilidad** de que el objeto reciba adicionalmente un encantamiento personalizado. Las chances por grupo son:

| Rareza | Probabilidad de aparecer |
|--------|--------------------------|
| Simple | 50% |
| Unico | 40% |
| Elite | 30% |
| Ultimate | 20% |
| Legendario | 10% |
| Fabled | No disponible en mesa |

Con el nivel mas alto de encantamiento puedes recibir entre 2 y 3 encantamientos custom a la vez.

Ademas, hay un **3% de probabilidad separado** de que la mesa te de directamente un **libro de encantamiento personalizado** (en lugar de encantarlo en el objeto). El nivel de encantamiento de la mesa determina la rareza del libro:

| Nivel de mesa | Rarezas posibles del libro |
|--------------|---------------------------|
| Nivel bajo | Simple, Unico |
| Nivel medio | Elite, Ultimate |
| Nivel alto | Legendario (los Fabled ya no salen de la mesa) |

### 🔧 Tinkerer (`/tinkerer`)

Intercambia libros de encantamiento que no quieras por **Gemas de Suerte**. Util para deshacerse de encantamientos duplicados o de rarezas bajas.

![](<../.gitbook/assets/ae_tinkerer.png>)

El menu tiene dos columnas: **INPUT** (izquierda) donde arrastras los libros que quieres cambiar, y **RESULT** (derecha) donde aparecen las Gemas de Suerte obtenidas. Puedes procesar varios libros a la vez en un solo intercambio.

### 🧪 Alchemist (`/alchemist`)

Combina Gemas de Suerte para obtener **Paquetes Arcanos**. Un Paquete Arcano es un envoltorio misterioso que al abrirse (clic derecho) puede contener una Gema de Suerte, aunque el resultado no esta garantizado.

![](<../.gitbook/assets/ae_alchemist.png>)

El menu tiene un slot central donde colocas las Gemas de Suerte. Las flechas indican la conversion: varias Gemas de Suerte se combinan en un Paquete Arcano.

### 📚 Diccionario de Encantamientos (`/enchantdex`)

Consulta todos los encantamientos del servidor directamente en el juego sin salir.

![](<../.gitbook/assets/ae_enchantdex.png>)

Al abrir el diccionario aparece una barra de categorias para filtrar por tipo. Al seleccionar una categoria se muestra la **lista de encantamientos** con paginacion:

![](<../.gitbook/assets/ae_enchantdex_list.png>)

Al hacer clic en cualquier encantamiento de la lista se abre su **ficha de detalle** con descripcion, niveles, items compatibles y como conseguirlo:

![](<../.gitbook/assets/ae_enchantdex_detail.png>)

### 🔨 Auction House (`/ah`)

Otros jugadores pueden publicar libros de encantamiento a la venta. Es una fuente util para conseguir libros raros de Legendario o Fabled sin depender del Enchanter.

---

## 🧷 Sistema de Ranuras (Slots)

Cada objeto tiene un numero limitado de **ranuras de encantamiento**:

- **Maximo base:** 9 ranuras
- **Maximo con mejoras:** 13 ranuras (+4 con Libro Universal o Tomos)

Las ranuras se pueden aumentar usando:

- **Libro Universal** — agrega +1 ranura al objeto (no tiene tasa de fallo)
- **Tomo de Armas / Tomo de Armadura / Tomo de Herramientas** — agrega varias ranuras a la vez segun el tipo de objeto, pero tiene una **Tasa de Exito** (puede fallar sin romper el objeto)

Agregar encantamientos consume ranuras segun el grupo del encantamiento. La descripción del objeto muestra las **ranuras libres** que le quedan.

---

## 🧪 Sistema de Aplicacion

Para aplicar un encantamiento, **arrastra el libro encima del objeto** en el inventario. Cada libro tiene dos metricas:

- **Tasa de exito:** Probabilidad de que el encantamiento se aplique correctamente.
- **Tasa de destruccion:** Probabilidad de que el objeto sea destruido si el encantamiento falla.

Puedes modificar estas tasas antes de aplicar el libro:

| Item | Como se usa | Efecto |
|------|-------------|--------|
| **Gema de Suerte** | Arrastrala sobre el **libro** antes de aplicarlo | Reduce la Tasa de Destruccion del libro en un porcentaje segun su rareza |
| **Runa de la Proteccion** | Arrastrala sobre el **objeto** antes de encantar | Protege el objeto de ser destruido si el encantamiento falla |
| **Paquete Arcano** | Abrir hace clic derecho | Puede contener una Gema de Suerte aleatoria segun la suerte |

**Subir de nivel un encantamiento:** combina dos libros del mismo encantamiento en el yunque, o arrastra directamente el libro sobre el objeto que ya lo tiene. Los objetos nunca se destruyen al combinar (solo podria eliminarse la proteccion de la Runa si hubiera fallo).

> Los items con la etiqueta **No Modificable** en su descripcion no pueden recibir encantamientos personalizados.

---

## 👻 Sistema de Almas

Algunos encantamientos de rareza **Fabled** consumen **Almas** al activarse. Para usar este sistema:

1. Obtiene una **Runa del Alma** (eventos del servidor o el Enchanter).
2. Arrastra la runa sobre el arma para activar el rastreo de almas.
3. Matar por sí solo no da almas: se consiguen con los encantamientos que las generan (ver abajo) o con una **Gema de Alma**.
4. Los encantamientos que consumen almas se activan automaticamente cuando tienes suficientes y se cumplen sus condiciones.

Los encantamientos que **gastan** almas son **Nulify** (40), **Rush** (10), **Multiplication** (8 por activacion) y **Diploid** (5 por activacion). Para alimentarlos existen los que **generan** almas: **Spiritmaster**, **Axe of Spirits**, **Soulgrind** y **Soulminer** (este solo genera almas al minar menas). Cada uno aparece marcado con 👻 en la lista de abajo.

---

## 💎 Rarezas

Los encantamientos se dividen en 6 niveles de rareza, de menor a mayor poder:

| Rareza | Color del libro | Descripcion |
|--------|----------------|-------------|
| **Simple** | Gris claro | Encantamientos basicos de utilidad y combate menor |
| **Unico** | Verde | Efectos de debuffs y mejoras moderadas |
| **Elite** | Azul claro | Habilidades de combate especializadas |
| **Ultimate** | Lavanda/Morado claro | Encantamientos poderosos con efectos de area |
| **Legendario** | Dorado/Naranja | Habilidades raras con efectos muy fuertes |
| **Fabled** | Rosa/Coral | Los encantamientos mas poderosos del servidor |

---

## 📜 Comandos

| Comando | Descripcion |
|---------|-------------|
| `/enchanter` | Abre el menu del encantador (XP o dinero) |
| `/tinkerer` | Intercambia libros por Gemas de Suerte |
| `/alchemist` | Combina Gemas de Suerte para obtener Paquetes Arcanos |
| `/enchantdex` | Abre el diccionario de encantamientos en el juego |
| `/ae list` | Lista todos los encantamientos custom por consola/chat |
| `/ae info [nombre]` | Informacion detallada de un encantamiento por consola/chat |
| `/withdrawsouls` | Retira almas acumuladas de un objeto |
| `/apply` | Reactiva los efectos de la armadura que llevas puesta (util si un efecto permanente deja de funcionar) |

---

## 📖 Lista de Encantamientos

Aplicar un encantamiento ocupa una ranura. Los símbolos de «Aplica a» indican qué objeto lo admite; El **Mazo**, las **Lanzas** y el **Escudo** también tienen los suyos.

<!-- AUTO:inicio encantamientos -->
Hay **235 encantamientos personalizados** en total. Cada rareza tiene su página con el detalle nivel por nivel. **Prob.** es la probabilidad de activarse y **Espera** el enfriamiento (del nivel 1 al máximo). 🆕 marca los más recientes.

| Rareza | Encantamientos |
|---|---:|
| [⚪ Simple](encantamientos-simple.md) | 20 |
| [🟢 Único](encantamientos-unico.md) | 28 |
| [🔵 Elite](encantamientos-elite.md) | 51 |
| [🟣 Ultimate](encantamientos-ultimate.md) | 52 |
| [🟡 Legendario](encantamientos-legendario.md) | 45 |
| [🔴 Fabled](encantamientos-fabled.md) | 39 |

### ⚪ Simple

Básicos de utilidad y combate menor. → [Ver el detalle por nivel](encantamientos-simple.md)

| Encantamiento | Aplica a | Niv. | Prob. | Espera | Qué hace |
|---|---|---:|---:|---:|---|
| **Antü** | Espadas | 2 | 100 % | — | La energía solar otorga velocidad de movimiento mientras empuñas la espada. |
| **Aquatic** | Cascos | 1 | 100 % | — | Permite respirar bajo el agua |
| **Bone Crusher** | Espadas, Hachas | 3 | 20–40 % | 2 s | Aumenta el daño infligido a esqueletos |
| **Brinco** | Cascos | 2 | 100 % | — | Otorga salto potenciado permanente. |
| **Brisa Ligera** | Botas | 2 | 100 % | — | Flotas suavemente como si una brisa te elevara, amortiguando las caídas permanentemente. |
| **Death Punch** | Espadas, Hachas | 5 | 14–40 % | 2 s | Aumenta el daño infligido a zombies. |
| **Experience** | Picos, Palas, Hachas | 5 | 15–75 % | 2 s | Posibilidad de obtener más experiencia de los minerales |
| **Glowing** | Cascos | 1 | 100 % | — | Proporciona visión nocturna permanente |
| **Hasten** | Picos, Palas, Hachas | 3 | 15–45 % | 3 s | Posibilidad de ganar prisa después de romper bloques |
| **Ketran 🆕** | Azadas | 3 | 15–25 % | 3 s | Al cosechar cultivos maduros puedes ganar experiencia. |
| **Lumbricida** | Palas | 2 | 2–5 % | — | Al excavar, probabilidad de recuperar saturación para no pasar hambre. |
| **Nawel** | Mazo | 3 | 25–45 % | 4 s | Posibilidad de levantar un poco al enemigo con tu golpe. |
| **Pesca Ruidosa** | Caña de pescar | 2 | 30–60 % | — | Delfines chapotearán fuerte al morder el pez ayudándote a atraparlo. |
| **Pichi** | Botas | 2 | 30–50 % | 3 s | Pequeño impulso de velocidad al saltar. |
| **Pies de Rana** | Botas | 2 | 100 % | — | Otorga de forma pasiva Gracia del Delfín, haciéndote nadar extremadamente rápido. |
| **Rebreather** | Picos | 2 | 30–60 % | 3 s | Posibilidad de recuperar aire al minar bajo el agua |
| **Smelting** | Picos, Palas | 3 | 33–100 % | — | Posibilidad de fundir bloques minados. |
| **Strike** | Tridente, Arco, Ballesta, Espadas | 3 | 8–14 % | 6 s | Posibilidad de golpear con un rayo al oponente |
| **Timbre de Vida** | Toda la armadura | 2 | 100 % | 30 s | Al ser golpeado suena una campana y ganas absorción. |
| **Trayén** | Lanzas | 3 | 30–80 % | 8 s | Posibilidad de obtener respiración acuática al golpear un enemigo bajo el agua. |

### 🟢 Único

Efectos moderados y debuffs. → [Ver el detalle por nivel](encantamientos-unico.md)

| Encantamiento | Aplica a | Niv. | Prob. | Espera | Qué hace |
|---|---|---:|---:|---:|---|
| **Alarma de Enderman** | Cascos | 1 | 20 % | 45 s | Al ser golpeado por un monstruo, puedes desvanecerte unos segundos. |
| **Anchimalen** | Cascos | 3 | 15–25 % | — | El espíritu de luz regenera lentamente tu salud mientras lo portas. |
| **Berserk** | Espadas, Hachas | 5 | 4–20 % | 8–4 s | Posibilidad de ganar fuerza y fatiga de minería. |
| **Devour** | Espadas, Hachas | 3 | 10–35 % | — | Posibilidad de restaurar comida al matar mobs. |
| **Famine** | Espadas, Hachas | 4 | 12–22 % | 8 s | Posibilidad de dar el efecto de hambre al oponente. |
| **Kull Kull 🆕** | Escudo | 3 | 20–35 % | 10 s | Al bloquear, el cuerno puede debilitar a quien te ataca. |
| **Kürüf Tiwe** | Tridente | 3 | 20–40 % | 5 s | Tu tridente arrojado puede arrastrar al enemigo hacia ti. |
| **Kürüfkona** | Mazo | 3 | 12–22 % | 6 s | El impacto del mazo aturde al enemigo, ralentizándolo y causando náuseas. |
| **Longko** | Espadas, Hachas | 2 | 60–100 % | 5 s | Al eliminar a un jugador, el jefe guerrero gana fuerza y velocidad temporalmente. |
| **Perish** | Tridente, Arco, Ballesta | 5 | 9–21 % | 12 s | Posibilidad de causar efecto de marchitamiento al disparar. |
| **Piel de Espinas** | Pecheras | 2 | 7–10 % | 8–7 s | Daña y ralentiza al atacante que te golpee. |
| **Pirün** | Lanzas | 3 | 12–20 % | 8 s | El giro veloz de la lanza envenena al enemigo al impactar. |
| **Poñü 🆕** | Azadas | 3 | 8–14 % | 10 s | Al cosechar cultivos maduros puedes recuperar hambre. |
| **Ravenous** | Espadas, Hachas | 4 | 14–26 % | 6 s | Posibilidad de recuperar hambre mientras luchas |
| **Raíz** | Pecheras | 3 | 15–35 % | 10–6 s | Posibilidad de plantarte firme y no retroceder al ser golpeado. |
| **Reflect** | Toda la armadura | 5 | 2–6 % | 30 s | Absorbe el daño del enemigo y lo refleja. |
| **Rugido Protector** | Pecheras | 2 | 10–20 % | 15 s | Tu rugido puede debilitar al monstruo que te ataca. |
| **Ruka** | Toda la armadura | 3 | 10–26 % | 12–8 s | Posibilidad de resguardarte y recibir menos daño de proyectiles. |
| **Sangre Tóxica** | Pecheras | 3 | 10–20 % | 8 s | Al ser atacado, tu sangre tóxica tiene probabilidad de envenenar y confundir a tu atacante. |
| **Shumpall 🆕** | Tridente | 3 | 25–45 % | 10 s | Al golpear bajo el agua, puedes nadar veloz y respirar un momento. |
| **Sin Alma** | Tridente, Arco, Ballesta | 4 | 20–65 % | 2 s a — | Aumenta el daño infligido a mobs hostiles. |
| **Slayer** | Espadas, Hachas | 4 | 25–100 % | 2 s a — | Aumenta el daño infligido a mobs pasivos |
| **Toque Helado** | Espadas, Hachas | 3 | 5–10 % | 12 s | Aplica fatiga minera y debilidad al rival temporalmente. |
| **Virus** | Tridente, Arco, Ballesta | 4 | 6–40 % | 8 s | Posibilidad de causar veneno al disparar. |
| **Waiki 🆕** | Lanzas | 3 | 10–18 % | 8 s | Tu lanza puede frenar al rival y darte velocidad para mantener la distancia. |
| **Ward** | Toda la armadura | 4 | 4–10 % | 20 s | Posibilidad de absorber el daño del enemigo |
| **Ñamku 🆕** | Ballesta | 3 | 20–35 % | 10 s | La vista del aguilucho marca al enemigo y puede hacerle un poco más de daño. |
| **Ñuke** | Pecheras | 3 | 8–16 % | 10 s | El espíritu materno otorga posibilidad de regeneración al ser golpeado. |

### 🔵 Elite

Habilidades de combate especializadas. → [Ver el detalle por nivel](encantamientos-elite.md)

| Encantamiento | Aplica a | Niv. | Prob. | Espera | Qué hace |
|---|---|---:|---:|---:|---|
| **Blind** | Espadas | 3 | 17–33 % | 5 s | Posibilidad de causar ceguera al atacar. |
| **Blunt Force** | Hachas | 4 | 5–12 % | 5 s | Posibilidad de golpear con gran fuerza. |
| **Bowmaster** | Tridente, Arco, Ballesta | 5 | 10–30 % | 2 s | Posibilidad de hacer más daño a jugadores que empuñan una espada. |
| **Coñi** | Espadas | 3 | 5–10 % | 10 s | Cada golpe del joven guerrero tiene posibilidad de infundirle fuerza momentánea. |
| **Critical** | Espadas | 3 | 25–45 % | 5 s | Aumenta el daño realizado con golpes críticos. |
| **Degüñ 🆕** | Mazo | 3 | 10–18 % | 10 s | El volcán despierta: tu mazo puede prender fuego al enemigo. |
| **Disparo de Ghast** | Arco, Ballesta | 3 | 15–35 % | 12–10 s | Dispara la flecha con el sonido desgarrador de un Ghast causando confusión. |
| **Ender Slayer** | Espadas, Hachas | 5 | 16–41 % | 2 s | Aumenta el daño infligido a Enderman y dragones Ender |
| **Escapist** | Botas | 1 | 30 % | 15 s | Posibilidad de obtener un impulso de Velocidad IV con poca salud. |
| **Extinguish** | Pantalones | 3 | 20–80 % | — | Posibilidad de extinguirse cuando estás en llamas. |
| **Frozen** | Toda la armadura | 3 | 19–26 % | 6 s | Puede causar lentitud al atacante cuando te defiendes. |
| **Geólogo Veloz** | Picos | 3 | 7–20 % | 8 s | Al picar ores, te otorga un subidón momentáneo de Velocidad para moverte volando por las cuevas. |
| **Gravedad Cero** | Arco, Ballesta | 4 | 4–10 % | 15 s | Las flechas imbuidas alteran la gravedad del objetivo, haciéndolo flotar. |
| **Greatsword** | Espadas | 5 | 10–30 % | 2 s | Posibilidad de hacer más daño a jugadores que empuñan un arco. |
| **Grito de Guerra** | Hachas | 3 | 4–8 % | 15 s | Aumenta el propio daño y marea al objetivo. |
| **Hook** | Caña de pescar | 3 | 15–35 % | 12 s | Obtén más experiencia al pescar. |
| **Immolate** | Espadas, Hachas | 3 | 25–75 % | 2 s a — | Aumenta el daño infligido a arañas |
| **Impact** | Tridente | 4 | 4–10 % | 12 s | Posibilidad de duplicar el daño de tu tridente arrojado. |
| **Impulso Sónico** | Arco, Ballesta | 3 | 10–20 % | 12 s | Otorga un fuerte impulso de velocidad al disparar. |
| **Infernal** | Espadas, Hachas | 3 | 15–50 % | 2 s | Posibilidad de prender fuego al enemigo. |
| **Kintu** | Espadas | 3 | 12–28 % | 20–12 s | Posibilidad de marcar al enemigo, revelándolo aunque sea invisible. |
| **Kollong** | Pantalones | 3 | 12–20 % | 8 s | Al ser atacado, lanzas una cortina de humo que ciega a tu agresor. |
| **Lafken** | Caña de pescar | 3 | 25–55 % | 15–10 s | Posibilidad de recuperar hambre al pescar, como un banquete del mar. |
| **Llanka** | Lanzas | 4 | 10–22 % | 12 s | La lanza de cristal congela al enemigo impidiéndole moverse. |
| **Magnet** | Espadas | 3 | 30–100 % | 5 s | Tu ataque atrae a los jugadores hacia ti. |
| **Marchitamiento** | Toda la armadura | 5 | 9–21 % | 12 s | Posibilidad de causar efecto de marchitamiento al atacante. |
| **Marksman** | Ballesta | 4 | 13–32 % | 3 s | Posibilidad de que tu ballesta haga de 25 a 75% más de daño. |
| **Mollfüñ 🆕** | Ballesta | 3 | 8–14 % | 10 s | Posibilidad de que tu ballesta deje al enemigo sangrando. |
| **Nether Slayer** | Espadas, Hachas | 5 | 16–41 % | 2 s | Aumenta el daño infligido a criaturas del Nether. |
| **Nightwalker** | Espadas | 3 | 40–100 % | 8 s | Ralentiza a los mobs durante la noche. |
| **Palin 🆕** | Lanzas | 3 | 8–14 % | 12 s | Un golpe de chueca con la lanza puede levantar al enemigo del suelo. |
| **Pillán** | Mazo | 4 | 6–14 % | 5 s | Invoca el rayo del espíritu del trueno al golpear, dañando también la armadura. |
| **Poison** | Espadas, Hachas | 3 | 6–35 % | 8 s | Posibilidad de causar veneno al atacar. |
| **Poisoned** | Toda la armadura | 4 | 8–23 % | 12 s | Posibilidad de envenenar a tu atacante. |
| **Poseidon** | Tridente | 4 | 13–32 % | 3 s | Posibilidad de que tu tridente arrojado haga de 25 a 75% más de daño. |
| **Rayen** | Azadas | 3 | 10–26 % | — | Posibilidad de una cosecha extra en cultivos maduros (en trigo, una semilla extra). |
| **Reaper** | Hachas | 4 | 8–14 % | 16–10 s | Posibilidad de dar efectos de Wither y ceguera al oponente. |
| **Reforged** | Hachas, Espadas, Picos, Palas | 10 | 8–80 % | — | Posibilidad de reparar 1 de durabilidad al golpear mobs o minar. |
| **Replenish** | Picos | 3 | 30–60 % | — | Posibilidad de restaurar comida mientras se mina. |
| **Smoke Bomb** | Cascos | 8 | 9–38 % | 2 s | Lanza una bomba de humo para distraer a los enemigos cuando tu salud es baja. |
| **Snap** | Caña de pescar | 3 | 15–35 % | 4–6 s | Si enganchas a una criatura con la caña, puedes atraerla hacia ti. |
| **Snare** | Arco, Ballesta | 4 | 12–29 % | 3 s | Posibilidad de ralentizar y fatigar a los enemigos con proyectiles. |
| **Springs** | Botas | 3 | 100 % | — | Otorga un impulso de salto. |
| **Suspend** | Espadas | 3 | 40–100 % | — | Posibilidad de no causar retroceso a los mobs. |
| **Tambores de Guerra** | Hachas | 3 | 8–16 % | 15 s | Golpear hace retumbar un yunque y puede otorgarte Fuerza. |
| **Trapial 🆕** | Escudo | 3 | 15–25 % | 12 s | Al bloquear, el zarpazo del puma puede lanzar al atacante por el aire. |
| **Trickster** | Toda la armadura | 8 | 5–20 % | 5 s | Posibilidad de teletransportarse detrás del oponente al ser golpeado. |
| **Tukukan 🆕** | Azadas | 3 | 10–20 % | 10 s | Al cosechar cultivos maduros, tu azada puede recuperar durabilidad. |
| **Vampire** | Espadas | 3 | 5–10 % | 10 s | Posibilidad de curarte después de atacar. |
| **Voodoo** | Toda la armadura | 6 | 5–21 % | 8 s | Posibilidad de debilitar al atacante. |
| **Wolves** | Pecheras | 10 | 6–30 % | 10 s | Posibilidad de invocar lobos para defenderte en combate. |

### 🟣 Ultimate

Poderosos, con efectos de área. → [Ver el detalle por nivel](encantamientos-ultimate.md)

| Encantamiento | Aplica a | Niv. | Prob. | Espera | Qué hace |
|---|---|---:|---:|---:|---|
| **Aegis** | Botas | 3 | 40–70 % | 3 s | Posibilidad de ganar velocidad al recibir daño por caída. |
| **Ambit** | Espadas, Hachas | 7 | 4–15 % | 8–14 s | Daño a mobs en un radio que aumenta con el nivel de encantamiento. |
| **Archer** | Arco | 4 | 13–32 % | 3 s | Posibilidad de que tus flechas de arco hagan de 30 a 90% más de daño. |
| **Arrow Break** | Hachas | 6 | 15–65 % | 8 s | Posibilidad de bloquear una flecha mientras sostienes este objeto. |
| **Arrow Deflect** | Toda la armadura | 4 | 8–20 % | 2 s | Posibilidad de prevenir que una flecha enemiga cause daño. |
| **Auto Reel** | Caña de pescar | 4 | 25–100 % | — | Automáticamente recoge la caña de pescar cuando muerde |
| **Beaconer** | Tridente | 3 | 33–75 % | 5 s | Posibilidad de escuchar el sonido del faro desactivándose al hacer clic derecho con un Tridente. |
| **Bleed** | Hachas | 6 | 6–20 % | 6 s | Causar sangrado al oponente. |
| **Ceguera Nocturna** | Espadas | 3 | 2–7 % | 18 s | Probabilidad de aplicar ceguera y marchitamiento al rival. |
| **Cherufe** | Mazo | 3 | 8–14 % | 12 s | Desata el espíritu del meteoro: quema al enemigo y daña a los cercanos. |
| **Cleave** | Hachas | 7 | 4–15 % | 8–14 s | Daña a las criaturas y jugadores cercanos, en un radio que crece con el nivel. |
| **Confuse** | Espadas | 4 | 12–18 % | 6–8 s | Posibilidad de dar el efecto de náusea. |
| **Cosecha** | Azadas | 9 | 13–100 % | — | Tiene la posibilidad de cosechar en un área de 3x3. |
| **Creeper Armor** | Toda la armadura | 3 | 10–25 % | — | Posibilidad de ser inmune al daño explosivo, con una posibilidad de curación en niveles más altos. |
| **Despegue** | Élitros | 2 | 100 % | 20–15 s | Haz clic derecho para salir disparado hacia el cielo sin necesidad de fuegos artificiales. |
| **Disintegrate** | Espadas | 4 | 12–46 % | 2 s | Posibilidad de causar daño adicional a la durabilidad de toda la armadura enemiga con cada ataque. |
| **Dodge** | Toda la armadura | 5 | 8–20 % | 20 s | Posibilidad de esquivar ataques físicos, con mayor probabilidad al agacharse. |
| **Endmaster** | Espadas | 3 | 25–75 % | — | Posibilidad de hacer 50% más de daño a mobs en el End. |
| **Erupción** | Picos | 3 | 1–3 % | 20–10 s | Crea una gran erupción minera destrozando bloques en una amplia zona. |
| **Espíritus** | Toda la armadura | 10 | 2–27 % | 15 s | Posibilidad de invocar blazes guardianes. |
| **Exalted** | Espadas | 4 | 12–36 % | 8 s | Posibilidad de eliminar efectos de poción negativos. |
| **Flap** | Élitros | 3 | 33–75 % | 5 s | Posibilidad de sonar como un dragón al hacer clic derecho con élitros. |
| **Guardians** | Toda la armadura | 10 | 6–24 % | 12 s | Posibilidad de invocar gólems de hierro para ayudarte. |
| **Heavy** | Toda la armadura | 5 | 4–21 % | 4 s | Posibilidad de reducir de 6 a 20% el daño de arcos enemigos. |
| **Ice Aspect** | Espadas | 3 | 15–31 % | 6 s | Posibilidad de causar lentitud en el enemigo. |
| **Immolation** | Espadas | 3 | 10–16 % | 4–5 s | Posibilidad de prender fuego a los mobs cercanos. |
| **Implants** | Cascos | 3 | 30–70 % | — | Restaura comida cada pocos segundos. |
| **Jelly Legs** | Botas | 3 | 40–100 % | — | Posibilidad de negar el daño por caída. |
| **Kimün** | Picos | 3 | 10–20 % | 1 s | El conocimiento ancestral puede darte experiencia al romper bloques. |
| **Longbow** | Arco, Ballesta | 4 | 12–33 % | 4 s | Posibilidad de hacer más daño a jugadores que empuñan un arco. |
| **Lucky** | Caña de pescar | 3 | 75–95 % | 12 s | Posibilidad de aumentar la suerte al pescar. |
| **Malón** | Lanzas | 3 | 8–14 % | 8–10 s | El giro de la lanza golpea a todos los enemigos en un radio creciente. |
| **Mawida** | Hachas | 4 | 8–28 % | 6–3 s | Posibilidad de talar el árbol completo de un solo golpe. |
| **Mjolnir** | Hachas | 4 | 6–12 % | 30 s | Posibilidad de invocar un poderoso relámpago sobre tu objetivo. |
| **Netherling** | Espadas | 3 | 25–75 % | — | Posibilidad de hacer 50% más de daño a mobs en el Nether. |
| **Night Owl** | Espadas | 3 | 40–80 % | — | Infligir más daño a los mobs durante la noche. |
| **Obsidianshield** | Toda la armadura | 1 | 100 % | — | Proporciona resistencia al fuego permanente. |
| **Parada Relámpago** | Espadas | 3 | 5–15 % | 18 s | Al recibir un golpe, puedes curarte un poco y frenar al atacante con un trueno. |
| **Permafrost** | Espadas | 5 | 15–25 % | 12–15 s | Posibilidad de ralentizar y hacer sangrar a los oponentes. |
| **Petrify** | Pantalones | 3 | 5–11 % | 20 s | Posibilidad de ralentizar al atacante. |
| **Piercing** | Arco, Ballesta | 5 | 13–37 % | 3 s | Posibilidad de que tus flechas hagan de 30 a 90% más de daño. |
| **Püllü** | Espadas | 3 | 7–13 % | 8 s | Posibilidad de robar vida y ganar experiencia al golpear. |
| **Rayün** | Toda la armadura | 3 | 5–11 % | 10 s | El rayo de luz contraataca al agresor con un relámpago cuando eres dañado. |
| **Reinforced** | Élitros | 4 | 15–75 % | 1 s | Reduce el daño recibido. |
| **Safeguard** | Toda la armadura | 2 | 5–9 % | 5 s | Posibilidad de obtener resistencia al daño al defender. |
| **Shatter** | Hachas | 4 | 12–46 % | 2 s | Posibilidad de causar daño adicional a la durabilidad de toda la armadura enemiga con cada ataque. |
| **Sniper** | Arco | 5 | 15–35 % | 5 s | Posibilidad de que un disparo a la cabeza con arco haga 60% más de daño. |
| **Striker** | Arco | 3 | 15–22 % | 8 s | Lluvia de flechas sobre el oponente. |
| **Swordsman** | Toda la armadura | 5 | 4–21 % | 4 s | Posibilidad de reducir el daño de espadas enemigas, hasta 22%. |
| **Tala Épica** | Hachas | 3 | 7–17 % | 4 s | Al talar, posibilidad de ganar prisa y velocidad. |
| **Taladro Ensordecedor** | Picos | 3 | 4–10 % | 10 s | Escucha el sonido de pistones pesados mientras destrozas bloques a máxima velocidad. |
| **Tank** | Toda la armadura | 4 | 5–16 % | 3 s | Posibilidad de reducir de 6 a 18% el daño de hachas enemigas. |

### 🟡 Legendario

Raros y muy fuertes. → [Ver el detalle por nivel](encantamientos-legendario.md)

| Encantamiento | Aplica a | Niv. | Prob. | Espera | Qué hace |
|---|---|---:|---:|---:|---|
| **Aqua** | Botas | 4 | 8–23 % | 5 s | Posibilidad de hacer doble daño mientras estás bajo el agua. |
| **Armored** | Toda la armadura | 4 | 10–22 % | 4 s | Posibilidad de reducir de 10 a 25% el daño de espadas enemigas. |
| **Aura Cristalina** | Pantalones | 3 | 5–11 % | 30 s | Al recibir golpes te recubres de cristal otorgando gran resistencia. |
| **Bait** | Caña de pescar | 3 | — | — | En revisión: por ahora no da pesca extra. · ⛔ **Desactivado** |
| **Barbarian** | Hachas | 4 | 8–25 % | 8 s | Posibilidad de infligir más daño con hachas. |
| **Beastslayer** | Espadas, Hachas | 4 | 25–100 % | 2 s a — | Aumenta el daño infligido a mobs hostiles. |
| **Blacksmith** | Hachas | 5 | 9–39 % | 3 s | Repara tu arma a cambio de hacer menos daño. |
| **Caos** | Arco, Ballesta | 4 | 5–12 % | 20 s | Probabilidad de tirar un rayo e incendiar el objetivo. |
| **Chaos** | Tridente | 5 | 6–18 % | 10 s | Posibilidad de que tu tridente arrojado debilite y marchite al enemigo. |
| **Convulse** | Botas | 6 | 8–18 % | 10 s | Posibilidad de lanzar a los atacantes por el aire. |
| **Coro del Vacío** | Arco, Ballesta | 3 | 5–11 % | 15 s | Proyectiles que silban con la brisa del Shulker aplicando ceguera levitante. |
| **Deadshot** | Tridente | 5 | 15–35 % | 5 s | Posibilidad de que un tridente a la cabeza haga 75% más de daño. |
| **Divert** | Toda la armadura | 5 | 6–16 % | 20–25 s | Con tu armadura, al ser golpeado puedes desviar veneno al atacante y regenerarte. |
| **Double Strike** | Espadas | 3 | 8–19 % | 15 s | Posibilidad de golpear dos veces. |
| **Espejismo** | Pantalones | 3 | 2–5 % | 30–20 s | Probabilidad de esquivar completamente un ataque y volverte invisible, confundiendo al atacante. |
| **Fortaleza** | Toda la armadura | 3 | 2–5 % | 45–35 s | Al recibir daño, puede otorgar Resistencia y Lentitud simulando inamovilidad. |
| **Gears** | Botas | 2 | 100 % | — | Añade velocidad cuando se equipa. |
| **Hardened** | Toda la armadura | 3 | 25–45 % | 7 s | Posibilidad de recuperar durabilidad cuando te dañan. |
| **Inflame** | Hachas | 3 | 10–16 % | 4–5 s | Posibilidad de prender fuego a quienes te rodean. |
| **Inquisitive** | Espadas | 4 | 30–45 % | 4 s | Posibilidad de aumentar las gotas de EXP de los mobs. |
| **Judgement** | Élitros | 5 | 6–16 % | 20–25 s | Con élitros puestos, al ser golpeado puedes envenenar al atacante y regenerarte. |
| **Kai Kai 🆕** | Tridente | 3 | 8–14 % | 15 s | La serpiente del mar golpea: tu tridente arrojado puede frenar y herir. |
| **Lava Walker** | Botas | 1 | 100 % | — | Caminar sobre la lava. |
| **Lawen** | Pecheras | 3 | 12–28 % | 40–25 s | Con poca vida, posibilidad de regenerarte con hierbas medicinales. |
| **Lifesteal** | Espadas | 5 | 9–25 % | 15 s | Posibilidad de robar salud al atacar. |
| **Longko Pillán** | Mazo | 3 | 4–8 % | 20–25 s | El jefe del trueno encadena relámpagos que golpean al objetivo y dañan su armadura. |
| **Lucid** | Toda la armadura | 3 | 22–42 % | 5 s | Posibilidad de curar ceguera y ganar visión nocturna cuando se recibe daño. |
| **Nawel Konün** | Lanzas | 3 | 6–10 % | 15–18 s | El jaguar puede duplicar el daño y robar vida al enemigo. |
| **Ngen** | Espadas, Hachas | 3 | 5–11 % | 10 s | El espíritu guardián a veces descarga daño espiritual extra en tus golpes. |
| **Nüyün 🆕** | Mazo | 3 | 6–10 % | 20 s | El temblor de tu mazo puede ralentizar a los enemigos cercanos. |
| **Overload** | Toda la armadura | 3 | 100 % | — | Desbloquea corazones adicionales. |
| **Patch** | Toda la armadura | 3 | 25–45 % | 7 s | Posibilidad de recuperar durabilidad cuando recibes daño de mobs. |
| **Perforante** | Hachas, Lanzas, Mazo | 4 | 5–14 % | 8–6 s | Posibilidad de que el golpe perfore y haga 20% más de daño. |
| **Rewe 🆕** | Escudo | 3 | 6–12 % | 30 s | Al ser golpeado con el escudo en la mano, puedes ganar absorción. |
| **Rocket Launch** | Arco | 3 | 12 % | 7 s | Posibilidad de lanzar al enemigo por el aire. |
| **Snag** | Espadas | 3 | 10–100 % | 30 s | Posibilidad de eliminar el efecto de velocidad de un enemigo. · 🎁 solo por eventos o admin |
| **Strife** | Tridente | 3 | 5–15 % | 3–8 s | Incrementa el daño cuerpo a cuerpo de los tridentes. |
| **Talismán de Fuego** | Toda la armadura, Picos | 1 | 100 % | — | Te brinda inmunidad total al fuego y visión nocturna permanente. |
| **Turmoil** | Toda la armadura | 3 | 10–18 % | 8 s | Posibilidad de impedir que aparezcan los guardianes de tu rival. |
| **Twinge** | Tridente | 4 | 8–18 % | 4 s | Hace que el enemigo sangre al ser golpeado con un ataque cuerpo a cuerpo. |
| **Unholy** | Toda la armadura | 5 | 4–12 % | 10 s | Al ser golpeado, puedes marchitar y debilitar al atacante. |
| **Water Walker** | Botas | 1 | 100 % | — | Caminar sobre el agua. |
| **Weichafe** | Espadas, Hachas | 3 | 20–50 % | 15–10 s | Al eliminar a un enemigo, ganas absorción y velocidad breves. |
| **Wekufe** | Toda la armadura | 3 | 5–9 % | 15 s | El espíritu maligno maldice al atacante con marchitamiento y debilidad al dañarte. |
| **Witranalwe** | Toda la armadura | 3 | 10–20 % | 20 s | El espíritu que se eleva: cuando tu salud es baja te vuelves invisible y veloz. |

### 🔴 Fabled

Los más poderosos del servidor. No salen de la mesa de encantamientos. → [Ver el detalle por nivel](encantamientos-fabled.md)

| Encantamiento | Aplica a | Niv. | Prob. | Espera | Qué hace |
|---|---|---:|---:|---:|---|
| **Bankai** | Espadas, Hachas | 3 | 2–5 % | 50–30 s | Libera el estado final de tu zanpakutō devastando al enemigo con poder absoluto. |
| **Bendición de Merlín** | Picos, Hachas, Palas | 2 | 1–2 % | 240–180 s | Posibilidad muy baja al minar de limpiar efectos negativos, curarte 4 corazones y darte suerte. |
| **Desmantelar** | Espadas | 4 | 5–15 % | 5–4 s | Una técnica de corte invisible que causa severa hemorragia. |
| **Despertar de Wither** | Espadas, Hachas | 3 | 4–10 % | 40 s | Golpes que desatan el rugido del Wither: marchitan y frenan al rival, y te curan. |
| **Destello Oscuro** | Espadas, Hachas | 3 | 3–8 % | 8–6 s | Un impacto concentrado de energía maldita que puede duplicar el daño. |
| **Diploid** | Espadas | 5 | 15–30 % | 5 s | Probabilidad de duplicar los drops de mobs comunes. Cuesta 5 almas / activación. · 👻 gasta 5 almas |
| **Discurso Maldito** | Arco, Ballesta, Tridente | 2 | 8–14 % | 12–10 s | Fuerza al enemigo a detenerse con palabras imbuidas en energía. |
| **Dominio Temporal** | Espadas, Hachas | 4 | 2–7 % | 45–40 s | Congela el tiempo para tu oponente mientras tú te aceleras. |
| **Exorcista** | Espadas | 4 | 30–60 % | 2 s | Posibilidad de hacer más daño a zombis, esqueletos, esqueletos wither y phantoms. |
| **Expansión de Dominio** | Espadas, Hachas | 3 | 5–11 % | 25–15 s | Atrapa a tu oponente abrumando todos sus sentidos. |
| **Flash Paso** | Botas, Pantalones | 3 | 6–12 % | 25–16 s | Domina el Shunpo para desaparecer del punto de impacto en un instante. |
| **Getsuga Tenshō** | Espadas, Hachas | 4 | 5–12 % | 20–14 s | Lanza una ola de energía espiritual comprimida que desgarra al enemigo. |
| **Golpe Divergente** | Espadas, Hachas | 4 | 10–25 % | 6–5 s | Un doble impacto que descarga energía de forma retardada. |
| **Hacha de los Espíritus** | Hachas | 3 | 45–75 % | — | Probabilidad de obtener más almas al matar jugadores. · 👻 genera almas |
| **Haste** | Picos, Palas, Hachas | 3 | 100 % | — | Permite usar las herramientas más rápido |
| **Hero** | Toda la armadura | 1 | 100 % | — | Otorga Héroe de la Aldea. |
| **Hueco Púrpura** | Arco, Ballesta, Tridente | 3 | 6–10 % | 14–10 s | Fusión de rojo y azul que borra la materia frente a ti. |
| **Infinito** | Toda la armadura | 3 | 2–6 % | 10–8 s | La técnica impecable que detiene los ataques antes de alcanzarte. |
| **Inmortalidad** | Pecheras | 3 | 100 % | 300 s | Si la vida baja críticamente, te recupera salud y otorga regeneración. |
| **Lluvia Negra** | Espadas, Hachas | 4 | 11–23 % | 20–6 s | La locura del combate te embriaga: posibilidad de golpear con más fuerza. |
| **Multiplication** | Picos | 5 | 10–26 % | 8–4 s | Posibilidad de obtener 1 mineral extra en menas naturales (sin toque de seda). Cuesta 8 almas / activación. · 👻 gasta 8 almas |
| **Neutralize** | Arco, Ballesta | 2 | 5–10 % | 20 s | Posibilidad de desarmar al oponente. |
| **Ngümin Antü** | Espadas, Hachas | 2 | 4–6 % | 60 s | El tejido solar detiene el tiempo: congela al objetivo y paraliza a los enemigos cercanos. |
| **Nulify** | Espadas, Hachas | 4 | 8–14 % | 10 s | Tiene una pequeña probabilidad de infligir el doble de daño dejando al enemigo ciego. Cuesta 40 almas/activación · 👻 gasta 40 almas |
| **Presión del Reiatsu** | Pecheras | 4 | 12–25 % | 14–8 s | Tu energía espiritual ralentiza y debilita a quien te ataca. |
| **Pulso de Dragón** | Toda la armadura, Élitros | 3 | 100 % | 240–190 s | Con poca vida, un aleteo cancela el golpe y te impulsa hacia arriba. |
| **Püllümapu** | Lanzas | 2 | 4–6 % | 35 s | Drena el alma de la tierra del enemigo: roba vida y aplica marchitamiento profundo. |
| **Restore** | Picos, Palas, Hachas | 4 | 40–100 % | — | Posibilidad de reparar el ítem a mitad de su durabilidad al romperse, perdiendo el encantamiento. |
| **Rush** | Élitros | 3 | 15–35 % | 5 s | Probabilidad de impulso de velocidad al despegar con la elytra. Cuesta 10 almas / activación. · 👻 gasta 10 almas |
| **Scare** | Espadas, Hachas | 5 | 1,8–6 % | 20 s | Posibilidad de cegar al oponente por un momento. |
| **Senescencia** | Toda la armadura | 4 | 5–12 % | 30–18 s | Drenas la vitalidad del enemigo canalizando el poder del Rey Espiritual. |
| **Sombra Quimera** | Toda la armadura | 3 | 100 % | 300–240 s | Con poca vida, te fundes en las sombras y eludes el siguiente golpe. |
| **Soulbound** | Herramientas, Espadas, Arco, Ballesta | 3 | — | — | Conservaba el objeto al morir. Desactivado temporalmente. · ⛔ **Desactivado** |
| **Soulgrind** | Espadas | 3 | 30–70 % | — | Probabilidad de obtener almas matando mobs. · 👻 genera almas |
| **Soulminer** | Picos | 3 | 5–15 % | — | Posibilidad de obtener almas al minar menas naturales. · 👻 genera almas |
| **Spiritmaster** | Espadas | 3 | 35–55 % | — | Tiene probabilidad de obtener más almas al matar jugadores. · 👻 genera almas |
| **Terraformer** | Picos | 1 | 100 % | — | Mina en un área de 3x3 de forma permanente. · 🎁 solo por eventos o admin |
| **Técnica Inversa** | Toda la armadura | 4 | 8–20 % | 25–20 s | Sanación avanzada al canalizar energía maldita positiva. |
| **Wenumapu** | Mazo | 2 | 5–7 % | 40 s | El cielo y la tierra colisionan: golpe devastador que sacude a todos los enemigos cercanos. |

### ⛔ Incompatibilidades

Estos encantamientos **no se pueden tener juntos** en el mismo objeto:

- **Archer** ✕ Piercing
- **Inmortalidad** ✕ Sombra Quimera
- **Inmortalidad** ✕ Pulso de Dragón
- **Inmortalidad** ✕ Técnica Inversa
- **Inmortalidad** ✕ Lawen
- **Lawen** ✕ Sombra Quimera
- **Lawen** ✕ Pulso de Dragón
- **Lawen** ✕ Técnica Inversa
- **Marksman** ✕ Piercing
- **Piercing** ✕ Poseidon
- **Pulso de Dragón** ✕ Sombra Quimera
- **Pulso de Dragón** ✕ Técnica Inversa
- **Sombra Quimera** ✕ Técnica Inversa
<!-- AUTO:fin encantamientos -->

---

## 🎁 Items Especiales del Plugin

Todos estos items tienen **textura personalizada** en el servidor. Ademas de los encantamientos, el plugin incluye items que modifican el sistema:

| Item (nombre en servidor) | Nombre original del plugin | Funcion |
|---------------------------|---------------------------|---------|
| **Encantamiento Aleatorio** | Random Enchantment Book | Haz clic derecho para limpiar el libro y revelar un encantamiento aleatorio de la rareza indicada |
| **Gema de Suerte** | Magic Dust | Arrastra sobre un **libro** antes de aplicarlo: reduce su Tasa de Destruccion segun la rareza de la gema |
| **Paquete Arcano** | Secret Dust | Paquete misterioso que al abrirse puede contener una Gema de Suerte (resultado aleatorio) |
| **Piedra Abandonada** | Mystery Dust | Item sin valor practico que puede obtenerse del Tinkerer en tiradas bajas |
| **Runa de la Proteccion** | White Scroll | Arrastra sobre el **objeto** antes de encantar: protege el objeto de ser destruido si un encantamiento falla |
| **Runa de Extraccion** | Black Scroll | Extrae un encantamiento aleatorio del objeto y lo convierte en libro (95% exito, 5% destruccion del objeto) |
| **Libro Universal** | Slot Increaser | Agrega +1 ranura de encantamiento al objeto sin riesgo (hasta el maximo de 13 ranuras) |
| **Runa del Alma** | Soul Tracker | Arrastra sobre un arma o herramienta para activar el rastreo de almas |
| **Gema de Alma** | Soul Gem | Aplica a un objeto con la Runa del Alma activa para añadirle almas directamente |
| **Runa de la Revelacion** | Transmog Scroll | Arrastra sobre un objeto: ordena sus encantamientos por rareza en el lore y añade un contador de encantamientos al nombre |
| **Runa del Ligado al Alma** | Holy White Scroll | Arrastra sobre armadura o armas: da 100% de probabilidad de no perder el objeto al morir |
| **Pluma Renombradora** | Item Nametag | Permite escribir un nombre personalizado (con colores) a cualquier objeto encantado |
| **Pergamino Minero** | BlockTrak | Registra el numero de bloques rotos con la herramienta; el contador aparece en el lore |
| **Pergamino Pescador** | FishTrak | Registra el numero de peces capturados con la cana de pescar |
| **Pergamino Guerrero** | StatTrak | Registra el numero de eliminaciones de jugadores con el arma |
| **Pergamino Cazador** | MobTrak | Registra el numero de mobs eliminados con el arma |
| **Tomo de Armas** | Weapon Enchantment Orb | Aumenta las ranuras de encantamiento de un arma en varios puntos; tiene Tasa de Exito (puede fallar) |
| **Tomo de Armadura** | Armor Enchantment Orb | Aumenta las ranuras de encantamiento de una pieza de armadura; tiene Tasa de Exito |
| **Tomo de Herramientas** | Tool Enchantment Orb | Aumenta las ranuras de encantamiento de una herramienta; tiene Tasa de Exito |
| **Totem de Renovacion** | Randomization Scroll | Arrastra sobre un **libro de encantamiento** para rerollear su Tasa de Destruccion por una nueva aleatoria |
| **Libro Cosmico** | Cosmo Book | Libro de rareza cosmica exclusivo de eventos y administracion; contiene encantamientos especiales |
