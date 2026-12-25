# 🌀 Wallmapu

_Actualizado el 25/12/2026._

{% hint style="success" %}
🗓️ **Disponible desde el 13 de noviembre.** Es la **nueva dimensión** de la semana 4. → [Hoja de ruta](hoja-de-ruta.md)
{% endhint %}

El **Wallmapu** es una dimensión aparte con mobs custom de la cultura mapuche, que ganan **nivel** mientras más te alejas del centro (hasta **nivel 30** en el borde) y sueltan materiales propios.

<img src="../.gitbook/assets/llave-wallmapu.png" alt="Llave Wallmapu" width="48"> <img src="../.gitbook/assets/wm-esencia-wenu.png" alt="Esencia del Wenu" width="48"> <img src="../.gitbook/assets/wm-corazon-cherufe.png" alt="Corazón de Cherufe" width="48"> <img src="../.gitbook/assets/wm-lagrima-pillan.png" alt="Lágrima del Pillán" width="48">

***

## 🔮 El Amuleto Simple

Para estar en el Wallmapu tienes que **llevar el Amuleto Simple** (el "Amuleto del Mapu") en tu inventario.

| Situación | Qué pasa |
|---|---|
| Entras **sin amuleto** | Acceso denegado y vuelves al spawn |
| **Pierdes o sueltas** el amuleto estando dentro | Tienes **1 minuto** para recuperarlo; si no, te saca |
| **Mueres** en el Wallmapu | Tienes **5 minutos** para volver con `/back`. Al llegar tienes **al menos 2 minutos** para recoger tus cosas y el amuleto |
| Ítems en el suelo | Desaparecen a los **5 minutos** |

{% hint style="warning" %}
En el Wallmapu el **PvP está activado**. Ten cuidado con lo que llevas contigo.
{% endhint %}

***

## 👹 Los mobs

| Tipo | Mobs |
|---|---|
| Comunes | Wekufé Guerrero, Pichi Cazador, Espíritu del Wenu, Kalku Brujo, Trauko del Bosque, Chonchón, Imbunche |
| Élites | Ngen Guardián, Cherufe |
| Criaturas legendarias | Camahueto y Piuchén (el más escaso) |

El nivel de cada mob depende de la distancia al centro `0,0` (cada **258 bloques** suben un nivel; máximo 30); los números exactos están en [Escalado de Mobs](escalado-de-mobs.md). Los mobs de nivel alto pegan fuerte y dan mejor botín, así que prepara tu equipo antes de alejarte.

***

## 🎁 El botín

El botín depende de **qué tan lejos del centro muere el mob**. Hay tres tramos:

| Tramo | Distancia al spawn | Nivel de los mobs |
|---|---|---|
| **Cerca (T1)** | menos de 2.580 bloques | 1 a 10 |
| **Medio (T2)** | 2.580 a 5.160 bloques | 11 a 20 |
| **Lejos (T3)** | más de 5.160 bloques | 21 a 30 |

Cada muerte hace **una tirada independiente por cada una de las 6 rarezas** (si sale una, no impide que salgan las otras) más los **trofeos propios** de cada mob. En una misma muerte pueden caer varios ítems.

| Rareza | Materiales |
|---|---|
| Común | <img src="../.gitbook/assets/wm-fragmento-ruku.png" alt="Fragmento Ruku" width="24"> Fragmento Ruku (1) |
| Poco común | <img src="../.gitbook/assets/wm-semilla-rehue.png" alt="Semilla del Rehue" width="24"> Semilla del Rehue **o** <img src="../.gitbook/assets/wm-resina-canelo.png" alt="Resina de Canelo" width="24"> Resina de Canelo |
| Rara | <img src="../.gitbook/assets/wm-piedra-kuyen.png" alt="Piedra del Küyen" width="24"> Piedra del Küyen **o** <img src="../.gitbook/assets/wm-plata-wenu.png" alt="Plata del Wenu" width="24"> Plata del Wenu |
| Épica | <img src="../.gitbook/assets/wm-esencia-wenu.png" alt="Esencia del Wenu" width="24"> Esencia del Wenu (80 %) **o** <img src="../.gitbook/assets/wm-fragmento-estelar.png" alt="Fragmento Estelar" width="24"> ✦ Fragmento Estelar (20 %) |
| Legendaria | <img src="../.gitbook/assets/wm-eltun-puro.png" alt="Eltun Puro" width="24"> Eltun Puro |
| Mítica | <img src="../.gitbook/assets/wm-lagrima-pillan.png" alt="Lágrima del Pillán" width="24"> Lágrima del Pillán |

