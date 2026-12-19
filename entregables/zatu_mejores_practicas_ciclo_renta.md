# Mejores prácticas del ciclo completo de una renta, para Zatu

Esta es la consolidación de cinco investigaciones paralelas más la investigación previa de contratos.

## Cobertura y confiabilidad

- **Con documentación oficial leída:**
  - Buildium: recargos, renovación, depósito, reparto de servicios y portal.
  - DoorLoop: renovación, orden de trabajo, firma y portal.
  - AppFolio: flujo de renovaciones, a través de una copia del artículo oficial.
  - Fuentes oficiales de gobierno: tesis de la Suprema Corte, gov.uk, Código Civil alemán y la norma NOM-151.
- **Evidencia débil:**
  - Los créditos de Firecrawl se agotaron a mitad de la investigación. Se renuevan en unas 5 horas y 44 minutos.
  - Yardi, Entrata, Rent Manager, TenantCloud, RealPage, Arthur, OpenRent, RENOSY, Console y las plataformas europeas y latinoamericanas quedaron prácticamente sin documentación leída.
  - itandi, PropertyMe y Goodlord solo tienen páginas comerciales o resúmenes.
  - En México solo encontré a Houm (página de ayuda) y Nocali (blog).
- **Marcas usadas.** C significa comprobado en documentación oficial. M significa marketing, de página comercial o blog de proveedor. I significa inferencia mía. "Sin evidencia" significa que no la encontré.
- **Cifras fiscales y legales de México.** Vienen de blogs de facturación y de conocimiento general. Un contador debe validarlas con las leyes vigentes y la Resolución Miscelánea Fiscal 2026 antes de programarlas.

Las abreviaturas usadas son:
- **CFDI:** factura electrónica del SAT.
- **CLABE:** número interbancario de 18 dígitos.
- **SPEI:** sistema de transferencias entre bancos.
- **INPC:** índice de inflación.
- **LFPDPPP:** ley de protección de datos personales de particulares.
- **NOM-151:** norma que da validez de conservación a documentos electrónicos.

---

## 1. Publicar la vacante y atraer candidatos

Datos que se llenan solos: sin evidencia de pantallas. Por inferencia, dirección, recámaras y renta salen de la ficha del inmueble, y el usuario confirma renta y fecha de disponibilidad con un clic.

