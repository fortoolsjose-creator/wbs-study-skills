# Superhuman: análisis con fuentes públicas

Fecha de la investigación: 3 de diciembre de 2026.
Método: lectura de páginas oficiales (sitio, blog de producto, centro de ayuda, DPA), reportes de prensa y reseñas de terceros. No se instaló la app, no se creó ninguna cuenta y no se capturó tráfico. La técnica de captura de paquetes del skill no aplica a un producto SaaS de terceros sin autorización.

Etiquetas de confianza: **[Fuente]** dato leído en una página oficial de Superhuman. **[Prensa]** reporte periodístico. **[Tercero]** blog, reseña o comparador. **[Inferencia]** conclusión mía. **[Vacío]** dato que no encontré o que no pude leer.

Aviso sobre las fuentes: la página superhuman.com/pricing devolvió solo código de seguimiento en mi lectura (carga con JavaScript), y la ficha de App Store dio error 404. Los precios vienen de páginas de terceros que citan la página oficial, y la calificación de App Store viene de una reseña de tercero.

## 1. Qué es "Superhuman" hoy

El nombre cubre dos cosas distintas.

1. **Superhuman Mail**, el cliente de correo rápido que fundó Rahul Vohra en 2014 [Tercero]. Funciona sobre una cuenta de Gmail o Outlook que el usuario ya tiene, como una capa de interfaz con atajos de teclado e IA. El buzón sigue siendo el de Google o Microsoft [Tercero].
2. **Superhuman, la empresa-suite.** Grammarly anunció la compra de Superhuman el 1 de julio de 2025, sin revelar el precio [Prensa: Reuters; Tercero]. En noviembre de 2025 la empresa combinada cambió su nombre de Grammarly a Superhuman. La suite incluye Grammarly, Coda (hoy "Docs"), Superhuman Mail y Superhuman Go [Tercero]. Anuncian más de 40 millones de usuarios y 50,000 organizaciones en toda la suite, y esa cifra abarca toda la suite [Tercero].

Datos de negocio del correo antes de la compra [Prensa: Reuters]: valuación de $825 millones en 2021, ingreso anual cercano a $35 millones, más de $110 millones levantados (IVP, Andreessen Horowitz entre otros), más de 100 empleados que se pasaron a Grammarly. Una página de directorio reporta "$30M/mes" de ingresos de Superhuman, que no cuadra con los $35 millones anuales de Reuters; no la uso.

Contradicción en una fuente: una página de Product School dice "adquisición por Grammarly en 2024" en un párrafo. Reuters y el análisis de digidai fechan el anuncio en julio de 2025, y tomo esa fecha.

## 2. Producto: qué hace, función por función

### 2.1 Núcleo de velocidad (el producto original)

- **Atajos de teclado.** Más de 100 atajos: E archiva, H pospone o recuerda, C redacta, R responde, J y K navegan [Tercero]. La paleta de comandos (Cmd+K en Mac, Ctrl+K en Windows) permite escribir la acción en lugar de recordar el atajo [Fuente: centro de ayuda lo usa para activar la IA; Tercero para la lista].
- **Split Inbox.** Divide el buzón en pestañas por tipo de correo, por ejemplo VIP, Notificaciones, Calendario o Equipo [Fuente]. Las divisiones son vistas sobre la misma cuenta [Tercero].
- **Archivar como "hecho".** El buzón se trata como una cola de tareas: archivar saca el elemento, posponer lo difiere y "Remind Me" lo regresa a una hora elegida [Tercero]. El objetivo declarado del producto es Inbox Zero [Tercero: podcast con Vohra].
- **Otras funciones:** programar envío, recordatorios, snippets (plantillas), calendario con "compartir disponibilidad", conversaciones compartidas y comentarios de equipo [Tercero].

### 2.2 Capa de IA (2024 a 2026)

Fuente principal: blog oficial "The next evolution of Superhuman AI" y la página de funciones.