Estos materiales se usan en crafteos del servidor: míralos en `/recetas`. → [Crafteos](crafteos.md)

### 📊 Probabilidad por muerte, según el tipo de mob y el tramo

Los porcentajes son la chance de que **esa tirada** salga en cada muerte.

**Mobs comunes**

| Rareza | Cerca (T1) | Medio (T2) | Lejos (T3) |
|---|---|---|---|
| Común (Fragmento Ruku) | 50 % | 60 % | 70 % |
| Poco común | 15 % | 25 % | 35 % |
| Rara | 4 % | 8 % | 14 % |
| Épica (tirada del Wenu) | 0,8 % | 2 % | 4 % |
| Legendaria (Eltun Puro) | 0,1 % | 0,4 % | 1 % |
| Mítica (Lágrima del Pillán) | no sale | 0,05 % | 0,2 % |

**Élites (Ngen Guardián y Cherufe)**

| Rareza | Cerca (T1) | Medio (T2) | Lejos (T3) |
|---|---|---|---|
| Común (Fragmento Ruku) | 100 % | 100 % | 100 % |
| Poco común | 50 % | 60 % | 75 % |
| Rara | 15 % | 25 % | 35 % |
| Épica (tirada del Wenu) | 6 % | 12 % | 21 % |
| Legendaria (Eltun Puro) | 0,6 % | 1,5 % | 3 % |

En los élites, la **Lágrima del Pillán** sale un **0,05 %** cerca (T1), **0,2 %** en la zona media (T2) y **1,2 %** en la lejana (T3).

**Criaturas legendarias (Camahueto y Piuchén)**

| Rareza | Cerca (T1) | Medio (T2) | Lejos (T3) |
|---|---|---|---|
| Común, Poco común y Rara | 100 % | 100 % | 100 % |
| Épica (tirada del Wenu) | 50 % | 65 % | 80 % |
| Legendaria (Eltun Puro) | 15 % | 25 % | 40 % |
| Mítica (Lágrima del Pillán) | 4 % | 8 % | 15 % |

{% hint style="info" %}
Las cifras son las de la **actualización del 19/12/2026**.
{% endhint %}

### ✨ Esencia del Wenu: cuántas salen de verdad

Cuando sale la tirada Épica, **8 de cada 10 veces es Esencia del Wenu** y 2 de cada 10 un Fragmento Estelar. La Esencia cae de a **1** unidad (la configuración dice 1-2, pero el plugin recorta los decimales y entrega siempre 1). Multiplicando:

| Mob | Cerca (T1) | Medio (T2) | Lejos (T3) |
|---|---|---|---|
| Común | 0,64 % | 1,6 % | 3,2 % |
| Élite | 4,8 % | 9,6 % | 16,8 % |
| Criatura legendaria | 40 % | 52 % | 64 % |

Es la probabilidad por muerte de que caiga **al menos 1** Esencia del Wenu; el Fragmento Estelar sale con un 20 % de la tirada Épica (por ejemplo, 4,2 % en un élite de la zona lejana).

***

## 🏆 Trofeos de cada mob

Cada mob suelta además su propio material. Son la chance por muerte, según el tramo.