| Práctica | Quién | Evidencia | México | Esfuerzo |
|---|---|---|---|---|
| Publicar una vez y aparecer en varios portales (Zillow, Trulia, HotPads) | Zillow Rental Manager | [zillow.com/rental-manager/post-a-listing](https://www.zillow.com/rental-manager/post-a-listing/) (C) | Parcial: depende de convenios con portales locales, sin evidencia | Alto |
| Reserva de visitas automática | itandi (Japón) | [nota de prensa](https://adv.tokyo-np.co.jp/prtimes/article137297/) (M) | Sí | Medio |

Errores que evitan: capturar el mismo anuncio varias veces (I). Si se publican fotos o teléfonos, aplica el aviso de privacidad de la LFPDPPP.

## 2. Solicitud, identidad, ingreso y referencias

Se llenan solos el historial de crédito, los registros públicos y el ingreso leído del banco (AppFolio y Goodlord). Se confirman con un clic el nombre legal tal como aparece en la identificación y las fechas.

| Práctica | Quién | Evidencia | México | Esfuerzo |
|---|---|---|---|---|
| Solicitud que no se puede enviar incompleta | AppFolio | [blog oficial](https://www.appfolio.com/blog/tenant-screening) (C) | Sí | Bajo |
| Revisión por niveles con tablero de avance en tiempo real | Goodlord | [página de referencias](https://www.goodlord.com/letting-agent-solutions/tenant-referencing) (C) | Sí, adaptado a buró, ingreso y referencias | Medio |
| Ingreso leído del banco | Goodlord, AppFolio | mismas páginas (C y M) | Parcial: la banca abierta en México es limitada (I) | Alto |
| Proceso formal para que el inquilino corrija datos erróneos | AppFolio | [appfolio.com/consumer](https://www.appfolio.com/consumer) (C) | Sí, similar a los derechos de acceso y rectificación de la ley de datos | Bajo |
| Solicitud directa a la aseguradora de renta, con orden de turnos | itandi | [ayuda itandi](https://support.itandi.co.jp/management/212850130220) (C) | Sí, análogo a la póliza jurídica | Alto |

- **Sensación de simple:** un resultado con bandera visible en lugar de documentos sueltos.
- **Errores que evitan:** solicitudes incompletas y criterios inconsistentes entre candidatos.
- **México:**
  - La póliza jurídica de Houm cuesta el 50% de una renta más IVA ([ayuda Houm](https://help.houm.com/mx/articles/330/cual-es-el-valor-de-la-poliza-juridica), C).
  - La consulta a buró necesita autorización del candidato (artículo 28 de la ley de sociedades de información crediticia, fragmento de tercero, confianza media).
  - La ley de datos personales cambió en marzo de 2025 y la autoridad pasó a la Secretaría Anticorrupción y Buen Gobierno. Las fuentes que lo confirman son secundarias, así que debe validarse.
  - El aval es costumbre local sin equivalente en EE.UU. ni Reino Unido.

## 3. Contrato, plantillas y firma

Se llenan solos inquilino, propiedad, unidad, renta, depósito y fechas. Con un clic se confirman renta, depósito, plazo y fecha de inicio.

| Práctica | Quién | Evidencia | México | Esfuerzo |
|---|---|---|---|---|
| Campos de autollenado elegidos de una lista desde la plantilla | DoorLoop | [campos de firma](https://support.doorloop.com/en/articles/8346443-electronic-signature-template-fields-overview) (C) | Sí | Medio |
| Plantilla como "paquete" de varios documentos, con ~50 campos y campos personalizados con tipo | Buildium | [guía eSignature](https://help.buildium.com/hc/s/article/esignature-for-leasing) (C) | Sí | Medio |
| Distinguir visualmente campos automáticos de manuales | AppFolio | [tutorial de tercero](https://www.apmhelp.com/educational-videos/appfolio-tutorials-ep-16-leasing) (C) | Sí | Bajo |
| Tres vías de firma: electrónica, fuera de la plataforma o "ya firmado" | DoorLoop | [contrato de renovación](https://support.doorloop.com/en/articles/10203405-create-a-renewal-contract-for-a-lease) (C) | Sí | Bajo |
| Firma por liga con evidencia (PDF, quién y cuándo, constancia NOM-151) | Nocali (modelo local) | [blog](https://nocali.mx/blog/contrato-de-arrendamiento-digital) (M) | Sí | Medio |
| Detectar datos fijos de otro inquilino, campos vacíos o cláusulas repetidas | Ninguna de las plataformas revisadas | sin evidencia | Sí | Medio |

- **Errores que evitan:** Buildium exige un campo que no sea fecha por firmante y valida el formato de los campos personalizados.
- **México:**
  - El arrendamiento debe constar por escrito (artículo 2406 del Código Civil Federal) y la firma electrónica puede cumplir esa forma. Estas citas vienen de Nocali y deben confirmarse con el código civil del estado.
  - La NOM-151 está comprobada en el [Diario Oficial](https://dof.gob.mx/normasOficiales/6499/seeco11_C/seeco11_C.html).
  - El pagaré sigue en papel en la práctica (M).

## 4. Entrega del inmueble e inventario

Se llenan solos la fecha y hora de cada foto y la estructura de cuartos, que se reutiliza en la salida. El inquilino confirma con su firma. No encontré pantallas concretas de ningún producto.

| Práctica | Quién | Evidencia | México | Esfuerzo |
|---|---|---|---|---|
| Fotos con fecha y hora automática dentro del informe | Inventory Hive (Reino Unido) | [Propertymark](https://www.propertymark.co.uk/resource/why-inventory-reports-are-agents-1-defence-in-deposit-disputes.html) (C, artículo firmado por el proveedor) | Sí | Bajo |
| Firma digital del inquilino con espacio para comentarios | Inventory Hive | misma URL | Sí | Medio |
| Misma estructura de cuartos en entrada y salida | Inventory Hive | misma URL | Sí | Medio |
| Descripciones objetivas en lugar de "buen estado" | Inventory Hive | misma URL | Sí | Bajo |

- **Errores que evitan:** informes sin firma, fotos borrosas o ausentes, y formatos dispersos en PDF y hojas de cálculo.
- **México:** no hay fuente local sobre valor probatorio. La práctica es razonable (I).
- **Otras plataformas:** sin evidencia para DoorLoop, AppFolio, Buildium, Yardi, Entrata, itandi y RENOSY.

## 5. Cobro de renta y conciliación bancaria

La asignación del pago al contrato es automática con una cuenta única (M). Sin evidencia de cómo las plataformas sugieren coincidencias.

| Práctica | Quién | Evidencia | México | Esfuerzo |
|---|---|---|---|---|
| Número de cuenta único por inquilino, para que el pago se asigne solo | Goodlord | [página de cobro](https://www.goodlord.com/product/rent-collection) (M) | Sí, equivale a una CLABE por contrato | Medio |
| Tablero pendiente, próximo y pagado | Goodlord | misma URL (M) | Sí | Bajo |
| Bitácora de transacciones y cobranza enviada | Goodlord | misma URL (M) | Sí | Bajo |
| Pago en efectivo en tiendas | Buildium con PayNearMe | [blog](https://www.buildium.com/blog/accepting-rents-in-cash-hidden-costs/) (M) | Sí, como OXXO | Medio |
| Cobro automático por débito bancario | GoCardless | [guía](https://gocardless.com/en-us/guides/posts/how-do-automated-rent-payments-work) (fragmento) | Parcial: domiciliación | Alto |

- **Error que evitan:** la referencia mal escrita por el inquilino (Goodlord, M).
- **México:** SPEI, cobro por QR del Banco de México (CoDi y DiMo), domiciliación y banca abierta quedaron sin investigar en fuentes oficiales.

## 6. Moras, recordatorios y cobranza

Es el proceso con mejor evidencia. El recargo se calcula solo, y el usuario confirma la sobrescritura de política en un contrato o la condonación.

| Práctica | Quién | Evidencia | México | Esfuerzo |
|---|---|---|---|---|
| Recargo por cargo con gracia propia, sin contaminar cargos nuevos | Buildium | [Customize Late Fees](https://help.buildium.com/hc/s/article/Customize-Late-Fees) (C) | Sí | Medio |
| Recargo solo sobre el saldo vencido tras pagos parciales | Buildium | misma URL (C) | Sí | Medio |
| Tope configurable al recargo | Buildium | misma URL (C) | Sí, y recomendable por la tesis sobre usura | Bajo |
| Política global con sobrescritura por propiedad o contrato | Buildium | misma URL (C) | Sí | Medio |
| Recordatorio desde 3 días antes y bitácora | Goodlord | página de cobro (M) | Sí | Bajo |

- **Sensación de simple:** una pantalla global con valores por defecto, y el recargo aparece como un cargo normal.
- **México:** la tesis aislada I.5o.C.97 C ([Semanario Judicial](https://sjf2.scjn.gob.mx/detalle/tesis/2014358), C) limita intereses y penas convencionales en arrendamiento por la prohibición de usura. Es criterio de un tribunal colegiado y no obliga como jurisprudencia. El tope y el cálculo visible en el estado de cuenta son recomendables.

## 7. Mantenimiento y proveedores

Se llenan solos propiedad y unidad. El dinero (renglones de piezas y mano de obra) se captura a mano. El único tope documentado es un interruptor manual "Aprobado por el dueño".

| Práctica | Quién | Evidencia | México | Esfuerzo |
|---|---|---|---|---|
| Orden de trabajo con un solo campo obligatorio y costos tras interruptores | DoorLoop | [crear orden](https://support.doorloop.com/en/articles/6322778-create-a-work-order) (C) | Sí | Bajo |
| Crear la orden desde la solicitud del inquilino | DoorLoop | misma URL (C) | Sí | Bajo |
| Foto y guía de autoayuda antes del ticket; todo con fecha y hora | Fixflo | [blog 2017](https://www.fixflo.com/blog/5-simple-steps-to-improve-your-repairs-process) (M) | Sí | Medio |
| Triaje y asignación con inteligencia artificial bajo supervisión humana | AppFolio | [mantenimiento](https://www.appfolio.com/property-manager/maintenance) (M) | Parcial: riesgo en urgencias | Alto |
| Tope de gasto con aprobación automática del dueño | Ninguna verificada | sin evidencia | Sí (I) | Medio |

- **México (I):**
  - Muchos proveedores no dan factura, así que conviene una opción de "recibo simple" que avise al dueño que el gasto no es deducible.
  - Hay que separar el desgaste por uso del mal uso, y un abogado debe validar la base legal por estado.
  - Las fotos del inquilino son datos personales.

## 8. Comunicación dueño–inquilino

La solicitud nace ya ligada al contrato del inquilino (Buildium, C).

| Práctica | Quién | Evidencia | México | Esfuerzo |
|---|---|---|---|---|
| Dos tipos de mensaje: mantenimiento o consulta general | Buildium | [Resident Center](https://buildium.my.site.com/HC/s/article/Resident-Center) (C) | Sí | Bajo |
| Anuncios del administrador con copia por correo | Buildium | misma URL (C) | Sí | Bajo |
| Sello de fecha y hora en cada mensaje | Fixflo | blog 2017 (M) | Sí, clave contra WhatsApp disperso | Bajo |
| WhatsApp como entrada que crea la solicitud | Ninguna verificada | sin evidencia | Sí, alta prioridad (I) | Medio |

## 9. Renovación e incrementos

Se llenan solos la renta actual, la fecha de vencimiento y los nombres legales. Con un clic se confirman renta nueva, inicio y vigencia (I). Ninguna plataforma documenta una tabla "antes y ahora".

| Práctica | Quién | Evidencia | México | Esfuerzo |
|---|---|---|---|---|
| Oferta con hasta 5 opciones; el inquilino acepta desde su portal | DoorLoop | [oferta](https://support.doorloop.com/en/articles/10099793-create-and-send-a-renewal-offer-for-a-lease) (C) | Sí | Medio |
| Aumento por % o monto, fecha límite y recordatorio 7 días antes | AppFolio | [flujo oficial (copia)](https://www.scribd.com/document/1010464533/AppFolio-s-Renewals-Flow-1754184012364) (C) | Sí | Medio |
| Reporte con cuánto subió la renta frente al contrato anterior | AppFolio | misma fuente (C) | Sí | Bajo |
| Lista de contratos que vencen en 120 días y ofertas en lote; al renovar pasan saldos, depósito y archivos | Buildium | [renovar](https://help.buildium.com/hc/s/article/How-to-renew-a-lease) (C) | Sí | Medio |
| Tope parametrizable con espera mínima: máximo 20% en 3 años, un año entre aumentos | Alemania | [§558 BGB](https://www.gesetze-im-internet.de/bgb/__558.html) (C) | Sí, en CDMX | Medio |
| Aviso con el cálculo del nuevo monto | Hackensack, NJ | [reglamento](https://ecode360.com/13166925) (fragmento) | Sí | Bajo |

- **México:**
  - La Suprema Corte declaró constitucional el artículo 2448 D del Código Civil de CDMX, que limita el aumento de renta de vivienda a la inflación anual del Banco de México ([El Universal](https://www.eluniversal.com.mx/metropoli/la-scjn-valida-tope-para-subir-rentas-de-casas/), prensa, 26/2/2026).
  - Dos notas dan porcentajes distintos y ninguna es oficial. El tope vigente debe leerse en Banxico o INEGI.
  - La reforma de 2024 exige registrar contratos en CDMX en un plazo de 30 días ([Canaco](https://www.canacosolucioneslegales.com.mx/reformas-al-cc-y-ley-de-vivienda/)).
  - Fuera de CDMX no encontré topes.

## 10. Salida, revisión y devolución del depósito

Se llenan solos el saldo del depósito, lo recibido, lo retenido y los nombres legales. El usuario captura los cargos y confirma su aplicación.

| Práctica | Quién | Evidencia | México | Esfuerzo |
|---|---|---|---|---|
| Flujo de 6 pasos: inspección, cargos, aplicar depósito, reembolsar, estado final, dar de baja | Buildium | [pasos](https://help.buildium.com/hc/s/article/Suggested-steps-when-ending-a-lease-1557494405644) (C) | Sí | Medio |
| Reporte con cuatro cifras: Recibido, Retenido, Reembolsado, Actual | Buildium | [reporte](https://help.buildium.com/hc/s/article/Security-Deposit-Tracking) (C) | Sí | Bajo |
| Disputa gratuita basada en evidencia de ambas partes; devolución en 10 días tras el acuerdo | Reino Unido | [gov.uk](https://www.gov.uk/tenancy-deposit-protection/disputes-and-problems) (C) | Parcial: no hay esquema equivalente | Alto |
| Presencia en la inspección y fotos como evidencia | Guía japonesa (vía municipio) | [Ushiku](https://www.city.ushiku.lg.jp/kouhoushi/2007_03_01/p12syohi.htm) (fragmento) | Sí | Bajo |

- **Error que evitan:** retener un depósito en el sistema no mueve el dinero del banco, y Buildium lo advierte.
- **México:** sin fuente oficial sobre plazos del depósito o acta de entrega. Lo propuesto es inferencia que requiere validación legal.

## 11. Reportes y estado de cuenta del dueño

Todo sale del libro contable. El estado debe dejar claro qué dinero ya llegó al banco y cuál sigue en tránsito (I, a partir de los filtros de pago al dueño de Buildium).

| Práctica | Quién | Evidencia | México | Esfuerzo |
|---|---|---|---|---|
| Estado por dueño o portafolio con imprimir, correo y descarga | Buildium | [owner statement](https://help.buildium.com/hc/s/article/Rental-owner-statement-1557494407490) (fragmento) | Sí | Bajo |
| Pago al dueño separado, con filtros por saldo y cobros pendientes | Buildium | Rental Owner Draw (fragmento) | Sí | Medio |
| Estado final al cerrar una propiedad | Buildium | [cierre](https://help.buildium.com/hc/s/article/Closing-out-a-rental-property-1557495464749) (fragmento) | Sí | Bajo |
| Exportar a PDF, Excel o CSV | Buildium | [flujo de efectivo](https://help.buildium.com/hc/s/article/Cash-flow-statement-report-1557494824125) (fragmento) | Sí | Bajo |

AppFolio solo tiene descripciones de terceros. Sin evidencia oficial de AppFolio, PropertyMe y Console.

## 12. Contabilidad, impuestos y facturación

El monto, el periodo y el cálculo de impuestos se llenan solos (I). Con un clic se confirman el RFC, la razón social, el código postal fiscal y el régimen del receptor, copiados de su constancia de situación fiscal.

| Práctica | Quién | Evidencia | México | Esfuerzo |
|---|---|---|---|---|
| Un solo software por obligación fiscal | Reino Unido (Making Tax Digital) | [gov.uk](https://www.gov.uk/guidance/choose-the-right-software-for-making-tax-digital-for-income-tax) (C) | Sí | Medio |
| Validar RFC, razón social, código postal y régimen antes de timbrar | Sin proveedor identificado | sin evidencia de pantallas (regla de CFDI 4.0, I) | Sí, obligatorio | Bajo |
| Calcular IVA y retenciones según el tipo de inquilino | Calculadoras mexicanas | [Heru](https://www.heru.app/calculadoras/factura-arrendamiento/) (M) | Sí | Medio |
| Paquete anual de fin de año fiscal para el dueño | PropertyMe | [guía](https://www.propertyme.com.au/blog/property-management/ultimate-guide-end-of-financial-year-property-managers) (M) | Sí | Medio |

- **México (confianza media, validar con contador):**
  - Retención de ISR del 10% cuando el inquilino es persona moral, y 1.25% en el régimen simplificado de confianza.
  - IVA de 16% en renta comercial, con casa-habitación exenta.
  - Retención de dos terceras partes del IVA con persona moral.
  - Deducción opcional del 35%.
  - El tope de ingresos del régimen simplificado y la versión vigente del Anexo 20 quedaron sin confirmar.

## 13. Gastos compartidos y cuotas

Se llena solo la parte de cada quien a partir de metros cuadrados u ocupantes (I). El usuario confirma el monto y el periodo del recibo antes de generar cargos.

| Práctica | Quién | Evidencia | México | Esfuerzo |
|---|---|---|---|---|
| Regla de reparto por tamaño u ocupación, definida una vez | Buildium | [reparto de servicios](https://help.buildium.com/hc/s/article/Ratio-Utility-Billing-System-1557494826310) (C) | Sí | Bajo |
| Captura mensual del recibo y cargos masivos | Buildium | misma URL (C) | Sí | Medio |
| Deshacer el lote de cargos | AppFolio | [guía](https://fliphtml5.com/gepz/eykm/Ratio_Utility_Billing_Quick_Reference_Guide_-_AppFolio_Help/) (copia de tercero) | Sí | Bajo |
| Barra "100% asignado" que bloquea el guardado si no suma | Sin evidencia | I | Sí | Bajo |

Para México no abrí la ley de propiedad en condominio. El prorrateo por indiviso es inferencia.

## 14. Portal del inquilino

Balance y contrato se leen de la cuenta, y el inquilino solo confirma método de pago y contacto (I).

| Práctica | Quién | Evidencia | México | Esfuerzo |
|---|---|---|---|---|
| Permisos del portal con interruptores | DoorLoop | [configuración](https://support.doorloop.com/en/articles/6081899-set-up-default-tenant-portal-settings) (C) | Sí, con un solo nivel | Bajo |
| Acceso extendido tras mudarse para pagar saldos | DoorLoop | misma URL (C) | Sí | Bajo |
| Portal gratis, adaptable a celular, con documentos y contactos | Buildium | [Resident Center](https://buildium.my.site.com/HC/s/article/Resident-Center) (C) | Sí | Medio |
| Entrada con enlace por WhatsApp o SMS | Ninguna verificada | sin evidencia | Sí, alta prioridad (I) | Medio |

- **México:** el reporte a buró como recompensa existe en Buildium, pero requeriría convenio y consentimiento expreso (confianza baja).
- **Parte confusa:** los niveles empresa, propiedad y contrato de DoorLoop y Buildium son demasiado para un dueño pequeño.

---

## Las 10 mejoras de mayor impacto para un software pequeño

1. **Contrato autollenado con confirmación de un clic.** Nombre legal, renta, depósito, plazo y fechas vienen de la ficha y de la solicitud. Una pantalla resumen pide confirmar esos datos antes de generar el PDF. DoorLoop y Buildium resuelven el autollenado. Esfuerzo medio.
2. **Cuenta CLABE única por contrato y conciliación automática por SPEI.** El pago llega identificado sin depender de la referencia que escriba el inquilino. Goodlord lo anuncia con cuenta única, pero es marketing. Esfuerzo medio a alto, y falta investigar proveedores.
3. **Revisor de plantillas.** Detecta nombres o montos fijos de otro inquilino, campos vacíos y cláusulas repetidas. Ninguna plataforma revisada lo hace, así que es diferenciación pura. Esfuerzo medio.
4. **Renovación guiada con tabla "antes y ahora".** Muestra renta anterior, porcentaje, tope aplicable y resultado, y deja ofrecer varias opciones como DoorLoop y AppFolio. En CDMX valida el tope por inflación. Esfuerzo medio.
5. **WhatsApp como entrada con historial sellado y orden de trabajo de un solo campo obligatorio.** Combina el esqueleto de DoorLoop con el rastro de fecha y hora de Fixflo. Esfuerzo medio.
6. **Recargos por mora con tope, calculados por cargo y solo sobre el saldo vencido.** Con recordatorio antes del vencimiento y cálculo visible. Buildium da el modelo y la tesis sobre usura recomienda el tope. Esfuerzo medio.
7. **Inventario de entrada con fotos fechadas y firma del inquilino.** Usa la misma estructura de cuartos en la salida. Esfuerzo medio.
8. **Facturación CFDI con validación fiscal.** Confirma RFC, régimen y código postal contra la constancia fiscal y calcula IVA y retenciones según el tipo de inquilino. Un contador debe validar las reglas. Esfuerzo medio.
9. **Salida en 6 pasos con evidencia por cada deducción.** Muestra el depósito en cuatro cifras: recibido, retenido, devuelto y actual. Esfuerzo medio.
10. **Estado de cuenta del dueño en un clic.** Separa lo cobrado en banco de lo pendiente y se exporta a PDF y Excel. Esfuerzo bajo a medio.

**Base legal transversal.** Estas mejoras requieren aviso de privacidad y autorización expresa antes de consultar buró de crédito. También requieren constancia NOM-151 en los contratos firmados.

## Cómo completar los huecos

Cuando se renueven los créditos de Firecrawl puedo lanzar una segunda ronda dirigida a:
- La ayuda oficial de AppFolio, DoorLoop y PropertyMe en pagos y recargos.
- Banxico y los proveedores de CLABE virtual.
- El SAT para CFDI y retenciones.
- El Código Civil de CDMX para depósito y registro de contratos.

Si prefieres este informe como documento compartible, puedo publicarlo como página.