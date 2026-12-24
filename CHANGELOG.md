# Changelog — Coruña Atlantics Web

## [2026-12-23] — Correo a Nocturnia, Día do Deporte na Rúa y fecha del Reel de la camiseta

**Qué se hizo:**
- **Nocturnia** (ocio joven del Concello, 12-30 años): investigado cómo proponer una actividad y correo enviado desde coruna.atlantics@, con el ok de Luis, para una iniciación al flag
- **Día do Deporte na Rúa 2027:** apuntado como importante; falta saber cómo y cuándo se apuntan los clubes
- **Tres avisos programados** en Claude (móvil y correo, 9:00): 11 de enero, 1 de febrero y 1 de marzo
- **Reel de la camiseta:** recomendado publicarlo el domingo 27 de diciembre sobre las 20:30, con el texto 1; Luis no lo ha confirmado

**Archivos modificados:** `CHANGELOG.md`, `docs/nocturnia-y-dia-del-deporte.md` (nuevo), `docs/pendiente.md`

**Pendiente:**
- Llamar a Deportes (981 189 800) por el Día do Deporte y el campo de Elviña
- Si Nocturnia y la UDC no contestan hacia el 11 de enero, reenviar los correos
- Para la propuesta de Nocturnia: quién da la sesión, cuánto cobrar y cuántos cinturones y balones hay
- Ver el Reel de la camiseta con sonido, elegir texto y publicarlo

## [2026-12-22] — Vídeo de la camiseta nueva y correo a la UDC por el campo de Elviña

**Qué se hizo:**
- **Vídeo de la camiseta:** Reel de 16 s hecho entero en local (tormenta, rayo dorado y la camiseta en el agua). Tras las correcciones de Luis: sin Artabro, cierre dentro de la escena y números de las mangas rehechos
- **Post de la camiseta:** cinco textos propuestos, guardados junto al vídeo
- **Campo de la UDC:** investigado cómo usarlo. Es de la universidad, no de la Fundación Deporte Galego, y hay dos caminos: el convenio del Concello con la UDC o uno propio
- **Correo enviado** a Deportes de la UDC desde coruna.atlantics@, con el ok de Luis, para pedir campo y una reunión en enero

**Archivos modificados:** `CHANGELOG.md`, `docs/convenio-udc.md` (nuevo), `docs/pabellones-fdg.md`, `docs/decisiones.md`, `docs/pendiente.md`, `videos/camiseta/` (nuevo), `videos/README.md`, `videos/.gitignore`. En `videos/output/`: `camiseta-local_reel.mp4` y `camiseta-local_texto.txt`

**Pendiente:**
- Elegir el texto y publicar el Reel, después de verlo entero con sonido
- Llamar a Deportes del Concello y seguir la respuesta de la UDC (detalle en `docs/pendiente.md`)

## [2026-12-20] — J3 cancelada por la borrasca Diane y textos del post de ROJO

**Qué se hizo:**
- **Alerta por Diane:** consultados los avisos de AEMET (rojo costero hasta el dom 20 a las 15:59) y la suspensión de la Xunta del sábado; vigilancia cada 30 min, quitada al decidir
- **J3 en casa cancelada por FEFAPA** por la alerta. Avisada la FDG en el hilo del 14 dic de que no vamos a Acea da Má (reserva 5514/2050). Salieron dos correos: el primero, cortado por Gmail, y se enviaron sin que Luis los viera (error mío)
- **Post de ROJO:** pasada la imagen y propuestos 13 textos nuevos (fichaje, Poseidón, huddle…)

**Archivos modificados:** `CHANGELOG.md`, `docs/pendiente.md`, `docs/pabellones-fdg.md`

**Pendiente:**
- Nueva fecha de la J3 (FEFAPA), cambiarla en la app y volver a pedir el campo a la FDG
- Elegir el texto del post de ROJO y publicarlo (sigue faltando confirmar que el local está abierto)

## [2026-12-19] — Scouting de Mariners F entero y en automático

**Qué se hizo:**
- **Mariners F analizado** (Madbulls–Mariners F, 22 feb 2026, Oviedo): 65 jugadas leídas, informe, página de capturas (artifact privado) y plan en PDF de 18 hojas
- **Seguimiento con la cámara en movimiento sin marcar nada:** mosaico de los snaps para ver todos los conos, calibración sobre el mosaico y dos scripts nuevos (`dir_los.py`, dirección y línea de scrimmage; `formaciones.py`, formaciones medidas en el snap)
- **Plan redibujado con lo medido:** las juntas, a 1-2 yd del center (dos a su izquierda y una a su derecha) y la #16 a 4 yd; la defensa espera a 4-7 yd. Los pases, punteados y con balón (antes parecía que corría la QB)
- **Skill `scouting-partido`:** el pipeline completo, con el seguimiento, se hace en cada partido sin preguntar
- `detectar_movil.py` reutiliza las alineaciones guardadas y se puede relanzar (antes se quedaba sin memoria)
- Otras cosas: tacos de plástico en Decathlon Ferrol para recoger, cuidado del balón de cuero y suspensión del deporte federado el sábado 19 por la borrasca Diane

**Archivos modificados:** `CHANGELOG.md`, `docs/decisiones.md`. Fuera de git: `.claude/skills/scouting-partido/SKILL.md`, `scouting/LEEME.md`, `scouting/detectar_movil.py`, `scouting/dir_los.py`, `scouting/formaciones.py`, `scouting/partidos/madbulls-marinersf/`, `capturas-marinersf/`, `plan-marinersf/`, `informe-marinersf.md`

**Pendiente:**
- Que Luis revise el plan de Mariners F y las jugadas dudosas; mirar si la suspensión por Diane se alarga al domingo 20 (J3 en casa)

## [2026-12-17] — Cuentas al día, J3 en casa y Game Week

**Qué se hizo:**
- **Cuentas:** gastos de la jornada y aportación de ROJO apuntados, y un pago duplicado borrado en la app. Caja igual en los dos sitios (detalle en `docs/privado/cuentas.md`)
- **J3:** la FDG concede la exención y el campo sale gratis. Revisado quién paga y monta qué: árbitros de 2 partidos (180 € más dietas y viaje sin confirmar); nosotros marcamos los dos campos y Ravens trae el material del campo 2
- **App:** hora y campo de los 5 partidos de la J3
- **Redes:** Game Week y Game Day de la J3 en azul noche con la cabeza de Poseidón (a color o de fondo), con sus textos
- **Anuncio de Instagram:** el de noviembre trajo 3 personas; se repite igual el 7 de enero

**Archivos modificados:** `CHANGELOG.md`, `docs/pendiente.md`, `docs/pabellones-fdg.md`. Fuera de git: `docs/privado/cuentas.md`, `redes/LEEME.md`, `redes/posts/game-week-20dic/`, `redes/posts/game-day-20dic/`, `redes/plantillas/_editables/game-week-20dic_*.html` y `game-day-20dic_*.html`

**Pendiente:**
- Preguntar a FEFAPA el importe total de árbitros, escribir a Ravens por el material del campo 2 y comprobar en Clupik la hora de Mariners F

## [2026-12-14] — Informe de Black Ravens, campo para la J3 y resultados de la J2

**Qué se hizo:**
- **Ravens analizado entero** (Norteños 40-7, 25 ene 2026): 68 jugadas a ojo, cruzadas con las marcas de Luis y el marcador. Corrige el informe anterior: juegan en zona, no al hombre, y había 6 jugadas mal leídas
- **Página de capturas de Ravens** (artifact privado) y 12 clips enviados
- **Plan contra Ravens en PDF** (31 hojas, formato Phoenix): 8 situaciones, capturas con círculos y 12 jugadas nuestras. Resumen en texto, con tabla por down, en `informe-j3.md`
- **J3 en casa, dom 20 dic:** solicitado el campo de fútbol de Acea da Má (11:00-16:00, 136,25 €) y pedida la exención a la FDG
- **Resultados de la J2** metidos en la app

**Archivos modificados:** `CHANGELOG.md`, `docs/pendiente.md`, `docs/pabellones-fdg.md`. Fuera de git: `scouting/partidos/plan-ravens/`, `capturas-ravens/`, `clips-ravens/`, `informe-j3.md`, `informe-nortenos-ravens.md`

**Pendiente:**
- Que Luis revise las defensas propuestas (sobre todo hojas 1 y 8) y llevar el plan nuevo a la página de capturas
- Respuesta de la FDG: después, apuntar el gasto, la sede y las horas

## [2026-12-13] — Clips para la J2 y Game Day de Gijón

**Qué se hizo:**
- **Clips pasados al móvil:** 14 de Norteños (8 de su ataque y 6 de su defensa, los de la página de capturas) y los 22 de nuestra J1 que Luis marcó con «Quiero el clip» (4 de ataque y 18 de defensa). Los de Norteños quedan en su carpeta, con minuto, down y resultado en el nombre
- **PNG de Game Day de la J2:** plantilla tridente visitante adaptada a dos rivales, con los escudos y las horas de Phoenix (11:00) y Norteños (12:15), y tres textos para el post

**Archivos modificados:** `CHANGELOG.md`, `docs/pendiente.md`. Fuera de git: `scouting/partidos/clips-nortenos/`, `redes/posts/game-day-13dic/`, `redes/plantillas/_editables/game-day-13dic_tridente-visitante.html`, `redes/LEEME.md`

**Pendiente:**
- Después de la J2: meter los dos resultados en la app y sacar el post de resultados

## [2026-12-11] — Norteños analizado como Phoenix y norma para todos los partidos

**Qué se hizo:**
- **Errores de quién ataca en Norteños** (p. ej. la jugada 19 era defensa): se decidía con un solo fotograma. Ahora se miran dos (snap y 1,5-2,5 s después) y se comprueba la serie de downs
- **Norma nueva:** todos los partidos se analizan como el de Phoenix (página de marcado con editor de vídeo en cada jugada, página de capturas y plan en PDF) sin esperar a que lo pida. Escrita en `scouting/LEEME.md`
- **`marcar.py`:** dos tipos de flag (del ataque se repite el down; de la defensa se avanzan yardas) y el editor de vídeo va por defecto, con el nombre del equipo en lo que se descarga
- **Informe de Norteños** a partir de las marcas de Luis (28 jugadas de ataque y 21 de defensa) en `informe-j2.md`: cómo atacan, cómo defienden y la propuesta de plan
- **Página de capturas de Norteños** (artifact privado): 14 tarjetas con el snap, 2,5 s después y el clip, más «El plan» con las 10 jugadas del playbook
- **Plan contra Norteños en PDF** (26 hojas, mismo formato que el de Phoenix): 6 situaciones de cómo defenderles y 5 hojas de cómo atacarles, con sus hojas «en el vídeo»

**Archivos modificados:** `CHANGELOG.md`, `docs/decisiones.md`. Fuera de git: `scouting/marcar.py`, `scouting/editor_en_pagina.html`, `scouting/LEEME.md`, `scouting/partidos/informe-j2.md`, `scouting/partidos/capturas-nortenos/`, `scouting/partidos/plan-nortenos/`

**Pendiente:**
- Que Luis revise el plan de Norteños (lo que hacemos y las jugadas son propuesta)
- Si quiere las capturas dibujadas como en Phoenix: abrirle la pizarra y rehacer el PDF

## [2026-12-10] — Revisión de la J1 contra Towers y clips de Phoenix ordenados

**Qué se hizo:**
- **Página «Atlantics–Towers: qué mejorar»** (artifact privado): botón «Quiero el clip»; quitadas las falsas jugadas; la dudosa del 21:51 pasa a defensa
- **Snaps antes del 22:21 revisados a ojo con zoom**, porque ahí el vídeo está montado con dos cámaras y la detección automática falla. Son 12 reales, todos los clips van como los de Phoenix (1 s antes del snap, 8 s) y quedan 33 de ataque y 34 de defensa
- **Clips de Phoenix:** se le habían pasado los 25 del informe en vez de los 29 que marcó. Se rehízo con los suyos (13 de ataque y 16 de defensa), numerados en el orden del informe y con los que no salen en él al final, en OneDrive y en el móvil
- Regla de idioma (siempre en castellano) en el CLAUDE.md global

**Archivos modificados:** `CHANGELOG.md`. Fuera de git: `scouting/partidos/atlantics-j1/` (index.tpl.html, lista.txt, clips/, snaps/), OneDrive `VIDEOS IPAD - Phoenix/`

**Pendiente:**
- Leer las marcas de Luis en la J1 (db «j1») y sacar qué mejorar
- Análisis de Norteños

## [2026-12-09] — Reel del entreno y plan de partido contra Oviedo Phoenix

**Qué se hizo:**
- **Reel del entreno del 9 dic:** se usó la portada especial de Training Day. Hubo seis textos para el post. Luis lo subió
- **Phoenix:** se analizaron las marcas de Luis en los 76 vídeos (35 de ataque y 41 de defensa) con los downs recalculados. Se extrajeron sus 29 clips con estrella y las conclusiones van en `informe-j2.md`
- **Página privada de capturas:** formaciones de Phoenix en el snap y 2,5 s después, con clip y notas
- **Plan para el equipo** (`scouting/partidos/plan-phoenix/`): 13 hojas A4 en PNG para WhatsApp y en PDF para imprimir
  - 8 hojas de cómo defenderles, situación a situación, con la defensa que dictó Luis (siempre en zona, CBs cerrando el medio en 1.º y 2.º down)
  - 5 hojas de cómo atacarles: su defensa base y las 13 jugadas del playbook que eligió Luis
- **Vocabulario de defensa** fijado para las hojas: CS/CW, SS/SW (sustituyen a J/S) y R; «cerrados» = cerrando el medio

**Archivos modificados:** `CHANGELOG.md`. Fuera de git: `scouting/partidos/informe-j2.md`, `scouting/partidos/plan-phoenix/` (generar.py, png/, plan-phoenix.pdf), `scouting/partidos/capturas-phoenix/`, `scouting/partidos/clips-phoenix/`, `redes/posts/reel-training-day-9dic/`, `redes/LEEME.md`

**Pendiente:**
- Norteños (J2, 12:15): preparar hojas como las de Phoenix el 11 dic
- Phoenix: Luis revisa las hojas de ataque (si «su lado izquierdo» es la izquierda de nuestro ataque) y las dudas de las situaciones 2 y 5; practicar zone to man contra bunch
- Grabar el domingo Mariners M–Norteños y Phoenix–Mariners M

## [2026-12-05] — Un jugador nuevo inscrito, licencias pagadas, caja cuadrada y J4 corregida

**Qué se hizo:**
- **Jugador nuevo inscrito en Clupik** (licencia FEFA Nacional Flag Senior, foto recortada) y pagos de tres jugadores apuntados
- **Autorizaciones FEFAPA** de dos jugadores firmadas con su ok; `firmar_fefapa.py` ahora elige jugador por argumento
- **Tres licencias pagadas** a la FEFA y a FEFAPA; justificantes guardados y enviados a las dos federaciones con las autorizaciones
- **Caja cuadrada con el extracto del banco**, igual en la app y en cuentas.md
- **J4 MadBulls corregida en la app:** sábado 16 ene por la mañana en el Díaz Vega (La Corredoria), como se pactó el 24 nov; el resto de fechas revisadas y bien
- Quitado el recordatorio de Nerion (Luis ya les escribió)

**Archivos modificados:** `CHANGELOG.md`, `docs/inscribir-licencias-fefa.md`, `docs/pendiente.md`. Fuera de git: `docs/privado/cuentas.md`, `docs/privado/facturas/`, `fefapa/`

**Pendiente:**
- Cobrar las cuotas que faltan; esperar la validación de las tres licencias y la hora de la J4

## [2026-12-04] — Licencia con pasaporte, Atlantics Wrapped y horario de la J2

**Qué se hizo:**
- **Pasaporte en FEFAPA:** el reglamento admite el pasaporte en la revisión del partido (art. 27) y remite a la FEFA para los extranjeros (art. 6); en Clupik, el formulario de perfil [FEFA] Extranjero acepta pasaporte y pide permiso de residencia
- **Primer jugador inscrito con el formulario Extranjero** en Clupik (licencia FEFA Nacional Flag Senior)
- **Atlantics Wrapped:** carrusel de 8 slides para Instagram con datos de entrenos inventados a propósito, RAIMAN 66 como el más fiel, recortado con rembg, y el top de «¡Flag!», «¡Lado fuerte derecha!», «¡Trips!» y «¡En dos, en dos!»
- **J2 (13 dic, Gijón):** horario metido en la app (11:00 contra Phoenix en el campo 2, 12:15 contra Norteños en el campo 1) y en `liga-norte-sedes.md`
- **Correo del club ordenado:** J2 y acreditaciones a FEFAPA, Campo 5 a Instalaciones (martes 22-24 desde el 12 ene), Esclavas a Colegios/Por cerrar, Cirque du Soleil a Patrocinadores
- **Respondidos** Colegio Esclavas (con el dossier; colegios siguen en pausa) y Cirque du Soleil (promoción para socios de OVO)
- **Pedido de Nerion:** el 4 dic llegaron los guantes Vapor Jet 9.0, una cinta D3 negra y la camiseta UA negra; solo falta el Playcoach del club

**Archivos modificados:** `CHANGELOG.md`, `docs/inscribir-licencias-fefa.md`, `docs/liga-norte-sedes.md`, `docs/pendiente.md`. Fuera de git: `docs/privado/cuentas.md`, `fefapa/`, `docs/privado/colegios/respuestas.md`, `redes/LEEME.md`, `redes/posts/wrapped/`, `redes/plantillas/_editables/` (generar_wrapped.py, wrapped_0*.html, foto-partido-raiman-66.jpg, jugador-raiman-66.png)

