# Scouting desde vídeo (flag 5v5)

Analiza partidos grabados con la cámara alta del fondo del campo (la de los vídeos de
Towers en YouTube): encuentra cada snap, sigue a los 10 jugadores y mide cómo defiende
cada equipo. Todo gratis y en local: yt-dlp, ffmpeg, OpenCV y YOLO (ultralytics, CPU).

Los datos de cada partido van en `partidos/<nombre>/`, fuera de git (son análisis de
rivales y el repo es público).

## Partido nuevo, paso a paso

1. **Carpeta**: `mkdir partidos/<local>-<visitante>` y entra en ella.
2. **Calibrar el campo** con los conos de ese mismo vídeo, nunca derivando la calibración
   de otro partido (el 23 nov así salió un error de 15 yd en el fondo). Saca un fondo sin
   jugadores con la mediana de ~30 fotogramas repartidos por el partido y busca los conos
   naranjas en él (`conos.py`; los jugadores de naranja también salen, por eso el fondo).
   En Cambre valen seis: esquinas cercanas (0,0) y (25,0), línea de gol cercana (0,10) y
   (25,10), y fondo (0,60) y (25,60) (X = banda izquierda 0, derecha 25). Guarda la
   homografía con `cv2.findHomography` en `H.npy`: el error en cada cono debe quedar por
   debajo de media yarda. Comprobación: la formación del ataque no debe salir inclinada
   (pendiente Y/X mediana cerca de 0). Si la cámara está más abierta o más cerrada, ajusta
   la franja de imagen que se analiza: `export CROP=300,880` (filas de píxeles, 1080p).
3. **Analizar**: `bash ../../partido.sh <url de YouTube>`. Si el rival va de naranja,
   `export COLOR=naranja` antes: de lejos el camuflaje azul claro de Towers casi no da azul
   saturado, así que se separa por el naranja y los árbitros se quitan. Barre el partido buscando
   snaps (~2 min), corta cada jugada y sigue a los jugadores (~45-100 s por jugada; un
   partido entero son 1-2 horas en segundo plano).
4. **Quién ataca**: el sistema no lo sabe decidir solo. Se mira el fotograma del snap
   (clip a 1,3 s) recortado alrededor de los jugadores: ataca el equipo que tiene al
   center y al QB agachados juntos en el centro. Se marca en la página
   «Drives por partido» (artifact en claude.ai): solo la primera jugada de cada drive.
   Exporta las marcas a `marcas.json` y ejecuta
   `python ../../marcas_a_manual.py marcas.json <prefijo>`; luego vuelve a pasar
   `jugada2.py` y `seg10.py` por cada jugada (lo hace `lote.sh` si lo relanzas).
5. **Defensa**: `python ../../cobertura.py <equipo azul> <equipo blanco>` saca, por
   equipo que defiende, profundidad, separación lateral con el receptor, cuánto le sigue
   y a qué distancia.
6. **Informe**: `python ../../informe.py <equipo azul> <equipo blanco> [tags a excluir]`
   saca por equipo formaciones, familias de ruta, ganancia y hombre/zona por jugada
   (`informe.json`). El ataque solo cuenta las jugadas con los cinco atacantes vistos
   (si falta uno, el QB sale mal y se tuercen formación y rutas). Se excluyen los snaps que no son jugada y los de seguimiento roto.
   El de Towers está en `partidos/informe-towers.md`.

## Receta para retransmisiones (la de Ravens y Mariners F): hacerlo todo sin que Luis marque nada (18 dic 2026)

Para vídeos retransmitidos (cámara que sigue el balón, con marcador). Luis no marca snaps:
se hace entero aquí. Ejemplo completo en `partidos/madbulls-marinersf/` y `informe-marinersf.md`.

