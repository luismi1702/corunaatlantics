# Inscribir jugadores y staff en la FEFA (Clupik)

Manual que pasó la federación el 22 oct 2026: `manual-clupik-licencias.pdf` (3 páginas).
Es el manual genérico de Clupik: las capturas son de otra federación (petanca catalana),
pero los menús son los mismos.

## Antes de empezar

En el correo del club tienen que estar los dos correos de Clupik. El que se titula
**"Registro completado con éxito"** trae la contraseña de la plataforma de la federación.

## Pasos

1. Entrar en https://clupik.pro/es/login y pulsar **Entrar como club**.
2. Ir a **Base de datos → Licencias** y pulsar el botón naranja **Crear licencia**.
3. Elegir una de las dos opciones:
   - **Crear perfil nuevo**: la persona nunca ha estado en la base de datos de la federación.
     Se meten todos sus datos personales.
   - **Seleccionar perfil existente**: ya estaba (otro deporte, otra competición o temporada).
     Se busca por nombre, apellidos o DNI y se selecciona.
4. Vale igual para jugadores que para cuerpo técnico (la licencia de staff, 85 €).

## Después

Cada licencia queda en la pestaña **En revisión** hasta que la federación compruebe los
datos y la valide; entonces pasa a **Validadas**. Las otras pestañas son Pendientes y
Canceladas. Hay también un botón de **Renovar licencias** para la temporada siguiente.

## La pantalla del equipo en la Liga Norte (FEFAPA)

Es otra pantalla, no la del manual: Panel de administración → Coruña Atlantics →
*Liga Norte de Flag Football Senior Mixta 26-27 (FEFAPA)*. Tiene un botón verde arriba
a la derecha, **Enviar a revisión**. Los jugadores se apuntan en **Participantes →
Deportistas → Crear participante**, y el staff en la pestaña **Cuerpo técnico**.

El 22 oct salían dos avisos en rojo:
- **Pendiente de pago: Equipo**, aunque los 400 € se pagaron por transferencia el 17 oct.
- **El número mínimo de jugadores por equipo es 5** (la plantilla estaba vacía).

### El formulario de "Crear participante → Crear perfil nuevo" (visto el 22 oct)

Cuatro pasos: Configuración (liga y equipo ya puestos) → Datos del participante
("Inscripción de jugador") → Datos de la licencia → Datos del perfil → Confirmación.

- **Licencia**: el desplegable mezcla licencias FEFA y FEFAPA. La **[FEFAPA] Licencia Mayor
  de Edad Flag** solo deja elegir clubes asturianos (Gijón Mariners, Oviedo Madbulls…), así que
  no vale para nosotros. La que encaja es **[FEFA] Licencia Nacional Flag Senior**: Tipo
  Deportista · Club *Coruña Atlantic* · Disciplina Flag football · Categoría Flag Senior ·
  Temporada 2026/2027 · Delegación FEFA.
- **Perfil**: formulario **[FEFA] Nacional** (hay otro "Extranjero"). Obligatorios: foto,
  nombre, apellidos, **email**, tipo y número de documento, caducidad, foto del frontal del
  DNI, sexo, fecha de nacimiento, nacionalidad y **teléfono**. Opcionales: domicilio,
  municipio, código postal, provincia y ciudad.
- La licencia FEFAPA pedía además los PDF de protección de datos y uso de imágenes, y deja
  subir un justificante de pago. Los tenemos en `fefapa/identidad/<jugador>/`.

### Jugadores con pasaporte (formularios mirados el 4 dic 2026, sin guardar nada)

- **[FEFA] Nacional**: tipo de documento DNI, Documento de identidad, NIE o **Pasaporte**.
  Pide además la caducidad del documento.
- **[FEFA] Extranjero**: tipo de documento Documento de identidad, NIE o **Pasaporte** (no
  sale DNI). Obligatorios: foto, nombre, apellidos, email, tipo y número de documento, sexo,
  fecha de nacimiento, nacionalidad, **Permiso de residencia** (archivo) y **Validez del
  permiso de residencia**. Opcionales: frontal del documento y teléfono. No pide caducidad.
- Reglamento de Flag 2026-27 de FEFAPA: el art. 6 remite a la FEFA para los extranjeros y el
  art. 27 admite DNI, NIE, pasaporte o carnet de conducir en la revisión del partido si la
  licencia no ha llegado.
- Extranjero con residencia concedida y la tarjeta todavía sin llegar: formulario
  **Extranjero**, tipo **Pasaporte** con el número del pasaporte. En "Permiso de residencia"
  va la resolución o el resguardo de la residencia, y en "Validez", su fecha de fin. Cuando
  llegue la tarjeta, se puede cambiar el documento del perfil al NIE.

### Inscritos el 22 oct 2026 (licencia FEFA Nacional Flag Senior)

Ocho jugadores y Luis. Datos sacados del documento, más el email y el móvil de la app. Si la foto
no es de carnet, recortarla (`foto-licencia.jpg`); si el documento está torcido, enderezarlo.

Trucos del formulario: al buscar "Atlantic" en Club sale también "[DEV] Atlantic Devils";
hay que buscar "Coru". Los desplegables fallan si se pulsan muy seguidos, así que hay
que revisar la pantalla de Confirmación antes de darle.

### 16 nov 2026: un jugador sin foto en la app

Mismo formulario y misma licencia. No había subido foto a la app, así que la foto del perfil
es un recorte de la del DNI (`foto-licencia.jpg`). Antes de crear el perfil, buscarlo por DNI en
"Seleccionar perfil existente": si no sale, "Crear perfil nuevo".

### Altas de diciembre de 2026

Tres jugadores más con la misma licencia (FEFA Nacional Flag Senior), desde Crear participante en la
plantilla de la Liga Norte: dos con el formulario [FEFA] Nacional y uno con el [FEFA] Extranjero.
Después del alta: pagar la licencia FEFA y la de FEFAPA y mandar las autorizaciones a FEFAPA.

- Buscar antes al jugador por su documento, por si ya tiene perfil.
- Las autorizaciones se firman con el ok de cada uno con `fefapa/firmar_fefapa.py` (fuera de git), en
  Segoe Script Bold (C:/Windows/Fonts/segoescb.ttf), por decisión de Luis.
- Los datos y papeles de cada jugador, fuera de git: `fefapa/` y `docs/privado/`.

## Lo que el manual no dice

- Qué documentos hay que subir (DNI, foto, reconocimiento médico) ni en qué formato:
  mirarlo en el formulario al crear la primera licencia y apuntarlo aquí.
- Cómo se paga la licencia (125 € por jugador: 85 de seguro + 40 de FEFA) ni si el pago
  va dentro de Clupik. Plazo: antes del 15 nov (ver `pendiente.md`).