**Pendiente:**
- Pagar la licencia del jugador nuevo y mandar sus autorizaciones a FEFAPA
- Publicar el Wrapped (sin publicar) y esperar la respuesta de Cirque du Soleil
- Escribir a Nerion por el Playcoach (lo hace Luis el 5 dic)

## [2026-12-03] — Fotos de partido para redes y Training Day de la piña

**Qué se hizo:**
- **Fotos de partido** (7, de la Liga Norte) revisadas: valen la piña de PARDO 5, la piña de RAIMAN y LUISMI, el 5 de pie y la carrera; descartadas las otras tres (rivales, vallas de anunciantes, jugador pequeño)
- **Pruebas con foto** en `redes/plantillas/pruebafoto/`: Game Day con cada piña (azul noche y Riverwalk teal), MVP con el 5 recortado con rembg y portada de Reel con la carrera. Rival, fecha y campo de relleno
- **Borradas por baja calidad** las fotos de entreno muralla, recepción y atardecer, con sus plantillas y su sitio en el catálogo
- **Training Day del 3 dic:** la piña de PARDO en semitono teal, en local, con tres opciones de texto en `redes/posts/training-day-pina/`

**Archivos modificados:** `CHANGELOG.md`. Fuera de git: `redes/LEEME.md`, `redes/plantillas/CATALOGO.png`, `redes/plantillas/_editables/` (catalogo.py, pruebafoto_*.html, training-day_foto-pina-local.html, foto-partido-*.jpg, jugador-pardo-pie.png, foto-training-pina.png), `redes/plantillas/pruebafoto/`, `redes/posts/training-day-pina/`

**Pendiente:**
- Luis elige cuáles de las pruebas con foto se quedan y en qué colores; pasarlas a sus carpetas definitivas.
- Para el próximo Game Day, usar la piña de RAIMAN y LUISMI con los datos reales del partido y el escudo del rival.
- No queda ninguna foto de entreno sin usar: hacen falta fotos nuevas de un entreno.

## [2026-12-02] — Correo del club y alta de un jugador en la FEFA

**Qué se hizo:**
- **Correo del club** revisado (sin tocar nada): el Concello da el Campo 5 los martes de 22 a 24 h desde el 12 ene (no dice qué instalación; preguntar en Deportes, 981 189 800, solicitud 93450), una propuesta de colaboración de Cirque du Soleil OVO sin contestar, las normas de acreditación de FEFAPA y los vídeos de la J1 de Towers
- **Jugador nuevo inscrito en Clupik** (licencia FEFA Nacional Flag Senior, en revisión): son 11 en la plantilla de la Liga Norte
- **Autorizaciones FEFAPA firmadas** con el ok del jugador y `fefapa/firmar_fefapa.py` (nuevo, fuera de git), con la firma en Segoe Script Bold, porque Mr Dafoe ya no está

**Archivos modificados:** `docs/inscribir-licencias-fefa.md`, `docs/pendiente.md`, `CHANGELOG.md`. Fuera de git: `fefapa/`

**Pendiente:**
- Luis paga los 140 € (125 FEFA + 15 FEFAPA).
- Con el justificante, sin volver a preguntar: apuntarlo en cuentas.md y en la app, contestar a la FEFA en «Pago de licencias Flag Senior» y mandar a secretaria@fefapa.es el justificante con las dos autorizaciones.
- Comunicar el campo de la J3 antes del 4 dic.
- Falta la documentación de un jugador en la app.

## [2026-11-26] — Subvención FO103A, correo del club y posts

**Qué se hizo:**
- **Correo del club:** aceptado jugar el sábado por la mañana (Madbulls, 16 ene); el resto de correos, etiquetados y archivados (bandeja vacía)
- **Subvención de la Diputación:** la Diputación descartó la FO103C/B y se va a por la **FO103A**. Bases leídas al detalle (solo valen gastos de 2027, se cobra en un único pago al justificar, mínimo el 50 %) y plan en 5 pasos en `docs/subvenciones-diputacion-2027.md`
- **Borradores FO103A** en `docs/privado/fo103a/`: presupuesto de 5.000 € (se piden 4.000 €, mínimo a gastar 2.500 €), memoria en gallego «Flag para todos 2027» con huecos y hoja de alta de socio (dos por A4, en PDF)
- **Redes:** Training Day y portada de Reel reutilizados; post nuevo de **Thanksgiving** (estilo del de Halloween, frase «al que recoge los conos, el doble») con su texto; pasado a Luis con el caption el mismo 26 nov para publicarlo

**Archivos modificados:** `docs/subvenciones-diputacion-2027.md`, `docs/pendiente.md`, `CLAUDE.md` (línea de subvenciones), `CHANGELOG.md`; fuera de git, `docs/privado/fo103a/` (presupuesto.md, memoria.md, alta-socio.html/.pdf), `redes/posts/fechas/thanksgiving.png/.txt`, `redes/plantillas/_editables/fecha_thanksgiving.html`, `redes/posts/training-day-qb2/`, `redes/posts/reel-training-day-receptor/`, `redes/LEEME.md`

**Pendiente:** recoger altas firmadas con 5 € hasta 25-30 socios; probar SUBTEL con el certificado de Luis; decidir el concello de fuera, nº de socios y socias y colaboraciones para rellenar la memoria; acuerdo de junta y certificado del secretario; presentar antes del 15 dic (plazo 18 dic); pedir precio del seguro para no federados; publicar hoy (26 nov) el post de Thanksgiving y marcarlo como publicado en `redes/LEEME.md`

## [2026-11-23] — Scouting: Towers con tres partidos y cómo juegan Norteños, Ravens y MadBulls