| Función | Qué hace según Superhuman | Plan |
|---|---|---|
| Auto Labels | Clasifica cada correo entrante: por responder, en espera, solicitudes de reunión, marketing y más [Fuente] | Starter |
| Auto Archive | Archiva marketing, ventas en frío y avisos de redes sociales; siguen visibles bajo su etiqueta [Fuente] | Starter |
| Custom Auto Labels | El usuario escribe un prompt corto ("solicitudes de empleo") y crea su propia etiqueta y pestaña [Fuente] | Business |
| Write with AI | Convierte frases sueltas en un correo completo [Fuente] | Starter |
| Voz y tono | Adapta el estilo por destinatario con base en correos anteriores enviados a esa persona [Fuente] | Starter |
| Instant Reply | Propone un borrador de respuesta para cada correo [Fuente] | Starter |
| Auto Drafts | Redacta solo las respuestas a correos que necesitan seguimiento, usando calendario, correos previos y documentos conectados [Fuente]. Los borradores quedan como borradores normales en Gmail u Outlook y el centro de ayuda dice que nunca se envían solos [Tercero citando el centro de ayuda] | Business |
| Auto Reminders y Auto Follow Up | Si el correo necesita respuesta, programa el recordatorio y escribe el seguimiento cuando vence. El blog plantea como siguiente paso que Superhuman envíe en nombre del usuario [Fuente] | Starter y Business, sin detalle |
| Auto Summarize | Resume conversaciones [Fuente] | Starter |
| Ask AI | Búsqueda en lenguaje natural sobre correo, calendario y web [Fuente] | Business |
| Write with Voice | Dictado que produce un correo completo desde el móvil [Fuente] | [Vacío] |
| Agendar con un toque | Crea el evento con título, asistentes y mejor horario [Fuente] | Starter |
| Superhuman Mail MCP | Conector para usar el buzón desde Claude y otras herramientas de IA. Cada envío pide confirmación por defecto y existe modo de solo lectura [Fuente: página del conector para Claude] | Business y Enterprise |

Nota: la asignación de funciones a planes viene de comparadores. La lista de Business coincide en los cuatro comparadores que leí (Auto Drafts, Ask AI, Custom Auto Labels, MCP, HubSpot, Salesforce, Recent Opens). Uno agrega Pipedrive y Smart Send.

### 2.3 Superhuman Go (agente fuera del correo)

- Asistente de IA "proactivo": muestra sugerencias mientras el usuario escribe y entiende lo que hay en pantalla [Fuente: superhuman.com/plans/go].
- Se conecta a más de 100 apps, tiene una tienda de agentes y un SDK de agentes [Tercero; Fuente en parte].
- Agentes personalizados sin código en el plan Business, con "Agent Builder" visual, que corren mientras se escribe, por horario o al llegar un correo o mensaje de Slack [Fuente].
- Va incluido en la suite. Planes de Go: Free, Pro ($12 al mes por miembro anual, $15 mensual) y Business ($33 anual, $40 mensual) [Fuente: superhuman.com/plans/go para Pro; Tercero para Business].
- Anuncio de noviembre de 2026: asistente personal que se puede nombrar, agentes de Go dentro de Docs y de Mail, y SDK para socios. Declaran más de 1 millón de usuarios activos mensuales [Tercero: cifra de la empresa sin verificar].
- Límite técnico observado por un tercero: Go corre como extensión del navegador, así que su proactividad existe mientras la sesión del navegador está abierta [Tercero: Carly].
- Se declara explícitamente que ninguna acción ocurre sin aprobación del usuario [Fuente].

## 3. Precios (Superhuman Mail)

Precio por miembro al mes, en dólares [Tercero, varias páginas que citan superhuman.com/pricing; consistentes entre sí]:

| Plan | Pago anual | Pago mensual | Qué agrega |
|---|---|---|---|
| Starter | $25 ($300 al año) | $30 | Cliente, IA principal, Split Inbox, calendario, colaboración |
| Business | $33 ($396 al año) | $40 | Auto Drafts, Ask AI, MCP, Custom Auto Labels, HubSpot y Salesforce, Recent Opens |
| Enterprise | cotización | cotización | SSO, SCIM, panel de administración, analítica de equipo, gerente de éxito, sin tope de asientos |