| Mob | Trofeo | Cerca (T1) | Medio (T2) | Lejos (T3) |
|---|---|---|---|---|
| Wekufé Guerrero | <img src="../.gitbook/assets/wm-ceniza-wekufe.png" alt="Ceniza de Wekufé" width="24"> Ceniza de Wekufé | 25 % | 32 % | 40 % |
| Pichi Cazador | <img src="../.gitbook/assets/wm-pluma-mapuche.png" alt="Pluma Mapuche" width="24"> Pluma Mapuche | 20 % | 28 % | 36 % |
| Espíritu del Wenu | <img src="../.gitbook/assets/wm-ectoplasma-wenu.png" alt="Ectoplasma del Wenu" width="24"> Ectoplasma del Wenu | 8 % | 12 % | 18 % |
| Kalku Brujo | <img src="../.gitbook/assets/wm-ojo-kalku.png" alt="Ojo del Kalku" width="24"> Ojo del Kalku | 8 % | 12 % | 18 % |
| Trauko del Bosque | <img src="../.gitbook/assets/wm-astilla-trauko.png" alt="Astilla del Pahueldún" width="24"> Astilla del Pahueldún | 25 % | 32 % | 40 % |
| Chonchón | <img src="../.gitbook/assets/wm-membrana-chonchon.png" alt="Membrana de Chonchón" width="24"> Membrana de Chonchón | 20 % | 28 % | 36 % |
| Imbunche | <img src="../.gitbook/assets/wm-piel-imbunche.png" alt="Piel de Imbunche" width="24"> Piel de Imbunche | 20 % | 28 % | 36 % |
| Ngen Guardián | <img src="../.gitbook/assets/wm-punta-ngen.png" alt="Punta de Lanza del Ngen" width="24"> Punta de Lanza del Ngen | 25 % | 35 % | 50 % |
| Cherufe | <img src="../.gitbook/assets/wm-brasa-cherufe.png" alt="Brasa de Cherufe" width="24"> Brasa de Cherufe | 60 % | 75 % | 90 % |
| Cherufe | <img src="../.gitbook/assets/wm-corazon-cherufe.png" alt="Corazón de Cherufe" width="24"> **Corazón de Cherufe** | **12 %** | **22 %** | **40 %** |
| Camahueto | <img src="../.gitbook/assets/wm-escama-camahueto.png" alt="Escama de Camahueto" width="24"> Escama de Camahueto | 50 % | 70 % | 100 % |
| Camahueto | <img src="../.gitbook/assets/wm-cuerno-camahueto.png" alt="Cuerno de Camahueto" width="24"> Cuerno de Camahueto | 10 % | 18 % | 30 % |
| Piuchén | <img src="../.gitbook/assets/wm-ala-piuchen.png" alt="Ala de Piuchén" width="24"> Ala de Piuchén | 60 % | 80 % | 100 % |
| Piuchén | <img src="../.gitbook/assets/wm-colmillo-piuchen.png" alt="Colmillo de Piuchén" width="24"> Colmillo de Piuchén | 4 % | 8 % | 15 % |

***

## 🛠️ Cambios del 19 de diciembre (balance de drops)

Para que conseguir los materiales más escasos no frene los crafteos, se ajustó el botín. **Está activo sin reinicio.**

| Material | Antes | Ahora |
|---|---|---|
| **Esencia del Wenu** | Tirada Épica de los élites 4 % / 8 % / 14 %; la Esencia salía el 60 % de las veces y siempre de a 1 | Élites 6 % / 12 % / 21 % (las criaturas legendarias siguen en 50 % / 65 % / 80 %); la Esencia sale el **80 %** de las veces y de a **1** |
| **Fragmento Estelar** | 40 % de la tirada Épica | 20 % de la tirada Épica |
| **Corazón de Cherufe** | 4,8 % / 9,6 % / 18 % | **12 % / 22 % / 40 %** |
| **Lágrima del Pillán** | En la zona lejana, las criaturas legendarias la soltaban un 8 % | Casi el doble de seguido: **15 %** en la zona lejana (y 4 % / 8 % cerca y en el medio) |

{% hint style="info" %}
La guía completa de qué suelta cada mob, con qué probabilidad y cuántas muertes cuesta cada trofeo, está en la **Guía de drops** del servidor y se actualiza en vivo en [servidor.mapucraft.com/drops](https://servidor.mapucraft.com/drops).
{% endhint %}