**Qué se hizo:**
- **Quién ataca** revisado a ojo snap a snap en el fotograma del snap (ataca quien tiene al center y al QB juntos) en Towers–Atlantics (54 jugadas; las propuestas de ayer fallaban en varios drives) y en el nuevo **Towers–Oviedo Phoenix** (81 snaps, 76 jugadas). Marcas corregidas en la página «Drives por partido»
- **Calibración corregida:** la de Pumas (y la de Oviedo, derivada de ella) fallaba 15 yd en el fondo del campo. Ahora sale de los conos de cada vídeo sobre un fondo sin jugadores (mediana de fotogramas), con menos de 0,15 yd de error; Pumas y Oviedo rehechos
- **`informe.py`** (nuevo): tendencias por equipo (formación, rutas, hombre/zona). El ataque solo cuenta jugadas con los cinco atacantes vistos. `cobertura.py` acepta los nombres de los equipos y `jugada2.py` tiene `COLOR=naranja` para rivales de naranja (y quita a los árbitros)
- **Informe de Towers** (3 partidos): zona en 57 de 73 jugadas a ~7,5 yd, 2x1 en 21 de 25 jugadas completas y rutas en vertical o hacia dentro (74-81 %)
- **`mov_cam.py`** (nuevo): detecta snaps en vídeos grabados a mano descontando el movimiento de la cámara (11 de 12 bien). La semifinal Towers–Norteños 2026 no se puede revisar (lejos, a contraluz y con el banquillo delante)
- **Norteños, Ravens y MadBulls vistos a ojo** en dos retransmisiones de los MadBulls (ene 2026): Norteños juega al hombre con rusher (#10/#41) y su QB de local es el #15; Ravens al hombre con margen, QB #7; MadBulls con rusher #47. Norteños va de azul marino en casa y de blanco fuera (primero lo dije al revés y lo corrigió él)
- Revisados el correo del club (FEFAPA dio las gracias por las autorizaciones) y el envío de las equipaciones (CTT ya no encuentra el número; Alibaba pide volver a iniciar sesión)

**Archivos modificados:** `scouting/informe.py` y `scouting/mov_cam.py` (nuevos), `scouting/cobertura.py`, `scouting/jugada2.py`, `scouting/LEEME.md`, `docs/pendiente.md`, `docs/decisiones.md`, `CHANGELOG.md`; fuera de git, `scouting/partidos/` (towers-oviedo, nortenos-ravens-2026, madbulls-nortenos-2026, informe-towers.md, informe-nortenos-ravens.md)

**Pendiente:** confirmar las posesiones de Towers–Oviedo en 2:02 y 13:09; entrar en Alibaba para leer a David sobre las equipaciones; mirar el ataque de MadBulls para la J4; grabar con cámara fija y en alto los partidos de los rivales en la J2

## [2026-11-22] — Scouting de partidos desde vídeo (Towers–Atlantics y Towers–Pumas)

**Qué se hizo:**
- **Sistema de scouting desde vídeo** en `scouting/`: campo calibrado con los conos (25 × 70 yd), barrido de snaps por movimiento (partido entero en ~2 min), seguimiento de los 10 jugadores con YOLO y análisis por jugada. Paso a paso y tabla de fiabilidad en `scouting/LEEME.md`
- **Towers–Atlantics:** 54 jugadas analizadas desde el min 22 (antes la cámara se movía). Colores: Towers azul, Atlantics blanco
- **Towers–Pumas:** 64 jugadas analizadas; quién ataca decidido a mano en 51
- **Zona u hombre:** las medidas que las separan salen del Towers–Pumas (Pumas al hombre, Towers en zona). Acierta el 80 % allí y 8 de 10 etiquetas del entrenador en el de los Atlantics
- **Páginas en claude.ai:** calibración de 12 jugadas (rutas, cobertura y receptor marcados por el entrenador) y «Drives por partido» para marcar qué equipo ataca, ya con propuestas cargadas
- **Lo que no funciona todavía:** decidir solo qué equipo ataca (cuatro reglas probadas), quién atrapa y el nombre exacto de la ruta (11 de 29; la familia, 20 de 29)

**Archivos modificados:** `scouting/` (nuevo), `.gitignore` (datos de partidos y pesos de YOLO fuera del repo), `CLAUDE.md` (línea de scouting/)

**Pendiente:** revisar las marcas de la página de drives (sobre todo Towers–Atlantics), aplicarlas y sacar el informe de tendencias por equipo


## [2026-11-21] — Wristband sin carátula, J1 de la Liga Norte y clasificación FEFAPA en la app

**Qué se hizo:**
- **Wristband** sin la carátula de ataque/defensa: las tres ventanas llevan jugadas. Solo la de ataque (8,8 × 6,8 cm) enviada en PDF desde el correo del club al personal
- **Post del resultado** Towers 40 – 6 Atlantics (J1, Cambre), versión tipográfica visitante con tres textos
- **Resultados de la J1** subidos a la app a partir de las stories de asturiasfootball
- **Reglas de clasificación y playoffs** de FEFAPA resumidas en `docs/liga-norte-reglas.md` (porcentaje de victorias, sin empates, incomparecencia 2-0, desempate del art. 34; formato de playoffs aún sin concretar)
- **App:** la clasificación se calcula con las reglas de FEFAPA (`app/js/clasificacion.js`) en la consola, la app del jugador y la demo; campo "No se presentó" en el partido, no deja guardar empates y ya no pide puntos por victoria/empate. Migración `34_fefapa.sql` ejecutada en Supabase (columna `no_presentado` y borrada la vista `clasificacion`); publicado (commit 3e54f5c) y comprobado en la web
- **Cuota en la app** puesta a 260 € en la temporada; estaba a 170
- **Balón y bucal:** FEFAPA (arts. 13 y 25) y la IFAF 2023 (regla 1): cuero o Wilson Revo, nada sobre rayas; el bucal, si se lleva, de color visible y no blanco (los transparentes no valen)

**Archivos modificados:** `app/js/clasificacion.js` (nuevo), `app/js/db.js`, `app/js/db-demo.js`, `app/js/vistas/competiciones.js`, `app/js/vistas/jug-equipo.js`, `app/sw.js`, `app/db/34_fefapa.sql` (nuevo), `app/db/00_instalar.sql`, `app/db/generar_instalador.py`, `playbook/wristband.py`, `playbook/wristband_grande.py`, `playbook/wristband*.pdf/html`, `docs/liga-norte-reglas.md` (nuevo), `docs/pendiente.md`, `docs/decisiones.md`, `CLAUDE.md`, `CHANGELOG.md`; fuera de git, `docs/privado/cuentas.md` y `redes/posts/resultado-21nov/`.

**Pendiente:** publicar el post del resultado y apuntarlo en `redes/LEEME.md`; confirmar una exención de cuota; preguntar a FEFAPA por las rayas del balón si hace falta.

## [2026-11-20] — Autorizaciones a FEFAPA, Game Day de Cambre y pedido de Nerion

**Qué se hizo:**
- **Autorizaciones FEFAPA** (protección de datos y uso de imagen) firmadas con el nombre de cada jugador (todos dieron el ok) en fuente manuscrita y enviadas a secretaria@fefapa.es: 9 jugadores + Luis
- **Cartel de Game Day** del sáb 21 nov (Towers vs Atlantics, 14:30, Campo Dani Mallo): versión visitante con la cabeza de Poseidón difuminada de fondo, Towers primero por ser local. Texto A elegido
- **Pedido de Nerion** llegado incompleto: faltan la camiseta UA y el Playcoach (club) y una cinta D3 y los guantes Vapor Jet 9.0
- **Post de agradecimiento a Nerion** con la foto del material en el césped y el estilo de los Training Day; texto B elegido. Descartados el montaje de la caja sobre un campo dibujado y sobre césped generado
- **Balón de cuero:** el reglamento de flag de FEFAPA (art. 13) obliga a cuero o Wilson Revo en senior, así que en el partido va el GD1
- **App:** a un jugador nuevo le salió "No hay conexión con el servidor" al pedir el código. El auth de Supabase dio dos 555 lentos y luego respondió bien siempre; fallo puntual, pendiente de que lo reintente

**Archivos modificados:** `docs/pendiente.md`, `CHANGELOG.md`; fuera de git, `fefapa/`, `redes/LEEME.md`, `redes/posts/game-day-21nov/`, `redes/posts/gracias-nerion/`, `redes/plantillas/_editables/game-day-21nov_tridente-visitante.html`, `gracias-nerion_campo.html`, `cabeza-grande.png` y `foto-nerion-material.png`.

**Pendiente:** respuesta de FEFAPA; reclamar a Nerion lo que falta; publicar el Game Day y el post de Nerion y apuntarlo en `redes/LEEME.md` (la foto del material parece retocada con IA: nota mal escrita y una caja de sleeves de más); confirmar que el jugador nuevo ya pudo registrarse.

## [2026-11-19] — Training Day de los flags en local con textos nuevos

**Qué se hizo:**
- **Training Day de los flags** pasado en la versión local (azul noche), sin generar nada; la visitante ya se había pasado
- Tres textos nuevos, menos repetitivos (reto, pregunta y dato), añadidos a `redes/posts/training-day-flags/texto.txt`
- Sacado sin pedirlo el Training Day de los conos (los 4 colores); se queda en `redes/posts/training-day-conos/` con tres textos
- `redes/LEEME.md`: flag y flags constan como pasados el 11 nov; conos, como preparado; sin usar quedan muralla y recepción

**Archivos modificados:** `CHANGELOG.md`; fuera de git, `redes/LEEME.md`, `redes/posts/training-day-flags/texto.txt`, `redes/posts/training-day-conos/` (nuevo) y `redes/plantillas/training-day/foto-conos-*.png`.

**Pendiente:** apuntar en `redes/LEEME.md` el día en que se publique el de los flags en local.

## [2026-11-19] — Campos al Concello por Solicitude xeral y retraso de las equipaciones

**Qué se hizo:**
- **Dos solicitudes generales en la sede del Concello** (por indicación de Alex, técnico de Deportes), firmadas con Autofirma: entrenos semanales (campo o medio campo de fútbol gratis; pabellón como último recurso), reg. n.º 93450; y un campo completo 4 h el sáb 19 o dom 20 dic para la J3 en casa, reg. n.º 93452. En los motivos va que la convocatoria IDM 2026-27 se pidió en plazo y aún no hay resolución
- Justificantes guardados en `docs/privado/`; cómo se tramita y el seguimiento, en `docs/usos-idm-concello.md`
- **Equipaciones:** David decía que llegaban el 20 nov. El paquete está en España desde el 19 nov, pero en CTT Express (008280004101970074223) sigue "Pendiente de recepción": se calcula que llegarán el lun 23 o el mar 24. Avisado por Alibaba de que el sábado es el primer partido y recordado que prometió la entrega antes del 18 nov

**Archivos modificados:** `CHANGELOG.md`, `docs/usos-idm-concello.md`, `docs/pendiente.md`; fuera de git, los dos justificantes en `docs/privado/`.

**Pendiente:** respuesta de David (dijo que lo miraría por la mañana, hora de China); plan B de camisetas para el sáb 21 en Cambre; respuesta del Concello (si no llega hacia el 1 dic, llamar al 981 189 800; el campo de la J3 hay que comunicarlo a la federación antes del 4 dic).

## [2026-11-19] — Factura de una licencia

**Qué se hizo:**
- **Factura FEFA n.º 2026-1000274** (19 nov, 125 €, "Licencia federativa Flag Senior"): licencia pagada el 16 nov. Sin cambio de dinero
- PDF guardado en `docs/privado/facturas/`, apuntada en `cuentas.md` y etiquetada Competiciones/FEFA y archivada en Gmail (bandeja vacía)
- Regla nueva: todas las facturas de la FEFA se procesan así sin preguntar. Para bajar el PDF desde Chrome hay que usar el botón Descargar del visor del adjunto (las descargas por JS no llegan a disco)

**Archivos modificados:** `CHANGELOG.md`; fuera de git, `docs/privado/cuentas.md` y `docs/privado/facturas/`.

**Pendiente:** cobrar lo que falta de una cuota; validación de la licencia en Clupik.

## [2026-11-18] — Factura de la licencia de club, post de la Liga Norte y póster retro

**Qué se hizo:**
- **Papeleras de Gmail revisadas** (club, personal, La Mina y cuartaydato): no faltaba nada. La papelera del club (1.341 correos de la limpieza del 23 oct) se vacía sola hacia el 22 nov
- **Factura de la licencia de club FEFA** (n.º 2026-1000267, 300 €, "Licencia Club Tackle 2026/27"): estaba archivada sin etiqueta. PDF guardado en `docs/privado/facturas/`, apuntada en `cuentas.md` (sin cambio de dinero) y etiquetada FEFA en Gmail
- **Post de la Liga Norte** (`redes/posts/liga-norte/`): escudo de Poseidón, logo de FEFAPA (de fefapa.es) y los 8 rivales, cada uno sobre el color de su club (Bisons rojo y Mariners verde según Wikipedia; el resto, sacado de su escudo). Ravens pasa a llamarse Black Ravens. Texto del post y hora recomendada (hoy o jueves, 19:30-21:00)
- **Póster retro** (`redes/plantillas/poster/retro.png`): "Atlantics" gigante en cursiva crema con sombra negra, fondo Riverwalk con grano, semitono y grada desenfocada. Al pie, Coruña, el tridente y WeAreAtlantics. `generar_poster.py` recorta al jugador con rembg y lo pone delante de las letras

**Archivos modificados:** `CHANGELOG.md`; fuera de git, `docs/privado/cuentas.md`, `docs/privado/facturas/FEFA-2026-1000267-licencia-club.pdf`, `redes/LEEME.md`, `redes/posts/liga-norte/`, `redes/plantillas/poster/` y, en `redes/plantillas/_editables/`, `liga-norte_especial.html`, `ln/`, `poster_retro.html` y `generar_poster.py`.

**Pendiente:** publicar el post de la Liga Norte (las cuentas de Instagram de FEFAPA y de los equipos, por mirar); confirmar los colores de Norteños, MadBulls, Phoenix y Pumas; primer póster con la foto de un jugador nuestro.

## [2026-11-16] — Correo del club, licencia de un jugador nuevo y subvenciones de la Diputación

**Qué se hizo:**
- **Correo:** revisado y ordenado (etiquetas de colegios, factura de la FEFA en FEFA, bandeja vacía). Guardada la factura de las 9 licencias (1.125 €)
- **J1:** el partido contra Towers es el sábado 21 a las 14:30 en el Dani Mallo; corregido en la app (estaba el domingo, sin hora)
- **Jugador nuevo:** PDF de FEFAPA rellenos e inscrito en Clupik (FEFA Nacional Flag Senior). Licencia pagada (125 €), apuntada en `cuentas.md` y en la app, y justificante enviado a la FEFA
- **Subvenciones de la Diputación 2027:** leídas las bases de FO103A/B/C, FO104 y D. La única realista es la FO103C (sin presupuesto mínimo); consulta enviada a deportes@dacoruna.gal sobre si la Liga Norte cuenta como nacional
- **Estatutos y registro:** bajados del Drive y revisados (adaptados a la Ley 3/2012). La junta se cambió en 2021 (notificación de Notifica.gal); para confirmar, certificado PR946A

**Archivos modificados:** `docs/subvenciones-diputacion-2027.md` (nuevo), `docs/pendiente.md`, `docs/inscribir-licencias-fefa.md`, `CHANGELOG.md`, `docs/decisiones.md`; fuera de git, `docs/privado/cuentas.md`, `docs/privado/facturas/`, `docs/privado/club/`, `fefapa/`.

**Pendiente:** respuesta de la Diputación; socios (Luis); certificado del REDEGA y cuenta del club; validación de la licencia nueva.

## [2026-11-15] — Plantillas para los uniformes de College Football 27

**Qué se hizo:**
- **Team Builder:** se intentó crear un uniforme nuevo, pero EA solo deja 5 (Home y Away fijos más 3 alternativos borrables) y ya están todos ocupados. Él decidió no borrar ninguno, así que no se ha tocado nada en el juego
- Propuesta escrita de un alternativo "Riverwalk" (casco mate, números en los hombros, rayas de manga, nameplate) basada en las opciones reales del editor
- **Plantillas para las Custom Layers:** 23 PNG sin fondo y recortados, generados con `equipacion/cfb27/generar.py`: "ATLANTICS" y "MARYLAND STATE" para el pecho (rectos y en arco), tiras para la nuca, tridente y monograma AC para la manga, letras MS, banderas de EE. UU. y Galicia, sello de la escuela y parche de capitán. Hoja de muestra en `equipacion/cfb27/hoja.png`

**Archivos modificados:** `equipacion/cfb27/` (nuevo: `generar.py`, `png/`, `hoja.png`), `CLAUDE.md`, `CHANGELOG.md`.

**Pendiente:** elegir qué alternativo se sustituye (si alguno) para montar el uniforme nuevo y subir las plantillas como Custom Layers.

## [2026-11-15] — Colegios aplazados y playbook publicado

**Qué se hizo:**
- **Colegios:** aplazadas hasta nuevo aviso todas las sesiones de flag. Avisados por correo, cada uno en su hilo, los 16 centros que habían respondido; sin rebotes. Calendario de coles republicado como aplazado
- **Playbook en la app:** Wheel y Drag no salían porque el commit del 13 nov no se había subido. Subido; la app ya las tiene
- **Caja:** apuntados los gastos del 14 nov en la app y en `cuentas.md`, con la misma cifra en los dos sitios
- Portada de Reel de Training Day de las vallas, en azul, preparada en `redes/`
- **College Football 27 (Team Builder de EA):** el logo principal de Atlantics salía pequeño en el juego porque la imagen tenía dos tercios de margen transparente. Subido el escudo recortado en 1024×1024 y guardado (sin Submit). Uniformes sin tocar; propuestas para hacerlos más realistas dadas en el chat

**Archivos modificados:** `docs/pendiente.md`, `CHANGELOG.md`, `videos/halloween/` (scripts); fuera de git, `docs/privado/cuentas.md`, `docs/privado/colegios/`, `redes/`.

**Pendiente:** avisar a Cidade Vella por WhatsApp; decidir si se hace Submit del equipo en el Team Builder y qué cambios de uniforme se aplican.

## [2026-11-13] — Wheel y Drag en el playbook, un jugador nuevo y FEFAPA pagada

**Qué se hizo:**
- **Playbook:** añadidas Wheel y Drag; todas las jugadas pasan a dibujarse en su formación Derecha (la izquierda se juega en espejo). Regenerados el A4, la wristband, la playsheet, la versión del móvil (artifact republicado) y `app/js/playbook-datos.js`
- **Jugador nuevo:** pago apuntado en la app y en `cuentas.md`; falta su documentación
- **FEFA:** pidió los datos de facturación del club y se le contestó desde coruna.atlantics@
- **FEFAPA:** pagadas desde la Revolut del club las 10 licencias de la Liga Norte (150 €). El justificante y la lista se enviaron a secretaria@fefapa.es, avisando de que una está pendiente de la aprobación de la FEFA
- **Caja:** la misma cifra en la app y en `cuentas.md`
- Los pylons se compraron en Net World Sports: 8 FORZA por 99,28 €, en preventa, y llegan después del 17 nov

**Archivos modificados:** `playbook/` (generar.py, wristband.py y los HTML/PDF), `app/js/playbook-datos.js`, `docs/pendiente.md`, `CHANGELOG.md`; fuera de git, `docs/privado/cuentas.md`.

**Pendiente:** documentación del jugador nuevo; después, pagar su licencia FEFA (125 €) y cobrar lo que falta de su cuota.

## [2026-11-09] — Carrusel del Madrid Game y Cidade Vella a la semana siguiente

**Qué se hizo:**
- **Redes, carrusel del NFL Madrid Game** (3 slides con estilo Atlantics: Madrid Game, NFL House y Bernabéu) en `redes/posts/madrid-game/`, con su texto. Sin publicar
- Gente borrada de las fotos con YOLO + LaMa y retoques con OpenCV (`mejorar.py`). Las slides se rehacen con `generar.py`
- **Cidade Vella:** cancelado el mar 10 y el jue 12 por motivos personales de uno de los que iban. Propuesto el mar 17 y el jue 19, a las mismas horas. Luis avisó a Marcos por WhatsApp
- Calendario de coles republicado: el 17 y el 19 van como "Propuesta", y lo de Cidade Vella está en Por cerrar

**Archivos modificados:** `CHANGELOG.md`. Fuera de git: `redes/posts/madrid-game/` (generar.py, mejorar.py, fotos/, 01-03.png, texto.txt), `redes/LEEME.md`, `docs/privado/colegios/` (calendario-confirmados.html, respuestas.md, envios.csv).

**Pendiente:** respuesta de Marcos sobre el 17 y el 19; en la slide 03 todavía salen personas (borrarlas necesita su permiso para ejecutar el modelo); IES Pastoriza ya no puede ir el mar 17 ni el jue 19.

## [2026-11-06] — Gmail al día, escudo para FEFAPA y primer partido de liga

**Qué se hizo:**
- **Gmail del club:** Montegrande (nuevo, pide información por teléfono) movido a Colegios/Por cerrar y el aviso de Clupik a Competiciones/FEFAPA. Bandeja vacía
- **Primer partido de la Liga Norte:** sáb 21 nov contra CFA Cambre Towers en el Campo Dani Mallo (hora sin poner)
- **Escudo:** el escudo del club es el de Poseidón (`avatar sin fondo v2.png`); enviado como documento PNG por WhatsApp a Aaron (FEFAPA), que lo pidió para redes
- Revisados los 4 borradores de colegios aparcados (Mosteirón, Sada y sus Contornos, Cruz do Sar, Carral): se dejan sin enviar
- Pasado el playbook en PDF

**Archivos modificados:** `CHANGELOG.md`, `docs/pendiente.md`, `docs/privado/colegios/respuestas.md` (fuera de git).

**Pendiente:** avisar a David de que el primer partido es el 21 nov y revisar su chat de Alibaba (pide iniciar sesión); llamar a Montegrande.

## [2026-11-05] — Cuentas, Gmail de colegios en subetiquetas y calendario de coles fijado

**Qué se hizo:**
- **Dinero:** pagos y gastos apuntados. Caja igual en la app y en `cuentas.md`
- **Gmail del club:** la etiqueta Colegios se divide en Confirmados, Por cerrar, Más adelante y Sin respuesta; ningún hilo queda sin subetiqueta. Someso sale de Spam
- **José Cornide** (Avda. Sardiñeira) confirma la semana del 18 de enero; falta saber qué día es la hora de 3º y 4º de 9:50
- **Calendario de coles:** página privada fijada en claude.ai con solo los colegios confirmados, el próximo día resaltado y lo que queda por cerrar
- **Redes:** pasados los dos PNG de Training Day con sus textos. Nueva regla: con cada PNG va también el texto del post
- **Entreno:** propuesta una sesión de 90 minutos para hoy y pasado el plan T1-T8 en PDF

**Archivos modificados:** `docs/pendiente.md`, `CHANGELOG.md`; fuera de git, `docs/privado/cuentas.md`, `docs/privado/colegios/respuestas.md` y `docs/privado/colegios/calendario-confirmados.html`.

**Pendiente:** apuntar en `redes/LEEME.md` qué Training Day se publicó; mandar el reparto a María Barbeito; contestar al IES Pastoriza; confirmar el 4º de Murguía; preguntar a José Cornide el día de las 9:50.

## [2026-11-04] — Licencias FEFA pagadas, filtro de subvenciones y colegios nuevos

**Qué se hizo:**
- **FEFA:** él pagó 9 licencias Flag Senior (9 × 125 = 1.125 €) a la cuenta que confirmó administracion@fefa.es. Le enviamos el justificante desde coruna.atlantics@. Aún no han contestado. Los 135 € de FEFAPA, más adelante
- **Dinero:** pagos apuntados. Caja igual en la app y en `cuentas.md`
- **Gmail del club:** filtro nuevo para que las alertas de la BDNS vayan a Subvenciones sin pasar por Recibidos. Ya ha funcionado con la de hoy, que no traía nada para el club. Correos de colegios etiquetados y bandeja vacía
- **Colegios:** confirmados Cidade Vella (10 y 12 nov), Curros (24 y 25 nov), Murguía (26 y 27 nov), Vila de Rutis (30 nov, 1 y 3 dic) y María Barbeito (semana del 14 dic, falta mandarle el reparto)
- **IES Pastoriza (Arteixo)** escribe por su cuenta: quieren flag con 2º de ESO, 5 grupos, en pista exterior

**Archivos modificados:** `docs/pendiente.md`, `CHANGELOG.md`; fuera de git, `docs/privado/cuentas.md` y `docs/privado/colegios/respuestas.md`.

**Pendiente:** contestar a María Barbeito y al IES Pastoriza (mañana); pagar FEFAPA (135 €); llamar a Novo Mesoiro; insistir al Liceo La Paz; certificado de delitos sexuales antes del 10 nov.

## [2026-11-02] — Calendario definitivo de la liga, correo a la FEFA y colegios

**Qué se hizo:**
- **Liga Norte:** llegó el calendario definitivo de FEFAPA. Las fechas no cambian; Mariners F–Ravens y Mariners M–Ravens pasan de la sede 2 a la nuestra, así que en casa (19-20 dic) hay 5 partidos y hacen falta dos campos. Corregido en la app (Supabase) y apuntado en `pendiente.md` con nuestros 9 partidos
- En la J1 (Towers, 21-22 nov) nos toca llevar el material del campo 2 y un asistente con licencia
- **FEFA:** encontrado el IBAN que dio el secretario general en julio; guardado en `docs/privado/cuentas.md`.
- Enviado a administracion@fefa.es (desde coruna.atlantics@, sin rebote) un correo con tres preguntas antes de pagar: si es por transferencia a esa cuenta o por Clupik, el concepto y si se pueden pagar 8 ahora y la novena después, y si son 125 € por jugador
- **Colegios:** Cidade Vella confirma el 10 y el 12 de noviembre; los demás, sin respuesta nueva. Apuntado en `respuestas.md` y `envios.csv`
- **Gmail del club:** bandeja vacía; la alerta de subvenciones del 31 oct (Comité Olímpico, no sirve) etiquetada en Subvenciones
- Revisada la oferta de Revolut Premium (2 meses gratis): descartada, no aporta nada al club y se renueva sola
- **Secretaría Xeral para o Deporte:** no ha llegado el certificado del REDEGA; teléfono a llamar: 881 996 342

**Archivos modificados:** `docs/pendiente.md`, `CHANGELOG.md`; fuera de git, `docs/privado/cuentas.md`, `docs/privado/colegios/respuestas.md`, `docs/privado/colegios/envios.csv`.

**Pendiente:** esperar la respuesta de la FEFA y pagar las 8 licencias; llamar a la Secretaría (REDEGA y cambio de domicilio) y a Novo Mesoiro; preguntar a la FEFA por el seguro de responsabilidad civil y la certificación federativa; reservar dos campos para el 19-20 dic.

## [2026-11-01] — Monograma AC y teal oficial nuevo

**Qué se hizo:**
- **Monograma AC** al estilo de los "NY" y "LA" de béisbol, tras varias rondas: varsity entrelazado en Graduate a una tinta, la A subida y por detrás de la C, y solo el pie de la A delante. Versiones teal y blanca en `monograma/definitivo/`, con formas cerradas para bordar o serigrafiar, en SVG y en PNG sin fondo. Las pruebas de color están en `monograma/svg/` y `monograma/png/`
- Maqueta del monograma en una gorra, en 4 combinaciones de color, solo como artifact: https://claude.ai/artifact/8CAcPauEQUxcsnmfymBoyr. Hoja del monograma: https://claude.ai/artifact/C84MJcbfpw172HxvtRpWFS
- **Teal oficial nuevo: Riverwalk Teal #038391** (RGB 3,131,145, CMYK 85,33,38,4), para todo lo que se haga a partir de ahora. Es el mismo tono que el #006E82 de las camisetas pero algo más claro; juntos se nota la diferencia. La web sigue con el #4ECDC4

**Archivos modificados:** `CLAUDE.md`, `CHANGELOG.md`, `monograma/` (nuevo: `generar.py`, `definitivo.py`, `fuentes/`, `definitivo/`, `svg/`, `png/`, `hoja.html`).

**Pendiente:** el monograma sigue en el teal antiguo #006E82; pasarlo al #038391 si él lo quiere. Comparar la camiseta de prueba con algo impreso en #038391.

## [2026-10-30] — Respuestas enviadas a los colegios, Gmail ordenado y caja cuadrada

**Qué se hizo:**
- **Colegios:** fechas retrasadas una semana, un colegio por día y primero A Coruña y alrededor. Enviadas las respuestas a 9 centros (la primera sesión es el 10 nov en Cidade Vella) y después las de Curros y Murguía con sus horas. Vila de Rutis ya ha confirmado. Carral descartado por distancia; Sada y Bergondo, para más adelante
- PNG del calendario en `docs/privado/colegios/calendario-colegios.png`
- **Gmail del club:** bandeja vacía. Se crearon las etiquetas Subvenciones, Instalaciones y Jugadores. Las alertas de subvenciones que llegaron no servían
- **Dinero:** pagos de varios jugadores apuntados. Caja igual en el banco, la app y `cuentas.md`
- **Vídeo de Halloween** con el logo sonriendo: se hizo pero él lo dejó (`videos/halloween/`, sin subir a git). Se usa el post de imagen ya hecho

**Archivos modificados:** `docs/pendiente.md`, `CHANGELOG.md`; fuera de git, `docs/privado/colegios/respuestas.md`, `docs/privado/cuentas.md`, `docs/privado/colegios/calendario-colegios.png`, `videos/halloween/`.

**Pendiente:** llamar a Novo Mesoiro (Martín); esperar la respuesta de Murguía sobre el grupo de 4º; tener el certificado de delitos sexuales y una segunda persona por sesión antes del 10 nov; reenviar las licencias a FEFA; publicar el post de Halloween el 31.

## [2026-10-29] — Respuestas de los colegios y calendario hasta enero

**Qué se hizo:**
- Revisados los correos de los colegios en coruna.atlantics@: ya son **13 centros interesados**. Desde el 23 se sumaron Manuel Murguía, Vila de Rutis, Vicente Otero (Carral), O Mosteirón (Sada), Liceo La Paz, CIFP Someso (llegó a Spam), María Barbeito y una profesora que no dice de qué centro es
- Calendario de noviembre a enero, contando con que él tiene todas las mañanas libres: dos centros por semana, unas 90 sesiones en unas 30 mañanas. Sada y sus Contornos queda para el 3.er trimestre
- **13 borradores de respuesta** en el Gmail del club, desde coruna.atlantics@ y con fechas y horas concretas. No se ha enviado ninguno. Al de Someso no se respondió desde Spam (Gmail avisa de un enlace): es un correo nuevo a la dirección de vicedirección
- Registro de cada centro (contacto, grupos, horarios y el de EF de Carral sacado de su PDF) en `docs/privado/colegios/respuestas.md`
- Calendario escolar 2026-27 (borrador): 7 dic Día do Ensino, 8 festivo, Navidad del 22 dic al 7 ene

**Archivos modificados:** `docs/pendiente.md`, `CHANGELOG.md`; fuera de git, `docs/privado/colegios/respuestas.md`.

**Pendiente:** revisar y enviar los 13 borradores (Cidade Vella y Murguía primero, porque van para la semana del 3 de noviembre); sacar el certificado de delitos sexuales antes del martes 3; buscar quién va cada mañana; contar los cinturones para los grupos de 30 del Liceo.

## [2026-10-28] — Reel, Halloween y alertas de subvenciones gratis

**Qué se hizo:**
- **Reel de Training Day:** se eligió la portada genérica en local (la anterior fue en visitante) y se escribieron tres textos nuevos (directa, corta y para captar). Todo en `redes/posts/reel-training-day-local/`, fuera de git
- **Halloween:** el post ya estaba hecho en `redes/posts/fechas/` (imagen y texto); sin publicar, para el 31/10
- **BOE Alerta** (4,99 €/mes) descartado: lo mismo sale gratis con las alertas oficiales de InfoSubvenciones, donde se registran por ley todas las convocatorias públicas
- Dos alertas creadas con coruna.atlantics@ (el registro con contraseña lo hizo él): n.º 298649 para Galicia (activada) y n.º 298650 para las del Estado en toda España. Las dos buscan "deporte/deportivo" en el título, para entidades sin actividad económica y solo subvenciones de dinero

**Archivos modificados:** `docs/decisiones.md`, `docs/pendiente.md`, `CHANGELOG.md`; fuera de git, `redes/posts/reel-training-day-local/`.

**Pendiente:** activar la alerta 298650 con el enlace del correo; publicar Halloween el 31/10 y el Reel.

## [2026-10-27] — Drive y Aspa en el playbook, bolsa de material y BuildMyJersey

**Qué se hizo:**
- **Playbook:** dos jugadas nuevas, copiadas de imágenes que pasó él. **Drive** (Spread): X Post, Y In a 7 yd, Z cruce corto por debajo del In y el center Out corto a la derecha. Va después de "In", que se queda. **Aspa** (Bunch): Y y Z se cruzan en profundo hacia las esquinas, X Out a 5 yd y el center Stick. Spread pasa a 7 jugadas y Bunch a 4; las dos páginas caben
- Regenerados `playbook.html`, el PDF, la versión del móvil (republicada en su artifact) y `app/js/playbook-datos.js`. Service worker a v87
- **Bolsa de material** (Under Armour de 101 L): separadores de polipropileno alveolar sin tapa, con sitio para los 8 pylons. Medidas, piezas y precios en `docs/bolsa-material.md`
- **BuildMyJersey** apuntado en `docs/proveedores-equipacion.md`: unos 45 USD por camiseta bordada desde 10 unidades, sin pantalón. Sirve para camisetas sueltas, no para la equipación
- Revisada una web de anuncio (Gridiron Coach Elite): 14 USD de entrada y luego 27 USD a la semana. Descartada
- **NFL:** los Dolphins contestaron. Nos pasan con su Country Manager en España, que puede abrirnos la puerta de NFL España (aún sin compromiso). Se le respondió a todos desde coruna.atlantics@, ofreciendo acoger un clinic y sin pedir llamada. En Gmail hay una etiqueta nueva, **NFL**, con este hilo y la confirmación del formulario de NFL FLAG; los dos están archivados

**Archivos modificados:** `playbook/generar.py`, `playbook/playbook.html`, `playbook/playbook.pdf`, `playbook/playbook-movil.html`, `app/js/playbook-datos.js`, `app/sw.js`, `docs/bolsa-material.md`, `docs/proveedores-equipacion.md`, `docs/nfl-flag-espana.md`, `docs/pendiente.md`, `docs/privado/contactos-nfl.md` (fuera de git), `CHANGELOG.md`.

**Pendiente:** medir la bolsa por dentro y probar la cremallera con los pylons antes de cortar el suelo falso; medir los conos altos; esperar la respuesta del Country Manager de los Dolphins.

## [2026-10-26] — Defensa del playbook en la app

**Qué se hizo:**
- **Equipo → Playbook** tiene ahora un selector Ataque / Defensa. La defensa va en tres pestañas: Alineaciones (con las posiciones CS, CW, J, S, R), Zona (Rocco, Jonas, Simon, Ramone, Salomé) y Hombre (Bunch, Joachim, Valhalla). Cada cobertura lleva su número de call, el dibujo con las zonas, qué hace cada uno y su punto débil con la solución
- `playbook/generar.py` exporta también el capítulo 6 a `app/js/playbook-datos.js` (mismos dibujos que el PDF; el PDF no cambia)
- Service worker a v86 para que los móviles cojan la versión nueva

**Archivos modificados:** `playbook/generar.py`, `app/js/playbook-datos.js`, `app/js/vistas/jug-playbook.js`, `app/css/app.css`, `app/sw.js`, `app/README.md`, `docs/pendiente.md`, `docs/decisiones.md`, `CHANGELOG.md`.

**Pendiente:** verlo en el móvil con la app instalada (cerrarla y abrirla si sigue saliendo solo el ataque).

## [2026-10-25] — Post de Game Day y música en Instagram

**Qué se hizo:**
- **Cartel de Game Day con escudos rivales borrado** (no gustó): fuera `redes/plantillas/game-day/rivales-local.png` y su editable. Los logos de Towers, Black Ravens y Canteiros se quedan en `_editables/`
- **Post de Game Day del 25 oct** (16:00, campo 11 de Caballeros): cartel teal oscuro (tridente y tipográfica) y tres textos en `redes/posts/game-day-25oct/`
- **Instagram sin música comercial:** la cuenta era de empresa, que solo tiene música libre de derechos. Se le explicó cómo pasarla a cuenta de creador (se puede volver a empresa cuando quiera)

**Archivos modificados:** `CHANGELOG.md`; fuera de git: `redes/plantillas/` y `redes/posts/game-day-25oct/`.

**Pendiente:** confirmar que con cuenta de creador sale la canción de Kanye; añadir las @ de los rivales al post si las pasa.

## [2026-10-25] — Extra de un jugador, norma del dinero y skills probadas

**Qué se hizo:**
- **Cuentas:** corregido el reparto del segundo pago de Artabro en `cuentas.md` y en la app. Saldo igual en los dos sitios
- **Norma nueva:** todo cambio de dinero se hace a la vez en `cuentas.md` y en la tesorería de la app (desde Chrome con `db.js`), sin dejárselo a él
- **Skill replica** instalada (11 skills en `~/.claude/skills/`). Probada con reseñas de apps de clubes (Spond, TeamSnap…); no salió nada útil y se borró lo generado
- Descartados el repo REA (no es una skill) y el scouting de rivales con IA
- Enviados el playbook y las dos wristbands en PDF

**Archivos modificados:** `docs/privado/cuentas.md` (fuera de git), `CHANGELOG.md`.

**Pendiente:** cobrar los extras que faltan; ROJO; devoluciones de Nerion; licencias FEFAPA (135) y FEFA (1.125) antes del 15 nov.

## [2026-10-24] — Cuentas al día, bolsa y pylons comprados, pruebas de David

**Qué se hizo:**
- **Cuentas:** la bolsa de material (Under Armour 101 L, 35,99 €) y los pylons apuntados como gasto en la app. Caja igual que la app
- **Pylons:** 8 FORZA en Net World Sports, 99,28 € con SAVE15; estaban agotados, así que es una reserva y llegan después del 17 nov
- **Correo del club** ordenado con etiquetas y limpio; los filtros automáticos los crea él
- **David:** mandó fotos de las pruebas de impresión, aprobadas; entra en producción el lunes 26 oct y desde ahí no se puede cambiar nada
- Consejos para meter el recorte de las jugadas en el wristband (recortar más pequeño, guía de tarjeta, plastificar)

**Archivos modificados:** `docs/pendiente.md`, `docs/proveedores-equipacion.md`, `docs/privado/cuentas.md` (fuera de git), `CHANGELOG.md`.

**Pendiente:** cobrar los 90 € de extra que faltan; marcador de downs; contestar a los colegios la semana del 26 oct; reclamar a David si el 12 nov no ha enviado.

## [2026-10-23] — Pedido de equipaciones pagado

**Qué se hizo:**
- **Pedido de David revisado:** lo había puesto en 1.103 USD y 60 días (contó 26 conjuntos de cada color). Tras reclamarlo lo dejó en **557 USD** (546 de los 26 conjuntos + 11 de una camiseta local extra), DDP, sin gastos de envío
- Pide que se siga su tabla de tallas (la del 17/10). Promete recibirlo **antes del 18 nov**; en el pedido, envío garantizado el 19 nov
- **Pagado** con Apple Pay: 557 USD ≈ 516 € con la comisión de tarjeta
- **Web:** Nerion Athletics añadido a patrocinadores (`web/patrocinador-nerion.png`, logo blanco recortado); con un número impar de patrocinadores, el último ya no se estira a todo el ancho
- **Reglamento de competiciones de Flag de FEFAPA** repasado entero: lo que hace falta (8 pylons, marcador de downs y del resultado, grabación, plazos) en `docs/pendiente.md`

**Archivos modificados:** `index.html`, `web/patrocinador-nerion.png`, `docs/proveedores-equipacion.md`, `docs/pendiente.md`, `CHANGELOG.md`.

**Pendiente:** seguir el envío; reclamar si el 10 nov no ha salido; `drop view tallas_pedido`; commit.

## [2026-10-22] — Game Day, NFL FLAG, pedido a Nerion y camiseta extra a David

**Qué se hizo:**
- **Cartel de Game Day** del domingo 25 oct (Black Ravens, Towers, Canteiros y Krakens; 16:00, campo 11 Caballeros): `redes/plantillas/_editables/game-day_rivales-local.html` → `redes/plantillas/game-day/rivales-local.png`
- **Post de Training Day** con la foto de flags sin usar y tres textos, en `redes/posts/training-day-flags/`
- **NFL FLAG en España (sin la FEFA):** correo a international@dolphins.com y formulario de nueva liga de nflflag.com enviado, con la Cidade Deportiva da Torre como campo (la provincia no tiene España: se envió vacía). Todo en `docs/nfl-flag-espana.md`
- **Pedido a Nerion:** factura NA2026035 revisada (456,99 €, 12 % de descuento bien aplicado) y repartida entre el club y dos jugadores en `docs/privado/cuentas.md`. La hoja de pedidos suma mal el total de tienda (se deja una camiseta y los guantes)
- **David (Alibaba):** enviados la dirección de envío, el teléfono y una camiseta local extra

**Archivos modificados:** `docs/nfl-flag-espana.md` (nuevo), `docs/pendiente.md`, `CHANGELOG.md`; fuera de git: `docs/privado/cuentas.md` y `redes/`.

**Pendiente:** pagar a Nerion y cobrar a los dos jugadores su parte; confirmación de David; respuestas de NFL y LinkedIn a Rafa De Los Santos; commit.

## [2026-10-22] — Flag en los colegios: lista de centros, dossier y correos

**Qué se hizo:**
- **Plan** de sesiones de flag en Educación Física (50 min, dos personas del club, material propio), requisitos (certificado negativo de delitos sexuales, seguro RC, fotos) y orden de contacto, en `docs/colegios/plan.md`
- **83 centros de A Coruña** de los datos abiertos de la Xunta, con teléfono, correo y web, en `docs/colegios/centros-coruna.csv`; se escriben primero 67: 19 institutos y CIFP, 21 concertados y 27 CEIP
- **Correos de deporte:** se rastrearon las webs de los centros. Solo el CEIP Curros Enríquez publica a sus dos profesores de EF; 9 concertados tienen correo propio; el resto va al oficial de la Xunta con "A la atención del Departamento de EF"
- **Dossier para centros** (3 páginas, 2 MB) con la imagen del club: `redes/dossier/dossier-colegios.html` → `docs/colegios/Dossier-Colegios-Coruna-Atlantics.pdf`
- **Correos** en cuatro versiones (institutos, FP, concertados, primaria), personalizados por centro, en `docs/colegios/correos.md`; destinatarios en `docs/privado/colegios/envios.csv` (fuera de git)

**Archivos modificados:** `docs/colegios/` (plan, CSV, dossier, correos), `docs/privado/colegios/`, `redes/dossier/dossier-colegios.html` y sus imágenes ligeras, `docs/pendiente.md`, `CHANGELOG.md`.

**Enviado el 22/10 por la tarde:** 115 correos (67 de A Coruña + Obradoiro, Anxela y 46 de los concellos de alrededor, lista en `docs/colegios/centros-alrededor.csv`) desde coruna.atlantics@gmail.com con Chrome. Antes se quitaron del dossier la hoja para familias y el bloque "Y después", y de los correos el trimestre. El remitente predeterminado de Gmail era atlantics@corunaatlantics.com y fallaba (SMTP caducado: rebotaba todo, también la inscripción en la Liga Norte del 17/10); ahora es coruna.atlantics@gmail.com.

**Pendiente:** certificado negativo antes de la primera sesión; apuntar respuestas; commit.

## [2026-10-22] — Licencias FEFA en Clupik, convocatoria de usos del Concello y cuentas fuera del repo

**Qué se hizo:**
- **9 jugadores inscritos en Clupik** (Liga Norte de FEFAPA) con la licencia FEFA Nacional Flag Senior. Datos del DNI, más el email y el móvil de la app; quedan en revisión de la federación. Guía y trucos del formulario en `docs/inscribir-licencias-fefa.md`, con el manual de Clupik en PDF
- **App:** corregidos el nombre y la fecha de nacimiento de un jugador según su DNI
- **Convocatoria de usos de las IDM:** contacto del Servicio Municipal de Deportes (981 189 800), plazos de la 2026-27 y trámite de uso puntual, en `docs/usos-idm-concello.md`
- **Privacidad:** el repo es público y la web sirve `docs/`, así que las cuentas con nombres e importes pasan de `pendiente.md` a `docs/privado/cuentas.md` (fuera de git). También quedan fuera de git `entrenos/` y `redes/`, como dice CLAUDE.md

**Pendiente:** que la FEFA valide las licencias y saber cómo se pagan; quitar el aviso "Pendiente de pago: Equipo" de Clupik antes de enviar el equipo a revisión; subir la defensa del playbook cuando se decida.

## [2026-10-21] — Countdown, propuesta de sedes de la Liga Norte, cuentas al día y pedido a Nerion

**Qué se hizo:**
- **Jugada Countdown** (Trips derecha, 5432) añadida al playbook: A4, móvil (artifact republicado), app, wristbands y playsheet regenerados
- **Propuesta de sedes de la Liga Norte** (optimización con scipy milp): sin tocar partidos, local/visitante ni jornadas, la B mantiene el tamaño de cada jornada y baja de 12.188 a 8.828 km (−28 %) y de 33 a 25 viajes sin que ningún equipo empeore. Detalle en `docs/liga-norte-sedes.md` y los dos PNG
- **Cuentas cuadradas con el extracto del banco** (detalle en `docs/privado/cuentas.md`, fuera de git). Primera jornada en principio el domingo 22 nov
- **Pedido a Nerion:** bolsa Wilson de 60 € (SKU WSBLWFB) en `ORDERS ATLANTICS.xlsx`; balón recomendado KS1 GD1 (talla oficial, 109,90 €). Su hoja aplica bien el 12 % (176,53 €), pero el total retailer omite la camiseta y falta el balón

**Archivos modificados:** `playbook/generar.py`, `wristband_grande.py`, HTML y PDF del playbook, `app/js/playbook-datos.js`, `docs/pendiente.md`, `docs/liga-norte-sedes.md` y `docs/liga-norte-propuesta-1.png` / `-2.png` (nuevos), `CHANGELOG.md`. Fuera del repo: `Downloads/ORDERS ATLANTICS.xlsx`.

**Pendiente:** saber qué significa el asterisco de las sedes y mandar la propuesta a la liga; pedir a Nerion que añada el balón y confirmar que 176,53 € es con IVA; color del Vapor Grip y talla del Playcoach; cobrar 8 × 90 € y los 500 € de ROJO; licencias FEFA y FEFAPA antes del 15 nov; confirmar pedido y bocetos de David; mirar en el reglamento la talla de balón de la liga mixta; sede de la primera jornada.

## [2026-10-20] — Cuentas de la temporada, pedido a David, acuerdo con Nerion y wristband grande

**Qué se hizo:**
- **Cuentas rehechas:** gastos fijos ≈ 2.591 € (≈ 2.898 € con árbitros y 26 conjuntos), con las licencias FEFA con seguro (9 × 125) que faltaban. Ingresos ≈ 3.888 €: cuotas, patrocinios y 90 € más por jugador. Margen ≈ 990 €; los 90 € se cobran igual y lo que sobre ayuda a quien no pueda pagar. Decisión registrada (commit `bc1b93d`, sin push)
- **Pantalón sin líneas a los lados** (norma de la liga): negro y blanco lisos con el tridente en oro delante, pernera izquierda. Simulación en castellano y en inglés con `equipacion/generar_pantalon.py`
- **Pedido mandado a David** por Alibaba (21:01) con el PDF: 13 local + 13 visitante, los 10 de la plantilla (leídos de la vista `tallas_pedido`, ya ejecutada) y 3 de reserva sin nombre (1 M, 13 L, 85 XL). Se le pide confirmar 546 USD, bocetos, plazo y pago
- **Acuerdo con Nerion:** el documento que mandaron es idéntico al del 15. Mensaje para Javier con lo que no se acepta: 5.a (imagen de los jugadores y "período razonable" tras terminar) y 2.d (buscarles compradores). Versiones reescritas en `docs/nerion/`, fuera de git
- **Wristband grande** para la muñequera de ventana de 17 × 12 cm (`playbook/wristband_grande.py`): carátula, ataque entero y defensa entera; la de 9 × 7 no se toca
- De paso: gastos en texto para el chat del grupo y el glosario de false start enviado

**Archivos modificados:** `docs/decisiones.md`, `docs/pendiente.md`, `docs/proveedores-equipacion.md`, `.gitignore`, `CHANGELOG.md`, `playbook/wristband_grande.py`, `wristband-grande.html` y `.pdf` (nuevos). Fuera de git: `equipacion/generar_pantalon.py`, `pantalon-sin-lineas.pdf`, `shorts-no-side-lines.pdf` y sus PNG, `docs/nerion/`.

**Pendiente:** revisar los bocetos nuevos de David, aprobarlos y pagar 546 USD el mismo día (llegada ≈ 11-18 nov); fecha del primer partido (creen que a finales de noviembre) al calendario; mandar a Javier el mensaje de 5.a y 2.d; cobrar los 90 €, ROJO y Artabro; medir la ventana de la muñequera grande cuando llegue; `drop view tallas_pedido` tras el pedido.

## [2026-10-19] — Wristband a la medida de la muñequera y defensa subida

**Qué se hizo:**
- **Wristband más pequeña:** la ventana real mide 90 × 70 mm por dentro, así que las tarjetas pasan de 128 × 68 a 88 × 68 mm (1 mm de holgura por lado). La medida sale de `VENTANA` en `wristband.py`
- Jugadas repartidas en menos columnas para que no queden diminutas: Spread 2 × 3, ventana 3 de ataque 3 × 4, zona de defensa 2 columnas; carátula con cabeza y título algo más pequeños
- PDF de la wristband regenerado
- **Commit y push** (`c662b09`) del playbook con el capítulo 6 de defensa, CHANGELOG, CLAUDE.md y decisiones. `docs/pendiente.md` se queda fuera a propósito (nombres e importes de jugadores; repo público)

**Archivos modificados:** `playbook/wristband.py`, `wristband.html`, `wristband.pdf`, `CHANGELOG.md`.

**Pendiente:** imprimir una wristband de prueba al 100 % y comprobar que la ventana 3 se lee en la muñeca; decidir qué hacer con las 5 PNG borradas de la raíz, `docs/correo-fefapa.md` y `playbook$f.pdf`, que siguen sin subir.

## [2026-10-18] — Playbook: nombres, jugadas nuevas, app, wristband, playsheet y defensa

**Qué se hizo:**
- **Jugadas de ataque con nombre propio** por su ruta clave (Fly Out, Mesh, Flood…) y **5 nuevas** dibujadas a partir de imágenes: Slant Go, Dagger, Doble Pase, Read Option y Mesh, todas desde nuestras formaciones. El capítulo 5 empieza cada formación en página nueva con su cabecera
- **Playbook en la app** (Equipo → Playbook), solo ataque, generado desde `playbook/generar.py` y disponible sin cobertura. Publicado
- **Wristband** para la Cutters Triple, ajustada después a la ventana medida (9 × 7 cm, tarjetas de 88 × 68 mm, jugadas en 2-3 columnas): carátula con la cabeza de Poseidón, jugadas numeradas por formación (11-16 Spread … 51 Trips Stacked). Ataque publicado
- **Playsheet** A4 vertical: jugadas por formación y un primer reparto por situaciones (borrador para el staff). Ataque publicado
- **Capítulo 6, Defensa:** sistema de los Ducs (5 alineaciones, 8 coberturas) con las aclaraciones de su autora; coberturas numeradas del 1 al 8 y cara de defensa en la wristband y la playsheet. Subido el 19 oct

**Archivos modificados:** `playbook/generar.py`, `wristband.py`, `playsheet.py` y sus HTML/PDF, `app/js/vistas/jug-playbook.js`, `jug-equipo.js`, `app/js/playbook-datos.js`, `app/css/app.css`, `app/sw.js`, `app/README.md`, `.gitignore`, `docs/decisiones.md`, `docs/pendiente.md`.

**Pendiente:** revisar el reparto de la playsheet de ataque; imprimir una wristband de prueba y comprobar que se lee; confirmar con la autora la profundidad del S en hombre a hombre.

## [2026-10-17] — Guía de tallas, pagos de la liga y licencias FEFA

**Qué se hizo:**
- **Guía de tallas para el grupo** (`redes/posts/guia-tallas/`): primero completa (camiseta, pantalón, instrucciones), luego reducida a una tabla vertical solo de camiseta, XS a 5XL, axila a axila y largo, a petición. Conversiones de la tabla de David revisadas de nuevo y bien. A David no se le pregunta nada más
- **Liga Norte (FEFAPA):** pagadas la inscripción (400 €) y la fianza (100 €) desde la cuenta personal; tesorería avisada desde la cuenta del club. La inscripción del equipo va por **Clupik**, no por LEVERADE como dice la convocatoria
- **Licencias:** leídas enteras la convocatoria y las tarifas de FEFA 26-27. Aparte de los 15 € de FEFAPA, cada jugador necesita la licencia de FEFA con seguro: **Flag Senior 125 €** (85 + 40). Staff 85 €, parte de accidentes 30 €. Licencia de club sin territorial 300 €, ya pagada
- **Cuentas del equipo** con 9 jugadores y el patrocinio: faltan ≈ 573 €. Se propone pedir 80 € más por jugador y se redacta el mensaje para el grupo
- **Cobros en la cuenta personal** apuntados en `docs/pendiente.md` para pasarlos luego al club

**Archivos modificados:** `docs/pendiente.md`, `redes/posts/guia-tallas/guia-tallas.html` y `.png` (fuera de git).

**Pendiente:** inscribir al club y al equipo en Clupik con los justificantes (18 oct, 23:59); cobrar los 80 € y pagar 9 licencias FEFA + FEFAPA antes del 15 nov; pagar a David; ejecutar `33_tallas_pedido.sql`. `docs/pendiente.md` lleva ahora nombres e importes de jugadores: no subirlo así al repo público.

## [2026-10-17] — Quién viene a cada cosa

**Qué se hizo:**
- **Pantalla del evento:** bloque "Quién viene" con cuántos van, dudan, no van y no han respondido, y los nombres de cada grupo. En la lista, debajo de cada nombre, lo que contestó. Solo cuentan los llamados a esa sesión (en un entreno de defensa no suma el "voy" de un QB)
- **Calendario:** en los próximos eventos, "N van" y "N no" a la derecha
- **Lo que contesta el jugador sale marcado**, en Hoy y en Agenda, que comparten la misma respuesta. La agenda dice encima de los botones "Has dicho que vas" o "Sin responder", y si no se guarda vuelve a como estaba
- **Arreglo de fondo en `html```:** un sí/no dentro de un atributo (`aria-pressed="${a === b}"`) se borraba, así que ningún botón salía marcado al abrir una pantalla: ni el Voy/No voy ya contestado, ni los filtros, ni las posiciones o las llaves de la ficha. Ahora se escribe "true"/"false" (sw v84)
- **`33_tallas_pedido.sql`:** vista con nombre de camiseta, dorsal y talla legible con la clave pública, para sacar la lista del pedido de equipaciones sin entrar en la app. Se puede borrar después del pedido (sw v83)

**Por qué:** el jugador ya contestaba en su agenda, pero el staff solo veía cuántos no habían respondido, no quién iba.

## [2026-10-16] — Auditoría de la app y sus arreglos

**Qué se hizo:**
- **Auditoría completa** con la app ya repartida (`docs/auditoria-app-2026-10-16.md`). Desde fuera, contra el Supabase real, no se lee nada salvo la plantilla pública de la web, que es a propósito. Las escrituras y las 31 funciones especiales están bien protegidas, no hay hueco de inyección y las 19 pantallas cargan sin error
- **Arreglado (`32_privacidad.sql`):** la ficha entera solo la leen roster y documentos; el resto de secciones usa `plantilla_club`. Las notas del staff pasan a tablas propias que el jugador no lee. Disponibilidad ya no marca a todos como no aptos a quien lleva el calendario. Las fotos de la tienda solo las cambia quien lleva la tienda
- **Cuota sin importe:** sale "Por fijar" en vez de "Al día"
- **El importe de la cuota se pone en Tesorería → Cuotas**, arriba, y un solo botón lo guarda y lo aplica a la plantilla. Antes solo estaba en Ajustes y no lo encontraba (sw v82)
- **RGPD:** texto de para qué se piden los documentos y cuándo se borran; el alta explica el tratamiento y, si es menor de 14 años, pide los datos del tutor y el consentimiento es suyo (`registrar_tutor`)
- **Tesorero que no es admin:** en Hoy, "N por validar" junto a Tesorería
- **Fuentes servidas desde `app/fonts/`** (16 archivos woff2, 348 KB) y fuera de la CSP los dominios de Google
- La pantalla de error escapa el mensaje
- **Versiones mezcladas al publicar:** con la app abierta durante la publicación, Tesorería dio "db.plantillaClub is not a function" (pantalla nueva, `db.js` viejo en memoria). Ahora, cuando entra un service worker nuevo, la app se recarga en el siguiente cambio de pantalla, y ese error concreto también provoca una recarga (sw v81)
- **David (Phenix) y el logo de Artabro 0 %:** primero se pidió en el pecho; David lo quería en vectorial, así que se vectorizó aquí (vtracer, `redes/posts/patrocinador-artabro/vector/`, PDF a color y en blanco) y se le mandó con el cambio: **en la espalda, debajo del número**, blanco en la local y a color en la visitante. Pendiente de bocetos y de si cambia precio o plazo

**Archivos modificados:** `app/db/32_privacidad.sql` (nuevo), `app/db/00_instalar.sql`, `app/db/generar_instalador.py`, `app/fonts/` (nuevo), `app/index.html`, `app/demo.html`, `app/js/app.js`, `app/js/db.js`, `app/js/db-demo.js`, `app/js/vistas/{alta,jug-ficha,jug-hoy,roster,documentacion,avisos,calendario,competiciones,cuotas,disponibilidad,estadisticas,lista,material,pago-avisado,tienda}.js`, `app/css/app.css`, `app/sw.js` (v80), `app/README.md`, `docs/auditoria-app-2026-10-16.md` (nuevo), `docs/pendiente.md`, `docs/decisiones.md`.

**Pendiente:** ejecutar `32_privacidad.sql` antes de publicar; fijar la cuota de 170 € y aplicarla; comprobar el SMTP de Supabase.

## [2026-10-16] — "Ya he pagado" y los documentos subidos cuentan como entregados

**Qué se hizo:**
- **Avisos de pago:** en Mi ficha, botón *Ya he pagado* (cuánto, cuándo, cómo y una nota). Mientras espera pone "Pendiente de confirmar" y deja quitar el aviso; si el club lo rechaza, se le dice y puede volver a avisar. En Hoy, la cuota pasa a "Avisado: falta que lo confirme el club"
- **Tesorería:** arriba de Cuotas, *Pagos por validar*. Cada uno se valida (con el importe corregible) o se marca como no encontrado. Validar apunta el pago y la cuota pasa sola a al día. Al jugador le llega un aviso al móvil en los dos casos. En el menú del staff, "N pagos por validar" el primero de lo urgente
- **Aviso al móvil de tesorería** al avisar el jugador: `enviar-push` v5 acepta `pago_avisado` y solo manda lo que devuelve `aviso_pago_al_staff`. Las notificaciones no llevan importes
- **Documentos:** lo que sube el jugador cuenta como entregado en su Hoy y en la baldosa de Documentos del staff. Antes le seguía saliendo "Falta la copia del DNI"
- Probado en la demo: avisar, ver la espera en Mi ficha y en Hoy, validar desde Tesorería y que pase a al día; sin errores en consola. El SQL se ha comprobado con un analizador de sintaxis, no contra Supabase

**Archivos modificados:** `app/db/31_pago_avisado.sql` (nuevo), `app/db/00_instalar.sql`, `app/db/generar_instalador.py`, `supabase/functions/enviar-push/index.ts` (v5), `app/js/vistas/pago-avisado.js` (nuevo), `app/js/vistas/{jug-ficha,jug-hoy,cuotas,menu}.js`, `app/js/db.js`, `app/js/db-demo.js`, `app/css/app.css`, `app/sw.js` (v79), `app/README.md`, `docs/pendiente.md`, `docs/decisiones.md`.

**Pendiente:** ejecutar `31_pago_avisado.sql`, desplegar `enviar-push` v5 y probar el circuito con un jugador de verdad.

## [2026-10-16] — La app explica cómo instalarse

**Qué se hizo:**
- **Enganchado `app/js/instalar.js`**, escrito en septiembre y sin usar. Sale en la **pantalla de entrada, antes de poner el correo** (primero se pone en Hoy y él lo prefirió al entrar), en Mi ficha y en Ajustes, y solo si la app no está instalada. Antes del correo porque en iPhone la app instalada no comparte la sesión con Safari: quien entra y luego instala tiene que volver a pedir el código. En Android, botón "Instalar en este móvil" cuando Chrome lo permite; si no, y en iPhone, los pasos numerados (Compartir → Añadir a pantalla de inicio)
- El módulo se carga al arrancar la app, porque el aviso de Chrome llega una sola vez y muy pronto
- Probado en la demo con iPhone, Android y simulando la app instalada: sale, sale y no sale; sin errores en consola
- **La app se recarga sola si un archivo falla al cargar.** Le salió "Algo ha fallado · Failed to fetch dynamically imported module: …/db.js" mientras se publicaba (tres subidas en 15 minutos: GitHub sirve unos archivos nuevos y otros viejos). Ahora recarga una vez por minuto como mucho; si vuelve a fallar enseña el error, sin bucle. Probado bloqueando `db.js` una vez (recarga y entra) y siempre (recarga una vez y enseña el error)
- Publicado antes el documento de identidad (commit df59638) y ejecutado `30_identidad.sql` en Supabase

**Archivos modificados:** `app/js/instalar.js` (nuevo en git), `app/js/app.js`, `app/js/vistas/jug-ficha.js`, `app/js/vistas/ajustes.js`, `app/css/app.css`, `app/sw.js` (v78), `docs/pendiente.md`.

**Pendiente:** probar en el móvil sin instalar y ya instalada; probar la subida del documento con la app instalada.

## [2026-10-16] — Árbitros de tres jornadas y el documento de identidad en la app

**Qué se hizo:**
- **Árbitros:** tras hablar con el presidente, hay que pagar 3 jornadas. Con 3 árbitros a 30 € salen 270 €, y hasta ≈ 765 € con dietas completas, frente a ≈ 719 € de margen
- **Qué documentación pide FEFAPA:** el reglamento de flag 2026-27 no dice el formato. Para la revisión en el partido acepta DNI, NIE, pasaporte o carnet de conducir
- **App: documento de identidad.** El jugador sube cara, dorso (no en el pasaporte) y foto de carnet desde Mi ficha. El staff los ve en Documentos, los baja en un ZIP con `jugadores.csv` y los borra cuando ya no hacen falta. Almacén privado con permisos en Postgres (`30_identidad.sql`). Probado en la demo: subida, cambio a pasaporte, ZIP válido y sin errores en consola

**Archivos modificados:** `app/db/30_identidad.sql` (nuevo), `app/db/00_instalar.sql`, `app/db/generar_instalador.py`, `app/js/zip.js` (nuevo), `app/js/vistas/identidad.js` (nuevo), `app/js/vistas/jug-ficha.js`, `app/js/vistas/documentacion.js`, `app/js/db.js`, `app/js/db-demo.js`, `app/css/app.css`, `app/sw.js` (v75), `app/README.md`, `docs/pendiente.md`, `docs/decisiones.md`.

**Pendiente:** ejecutar `30_identidad.sql` en Supabase, publicar y probar la subida con la app instalada en el móvil; en LEVERADE, mirar qué formato piden para los documentos.

## [2026-10-15] — Presupuesto de la liga con 10 jugadores, avatar de redes y acuerdo con Nerion

**Qué se hizo:**
- **Training Day de flag** (teal oscuro, la foto que quedaba libre) con tres textos en `redes/posts/training-day-flag/`; recomendado el C, el de captar
- **Avatar para redes** en 1080×1080 (`redes/avatar/generar_avatar.py`): Poseidón, cabeza y escudo sobre el teal de los destacados. El logo se encaja midiendo hasta dónde llega el dibujo, no su rectángulo, porque las letras de ATLANTICS pisaban el aro
- **Revisión del acuerdo con Nerion Athletics:** firmable con cambios. Hay que quitar la cesión de la imagen de los jugadores, que la terminación valga para las dos partes, quitar la obligación de buscarles compradores y añadir CIF y domicilio. Además, los balones KS1 tienen el mismo 10 % que el código público y quedan restos de una plantilla de tackle
- **Presupuesto de la Liga Norte:** 10 jugadores, 12 equipaciones de cada, patrocinio de 500 € y cuota de 170 €. Gastos fijos de ≈ 1.481 €, entran 2.200 € y quedan ≈ 719 € para árbitros, staff y cuenta
- **Inscripción en FEFAPA:** el club ya está federado en FEFA y nadie ha pedido registros. En el calendario están la llamada del viernes 16 al presidente de la liga, con sus preguntas, y el límite del domingo 18 a las 23:59

**Archivos modificados:** `docs/pendiente.md`, `docs/decisiones.md`, `CHANGELOG.md`. Fuera de git: `redes/posts/training-day-flag/` (nuevo), `redes/avatar/` (nuevo) y `redes/calendario/calendario-octubre-2026.html`, republicado en la misma URL.

**Pendiente:** llamar el viernes 16 al presidente de la liga y hacer la inscripción en LEVERADE antes del domingo 18 a las 23:59 (400 € + 100 €, con el documento de FEFA); elegir el avatar y, si es la cabeza, cambiar también `web/avatar-ig.png`; responder a Nerion con los cambios del acuerdo; mandar a David las tallas, nombres y números de los 10, más 2 conjuntos comodín; poner la cuota de 170 € en la app; apuntar en `redes/LEEME.md` el día en que salga el Training Day de flag.

## [2026-10-14] — Artabro, nuevo patrocinador, y patrocinio a las hamburgueserías

**Qué se hizo:**
- **Planning del jueves 15:** Training Day de las botas en el feed y en story, sesión 1 del entreno (`entrenos/sesion-1.pdf`) y grabar clips para el Reel del martes 20
- **Cartel de patrocinador de Artabro Organic Gin** (modelo tridente-especial) en `redes/posts/patrocinador-artabro/`, con dos textos. El logo se recortó de una captura de su Instagram y se dejó en blanco, sin fondo
- **Dossier al día:** Artabro aparece junto a O'Culto y Nanys en "Nuestros patrocinadores". Se rehicieron los dos PDF; el ligero pesa 636 KB
- **Mensajes para 19 hamburgueserías**, uno por local, en `redes/dossier/mensajes-hamburgueserias.md`: 3 correos (Hermes' Journey, Uptown y Feypo) y 16 DM. Llevan la frase de la bacon cheeseburger y terminan con "si os apetece ser nuestros patrocinadores", sin pedir visita
- **Contactos comprobados en la web de cada local y en Páxinas Galegas.** ROJO figura como cerrado temporalmente, en el local de La Burguería ahora está Jack's, la web de Devoto está hackeada y los locales de La Pepita en Coruña los lleva un franquiciado de la ciudad
- **Envío por el navegador:** no se pudo, porque Chrome no tiene abierta la sesión de Instagram del club

**Archivos modificados:** `docs/pendiente.md`, `docs/decisiones.md`. Fuera de git, en `redes/`: `posts/patrocinador-artabro/` (nuevo), `plantillas/_editables/logo-artabro-blanco.png` y su HTML, `dossier/dossier-patrocinio.html`, los dos PDF del dossier, `dossier/img/logo-artabro-blanco.png`, `dossier/mensajes-hamburgueserias.md` (nuevo), `dossier/mensajes-patrocinio.txt` y `LEEME.md`.

**Pendiente:** enviar los 19 mensajes, de 4 a 5 al día; el @ de Instagram de Artabro y el día de su post; preguntar a ROJO si sigue abierto antes de publicar su cartel; pedir a Artabro el logo en buena calidad.

## [2026-10-13] — Equipación con David (Phenix), playbook del club y hoja del entreno

**Qué se hizo:**
- **Proveedor elegido: David Young (Phenix)**, 504 USD ≈ 441 € por 24 conjuntos con envío, aranceles e IVA incluidos, 3-4 semanas. Se le comunicó por Alibaba; las tallas van a finales de semana y después el pago
- **Datos nuevos de los tres** en `docs/proveedores-equipacion.md`: telas (David camiseta 180 g y pantalón interlock 160 g; Winnie 180 g, malla 230 g a +1 USD), pedido mínimo de reposición (David 3 conjuntos a 20 USD más envío; Gloria 10; Winnie sin cifra) y bocetos corregidos
- **Playbook del club** (`playbook/generar.py`): el de 2016-2017 pasado a nuestro formato y puesto al día: sin RB, quarterback siempre en shotgun, nombres de NFL Flag (Spread, Twins, Trips, Bunch, Trips Stacked), audible único "Blanco" y 12 jugadas con su explicación
- **Playbook en el móvil:** versión adaptable publicada como artifact privado y fijado; se republica en la misma URL
- **Hoja del entreno del jueves** (`entrenos/sesion-1.pdf`, 2 A4): ataque y defensa trabajan a la vez en grupos fijos (rutas y tres jugadas; backpedal y zona 2-1-2), scrimmage final y hoja de jugadas (Spread 1, Spread 2, Trips Stacked 1)
- **Redes:** portada de Reel de las vallas (teal oscuro) entregada con tres textos en `redes/posts/reel-training-day-vallas/texto.txt`; sin publicar
- **Alibaba:** un mensaje para David salió por error en el chat de Gloria; desde entonces se envía chat a chat comprobando el nombre antes de pulsar Enviar

**Archivos modificados:** `docs/proveedores-equipacion.md`, `docs/pendiente.md`, `docs/decisiones.md`, `CLAUDE.md`; nuevos y fuera de git: `playbook/` (`generar.py`, `playbook.html`, `playbook.pdf`, `playbook-movil.html`), `entrenos/sesion-1.html` y `.pdf`, `redes/posts/reel-training-day-vallas/`.

**Pendiente:** lista de tallas, nombres y números para David y el pago (con "DDP, import duties and Spanish VAT included" y Trade Assurance); avisar a Winnie y a Gloria; contrastar las reglas del playbook con el reglamento actual; shotgun a 6 o 6,5 yardas; publicar el Reel de las vallas; inscripción en la liga antes del 18 oct.

## [2026-10-12] — Equipación: tres finalistas con boceto, números en Jersey M54 y sudaderas con TeamPrinted

**Qué se hizo:**
- **Proveedores (10-12 oct):** quedan tres. Gloria (Normzl) bajó el envío a 103 USD DDP → 463 USD ≈ 405 €; Winnie (Kuzhida) 485,56 USD ≈ 425 €; David (Phenix) 504 USD ≈ 441 €. Fichas, ofertas y el estado de cada boceto en `docs/proveedores-equipacion.md`
- **Bocetos:** Winnie lleva tres rondas y solo le falta poner el tridente vertical y centrado en la manga de la visitante; David corrigió "AYLANTICS" y le falta el canesú de la espalda; Gloria aún no ha mandado ninguno. A él le gusta más la base (corte) de David
- **Tipografía de los números: Jersey M54**, elegida viéndola puesta en la camiseta con el 17 (antes gustó Freshman y se descartó). Enviada a David y a Winnie con una prueba; manga: número en la local, tridente en la visitante
- **Fichas del proveedor regeneradas** con los dorsales de pecho y espalda en Jersey M54 (`equipacion/numeros_render.py`); los renders originales quedan guardados como `-original.png`
- **Sudaderas de calle para vender:** se harán con TeamPrinted (desde 15,20 €/pieza), más adelante y sin fecha; las de Alibaba quedan descartadas. Pasos y mensaje de WhatsApp en `docs/pendiente.md`
- **Redes:** Reel del entreno publicado el 10 oct con la portada `training-day-qb2-local.png`; calendario del móvil republicado
- De paso: muñequera de QB (Cutters Playmaker Triple, 17,50 € en Forelle) y comparativa de la tipografía de los Commanders

**Archivos modificados:** `docs/proveedores-equipacion.md`, `docs/pendiente.md`, `docs/decisiones.md`; fuera de git: `equipacion/numeros_render.py`, `equipacion/fuentes/`, `equipacion/pruebas-numeros/`, `equipacion/render-proveedor-*` y `ficha-proveedor-*`, `redes/posts/reel-training-day-qb2/`, `redes/calendario/calendario-octubre-2026.html`, `redes/LEEME.md`.

**Pendiente:** bocetos del 13 oct (David con el canesú, el primero de Gloria, el de Winnie con el tridente) y elegir proveedor; que el pedido diga "DDP, import duties and Spanish VAT included" y vaya con Trade Assurance (a Gloria no se le dio correo); lista de tallas, nombres y números; decidir si el ATLANTICS del pecho y los nombres cambian de fuente; inscripción en la liga antes del 18 oct.

## [2026-10-09] — Proveedor de la equipación de flag: comparativa en Alibaba y tridente en vectorial

**Qué se hizo:**
- **Comparativa de proveedores** para 24 conjuntos (12 local + 12 visitante, sublimados, nombre y número distintos, entrega en A Coruña), a 0,875 €/USD: revisadas las conversaciones y los perfiles de Alibaba, abiertos chats nuevos y negociado precio con mensajes aprobados uno a uno
- **Estilo aclarado a todos:** es flag, se quiere corte de réplica/fan NFL (tipo Fanatics), no camiseta de tackle; el corte de fútbol vale solo como segunda opción si sale más barato
- **En principio se trabaja con David Young (Shenzhen Phenix):** réplica a 21 USD/conjunto con envío y tasas incluidos = 504 USD ≈ 441 € (36,75 €/jugador), 3-4 semanas en total, reposición mínima 5 conjuntos; corte fútbol 18 USD
- **Resto:** Jenny Gu (Vosea) 457,63 € y no baja el envío de 199 USD; Ella Qi 343 € pero solo corte fútbol; Borsco réplica 623,88 €; Rhea Lin rechazó la contraoferta; Misha, Kuzhida, Lishang y Aowei sin precio cerrado
- **Tridente en vectorial** para la manga (David lo pidió para editar los colores): trazado del PNG con `vtracer` a 12 colores planos → `equipacion/tridente-vector.{svg,pdf,zip}`, enviado junto con la tipografía (Graduate)
- **Alibaba:** apagada la traducción automática de los mensajes enviados (salían en chino); ahora salen en inglés tal cual
- De paso: inflador eléctrico de balones en Amazon (Pumteck MY01, 25,99 €) y material/colaboración con Nerion Athletics, con borrador de mensaje para que lo envíe él

**Archivos modificados:** `equipacion/tridente-vector.svg`, `.pdf`, `.zip` y `tridente-vector-comparativa.png` (nuevos, fuera de git), `docs/decisiones.md`, `docs/pendiente.md`.

**Pendiente:** boceto de David con los dos diseños y el teal/oro en CMYK, y saber si le vale el vectorial; decidir la semana del 12 oct; lista de tallas, nombres y números de los 12; que el pedido diga por escrito "DDP, aranceles e IVA español incluidos" y vaya con Trade Assurance; bocetos de Jenny el lunes 12; enviar el mensaje a Nerion.

## [2026-10-08] — Training Day de la escalera y búsqueda de cuenta para el club

**Qué se hizo:**
- **Instagram:** publicado el Training Day de la escalera en azul noche (`foto-escalera-local.png`) con el texto B; imagen y los tres textos en `redes/posts/training-day-escalera/`
- **Registro de Training Day subidos** en `redes/LEEME.md`: balón (1 oct) y escalera (8 oct) publicados, botas (15) y lanzamiento (29) programados, flag y flags libres
- **Calendario del móvil** republicado en la misma dirección: el jueves 8 como publicado, la llamada al Sabadell el viernes 9 (962 000 610, se toca para llamar) y un color nuevo "Gestión del club"
- **Cuenta bancaria del club:** comparadas las opciones. No hay ninguna gratuita y 100 % online para una asociación: Revolut, ING, Openbank, imagin y N26 no las admiten. A 0 € solo Sabadell (línea Tercer Sector, por correo); online de pago, NeusBank (unos 40 €/año) y Qonto (desde 9 €/mes)
- Revisado el aviso de protección de datos del alta online de CaixaBank (estándar, no compromete)

**Archivos modificados:** `docs/pendiente.md`, `redes/LEEME.md`, `redes/calendario/calendario-octubre-2026.html`, `redes/posts/training-day-escalera/` (nuevo). Todo `redes/` sigue fuera de git.

**Pendiente:** llamar al Sabadell el viernes 9 y pedir las condiciones por escrito; confirmar que el alta de CaixaBank es para la asociación y no personal, y qué comisión lleva; averiguar si la cuenta antigua del club sigue abierta; la inscripción en la liga sigue venciendo el 18 oct.

## [2026-10-07] — Patrocinadores en la web, calendario en el móvil, varsity, liga y renders de la equipación

**Qué se hizo:**
- **Web:** sección "Nuestros patrocinadores" con O'Culto y Nanys Fotomatón entre el roster y el Instagram, con CTA de patrocinio (commits `cc12f47` y `aff1206`, publicados y comprobados)
- **Calendario de redes en el móvil:** artifact privado (https://claude.ai/artifact/WaU3rgqeaLjonN6rE7emSk) que marca el día de hoy y deja tachar lo publicado (se guarda en su base, colección `hecho`)
- **Instagram:** portadas de destacados (`generar_destacados.py`, El juego con la cabeza de Poseidón), marco transparente vacío para fotos (`generar_marcos.py`), textos del Training Day y @nanysfotomaton en su post
- **Chaqueta varsity** (`equipacion/generar_varsity.py`): 12 opciones inspiradas en NFL/streetwear; elegida la **2C** con el punto del proveedor **JKS-63** (teal con raya blanca), ficha final `equipacion/varsity/final-2c-3.png`
- **Equipación de flag:** renders de catálogo (`generar_render.py`), el render del proveedor ampliado con Real-ESRGAN y fichas con los colores y dónde va cada uno (`ficha_proveedor.py` → `ficha-proveedor-{local,visitante}.png`)
- **Montaje** de un jugador NFL con la equipación de football de Atlantics (casco negro con tridentes): `equipacion/montaje-jugador-football.jpg`, solo como boceto, no publicable
- **Liga Norte FEFAPA:** leída la convocatoria; checklist con plazos y costes en `docs/pendiente.md` y borrador de correo a FEFAPA en `docs/correo-fefapa.md`

**Archivos modificados:** `index.html`, `web/patrocinador-{oculto,nanys}.png`, `docs/pendiente.md`, `docs/correo-fefapa.md` (nuevo), `equipacion/` (`generar_varsity.py`, `generar_render.py`, `ficha_proveedor.py`, `varsity/`, renders y fichas; fuera de git), `redes/` (destacados, marcos, calendario, posts; fuera de git).

**Pendiente:** inscripción en la liga **antes del 18 oct a las 23:59** (registro de entidades deportivas, cuenta del club, correo a FEFAPA) y 6 licencias antes del 15 nov; día de publicación de Nanys y mover el post de posiciones (ya publicado el 6) en el calendario; @ de ROJO; siguen sin revisar los PNG borrados de la raíz (`Game Day.png`, `MVP.png`…).

## [2026-09-30] — Ropa del club en bocetos, captación por Instagram y entrenos en jueves

**Qué se hizo:**
- **Web:** la tarjeta "Quiero jugar" pasa a "Ven a probar" y abre un DM de Instagram; la app queda como enlace pequeño para los que ya son del equipo (commit `1a9e69c`, publicado y comprobado en corunaatlantics.com)
- **Entrenos los jueves:** calendario de octubre rehecho (Training Day los jueves, Reel el martes siguiente, Nanys al sábado 3) y el post de la NFL en Madrid corregido; hoy se publicó el carrusel de las 7 razones
- **Uniformes de flag** en ficha técnica (`equipacion/generar.py`): local teal con pantalón negro y franjas en los hombros, visitante blanca con los tridentes del club en las mangas; números de bloque dibujados a mano con doble perfil, PLAYER NAME a la espalda y fila de colores al pie
- **Sudaderas y chándales** (`equipacion/generar_ropa.py`): cuatro rondas de 6 + 6 diseños inspirados en NFL/college (Sideline, Starter, Pro Standard, Mitchell & Ness, Kith, Tech Fleece), guardadas en `equipacion/rondaN/`, y catálogo numerado S1–S24 / C1–C24 (`catalogo.py`)
- **Definitivas** pulidas una a una con `equipacion/mejoras.py`: sudaderas S6, S18 y S21 y chándales C2, C12 y C19 (`mejoras-*FINAL.png`, cada una con sus códigos de color)
- **Redes:** los carruseles del glosario y de posiciones alternan fondo azul noche / teal / teal oscuro (`redes/plantillas/_editables/cambiar_fondo.py`); los azules de antes quedan en `_copia-fondo-azul/`
- Logo principal nuevo pasado a PNG transparente y enviado al móvil

**Archivos modificados:** `index.html`, `docs/decisiones.md`, `CLAUDE.md`, `equipacion/` (nuevo, sin subir), `redes/calendario/calendario-octubre-2026.html`, `redes/posts/fechas/nfl-madrid.*`, `redes/posts/glosario-0{1,2,4,6}-*/`, `redes/posts/posiciones-general/`, `redes/plantillas/_editables/` (`cambiar_fondo.py` y fondos), `redes/LEEME.md`.

**Pendiente:** decidir con qué definitivas se queda el club y pedir a la proveedora Pantone y muestra impresa; subir `CLAUDE.md` y decidir si `equipacion/` entra en git; aparecen borrados en git `Game Day.png`, `MVP.png`, `game day 3.png`, `gameday 2.png` y `resultado final.png` en la raíz (no los borró esta sesión: revisar); falta el @ de Nanys antes del sábado 3.

## [2026-09-26] — La marca nueva en todo: guía, plantillas, web, app, vídeo y patrocinio

**Qué se hizo:**
- **Guía de marca** publicada (https://claude.ai/artifact/TjT3b29EXEJF58LczDB4RE, copia en `redes/guia-marca/`). Teal de la equipación elegido: **#006E82** (CMYK C85 M35 Y28 K14 con perfil SWOP); el negro no es de la equipación; fondo de casa en azul noche #0A1626
- **Plantillas de Instagram** en `redes/plantillas/<tipo>/<estilo>-<color>.png` (Game Day, Victoria, Resultado final, Resultados 3/4 partidos, Clasificación, MVP, Training Day, Patrocinador, portadas de Reel), casi todas en 4 colores. Editables y `render.py`/`catalogo.py` en `_editables/`; índice en `redes/LEEME.md` y `CATALOGO.png`
- **Posts listos** en `redes/posts/`: carrusel de identidad (publicado), O'Culto (publicado el 26/09), Nanys y ROJO, 7 razones para jugar, Glosario NFL #01–#06, posiciones tackle y flag, Halloween, NFL Madrid y cartel de captación A4
- **Web:** título en Anton (fuera Bebas Neue), avatar nuevo en WebP, botón de Instagram en oro y quitadas las temporadas para que sea atemporal (commit `cdf5565`)
- **App:** logo nuevo, botones y filtros en teal G, "Mi ficha" de la demo arreglada (faltaba `VAPID_PUBLICA` en `config-demo.js`) y service worker v74 (commit `4a80935`)
- **Vídeo:** LUT de marca y `videos/estilo_atlantics.py` para los clips; cierre oficial `videos/assets/cierre_atlantics_tormenta.mp4`, con el logo animado y sin marca de IA. Instalado `rembg` para recortar jugadores
- **Patrocinio:** dossier en PDF A4 sin niveles ni precios, con datos contrastados de la NFL en España (`redes/dossier/`), contactos de hamburgueserías y mensajes para enviarlo. Calendario de octubre publicado (https://claude.ai/artifact/Q8xMfTCwNadWvqTi8cuU7m)

**Archivos modificados:** `index.html`, `web/avatar-hero*.{png,webp}` (nuevos), `avatar sin fondo v2.png` (nuevo; borrado `avatar Sin fondo.png`), `boceto camis flag*.png`, `app/img/logo-principal.webp`, `app/css/app.css`, `app/js/config-demo.js`, `app/sw.js`, `videos/estilo_atlantics.py` y `videos/assets/{lut,cierre}/` (nuevos), `videos/README.md`, `redes/` (nuevo, fuera de git).

**Pendiente:** enviar el dossier a las hamburgueserías desde el Gmail del club (el conector de Gmail está en otra cuenta), @ de Instagram de Nanys y ROJO, versión para Instagram del cartel de captación y decidir si `redes/` entra en git.

## [2026-09-19] — Avisos al móvil a quien le toca, y dos agujeros de seguridad

**Qué se hizo:**
- **Las notificaciones van a una lista de personas**, no siempre a todo el equipo (`28_push_dirigido.sql`). Un aviso para la defensa se veía solo en su tablón pero sonaba en los cincuenta móviles: eso queda arreglado
- **Cancelar o mover un evento avisa a los convocados**, con una casilla en la ficha del evento marcada por defecto. Solo suena si cambia el día, la hora, el lugar o se cancela; corregir una nota no molesta a nadie
- **Dos botones nuevos:** avisar a quien no ha dicho si viene a un entreno, y a quien debe la cuota. El de la cuota no lleva el importe, porque sale en la pantalla bloqueada
- Se cuentan personas y no aparatos, y tras cada envío la app dice a cuántos de la lista ha llegado: el resto hay que perseguirlo por WhatsApp
- **Auditada la app entera** —23 tablas, políticas, vistas, funciones, navegador, service worker e historial de git— a raíz de una pregunta sobre seguridad. El modelo de permisos aguantó; salieron dos cosas
- **Quitarle el acceso a alguien del staff no le cerraba la API** (`29_acceso_manda.sql`): `es_staff()` y `es_admin()` miraban el rol y no el acceso, así que con su correo podía seguir leyendo teléfonos, DNI y notas. La migración repara antes a los admin con el acceso en `nuevo`, que si no se quedarían fuera de su propio club
- **`supabase-js` y el generador de QR ya no se bajan de un CDN al arrancar**: viven en `app/js/vendor/` y se actualizan con `vendor/actualizar.py`, que falla si queda una referencia a internet. `index.html` lleva además una Content-Security-Policy
- Encontrado de paso que `generar_instalador.py` se había quedado sin los archivos 26 y 27: el instalador los tenía, pero se habrían perdido al regenerarlo
- **Analizados Abler, 360Player y Veo** a petición: lo que merece la pena copiar está en la respuesta de cada uno; de Veo la conclusión es que no, 800-1.400 € al año más la cámara
- Probado con navegador automático sobre la demo y sobre la app: los cuatro envíos, la CSP sin violaciones, el QR con la copia local y cero peticiones al CDN

**Archivos modificados:** `app/db/28_push_dirigido.sql` y `29_acceso_manda.sql` (nuevos), `app/db/00_instalar.sql`, `03_arranque.sql`, `generar_instalador.py`, `app/js/vendor/` (nuevo), `app/index.html`, `app/js/db.js`, `db-demo.js`, `ui.js`, `vistas/{avisos,calendario,cuotas,lista}.js`, `app/sw.js` (v71 → v73), `supabase/functions/enviar-push/index.ts` (v4), `app/README.md`, `docs/decisiones.md`, `docs/pendiente.md` (nuevo), `CLAUDE.md`.

**Pendiente:** todo lo que queda vive ahora en `docs/pendiente.md`, para no ir persiguiéndolo por el changelog. Lo inmediato: probar los tres avisos con la app instalada en el móvil (el SQL, la función y el login ya están comprobados). Sigue ahí lo de que los delegados leen el DNI y las notas del staff, las fuentes de Google por el RGPD, `vapid.txt` fuera del ordenador, el importe de la cuota y el horario, y `app/js/instalar.js` sin enganchar.

## [2026-09-08] — La app no bajaba con la rueda ni con el dedo

**Qué se hizo:**
- Arreglado el fallo que impedía **hacer scroll en la app**: sólo bajaba arrastrando la barra lateral. `overflow-x: hidden` y `overscroll-behavior-y: none` estaban en `html, body`; pasan a `html` a secas
- La causa, para no repetirla: cuando `html` lleva un overflow distinto de `visible`, el del `body` **deja de propagarse al viewport** y el body pasa a ser su propio contenedor de scroll. Como crece con su contenido, ese contenedor nunca desborda, así que no tiene recorrido; el gesto debería encadenarse al de arriba y `overscroll-behavior-y: none` es justo lo que lo bloquea
- Comprobado con el CSS real sobre una réplica de la pantalla de alta: el body queda en `overflow: visible` y la rueda llega hasta el botón de enviar
- Verificado de paso que **la app sí cumple los requisitos para instalarse** en Android: manifest servido con el tipo correcto y enlazado, los tres iconos responden, y el service worker tiene su manejador de `fetch`

**Archivos modificados:** `app/css/app.css`, `app/sw.js` (v70 → v71).

**Pendiente:**
- Decidir qué hacer con `app/js/instalar.js`: escrito y sin enganchar a ninguna pantalla. Ofrecería un botón "Instalar en este móvil" en Android —capturando `beforeinstallprompt`— y las instrucciones exactas en iPhone, donde esa API no existe. Hoy la app no dice en ningún sitio cómo instalarse, y de ahí salió el "por internet no se puede bajar"
- Lo que ya venía de antes: guardar `vapid.txt` fuera del ordenador; fijar el importe de la cuota y el horario de entrenos; probar con un correo ajeno que un registrado sin aprobar no ve nada; impedir borrar un producto de la tienda con pedidos ya cobrados

## [2026-09-07] — El tablón del jugador, y tres fallos que llevaban ahí desde el principio

**Qué se hizo:**
- **Hoy pasa a ser un tablón de anuncios**: pared turquesa con una trama de tridentes, balones y rayos, notas de papel claro clavadas con chincheta y un poco torcidas, el dorsal pintado en cobre en la esquina y el logotipo clavado abajo. Sólo en Hoy; el resto de pantallas conservan el campo
- **Cada clase de cita tiene su dibujo**, en relieve sobre la tarjeta: cono el entreno, balón el amistoso, trofeo la competición, tele la sesión de vídeo (`27_sesiones_de_video.sql`)
- **Ajustes → Ver como jugador**: abre la app del jugador con su propia ficha, para comprobar cómo le llega a la plantilla lo que publica
- **Un logo de fondo por pestaña**: circular en Agenda, balón en Equipo, Football 2 en Avisos; Mi ficha se queda con el dorsal
- **Exportar a CSV la plantilla y cada competición**, que era lo único sin respaldo. `descargarCSV()` deja de estar escrito cuatro veces y vive en `ui.js`
- Cerrada la vista `companeros` (`26_companeros_cerrado.sql`): un registrado sin aprobar podía pedírsela a la API y leer apellidos, ids y quién estaba lesionado
- En la web, el formulario "Quiero jugar" deja de abrir el correo del visitante y lleva a la app. Añadidos descripción, Open Graph y favicon

**Tres fallos viejos, invisibles hasta ahora:**
- La filigrana del fondo vive en `body::before` con `z-index: -1`, y un hijo con z-index negativo se pinta **por detrás del fondo de su propio padre**. Con el degradado opaco del body encima, las líneas del campo no se habían visto nunca. Ahora el degradado va dentro de esa misma capa
- Faltaba `--safe-t`. Con `viewport-fit=cover` y la barra de estado en translúcido, en la app **instalada** la cabecera quedaba bajo el reloj y el icono de la tienda no se podía tocar. En Safari no se notaba
- `pantallaApp` registraba un oyente de `hashchange` por arranque sin quitar el anterior. Con una sola app la duplicidad no se veía; con dos caras provocaba saltos a la consola

**Archivos modificados:** `app/css/app.css`, `app/js/app.js`, `app/js/ui.js`, `app/js/db.js`, `app/index.html`, `app/sw.js` (v55 → v70), las vistas `jug-hoy`, `jug-agenda`, `calendario`, `lista`, `competiciones`, `roster`, `ajustes`, `tesoreria`, `documentacion`; `app/db/25`, `26` y `27`; `app/img/{circular,balon,football}.webp`; `index.html` y `web/`.

**Pendiente:** guardar `vapid.txt` fuera del ordenador; fijar el importe de la cuota y el horario de entrenos; probar con un correo ajeno que un registrado sin aprobar no ve nada; impedir borrar un producto de la tienda con pedidos ya cobrados.

## [2026-09-05] — Repaso: la web, el jugador y los documentos

**Qué se hizo:**
- El **roster de la web** sale de la plantilla real (`24_plantilla_publica.sql`): dorsal, nombre de camiseta y posición, lo mismo que se ve en la espalda en un partido. Nada de contacto ni de cuotas, y sólo gente aprobada y de alta
- **Documentos** se queda en licencia, DNI y foto: el club no pide seguro ni reconocimiento médico (`25_sin_seguro_ni_reconocimiento.sql`). Con ellos, "¿quién puede jugar?" habría dicho que nadie, para siempre
- El **dorsal del jugador** pasa a ser el fondo de su app: centrado, a lo ancho de la pantalla. Ajustado al ancho y no al alto, porque forzarlo a llenar el alto lo recorta por los lados y deja de leerse
- En la barra de arriba del jugador, la **cabeza de Poseidón** en vez del logotipo entero
- El **cerrojo** deja de decir "esta app está bloqueada" y "desbloquear": la sesión sigue abierta y sólo hace falta confirmar quién eres
- Arreglada la **banda blanca** de iOS en las pantallas cortas: el fondo va también en `html`
- "Aplicar el importe a la plantilla" se muda de Ajustes a **Tesorería → Cuotas**, y sólo aparece cuando hay cuotas sin abrir
- La lista de temporadas sólo se enseña cuando hay más de una

## [2026-09-05] — Avisos al móvil

**Qué se hizo:**
- Notificaciones push funcionando: se publica un aviso y suena en el móvil de todo el que las tenga activadas, con la app cerrada
- Cada uno las activa desde **Mi ficha → Avisos en el móvil** (el staff, desde Ajustes). El permiso se pide con un toque suyo y nunca al abrir la app: el "no" de un navegador es para siempre
- En iPhone hace falta tener la app instalada en la pantalla de inicio; si no lo está, el botón lo explica con lo que hay que hacer en vez de dejarlo en "no se puede"
- El cifrado del contenido está escrito a mano con WebCrypto y **comprobado contra el vector de prueba del RFC 8291**, en vez de arrastrar una dependencia
- La función no usa la clave de servidor del proyecto: la base de datos expone dos operaciones (`suscripciones_para_enviar`, `borrar_suscripciones`) que sólo responden a quien lleva los avisos
- Las suscripciones muertas se borran solas al recibir un 404 o un 410
- Sólo suenan los avisos nuevos: corregir uno ya publicado no vuelve a molestar a nadie
- La función responde a una petición GET con su versión y el estado de sus secretos, para poder diagnosticarla desde fuera sin acceso al panel

**Lo que costó, para que no se repita:**
Tres fallos encadenados, todos de diagnóstico y no de diseño. "Cero enviados" se contaba
igual que "nadie apuntado", así que el mensaje mandaba a buscar donde no era. La propia
comprobación de vida traía dos variables con el mismo nombre y tumbaba la función entera.
Y el fallo real era **un salto de línea al final de la clave privada**, pegado sin querer
desde el fichero: `invalid b64 coordinate`, un error que no apunta ni de lejos a un
carácter invisible. Ahora los secretos se limpian antes de usarse.

**Pendiente en Supabase:** ejecutar `13` a `23` en orden (hecho), y guardar `vapid.txt`
fuera del ordenador: si se pierde la clave privada, todos los móviles tienen que volver a
activar los avisos.

## [2026-09-05] — La tienda, de punta a punta

**Qué se hizo:**
- El pedido llega hasta el final: **Pedido → Cobrado → Entregado**. Cada línea tiene ahora dos botones, y lo entregado sale de la lista de trabajo a un apartado propio (con la fecha y un "Deshacer" por si te confundes)
- La chincheta de Tienda deja de apagarse al cobrar: **cuenta lo que sigue abierto hasta que se entrega**, que es cuando ya no queda nada por hacer
- **Cobrar es apuntar:** marcar un pedido como pagado crea el ingreso en la caja al momento, con el producto y el nombre en el concepto (`cobrar_pedido()`, `app/db/20_cobro_directo.sql`). Desmarcarlo retira el apunte
- Quien lleva la tienda pero no la tesorería puede marcar el cobro, pero no escribe en la caja: queda pendiente y lo apunta luego quien lleve las cuentas. Marcar un cobro es de la tienda; escribir en la caja, de la tesorería
- Botón **"Apuntar en tesorería"** por producto, ahora como escoba de lo que quedó suelto: crea un ingreso en la caja como *merchandising* con todo lo cobrado que aún no había entrado, y marca esos pedidos para que no se cuenten dos veces. Va en la función `apuntar_tienda_en_tesoreria()` porque crear el apunte y marcar los pedidos tienen que pasar juntos o no pasar
- Si borras ese movimiento en Tesorería, los pedidos vuelven a estar sin apuntar y se pueden reapuntar
- **Agujero cerrado:** la política dejaba al jugador editar su propia fila de pedido entera, así que podía marcarse como pagado él solo. El nuevo disparador `bloquear_campos_del_pedido()` le deja una única cosa: retirar el pedido, y sólo mientras siga pendiente
- Un producto ya entregado se puede volver a pedir; antes el primer pedido bloqueaba el producto para siempre

**Por qué:**
El estado `entregado` existía en el enum desde el principio y no lo ponía nadie. El pedido
no se cerraba nunca, y como la app sólo impedía cancelar cuando estaba entregado, un jugador
podía retirar algo que ya había pagado. Y lo cobrado por la tienda no llegaba a la caja: se
sabía quién había pagado, pero ese dinero no existía para la tesorería.

**Pendiente en Supabase:** ejecutar `13`, `15`, `16`, `17`, `18`, `19` y `20`, en ese orden.

## [2026-09-05] — Capitanes

**Qué se hizo:**
- Se puede nombrar capitán a cualquiera desde su ficha del roster, y sale con una **C** dorada en la esquina del dorsal: en el roster del staff y en la plantilla que ven los jugadores
- Pueden ser varios, que es lo normal (uno de ataque, otro de defensa)
- Nueva columna `perfiles.es_capitan` y la C añadida a la vista `companeros` (`app/db/18_capitanes.sql`)
- Nombrar capitán es del club: el disparador `bloquear_campos_de_club()` impide que un jugador se ponga la C editando su propia ficha
- Quien pasa a baja suelta el galón automáticamente

**Por qué:**
Ser capitán no es un permiso: no abre ninguna pantalla ni deja tocar nada. Por eso es una
columna de la ficha y no una fila en `permisos` — quien además lleve la tesorería la lleva
porque se la han dado, no por llevar la C.

**Pendiente en Supabase:** ejecutar `13`, `15`, `16`, `17` y `18`, en ese orden.

## [2026-09-05] — Cada seccion, en manos de quien la lleva

**Qué se hizo:**
- Los permisos dejan de ser un rango y pasan a ser una lista: se elige a cualquiera de la plantilla y se le dan, una a una, las secciones que lleva (Tesorería, Roster, Documentos, Calendario, Avisos, Liga, Material, Tienda)
- Se reparten desde su propia ficha en el Roster, con un toque por sección. Repartir llaves es solo del admin
- Quien recibe una sección **no cambia de app**: sigue en la del jugador y las secciones le aparecen en su pantalla principal (Hoy), en un bloque "Del club" justo debajo del próximo entreno. Son las mismas pantallas que ve el admin
- Nueva tabla `permisos` y función `puede(seccion)` (`app/db/17_permisos.sql`): todas las políticas RLS pasan de `es_staff()` / `es_admin()` a la llave que les corresponde
- El disparador `bloquear_campos_de_club()` deja pasar a quien lleva el roster, pero el **rol sigue siendo solo del admin**: un delegado no puede ascender a nadie, ni a sí mismo
- `resolver_solicitud()` pasa a pedir la llave del roster; `aplicar_importe_cuota()`, la de tesorería
- La consola completa queda para el rol `admin`. El rol `staff`, que nunca se usó, ya no da acceso por sí solo: ahora se dan secciones
- Apagada la marca de agua del dorsal cuando un jugador está dentro de una sección del club: ahí no es su ficha, y estorbaba para leer cifras

**Por qué:**
En un club la responsabilidad no viene en bloque: uno lleva el material, otra la
tesorería, otro pone los avisos, y ninguno necesita lo demás. Con dos roles había que
elegir entre no delegar nada o dar las llaves enteras. Ahora se da exactamente lo que
alguien lleva, y quien lo impone es Postgres: un delegado del material que se ponga a
hacer peticiones a mano no saca ni una cuota.

**Pendiente en Supabase:** ejecutar `13_permisos_funciones.sql`, `15_competiciones.sql`, `16_estadisticas_visibles.sql` y `17_permisos.sql`, en ese orden.

## [2026-09-05] — Liga: la clasificación se calcula sola

**Qué se hizo:**
- Rehecha la sección de Liga alrededor de dos ideas: primero los equipos que juegan la competición, después los partidos
- La clasificación deja de teclearse. Se calcula desde los resultados (`clasificacion` pasa de tabla a vista): jugados, ganados, empatados, perdidos, puntos a favor y en contra, diferencia y puntos
- Se apuntan **todos** los partidos de la liga, no solo los nuestros: sin los de los demás entre ellos la tabla no puede salir
- Puntos por victoria y por empate configurables por competición, porque no todas las federaciones puntúan igual
- Nuestros partidos ya no se escriben dos veces: al apuntar uno en el que jugamos, se crea solo en el calendario con rival, campo y local/visitante, y desde ahí siguen funcionando pasar lista y las estadísticas por jugador
- El marcador se sincroniza en los dos sentidos: se toque en la liga o en la pantalla del partido, la tabla se entera
- Las estadísticas se apuntan donde se apunta el resultado: al guardar un partido nuestro con marcador, se abre directamente la lista de jugadores; y queda un botón en el partido para volver a ellas. Extraídas a `app/js/vistas/stats-partido.js`, compartidas con la pantalla del partido
- Añadido "Pases interceptados" en las estadísticas de ataque, la INT del que lanza (se llama distinto que la de defensa para que en la misma lista se sepa cuál es cuál). Sin migración: la tabla de estadísticas guarda una fila por concepto, así que añadir uno es editar una lista
- Nueva tabla `equipos_competicion` y `partidos_competicion` (`app/db/15_competiciones.sql`, reescrito); retirada la vista `balance_competicion`, que ahora es la fila de la tabla

**Por qué:**
Una clasificación escrita a mano envejece: se copia de la federación una vez y a la
tercera jornada ya contradice a los resultados que la propia app tiene apuntados. Metiendo
los partidos —que es lo que uno mira igualmente— la tabla no puede estar mal.

**Pendiente en Supabase:** ejecutar `13_permisos_funciones.sql`, `15_competiciones.sql` y `16_estadisticas_visibles.sql`.

## [2026-09-04] — App del equipo: plan y consola de gestión (fase 1A)

**Qué se hizo:**
- Decidido el alcance de la app tras concretar público (plantilla y staff), dolores a resolver y disposición a mantenerla; documentado en `docs/app-plan.md`
- Elegido el stack: PWA vanilla en `corunaatlantics.com/app/` + Supabase free, coste 0 € y sin tiendas de apps
- Reordenadas las fases al pedir el usuario una consola de gestión propia: la fase 1A pasa a ser el panel de admin, porque aporta valor aunque ningún jugador instale la app
- Escrito el esquema de base de datos (`app/db/01_schema.sql`): temporadas, perfiles, cuotas, pagos, documentación con caducidades y tutores legales previstos para categoría base
- Escritas las políticas RLS (`app/db/02_rls.sql`): los datos económicos solo los ve el rol admin, impuesto por Postgres y no por la interfaz
- Construida la consola: panel diario, roster con control de dorsales, cuotas con pagos fraccionados y exentos, documentación con semáforo y exportación a CSV
- Añadido `app/demo.html` con 18 jugadores inventados, para ver la app sin crear cuenta en Supabase
- Generados los iconos de la PWA a partir del logo circular
- Añadida la tesorería completa (`app/db/04_tesoreria.sql` + `app/js/vistas/tesoreria.js`): saldo de temporada, ingresos separados entre cuotas y otros, desglose de gastos por categoría y exportación a CSV
- Evitado el doble conteo del dinero: `movimientos` excluye las cuotas por restricción de la base de datos, y el resumen las suma desde `pagos`
- Rediseñada la entrada de la app: la primera pantalla pasa a ser un menú de baldosas sin cifras de dinero, con chinchetas que solo indican cuántas cosas hay pendientes; el panel de cifras queda como "Resumen"
- Incorporados los logos del club a la interfaz: el **logotipo principal** (`avatar Sin fondo.png`) preside el menú y el login, y el tridente queda como filigrana tenue del resto de pantallas (`app/img/`, versiones sin fondo y en WebP)
- Dado carácter visual a la app: fondo con líneas de yardas al 3,5 % y resplandor de focos, oro para las áreas de dinero y teal para las de personas, filo de luz en las tarjetas para separarlas de las filas de lista, indicador de pestaña activa, rótulos con marca dorada, cifras con `tabular-nums` y entrada escalonada respetando `prefers-reduced-motion`
- Movidos los Ajustes de la barra inferior al engranaje de la cabecera, para que cinco pestañas sigan siendo cómodas en un móvil estrecho

- Añadido el calendario (`app/db/05_calendario.sql`): horario semanal que genera los entrenos, más sesiones sueltas y partidos con rival
- Añadido "pasar lista" para el staff: un toque en la fila cicla presente / falta / justificado y guarda al momento, con pintado optimista para que vaya al ritmo del dedo
- Añadida la pantalla de disponibilidad, que cruza lesiones, licencia, seguro y reconocimiento médico y agrupa en puede jugar / con pegas / no puede; el dinero queda deliberadamente fuera
- Añadido contacto de un toque en la ficha (llamar y WhatsApp), contacto de emergencia destacado y porcentaje de asistencia por jugador
- Añadido el recordatorio de cuota individual por WhatsApp, con el mensaje escrito y el envío en manos del usuario

- Añadida la app del jugador (`app/db/06_jugador.sql` + vistas `jug-*`): Hoy con confirmación de asistencia y recuento de confirmados, Agenda, Equipo y Mi ficha con su papeleo y su cuota
- Separadas `confirmacion` (la escribe el jugador) y `estado` (la escribe el staff pasando lista), con un disparador que impide a un jugador marcarse presente
- Añadida la vista `companeros`, que expone solo nombre, dorsal y posición
- El armazón monta un mapa de pantallas distinto según el rol; eliminada la pantalla de "sin permisos", que ya no tiene sentido
- Añadido a la vista previa un interruptor para alternar entre staff y jugador

- Personalizada la app del jugador: su dorsal en hueco ocupando el fondo de sus pantallas, chapa con dorsal, posiciones y unidad, y aviso cuando la sesión no es de su unidad
- Centralizadas en `ui.js` las listas de posiciones por unidad, que estaban repetidas en tres vistas

- Añadido el bloqueo biométrico opcional (`app/js/cerrojo.js`): Face ID, huella o código del dispositivo para abrir la app, vía WebAuthn y por dispositivo, con salida de emergencia por correo
- Descartado el reconocimiento facial para pasar lista: dato biométrico de categoría especial, desproporcionado frente a tocar un nombre en una lista, y con categoría base a la vista

- Añadido el registro de jugadores con aprobación (`app/db/07_registro.sql`): pantalla de entrada con dos caminos, formulario de ficha completa, estado pendiente y pantalla de solicitudes para aprobar o rechazar
- Cerrado el agujero de que cualquiera con el enlace se convirtiera en jugador con acceso: el estado de acceso va en columna aparte del deportivo y las políticas de calendario, temporadas y compañeros exigen estar aprobado
- Las altas hechas por el club desde Roster entran aprobadas sin pasar por solicitud

- Validado todo el SQL con el parser real de PostgreSQL (libpg_query): 152 sentencias sin errores de sintaxis
- Corregido que el disparador que impide a un jugador tocar campos del club se aplicara también a los disparadores del sistema, lo que revertía el enlace de una ficha con su cuenta recién creada
- Corregido que una solicitud sin aprobar recibiera ya cuota y ficha de documentación, y apareciera en el roster como si fuera plantilla
- Añadido `app/db/00_instalar.sql`, generado, para montar la base de datos de una sola pegada

- Añadido que el jugador elija su dorsal (`app/db/08_dorsales.sql`): rejilla de 0 a 99 en Mi ficha con los ocupados marcados, solo para aprobados, y el bloqueo garantizado por el índice único

- Separado "quitar el acceso" de "dar de baja" y de "borrar": quitar el acceso impide entrar en la app sin tocar el histórico, y es reversible con un toque
- Sustituido el error técnico de "tu cuenta no tiene ficha asociada" por una pantalla que explica qué ha pasado y a quién dirigirse
- Documentado en el README el borrado completo para una petición de RGPD: la ficha desde la app y la cuenta desde el panel de Supabase

- Añadido el tablón de avisos (`app/db/09_avisos.sql`): publicación desde el staff, dirigible a una unidad, urgentes fijados arriba, y registro de quién lo ha leído con la lista de quién no
- Añadido el inventario de material (`app/db/10_material.sql`): piezas por tipo, entregas y devoluciones con estado y fianza, y aviso de lo que está en manos de gente que causó baja
- Añadido un QR del enlace de la app en Solicitudes, para repartirla en un entreno de una vez
- La pantalla Hoy del jugador abre con una franja de avisos sin leer, por encima del próximo entreno

- Añadido `aplicar_importe_cuota` (`app/db/11_importe_cuota.sql`): permite fijar el precio de la cuota después de que la gente ya se haya registrado, poniendo al día las cuotas que quedaron a cero sin tocar las que tienen pagos, importe propio o exención

- Cambiado el icono de la app al Poseidón: es el que mejor aguanta el tamaño de un icono y hace que la pantalla de inicio y la portada de la app hablen el mismo idioma

- Simplificada la puesta en marcha (`app/db/12_arranque_automatico.sql`): el instalador crea ya una temporada y la primera cuenta que entra en la app se convierte en administradora, así que sobra el paso manual de nombrarse admin desde el editor SQL

- Revisión exhaustiva del proyecto. Corregido que `hoyISO()` calculara la fecha en UTC: en España, entre medianoche y las dos, el entreno del propio día se contaba como pasado y desaparecía de "próximos"
- Cerradas dos funciones que quedaban expuestas como llamada remota sin comprobar quién llamaba (`app/db/13_permisos_funciones.sql`)
- Endurecidos otros dos sitios donde el ancho podía apretar: las tiras de la pantalla del jugador y las etiquetas de la barra de pestañas en pantallas estrechas
- Quitadas cuatro importaciones sin usar

- Añadida la equipacion del club (`app/db/14_tienda.sql`): productos con foto, descripcion, precio y tallas; el jugador pide su talla desde la app y el staff ve cuantas encargar de cada una y quien ha pagado
- Las fotos se suben al almacenamiento propio de Supabase, en un bucket publico donde solo el staff puede escribir
- Comparada la app con Clupik: su plan gratuito corta en 50 deportistas y deja entrenamientos y asistencia en el plan de 39 euros al mes

- Añadidas competiciones, clasificación y estadísticas (`app/db/15_competiciones.sql`): la tabla de la liga se teclea porque la app solo conoce nuestros partidos, y el balance propio sí lo calcula
- Las estadísticas van en filas y no en columnas, así que añadir un concepto nuevo es una línea en `ui.js` y no una migración
- Catálogo pensado para flag y para lo llamativo: TD, pases de TD, recepciones, conversiones, intercepciones, banderas, sacks y TD defensivos
- El resultado del partido se apunta en su propia pantalla, y desde ahí se meten los números de cada jugador

- Los jugadores ya ven la clasificación de la liga y las estadísticas (`app/db/16_estadisticas_visibles.sql`); meterlas sigue siendo cosa del staff
- La pestaña Equipo del jugador pasa a tener tres vistas —plantilla, clasificación y números— en vez de una sexta pestaña que no cabía abajo

- Recortado el catalogo de estadisticas a cinco conceptos: TD, pases de TD, intercepciones, sacks y TD defensivos

- Depurada la consola de quince pantallas a nueve: Resumen se funde con el menu, Cuotas y Tesoreria pasan a ser Dinero, Competiciones y Estadisticas pasan a ser Liga, Solicitudes entra dentro de Roster y la disponibilidad se consulta desde el propio partido
- La barra de abajo pasa a definirse en una lista propia (TABS_STAFF / TABS_JUGADOR) en vez de deducirse del orden del mapa de rutas

**Archivos nuevos:**
- `app/` completo (HTML, CSS, JS, SQL, iconos, README)
- `docs/app-plan.md`

**Archivos modificados:**
- `docs/decisiones.md`, `CHANGELOG.md`

**Pendiente:**
- Crear el proyecto de Supabase y rellenar `app/js/config.js` (pasos en `app/README.md`)
- Fijar el importe de la cuota de la temporada
- Fase 1B: asistencia a entrenos y tablón de avisos

## [2026-09-01] — Web caída: certificado SSL de GitHub Pages

**Qué se hizo:**
- Diagnosticado el fallo de `corunaatlantics.com`: no estaba caída, GitHub Pages servía su certificado genérico `*.github.io` en vez de uno para el dominio, y Chrome lo bloqueaba con `ERR_CERT_COMMON_NAME_INVALID`
- Verificado que el DNS estaba correcto (A records a las 4 IPs de GitHub y `www` como CNAME a `luismi1702.github.io`): el fallo era solo del certificado
- Reprovisionado el certificado vía API de GitHub quitando y volviendo a asignar el custom domain; Let's Encrypt lo emitió en menos de un minuto
- Activado **Enforce HTTPS**, que estaba desactivado
- Verificado el resultado: certificado `CN=corunaatlantics.com` con SAN para `www`, válido hasta el 30-nov-2026, HTTP 200 en el dominio raíz y redirección 301 desde `http://` y desde `www`
- Causa probable: el certificado anterior era del 2 de agosto y falló la renovación automática de GitHub (~60 días)

**Archivos modificados:**
- Ninguno del repo; los cambios fueron en la configuración de GitHub Pages
- `CHANGELOG.md`, `docs/decisiones.md`, `CLAUDE.md`

**Pendiente:**
- Revisar el estado del certificado a finales de noviembre de 2026, antes de que expire el actual

## [2026-08-27] — Reel de entrenamiento y contacto con ESN

**Qué se hizo:**
- Montado pack de producción de vídeo en `videos/assets/`: endcard animado 3s, endcard estático (sirve de portada), 6 logos recortados al contenido y fuentes Anton + Barlow descargadas de Google Fonts
- Generados 5 overlays de texto en PNG transparente con Anton, para poder editar en móvil sin instalar fuentes
- Escrito `videos/GUION_REEL_HYPE.md`: timeline de 24s escena a escena, pasos de CapCut (PC y móvil), copy de Instagram y hashtags
- Reel de entrenamiento montado y publicado en Instagram por el usuario
- Redactado `docs/contacto-esn-coruna.md`: correo a ESN A Coruña en español e inglés, versión DM y mensajes de seguimiento
- Enviado DM a ESN A Coruña el 27/08 (registrado en el documento); correo pendiente de envío
- Reenfocado el mensaje a ESN por indicación del usuario: sin mencionar la refundación y sin hablar de gratuidad

**Archivos modificados:**
- `videos/GUION_REEL_HYPE.md` (nuevo)
- `videos/assets/` (nuevo: endcard, logos, fuentes, textos)
- `docs/contacto-esn-coruna.md` (nuevo)
- `docs/decisiones.md` (nuevo)
- `CLAUDE.md`

**Pendiente:**
- Archivar el Reel exportado en `videos/output/` como `2026-08-27_entreno-hype_reel.mp4`
- Rellenar días, hora y lugar de entreno en los textos de `docs/contacto-esn-coruna.md`
- Enviar el correo a ESN y valorar enviarlo también a la ORI de la UDC y residencias
- Si ESN no responde, recordatorio el 3 de septiembre
- Publicar el mismo vídeo en TikTok con uno o dos días de diferencia

## [2026-05-21] — Fuentes, móvil y ajustes visuales

**Qué se hizo:**
- Probadas y descartadas Russo One y Bebas Neue para el hero title; se quedó Bebas Neue
- Aumentado tamaño del título hero en desktop y móvil
- Arreglados efectos de lluvia/relámpago: movidos de `position:fixed` a `position:absolute` dentro del hero para que no sangren por debajo del footer
- Corregido layout móvil completo: mascota, botones, grids de secciones, gaps y paddings
- Corregido desbordamiento horizontal en móvil (`overflow-x: hidden` en `html` + `body`, `max-width: none` → `100%` en móvil)
- Eliminado `mix-blend-mode: multiply` de la mascota del hero (oscurecía la imagen)
- Restaurado tamaño correcto de la mascota en desktop (`max-width: none`)
- Mascota del hero movida un poco más a la izquierda (`translateX -80px`)

**Archivos modificados:**
- `index.html`

**Pendiente:**
- Ninguno (web considerada completa por el usuario)