- No hay plan gratis para Mail. La suite sí tiene un plan gratis que cubre Grammarly, Docs y Go [Tercero].
- Descuento por pago anual: 17% [Tercero].
- Tope de asientos: una fuente dice 25 asientos para Starter y Business, y otra dice que hasta 14 personas pueden estar bajo una cuenta de facturación anual. Las dos cifras no coinciden y no pude verificar la oficial.
- Startups elegibles pueden obtener Business gratis durante 12 meses para hasta 5 personas [Tercero].
- Un tercero estima que Starter se paga solo si ahorra unos 7 minutos de correo por semana a una hora valuada en $50. Es aritmética del tercero y depende de su supuesto.

## 4. Onboarding

Es el aspecto más estudiado de Superhuman.

- **Llamada 1 a 1 de 30 minutos** con un especialista de onboarding. Vohra la describe él mismo en el podcast de WorkOS: "one-to-one, 30 minute onboarding call with one of our onboarding specialists" [Fuente: dicho del CEO en podcast, fecha no verificada].
- **Contenido de la llamada** [Tercero, varias coincidencias]: enseñar atajos, configurar la cuenta, importar y limpiar el buzón hasta quedar cerca de Inbox Zero, y recoger datos de la encuesta de ajuste producto-mercado.
- **Lista de espera curada.** Vohra explica que la lista de espera permitió "curar las primeras cohortes" y optimizar el onboarding hasta que la retención fuera casi irrompible [Tercero: respuesta atribuida a Vohra en ceoinsider.io, de fiabilidad media].
- **Tamaño de la lista de espera:** 180,000, 400,000 y 550,000 según la fuente y el año [Tercero]. Corresponden a momentos distintos.
- **Versión empresarial:** identificar a un patrocinador ejecutivo y organizar una reunión general donde un vendedor experto demuestra el valor, y después reservar las sesiones 1 a 1 [Fuente: Vohra en WorkOS]. Vohra dice que no van a abandonar el 1 a 1.
- **Hoy en el centro de ayuda:** guías de "Getting started" para Mail, Go y Docs, un webinar semanal "Save Time with Superhuman AI" y la activación de IA con Cmd+K [Fuente].
- **Si la llamada sigue siendo obligatoria en 2026:** [Vacío]. El centro de ayuda ofrece webinar y guías para quien prefiere ir a su ritmo.
- **Marco de diseño de juego** que Vohra ha descrito [Tercero: resúmenes de entrevistas]: meta (Inbox Zero), tutorial (la llamada), control (atajos) y ritmo (velocidad). La imagen que aparece al llegar a Inbox Zero refuerza la sensación de logro [Tercero].
- **Números de la llamada** (28 minutos reales, especialista que aporta $650 mil de ARR al año, herramientas Calendly, Zoom, Typeform, Pocus): vienen de un blog de marketing que cita a medias First Round y no pude confirmarlos [Tercero, fiabilidad baja].

## 5. Cómo decide qué construir: el motor de ajuste producto-mercado

Fuente: entrevistas con Vohra (Viva Tech 2025, podcast de Product School, WorkOS).

1. Encuesta a usuarios con la pregunta de Sean Ellis: "¿Cómo te sentirías si ya no pudieras usar el producto?" y se mide el porcentaje que responde "muy decepcionado". La regla citada es 40%: las empresas que crecían rápido casi siempre superaban 40%, y las que batallaban quedaban abajo [Fuente: Vohra].
2. Segmentar a los que responden "muy decepcionado" para describir al usuario que ama el producto.
3. Analizar por qué lo aman y por qué los "algo decepcionados" no. Vohra dice que ignora la mayor parte de la retroalimentación para enfocarse en el cliente de altas expectativas, y que bastan unas 20 citas textuales para interpretar el patrón [Tercero: resumen de podcast].
4. Construir el mapa de ruta con la mitad de tiempo en lo que los usuarios aman y la otra mitad en lo que frena a los "algo decepcionados".
5. Repetir la encuesta cada trimestre.

Resultado reportado: 58% de "muy decepcionados" [Tercero: Omega Point; la cifra de arranque no la verifiqué aquí].