1. `python mov_cam.py partido.mp4` → `mov.npy` y `mov_cam.npy` (movimiento a 10 fps).
2. Candidatos: `python snaps_rel3.py ...` y, para no perder ninguno, `python snaps_suelto.py mov.npy > cand.txt`.
3. Revisión a ojo: `tira3.py` (3 fotogramas por jugada) para quitar los que no son snap y
   decidir quién ataca con el marcador y la continuidad de la serie (la posesión solo cambia
   tras TD + conversión, intercepción, 4.º down fallado o descanso). Lo dudoso, a `dudas.txt`,
   y al final se le dice a Luis; no se asigna a ciegas.
4. `lista.txt` y `tira6.py` (6 fotogramas, del snap a +4,6 s) para leer cada jugada: QB,
   formación, lado y profundidad del pase, cómo acaba, defensa. Se apunta en `detalle.txt`.
5. `python clips_capturas.py partido.mp4 lista.txt ../capturas-<rival>` → clips y capturas.
6. Copiar `capturas-ravens/generar.py` (página, cambiando ATA, DEF, DEFENDEMOS y ATACAMOS)
   y `plan-ravens/generar.py` (diapositivas), escribir `informe-<rival>.md` y crear la página
   solo con los clips que usa (límite 32 MiB por archivo y 64 MiB por llamada).

## Norma: todos los partidos se analizan como el de Phoenix (Luis, 11 dic 2026)

1. **Snaps y quién ataca.** Candidatos de snap → revisión a ojo → `lista.txt`
   `[[id, segundo_del_snap, 'ata'|'def'], ...]`. Quién ataca NO se decide con un solo
   fotograma. En Norteños–Ravens (11 dic) se hizo así y salieron mal varias jugadas: la 19
   del ataque (28:46) tenía a los de azul marino repartidos por el campo y a los de blanco
   juntos en su lado, y se leyó al revés. Para que no se repita:
   - Mirar el snap y otro fotograma 1,5-2,5 s después: ataca el equipo cuyo QB tiene el
     balón y retrocede, y cuyos receptores corren hacia la meta contraria.
   - **Comprobar la serie**: la posesión solo cambia tras TD + conversión, intercepción,
     4.º down fallado o descanso. Si la lista cambia de equipo sin una de esas, o no cambia
     tras una, esa jugada se vuelve a mirar. En la 28:46 el 4.º down de la jugada anterior
     (28:00, incompleto) ya decía que el balón pasaba a Ravens.
   - El marcador del vídeo ayuda: quien suma puntos acaba de atacar.
   - Si con todo sigue dudosa, se le dice a Luis cuáles son al darle la página; no se
     asigna a ciegas.
2. **Página para marcar**: `python marcar.py <partido>` (config en `CONFIG`), con el clip
   y la captura del snap en cada jugada y **el editor de vídeo en cada jugada**
   (`editor_en_pagina.html`; va siempre salvo `editor=False`). Al publicar, declarar la
   base de datos y la capacidad `downloads`. La penalización tiene dos opciones: flag del
   ataque (se repite el down) y flag de la defensa (avanzan yardas: se repite el down, o
   1.º down si con las yardas pasan el medio campo).
3. **Informe = página de capturas** como `partidos/capturas-phoenix/` (y
   `capturas-nortenos/`): una tarjeta por cosa a preparar, con la captura en el snap y otra
   2,5 s después (mirarlas: si la cámara hace zoom, coger otro momento), los datos, sus notas
   entre comillas, «Qué hacemos» y el clip. Se copia `generar.py`, se cambian ATA y DEF y se
   publica. Además, el resumen en texto en el informe de la jornada, con el formato de la sección de
   Phoenix en `partidos/informe-j2.md`: tipo de jugada, formación, lado y profundidad del
   pase, % completos, lado fuerte, rutas y notas suyas, tabla por down; en defensa,
   cobertura, rush, profundidad, qué les hacen y por down. Solo cuentan sus marcas.
