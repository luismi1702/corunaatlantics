---
name: scouting-partido
description: Scouting completo de un rival desde un vídeo de partido (flag 5v5): snaps, quién ataca, lectura jugada a jugada, seguimiento de jugadores y formaciones medidas, página de capturas con clips, plan en diapositivas (PDF) e informe. Usar cuando Luis pida revisar, analizar o hacer el informe/scouting de un partido o de un rival (p. ej. «vamos con el partido de X», «hazme el informe de Ravens», un enlace de YouTube de un partido de la Liga Norte).
---

# Scouting de un partido, de principio a fin

Se hace TODO, en este orden, sin preguntarle a Luis si quiere cada paso. Él no marca snaps ni nada:
lo único que se le consulta al final son las jugadas dudosas. Responderle en castellano.

Todo vive en `scouting/` (ver `scouting/LEEME.md`). Los datos del partido van en
`scouting/partidos/<local>-<visitante>/` (fuera de git: el repo es público).
Entorno con la tarjeta gráfica para YOLO: `C:/Users/luism/venvs/scouting-gpu/Scripts/python.exe` (`$PY`).
Los procesos largos, en segundo plano; nada de `sleep` para esperar.

## 0. Vídeo
- Buscar el partido (canales de la liga / de los clubes; ver la memoria «Vídeos de rivales»).
- Descargar con yt-dlp a `partido.mp4` (1080p) y `full720.mp4` (1280x720, sin audio) para el seguimiento.
- Mirar 4-6 fotogramas: colores de cada equipo, si hay marcador, si la cámara es fija o gira/hace zoom.

## 1. Snaps y quién ataca
1. `python ../../mov_cam.py partido.mp4` → `mov.npy`, `mov_cam.npy`.
2. Candidatos: `snaps_rel3.py` y `python ../../snaps_suelto.py mov.npy > cand_s.txt` (unir los dos).
3. `python ../../tira3.py partido.mp4 <lista> hojas2` y mirar las hojas: quitar lo que no es snap y decidir
   quién ataca con el fotograma del snap + marcador + continuidad de la serie (la posesión solo cambia tras
   TD + conversión, intercepción, 4.º down fallado o descanso). Lo dudoso a `dudas.txt`, nunca a ciegas.
4. `lista.txt`: `[["7_28.8", 448.8, "ata"], ...]`; "ata" = ataca el rival que estudiamos.

## 2. Lectura jugada a jugada
- `python ../../tira6.py partido.mp4 lista.txt det6` (6 fotogramas, -0,3 a +4,6 s; 2 jugadas por hoja).
- Mirar TODAS las hojas y escribir `detalle.txt`: `m:ss.s ATA|DEF | formación/QB | lado y profundidad del pase | resultado`.
  Izquierda/derecha vistas por el que ataca. Lo que no se ve: «?». Dorsales solo si se leen.

## 3. Seguimiento de jugadores y formaciones medidas (siempre)
- Cámara fija: calibrar con los conos (`conos.py`, `H.npy`), `detectar_gpu.py`, `seguir_auto.py` (LEEME, «Seguimiento automático»).
- Cámara que gira/hace zoom (receta de Mariners F, 18 dic; ver `partidos/madbulls-marinersf/chk/`):
  1. Mosaico: alinear los snaps a uno de referencia (`chk/mosaico.py` → `R_snaps.json` y `mosaico.jpg`). Ahí se ve
     el campo entero con todos sus conos aunque ningún fotograma los muestre todos.
  2. Calibrar en el mosaico (`chk/calib3.py`): conos de una banda a yardas conocidas, las dos esquinas cercanas y
     puntos de la línea de fondo con la otra coordenada libre. Comprobarlo con la vista desde arriba (`top_*.jpg`):
     las líneas del campo salen rectas y con su medida. Guardar `H_ref.npy` / `H_ref_inv.npy`.
  3. `detectar_movil.py full720.mp4 <seg_ref> tag:seg ...`: con `R_snaps.json` en la carpeta no vuelve a alinear
     (si no, se queda sin memoria con 65 jugadas) y salta las que ya tienen `detm_`, así que se puede relanzar.
  4. `python ../../dir_los.py <color del que ataca en "ata"> <segundo del descanso>`: dirección y línea de cada
     jugada sin tocar nada (por mayoría en cada parte), y llama a `movil_a_auto.py`. Luego
     `seguir_auto.py <tag> 1920 --movil` en todas.
  5. `python ../../formaciones.py ata|def` → `formaciones_*.json` (posiciones respecto al center, vistas desde
     detrás del QB) y una hoja para revisarlas. Las del plan son la mediana de las jugadas que se ven bien.
- Fiable: posiciones en el snap (formación, separaciones, profundidad de la defensa). NO fiable: rutas y quién es
  quién después del snap; el balón no se detecta. Las rutas no se dibujan si no se ven (memoria «Jugadas: literal»).
- Con las posiciones del snap se dibujan las formaciones del plan; si algo no encaja, repasar `auto_<tag>.jpg`.

## 4. Clips y capturas
`python ../../clips_capturas.py partido.mp4 lista.txt ../capturas-<rival>` → `clips/<tag>.mp4` y `img/<tag>_a|_b.jpg`.

## 5. Página de capturas (artifact)
- Copiar `partidos/capturas-marinersf/generar.py` (+ `fonts/`, `tridente.png`), cambiar ATA, DEF, DEFENDEMOS y
  ATACAMOS (tarjetas con datos del `detalle.txt` y «Qué hacemos») y los textos de cabecera. Mirar las capturas
  elegidas antes (si la cámara hace zoom, coger otro momento).
- Crear el artifact con `publish_files` solo con los archivos que usa (≤32 MiB por archivo, ≤64 MiB por llamada).
  Al republicar, misma URL.

## 6. Plan en diapositivas (PDF)
- Copiar `partidos/plan-marinersf/generar.py`: «Cómo defenderles» (una hoja por situación + sus páginas «en el
  vídeo») y «Cómo atacarles» (su defensa + nuestras jugadas del playbook con `jugada(form, nombre)`).
- El pase se dibuja punteado con un balón al final, nunca como flecha desde el QB (parece una carrera).
- Mirar las PNG: un título en dos líneas saca el pie. Mandarle el PDF con SendUserFile.

## 7. Informe en texto
`scouting/partidos/informe-<rival>.md`: resumen (su ataque, su defensa, plan) + tablas jugada a jugada desde
`detalle.txt` + lista de dudosas + enlaces a la página y al PDF.

## 8. Entrega a Luis
Enlace de la página, el PDF enviado, 4-6 líneas de cómo juegan, y la lista de jugadas dudosas.
Los clips que marque con «clip» se le mandan sin preguntar. Actualizar `PENDIENTE.md` del partido y la memoria.