Cifras de eficacia: la empresa dice que sus usuarios "responden 72% más correos por hora" y "ahorran 4 horas a la semana", con un estudio de caso de una consultora grande [Fuente: Reuters recoge la primera cifra; el podcast recoge ambas]. Son mediciones de Superhuman sin estudio independiente.

## 6. Arquitectura y seguridad (lo que se puede inferir sin tráfico)

- **Infraestructura:** Google Cloud Platform. Claves con Cloud KMS, tráfico entre servicios protegido con ALTS, Google Kubernetes Engine, contenedores "distroless" [Fuente: DPA y blog de seguridad].
- **Autenticación:** OAuth2 delegado a Google o Microsoft. No guardan contraseñas [Fuente].
- **Certificaciones:** SOC 2 Tipo 2 e ISO 27001, con auditoría anual de terceros [Fuente: DPA de julio de 2026].
- **Subprocesadores:** el resumen de un tercero dice que incluyen a OpenAI y Anthropic [Tercero].
- **Dónde vive el correo:** hay dos afirmaciones que chocan.
  - El blog de seguridad (más antiguo) dice que el buzón "nunca se guarda en nuestros servidores" y vive en la máquina del usuario [Fuente].
  - El centro de ayuda actual dice que con Ask AI activado, Mail guarda los correos mediante un proveedor externo con SOC 2, cifrados en tránsito y en reposo [Fuente].
  - Lectura mía: la primera afirmación describe la versión anterior sin funciones de búsqueda con IA. Con Ask AI se necesita un índice del lado del servidor [Inferencia].
- **Retención de consultas de IA** [Fuente: centro de ayuda]: Write with AI no se almacena. Instant Reply y Auto Summarize se guardan 90 días para que reaparezcan al abrir el correo. Ask AI guarda consultas y respuestas para calidad y depuración. No se guardan calendario ni adjuntos, salvo el nombre del adjunto.
- **Entrenamiento con datos del usuario:** el centro de ayuda dice que ni Mail ni ningún proveedor entrena con los datos. La política de privacidad vigente desde el 6 de julio de 2026 dice que la información se usa para entrenar modelos de IA, con un control en la configuración de la cuenta [Tercero que resume la política]. Esto es una contradicción abierta: habría que leer la política completa para saber qué texto cubre cada plan. Para Business y Education, Go trae el entrenamiento apagado por defecto [Fuente].
- **HIPAA:** no firman BAA [Fuente: blog de seguridad, puede estar desactualizado].
- **Historial:** en 2019 la función de recibos de lectura generó críticas por rastrear ubicación y hora de apertura. Después la hicieron opcional [Tercero].
- **MCP:** el centro de ayuda indica que no hay registro específico del servidor MCP ni marca que distinga si una acción vino de una persona o de una herramienta [Tercero citando el centro de ayuda].

## 7. Reputación

- App Store: 4.6 con 3,750 calificaciones. Google Play: 4.5 con 744. Trustpilot: 2.0 con 13 reseñas, en noviembre de 2026 [Tercero]. No pude abrir la ficha de App Store para verificar.
- Críticas frecuentes en comparadores: precio alto, curva de aprendizaje de los atajos, y que la organización vive dentro de Superhuman y no se ve en la app nativa de Gmail o de Outlook en el teléfono [Tercero].

## 8. Por qué lo hace así

Todo este apartado es [Inferencia] apoyada en lo anterior.

1. **Vende velocidad para una persona que cobra caro por su tiempo.** El precio de $30 al mes solo se justifica con ahorro medible, y la llamada de 30 minutos obliga a que el usuario sienta ese ahorro el primer día.
2. **La llamada de onboarding es la forma de producir hábito.** Los atajos no se descubren solos. Sin la llamada, muchos usuarios abandonarían antes de formar memoria muscular.
3. **El precio escalonado empuja la IA que escribe por el usuario al plan Business.** Auto Drafts, Ask AI y las integraciones con CRM son lo que más valor percibido genera para equipos de ventas, y ahí está el salto de $25 a $33.
4. **Funcionar sobre Gmail y Outlook baja el costo de adopción.** No hay migración de datos. Esto limita lo que el producto puede inventar (las etiquetas de Superhuman no existen en Gmail), y por eso un competidor que trabaja dentro de Gmail gana en comodidad en el teléfono.
5. **La compra por Grammarly cambia el objetivo.** De ser el mejor cliente de correo pasa a ser la puerta del correo en una suite con agentes (Go) y documentos (Docs). El correo es el lugar donde se acumula el contexto de trabajo.