4. **Plan en diapositivas** como `partidos/plan-phoenix/` y `plan-nortenos/` (copiar
   `generar.py`): «Cómo defenderles», una hoja por situación (lo que hacen + lo que hacemos,
   dibujado) seguida de sus páginas «en el vídeo» (snap y 2,5 s después); «Cómo atacarles»:
   su defensa, capturas y nuestras jugadas del playbook. Sale PNG por hoja y PDF. Sin
   esperar a que lo pida: va con el informe. Lo que hacemos es propuesta hasta que Luis
   lo revise. Mirar las hojas: si un título ocupa dos líneas, el pie se sale.
5. **Clips**: los que marque con «clip» se le mandan sin preguntar.

## Qué es fiable (medido en Towers–Atlantics y Towers–Pumas, nov 2026)

| Pieza | Resultado |
|---|---|
| Encontrar los snaps | coincide con los snaps comprobados a ±0,4 s; descarta la salida del huddle |
| Seguir a los jugadores | 88 % del tiempo con detección real; 3× menos saltos tras `seg10.py` |
| Zona u hombre por jugada | 80 % en Towers–Pumas; 8 de 10 en las etiquetas del entrenador (Atlantics) |
| Familia de la ruta (vertical / dentro / fuera / vuelta) | 20 de 29 |
| Nombre exacto de la ruta | 11 de 29: no fiable todavía |
| Quién ataca | NO automático (ninguna regla pasa del 75 %); a ojo en el fotograma del snap sale claro en 54 de 56 |
| Quién atrapa | NO: el balón casi no se detecta |

Lo que separa hombre de zona (umbrales de `cobertura.py`, punto medio entre los dos equipos):
separación lateral con el receptor en el snap < 1 yd, distancia durante la jugada < 6,8 yd
y velocidad parecida a la de un receptor concreto (correlación > 0,43). Con dos de las tres
se clasifica como hombre.

## Pizarra animada: la jugada vista desde arriba junto al vídeo (14 dic 2026)

Idea de github.com/Sujar-Henry/pitch-replay (fútbol 11; no vale tal cual: su campo mide mínimo
41 m de ancho). Aquí va con nuestro campo y nuestra calibración. El seguimiento automático
(`res2_`) confunde jugadores en los cruces y en el snap, así que se hace **asistido**:

1. `python ../../detectar_asistido.py <tag> <video>` (YOLO 11m ampliado, ~2 min por jugada) →
   `det_<tag>.json` y hojas numeradas cada 0,5 s.
2. Mirar las hojas (y `zoom_asistido.py` en los cruces) y escribir quién es quién en
   `anclas_<tag>.json`. Ejemplo: `partidos/towers-atlantics/anclas_59_35.8.json`.
3. `python ../../seguir_asistido.py <tag> <ancho del vídeo>` → `res3_<tag>.json`. Si alguien
   pasa de ~9,5 m/s, hay un cruce mal puesto: añadir un ancla ahí.
4. `python ../../pizarra_video.py <tag> <video> <equipo azul> <equipo blanco> pizarra/<tag>.mp4 --hoja`
   y mirar la hoja antes de dárselo a Luis.

Pide cámara fija y `H.npy` de ese vídeo. No sale el balón. Probado en una jugada (59:35 de
Towers–Atlantics): cada jugador detectado el 89-100 % del tiempo.

## Scripts

- `mov.py`, `snaps_mov.py`: señal de movimiento dentro del campo y detección de snaps.
- `mov_cam.py`: la misma señal para vídeos grabados a mano (descuenta el movimiento y el zoom
  de la cámara). Encuentra bien los snaps (11 de 12 en la semifinal Towers–Norteños 2026),
  pero sin cámara fija no hay calibración ni medidas, y en ese vídeo los jugadores salen tan
  pequeños, y tapados por el banquillo, que tampoco se puede revisar a ojo. Los partidos de
  Towers fuera de casa en LNFF2026 están grabados así o a ras de suelo: no sirven.
