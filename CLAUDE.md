# Coruña Atlantics — Web

Web estática del equipo de fútbol americano de A Coruña. Refundación 2026.

## Hosting
GitHub Pages (repo luismi1702/corunaatlantics, rama master) con dominio propio
corunaatlantics.com via el archivo CNAME. El certificado SSL lo emite GitHub y ya ha
fallado al renovarse una vez; si la web da ERR_CERT_COMMON_NAME_INVALID el arreglo esta
en docs/decisiones.md (no es un fallo del codigo ni del DNS).

## Stack
HTML5 + CSS3 + Vanilla JS · Sin frameworks · 100% estático

## Regla de imágenes
Usar SIEMPRE las versiones sin fondo (transparentes) para logos y mascotas en la web.
Las versiones FONDO.png / CON FONDO.png son solo para uso fuera de la web.

## Identidad visual (rebranding mayo 2026)
Colores: Teal #4ECDC4 (web) / #038391 Riverwalk Teal (diseños nuevos: equipación, merch, redes, impresos; RGB 3,131,145, CMYK 85,33,38,4; sustituye al #006E82 desde oct 2026) · Gold #D4A843 · Ink #040d12 (fondo de la web; en la equipación el negro solo va en el pantalón de la local)
Tipografía: Anton (titulares) · Barlow Condensed (UI) · Barlow (cuerpo)
Hashtag: #WeAreAtlantics · Mascota: Poseidón (teal, tridente dorado)

## Archivos web
- index.html — landing principal
- patrocinio.html — dossier patrocinio (pendiente actualizar branding)
- app/ — app del equipo (consola de gestión + app del jugador), ver app/README.md
- docs/app-plan.md — plan del proyecto de la app
- docs/legal-reactivacion.md — checklist legal refundación
- docs/decisiones.md — registro de decisiones técnicas
- docs/pendiente.md — lo que tiene que hacer él a mano (Supabase, pruebas en el móvil)
- docs/contacto-esn-coruna.md — textos de contacto con ESN y universidades
- docs/liga-norte-reglas.md — reglas de clasificación, desempate y playoffs de la Liga Norte (FEFAPA) y cómo las aplica la app
- docs/subvenciones-diputacion-2027.md — ayudas de la Diputación de A Coruña 2027: bases, requisitos y plan (se va a por la FO103A; borradores en docs/privado/fo103a/)
- docs/colegios/ — sesiones de flag en colegios: plan, lista de centros, dossier PDF y correos
- docs/privado/ — fuera de git (el repo es público y la web sirve docs/): cuentas con nombres e importes y listas con correos de personas. Nunca datos personales en docs/ fuera de esta carpeta
- videos/GUION_REEL_HYPE.md — guión y flujo de montaje de Reels
- equipacion/ — bocetos de ropa: uniformes (generar.py), sudaderas y chándales (generar_ropa.py, rondas en rondaN/, definitivas con mejoras.py), varsity (generar_varsity.py) y renders/fichas para el proveedor (generar_render.py, ficha_proveedor.py); cfb27/ son plantillas PNG para las Custom Layers de los uniformes del Team Builder de College Football 27 (generar.py)
- monograma/ – monograma AC entrelazado estilo varsity. Elegido: Graduate a una tinta, en definitivo/ (definitivo.py, formas cerradas para bordar/serigrafiar, teal y blanco). generar.py saca las pruebas de color en svg/ y png/ y hoja.html
- playbook/ — playbook del club (generar.py saca el A4, la versión del móvil y app/js/playbook-datos.js; wristband.py y playsheet.py, las de ataque y defensa; wristband_grande.py, la de la muñequera de 17 × 12 cm); entrenos/ — hojas de entrenamiento para imprimir (fuera de git)
- redes/ — plantillas y posts de Instagram (fuera de git); índice en redes/LEEME.md, guía de marca en redes/guia-marca/
- scouting/ – análisis táctico de partidos desde vídeo (snaps, jugadores, zona u hombre); cómo usarlo y qué es fiable en scouting/LEEME.md. Los datos de cada partido van en scouting/partidos/ (fuera de git)

## Vídeos de fondo
- storm.mp4 — fondo principal (autoplay), el único que carga la web
- waves.mp4 — ya no se usa (87 MB, sin referencias)

## Logos archivados
logos-antiguos/ — branding anterior al rebranding de mayo 2026

## Regla de comunicación externa
En textos dirigidos fuera del club (correos, redes, patrocinadores) NO mencionar la
refundación ni que entrenar sea gratuito. Hablar de "nueva temporada". Motivo en
docs/decisiones.md.

## App del equipo
PWA estática en app/, servida en corunaatlantics.com/app/ con Supabase (plan free)
como base de datos. Dos caras según el rol: consola de gestión para el staff y app
para el jugador. El SQL va en app/db/ y se ejecuta en orden. Puesta en marcha y
decisiones de diseño en app/README.md y docs/app-plan.md.

Regla: los datos económicos y la documentación ajena los protege Postgres con Row
Level Security, nunca la interfaz. Si una pantalla necesita esconder algo, el
permiso va en app/db/02_rls.sql.

Regla: lo que se toque de la cabecera o de los bordes hay que probarlo con la app
INSTALADA en el móvil, no en Safari. La app usa viewport-fit=cover y la barra de
estado en translúcido, así que instalada se dibuja por debajo del reloj y de la isla
dinámica; en Safari la barra la pinta el navegador y el fallo no se ve. Para eso están
--safe-t y --safe-b.

## Cuánto comprobar
- Tras un cambio visual, míralo una vez en móvil y en escritorio, y arregla lo que falle. En algo grande, pide a un subagente nuevo que lo critique; dos rondas como máximo.
- En un retoque de texto o de color no hace falta comprobar nada más.
- Haz lo que se ha pedido. Si ves otras mejoras, apúntalas al final y no las toques.
- En permisos (app/db/02_rls.sql) y datos personales, comprueba todo lo que haga falta.