## 9. Qué se puede aprovechar para Zatu

Todo este apartado es [Inferencia]. Zatu es un sistema de gestión de rentas en México y Superhuman es un cliente de correo, así que traslado principios de diseño.

1. **Onboarding asistido.** Un administrador de propiedades que migra contratos, inquilinos y saldos desde Excel se parece al usuario que migra su buzón. Una sesión de 30 minutos donde se cargan sus primeros 5 contratos y se registra un primer cobro cubre el mismo objetivo que Inbox Zero: dejar al usuario con un resultado real el primer día. Vivook, de los productos de condominios que revisé, ofrece "migración asistida" y capacitación 1 a 1 en su proceso de alta, así que el mercado mexicano ya espera algo parecido.
2. **Encuesta de ajuste producto-mercado.** Con las preguntas de Sean Ellis más segmentación por tipo de cliente (propietario directo, administrador con varias propiedades). Es barata y no requiere desarrollo, solo un formulario cada trimestre.
3. **Recordatorio automático con borrador.** Auto Reminders de Superhuman programa el seguimiento y redacta el mensaje. La misma idea aplica a cobranza: el sistema detecta una renta vencida, propone el mensaje de WhatsApp o correo y espera un clic de aprobación. La auditoría de Zatu tiene motor de mora y WhatsApp Cloud API, lo que deja esta función cerca.
4. **Regla de "nada se envía sin aprobación" por defecto.** Superhuman la repite en Auto Drafts, MCP y Go. Para Zatu, aplicar esa regla a mensajes a inquilinos protege la relación comercial del cliente.
5. **Paleta de comandos para administradores que viven en el sistema.** Con 395 acciones de servidor en el código, una paleta de búsqueda ("registrar pago de [inquilino]") reduce clics sin cambiar el modelo de datos. Es una función de interfaz con costo moderado.
6. **Precios escalonados por valor de automatización.** El salto entre Starter y Business pone la IA y las integraciones en el plan alto. Zatu puede cobrar la automatización de cobranza o la conciliación en un plan superior, y dejar en el básico el registro de contratos y pagos.
7. **Cuidado con la privacidad.** Las contradicciones de Superhuman sobre almacenamiento y entrenamiento muestran el costo de no alinear la documentación con la política. Zatu maneja datos de inquilinos (identificaciones, ingresos) bajo la LFPDPPP, y el aviso de privacidad y la documentación deberían decir lo mismo.

## 10. Qué falta

- Precios y topes de asientos oficiales (la página de precios no cargó como texto). Se resuelve abriendo superhuman.com/pricing en un navegador.
- Si la llamada de onboarding sigue siendo obligatoria para cuentas nuevas.
- Texto completo de la política de privacidad vigente sobre entrenamiento de IA.
- Ficha de App Store (404 en mi lectura) y notas por país.
- Tasas reales de retención y de conversión de Starter a Business: no hay datos públicos.

## 11. Fuentes consultadas

- superhuman.com (pricing, plans, plans/go, mail/features/ai-native-email-client, mail/features/email-mcp/claude, legal/dpa)
- blog.superhuman.com (the-next-superhuman-ai, go-1-0, superhuman-soc-2-compliant-data-privacy)
- help.superhuman.com (inicio y "Superhuman AI Overview")
- Reuters vía Yahoo Finance: "Grammarly to acquire email startup Superhuman in AI platform push"
- Entrevistas con Rahul Vohra: Product School (podcast), WorkOS (podcast), French Tech Journal (Viva Tech 2025), Worklife, Scaling Your Startup
- Comparadores y reseñas de terceros: shipmail.to, usecarly.com, getinboxzero.com, academy.techpresso.co, dupple.com, toolradar.com, checkthat.ai, aayushjain.com, efficient.app, max-productive.ai, hyperclapper.com, digidai.github.io, flowjam.com, omegapoint.systems, waitlister.me, ceoinsider.io
