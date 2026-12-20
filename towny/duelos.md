# 🗡️ Duelos y ranking ELO

_Actualizado el 19/12/2026._

Los **Duelos** son combates 1v1 con kits. Desde diciembre el plugin está **traducido al español** y hay un **modo justo** y un **ranking competitivo con ligas** (MapuDuelos).

| | |
|---|---|
| **Warp** | `/warp preduels` |
| **Kits** | 5 kits disponibles |
| **Arenas** | 3 arenas |
| **Duración máxima** | 10 minutos por duelo |
| **Apuestas de dinero** | Desactivadas |

***

## ⚖️ Modo justo

Dentro de los duelos **todos pelean en igualdad**:

* **Vida normal**: no vale entrar con más corazones por tus habilidades.
* **Sin habilidades de ValhallaMMO**.
* **Sin encantamientos especiales** (los custom de AdvancedEnchantments no cuentan).

El ranking competitivo **solo puntúa si el modo justo está activo**: así la clasificación mide tu pericia y no tu nivel de skills.

***

## 📜 Comandos

| Comando | Descripción |
|---|---|
| `/duel [jugador]` | Enviar solicitud de duelo amistoso |
| `/duel accept` · `/duel deny` | Aceptar o rechazar un duelo entrante |
| `/duel spectate [jugador]` | Espectar un duelo activo |
| `/duelos` (alias `/rankduelos`) | Abre el menú del ranking |
| `/duelos perfil [jugador]` | Tu perfil (o el de otro): ELO, liga, racha, victorias y derrotas |
| `/duelos top` | Tabla de mejores jugadores |
| `/duelos historial` | Tus últimos duelos |
| `/duelos cola` | Entrar a la cola de un duelo clasificatorio |
| `/duelos recompensas` | Ver y reclamar tus premios de temporada |

***

## 🏅 Ranking ELO

Solo cuentan los duelos **clasificatorios** (los de la cola `/duelos cola`, 1v1 y con kits rankeados). Los duelos amistosos y los retos directos **no suman ni restan ELO**.

### Cómo se calcula

* Todos parten con **1000 ELO**; nunca bajas de 100.
* Ganar a alguien con más ELO que tú da más puntos; ganar a alguien con menos, menos. Perder funciona al revés.
* Los **primeros 5 duelos** son de **calibración**: mueven más tu ELO y, al terminarlos, entras a una liga.
* A medida que juegas, el ELO se mueve más despacio: **desde 30 partidas** el cambio por duelo baja, y con **1.700 ELO o más** baja todavía más.
* Para puntuar, el duelo debe durar al menos **30 segundos de combate**.
* Si te desconectas a mitad de duelo, **pierdes**. Quien gana por desconexión solo cobra la mitad si hubo al menos 15 s de combate.

### Contra el abuso

* **Mismo rival en 24 horas:** los duelos 1º a 3º cuentan completos, el 4º y 5º **a la mitad** y desde el 6º **no mueven el ELO**.
* Dos cuentas desde la **misma IP** no puntúan entre sí.
* El staff puede invalidar un duelo sospechoso (por ejemplo, entregas de partidas).

### Ligas

| Liga | ELO necesario |
|---|---|
| Sin clasificar | Antes de terminar tus 5 duelos de calibración |
| **Chincol** | Clasificado, hasta 899 |
| **Pudú** | 900 |
| **Zorro Culpeo** | 1.050 |
| **Guanaco** | 1.200 |
| **Puma** | 1.350 |
| **Huemul** | 1.500 |
| **Cóndor** | 1.700 |

Para que no subas y bajes de liga por un solo duelo, bajar de liga exige caer **25 puntos** por debajo del umbral, y al subir de liga tienes un **escudo de 2 partidas**.

### Temporadas

* La **Temporada 0** dura **7 días**, es de calibración y **no da premios**.
* Después vienen temporadas de **28 días**, con **premios** al cierre según tu liga y el top (títulos y llaves). Necesitas haber jugado al menos 10 duelos válidos en la temporada y estar clasificado.
* Al empezar una temporada nueva, tu ELO se acerca a 1000: conservas la mitad de la distancia que tenías (con un mínimo de 600 y un máximo de 1.400).

***

{% hint style="info" %}
Cada kit rankeado tiene además su propio ranking (top por kit). Para entrar al top de un kit necesitas 3 duelos con él.
{% endhint %}