- `track_rapido.py`: detección y seguimiento (YOLO 11s, 30 fps, franja `CROP`).
- `jugada2.py`: roles en el snap (azul = umbral de color del torso), línea de scrimmage, QB.
- `seg10.py`: seguimiento de las 10 plazas con emparejamiento húngaro y suavizado.
- `cobertura.py`: medidas de la defensa. `rutas3.py`: rutas por plantillas.
- `analisis.py`: resumen y diagramas. `ver_seg.py`: comprobar el seguimiento sobre el vídeo.

## Seguimiento automático con etiquetas (prueba del 14 dic 2026)

Idea de Luis: en el snap están todos colocados y casi quietos, así que ahí se decide quién es C, QB, X, Y, Z
(como en el playbook) y los cinco defensas. Entorno aparte con la tarjeta gráfica (3,5 GB, fuera de OneDrive):
`C:/Users/luism/venvs/scouting-gpu`. Desde la carpeta del partido:

1. `<venv>/Scripts/python.exe ../../detectar_gpu.py <video> <tags...>` -> `detg_<tag>.json` (12 s por jugada; con el procesador, 130)
2. `... ../../seguir_auto.py <tag> <ancho del vídeo>` -> `res3a_<tag>.json` (necesita `res2_<tag>.json` para dirección y línea)
3. `... ../../ver_auto.py <video> <tag> 0 1 1.8 2.6 3.4 4.4` -> `auto_<tag>.jpg`, para repasarlo

Resultado en 5 jugadas de Towers-Atlantics: en las cinco salen bien los 5 atacantes y los 5 defensas del snap.
Contra la 59:35 corregida a mano, 94 % del tiempo a menos de 2 yd (ataque 100 %; fallan D1 y D4 al final).
En las otras cuatro solo hay repaso a ojo de 6 fotogramas por jugada: unas 11 etiquetas mal o dudosas de 240,
casi todas tras la recepción, con el montón de gente (58:15: se cambian C y Z, y D1 y D4, desde el +3).

- El equipo se decide por colocación, no por color: el blanco a la sombra da tanto azul como un defensa.
- Los avisos de velocidad no bastan: saltan con jugadores que están bien y se callan algún fallo. Hay que mirar la hoja.
- Solo probado en este vídeo (cámara fija). En otro partido hay que repetir antes la homografía.

## Cámara que gira y hace zoom (14 dic 2026, Norteños-Ravens)

Vale si está en trípode (no se desplaza). `camara_movil.py` alinea cada fotograma con uno de referencia usando el
fondo; idea de nfl-3d-replay (MIT). Los conos de la banda (0, 5, 10, 25, 40, 45 y 50 yd) dan la calibración: se marca
una vez y sale `H_ref.npy` (error en los conos, hasta 0,6 yd). Luego `detectar_movil.py` (35 s por jugada),
`movil_a_auto.py` y `seguir_auto.py <tag> 1920 --movil`.

- Fiable: posiciones en el snap (el center sale siempre a 12 yd de la banda). Al fondo del campo la yarda exacta puede
  fallar unas 3 yd, aunque las distancias entre jugadores cercanos se mantienen.
- **No fiable: rutas y quién es quién después del snap.** Encuentra a los 5 atacantes en 15 de 20, pero casi todas
  las jugadas tienen saltos imposibles: cámara baja, jugadores que se tapan. Si el cámara cierra el plano, se pierde.
- El destino del pase, el resultado y el defensor superado se sacan a ojo con la tira de fotogramas; ahí se leen dorsales.
- Los segundos de `lista.txt` no son el snap exacto: hasta 4,6 s de diferencia. Ajustarlo mirando la tira.

### Cámara móvil sin marcar nada (Mariners F, 18 dic 2026)
Mosaico de los snaps → calibración en el mosaico → `detectar_movil.py` (reusa `R_snaps.json`) → `dir_los.py` →
`seguir_auto.py --movil` → `formaciones.py`. Pasos y por qué, en `.claude/skills/scouting-partido/SKILL.md` (paso 3).
