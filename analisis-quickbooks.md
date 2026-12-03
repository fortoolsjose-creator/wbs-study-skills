# QuickBooks: análisis con fuentes públicas

Fecha de la investigación: 3 de diciembre de 2026.
Método: páginas oficiales de Intuit (precios, ayuda, documentación para desarrolladores citada por terceros), reportes de prensa y guías de terceros. No se creó cuenta, no se usó el sandbox y no se capturó tráfico.

Etiquetas de confianza: **[Fuente]** dato leído en una página oficial de Intuit. **[Prensa]** reporte periodístico. **[Tercero]** blog, comparador o guía de un proveedor (varios venden alternativas a QuickBooks, y lo señalo cuando aplica). **[Inferencia]** conclusión mía. **[Vacío]** dato que no encontré.

Aviso sobre las fuentes: no pude leer como texto la documentación de la API en developer.intuit.com. Las entidades, límites y flujos de la API vienen de guías de terceros que la citan y coinciden entre sí en lo principal. Donde difieren, lo marco.

## 1. Qué es QuickBooks y qué parte importa aquí

QuickBooks es la línea de contabilidad de Intuit. Existen QuickBooks Online (nube), QuickBooks Desktop (instalado, ya migrado a suscripción) y productos para el mercado medio (Intuit Enterprise Suite). Este análisis se centra en QuickBooks Online (QBO), porque es el producto con API pública y el que se compara con software de administración de propiedades.

Datos de empresa [Prensa y Tercero]:
- Intuit reportó ingresos de $4.4 mil millones en el primer trimestre de su año fiscal 2027, con alza de 12% (llamada del 19 de noviembre de 2026).
- Los ingresos del ecosistema online de QBO Advanced e Intuit Enterprise Suite crecieron 41% en ese trimestre.
- Intuit acordó vender Mailchimp a Bending Spoons por $3.68 mil millones ($3.31 mil millones en efectivo), con cierre esperado a inicios de 2027.
- El ingreso internacional es menor a 10% del total, según un análisis de tercero. QuickBooks opera en Reino Unido, Canadá y Australia, donde Xero domina Reino Unido y Australia.
- Un comparador cita "más de 7 millones de usuarios" sin fuente primaria, y lo dejo como dato de baja confianza.

## 2. QuickBooks en México: ya no existe

Intuit anunció el cierre de QuickBooks México y Brasil. Desde el 1 de octubre de 2022 dejó de aceptar registros nuevos, y los productos dejaron de estar disponibles el 30 de abril de 2023 [Tercero: varios blogs y notas, entre ellos un competidor; el perfil de Instagram de QuickBooks México repite la fecha del 30 de abril de 2023]. Intuit dijo que se enfocaría en Estados Unidos, Reino Unido, Canadá y Australia. A partir del 1 de enero de 2023 los clientes mexicanos ya no podían timbrar, cancelar ni descargar facturas [Tercero: Alegra, competidor].

Limitaciones que un competidor atribuye a la versión mexicana [Tercero con interés]: sin contabilidad electrónica en los términos del SAT, sin cancelación de facturas, sin DIOT, sin CFDI 4.0, sin balanza de comprobación.

Las páginas "QuickBooks: precios y opiniones en México" de comparadores muestran precios en dólares de la versión de Estados Unidos, sin ninguna indicación de contratación en México [Inferencia].

Consecuencia para Zatu: el mercado mexicano de contabilidad para pequeños negocios no tiene a QuickBooks como opción. Los competidores nombrados en las fuentes son Alegra, Bind y Contpaqi [Tercero].

## 3. Producto: planes y qué trae cada uno

Precios de lista de QBO en Estados Unidos, por mes, pago mensual [Tercero: imprest.ai, fitsmallbusiness.com, toollers.com, costbench.com; consistentes entre sí]:

| Plan | Usuarios | Precio | Qué marca el salto |
|---|---|---|---|
| Free | 1, sin contador | $0 | Un banco conectado, ingresos y gastos básicos, facturación limitada |
| Simple Start | 1 + 2 contadores | $38 | Contabilidad de partida doble, facturas, gastos, conciliación |
| Essentials | 3 + 2 contadores | $85 | Bills (cuentas por pagar), tiempo, multimoneda |
| Plus | 5 + 2 contadores | $140 | Clases y ubicaciones, inventario, presupuestos, transacciones recurrentes, órdenes de compra, proyectos |
| Advanced | 25 + 3 contadores | $340 | Permisos personalizados, transacciones por lote, flujos automatizados, catálogo de cuentas sin límite, soporte prioritario |

- Los precios subieron el 1 de agosto de 2026: Essentials de $75 a $85, Plus de $115 a $140 y Advanced de $275 a $340 [Tercero: imprest.ai]. Otro comparador (erpresearch.com) reporta alzas de 41% en Plus y 70% en Advanced y deja Essentials en $75. Esas cifras no coinciden con las de imprest.ai, y no pude verificar la oficial. Uso los $85, $140 y $340 porque tres fuentes los repiten.
- Promoción: 50% de descuento los primeros 3 meses, que exige comprar sin la prueba gratis de 30 días [Fuente: página de precios de Intuit en español].
- Se cobra por archivo de empresa. Los topes de usuarios (1, 3, 5, 25) obligan a cambiar de plan al llegar al límite [Tercero].
- Nómina, procesamiento de pagos y tiempo se cobran aparte [Tercero].
- Catálogo de cuentas: hasta 250 cuentas en Simple Start, Essentials y Plus, y sin límite en Advanced. Clases y ubicaciones: no incluidas en Simple Start y Essentials, 40 combinadas en Plus, sin límite en Advanced [Tercero: imprest.ai].
- Conflicto: una fuente dice que Simple Start ya incluye gestión de bills y otra dice que Essentials la agrega. No pude resolverlo.
- Intuit sube precios casi cada año, usualmente en verano. Su CFO dijo a Reuters: "Every time we do a price change, we realize that we were too conservative, but customer attrition ends up being below our expectations" [Prensa: Reuters].

## 4. Cómo funcionan los egresos (el módulo más parecido a lo que hace Zatu)

### 4.1 Bill contra Expense

- **Bill:** transacción a crédito. Se registra cuando el proveedor entrega, tiene fecha de vencimiento, aumenta cuentas por pagar y se paga después [Tercero, varias guías coinciden].
- **Expense:** se registra cuando ya se pagó (efectivo, tarjeta o cheque), baja el saldo del banco al momento y se salta cuentas por pagar [Tercero].
- **Efecto en reportes:** con base devengada, el gasto cae en el mes de la factura. Con base de efectivo, un bill no aparece en el estado de resultados hasta que se paga [Tercero].
- **Bill payment:** pago a un proveedor aplicado a uno o más bills. Se puede ligar a notas de crédito de proveedor (VendorCredit) y a asientos de diario [Fuente: documentación para desarrolladores, vía página estática de Intuit].
- **Recurrentes:** se pueden programar bills recurrentes [Tercero]. El plan que los habilita no queda claro entre fuentes.

Esto coincide con la separación Bill y Expense que ya documenté de DoorLoop. La diferencia con DoorLoop es que QBO no tiene regla de fondos disponibles ni asignación por unidad.

### 4.2 Permisos sobre egresos (Advanced)

Fuente: artículo oficial de ayuda "Add and manage custom roles in QuickBooks Online Advanced".
- Se puede dar permiso de ver, crear, copiar, editar y anular bills por separado de pagarlos.
- "Pay bills online using QB Bill Pay if you have the 'pay' permission" es un permiso distinto al de crear.
- Imprimir cheques exige acceso completo a cheques.
- Hay un rol de reclamos de gastos que solo puede subir o enviar reclamos para revisión.

Un contador describe el efecto [Tercero: reedcorp.tax]: en Plus no se puede separar a quien captura un bill de quien lo aprueba y paga, y en Advanced sí con un rol de capturista y otro de aprobador. Es una conclusión de un tercero, y la documentación oficial confirma que existen permisos separados en Advanced.

### 4.3 Conciliación bancaria: dos mecanismos distintos

1. **Bank feeds** (día a día). Las transacciones del banco llegan a la pestaña "For review" (con unas 24 horas de retraso [Tercero]). El sistema intenta, en este orden:
   - primero buscar un registro existente para hacer **match**,
   - si no hay match, aplica una **regla de banco** definida por el usuario,
   - si tampoco hay regla, queda para **agregar** como transacción nueva [Tercero: contador ProAdvisor].
   Criterios de match sugeridos [Tercero: Redmond Accounting; sin confirmación oficial]: la transacción está en el libro mayor, sin conciliar, con el monto exactamente igual y único, dentro de 90 días de la fecha del banco y en la misma cuenta.
2. **Conciliación clásica** (mensual). Se compara el registro de QBO contra un estado de cuenta de un periodo y se marcan las transacciones como conciliadas [Tercero].

Hecho importante [Tercero]: hacer match en el feed no concilia la cuenta. El match solo dice que el movimiento del banco corresponde a un registro. La verificación del periodo se hace aparte.

Debilidades documentadas por terceros: las reglas de banco dejan de coincidir sin aviso cuando un proveedor cambia su referencia, y el feed no evita duplicados. Un tercero que vende conciliación con IA lo dice con interés comercial.

## 5. Modelo de datos y API (inferencia sobre cómo está construido)

Fuente: guías de desarrolladores que citan developer.intuit.com.

- **API REST** con JSON o XML, autenticación solo con OAuth 2.0 (sin llaves de API). Alcances: `com.intuit.quickbooks.accounting` y `com.intuit.quickbooks.payment` [Tercero].
- **"Realm":** cada empresa conectada es un `realmId`. Todos los límites se miden por realm [Tercero].
- **Más de 60 tipos de entidad.**
  - Transacciones: Invoice, Payment, SalesReceipt, Estimate, CreditMemo, RefundReceipt, Bill, BillPayment, VendorCredit, Purchase, PurchaseOrder, JournalEntry, Deposit, Transfer.
  - Listas maestras: Customer, Vendor, Employee, Item, Account, Class, Department, TaxCode, TaxRate, PaymentMethod, Term.
- **Cuentas contables:** `Account` clasifica con `AccountType` y `AccountSubType` (Bank, Accounts Receivable, Expense, etc.) [Tercero].
- **Transacciones ligadas (`LinkedTxn`).** Un pago a cliente (`Payment`) se aplica a facturas, notas de crédito, cheques o asientos mediante líneas ligadas. Un `BillPayment` se liga a Bill, VendorCredit, JournalEntry y Deposit. Un `Deposit` se liga a Transfer, Payment, SalesReceipt, JournalEntry y BillPayment [Fuente: página estática de la documentación de Intuit, tabla "manage linked transactions"].
- **Asiento de diario:** exige al menos un par débito y crédito con cuenta del catálogo [Tercero que cita la documentación].
- **Eliminar y desactivar:** facturas y bills se pueden anular o borrar con `operation=delete`. Cuentas, proveedores e ítems solo se desactivan [Tercero].
- **Consulta:** lenguaje tipo SQL (`SELECT * FROM Invoice WHERE ...`), sin `PUT` ni `PATCH`; las actualizaciones van por `POST` con el objeto completo [Tercero: dev.to].
- **Reportes:** endpoints de solo lectura para pérdidas y ganancias, balance, balanza de comprobación y antigüedad de cuentas por cobrar y por pagar [Tercero].
- **Webhooks** al crear, actualizar o borrar, con token de verificación para validar firma. Entidades con webhook: Account, Bill, BillPayment, Budget, Class, CreditMemo, Currency, Customer, Department, Deposit, Employee, Estimate, Invoice, Item, JournalEntry, Payment, Purchase, PurchaseOrder, RefundReceipt, SalesReceipt, TimeActivity, Transfer, Vendor y VendorCredit [Tercero].
- **Límites** [Tercero, varias fuentes coinciden, citan la documentación de Intuit]:

| Límite | Valor |
|---|---|
| Solicitudes por minuto | 500 por realm |
| Concurrencia | 10 por app y realm (una fuente lo da como 10 por segundo) |
| Operaciones por lote | 30 recomendadas |
| Lotes por minuto | 40 por app y realm |
| Filas por consulta | 100 por defecto, máximo 1,000 |
| Tiempo de espera | 120 segundos |
| Respuesta de exceso | HTTP 429, código 003001 "ThrottleExceeded"; esperar 60 segundos |

  Una fuente agrega "10,000 solicitudes por día" y las demás no lo mencionan; lo dejo como dato no confirmado.
- **Sandbox:** hasta cinco empresas de prueba por cuenta de desarrollador [Tercero].
- **Cambios incrementales (CDC):** mecanismo para traer cambios desde una fecha. La ventana máxima de retención no está clara en las fuentes [Vacío].

## 6. IA y agentes

- **Intuit Assist:** asistente que resume, redacta correos y recordatorios de cobro, categoriza transacciones y responde preguntas sobre las finanzas del negocio [Prensa: Fast Company; Tercero].
- **Agentes 2026** [Tercero]: contabilidad (categoriza, ayuda a conciliar, detecta anomalías y marca partidas para revisión), pagos, clientes (busca leads en el correo), impuestos sobre ventas y finanzas (reportes, KPI, escenarios).
- **Integración con herramientas de IA externas** [Prensa y Tercero]: alianzas con Anthropic y OpenAI, y con Perplexity, mediante el protocolo MCP. Intuit reportó que más de 30% de los clientes que conectaron una herramienta de IA la usan cada semana, con más de 2 millones de llamadas por semana a QuickBooks (llamada de resultados de noviembre de 2026).
- **Efecto comercial:** los agentes elevan el ingreso por cliente al aumentar la adopción de nómina y QuickBooks Live (servicio con contador humano) [Prensa].
- Un tercero afirma "90% de precisión" en categorización sin metodología, y lo descarto como dato.

## 7. Onboarding

- Prueba gratis de 30 días y, después de comprar, una llamada gratis de incorporación con un experto para configurar y resolver dudas. Intuit recomienda hacerla en los primeros 30 días [Fuente: página de precios en español].
- Importación desde Excel de clientes, proveedores, artículos y catálogo de cuentas [Fuente].
- Soporte telefónico gratis incluido, chat en vivo y webinars bajo demanda [Fuente].
- Prueba para estudiantes de 12 meses [Fuente].
- Tarifa con descuento solo si se compra de inmediato y se renuncia a la prueba gratis [Fuente].

## 8. QuickBooks para arrendadores: lo que dicen quienes lo usan para eso

Fuente: guías de proveedores de software de rentas (Baselane, RentRedi, Landlord's Ledger) y de contadores. Los tres primeros venden alternativas, así que su énfasis en los defectos es interesado, aunque coincide con lo que dicen contadores independientes.

- QuickBooks no trata propiedades ni unidades como objetos de primera clase. Se usan **clases** para propiedades (o unidades), **ubicaciones** para propiedades o empresas, y los **inquilinos como clientes** [Tercero, 6 fuentes coinciden].
- Clases y ubicaciones exigen el plan Plus. El tope combinado de 40 obliga a pasar a Advanced con portafolios grandes o con clase por unidad [Tercero].
- Solo se permite una ubicación por transacción, aunque se pueden asignar varias clases por línea, lo que permite repartir un costo entre propiedades [Tercero: theclose.com].
- Los depósitos en garantía se registran como pasivo y solo pasan a ingreso si se retienen por daños o renta impaga [Tercero: contador].
- No calcula depreciación automática [Tercero].
- No cobra renta, no administra contratos ni guarda documentos del contrato [Tercero].
- Hay recomendaciones de usar software especializado a partir de unas 80 propiedades, o antes si hay mora, pagos parciales y reembolsos [Tercero].

## 9. Por qué está construido así

Todo este apartado es [Inferencia].

1. **Es contabilidad general para cualquier negocio.** El modelo de partida doble (cuentas, asientos, transacciones ligadas) sirve a todos y por eso carece del concepto de propiedad, contrato o inquilino. Esas necesidades se resuelven con etiquetas (clases y ubicaciones).
2. **El precio por escalones empuja el control al plan alto.** Permisos separados para capturar y pagar, flujos automatizados y soporte prioritario están en Advanced, que es donde Intuit reporta su crecimiento más rápido.
3. **La API abierta funciona como estrategia de distribución.** Más de 60 entidades, webhooks y OAuth permiten que cientos de aplicaciones de terceros se conecten, y hacen difícil que un cliente abandone QuickBooks.
4. **Los límites por empresa protegen la plataforma.** 500 solicitudes por minuto por realm con lotes de 30 obligan a diseñar integraciones por lotes y por eventos.
5. **La IA se apoya en datos que ya viven en la cuenta.** El agente de contabilidad opera sobre bank feeds, facturas y bills que el usuario ya tiene, y ahí es donde Intuit ve ventaja.
6. **La salida de México refleja prioridades.** Mantener un motor fiscal local (CFDI, contabilidad electrónica, DIOT) cuesta más de lo que Intuit quiso invertir fuera de sus cuatro mercados principales.

## 10. Qué se puede aprovechar para Zatu

Todo este apartado es [Inferencia].

1. **Zatu cubre lo que QuickBooks resuelve con parches.** Propiedad, unidad, contrato e inquilino como objetos de primera clase es justo lo que los arrendadores piden en las guías de QuickBooks. Esa es una frase de posicionamiento defendible: "contabilidad por propiedad sin clases ni ubicaciones".
2. **México quedó sin QuickBooks.** Los rivales de Zatu en contabilidad para el mercado mexicano son Excel, Alegra y Contpaqi, con QuickBooks fuera de la lista. El motor fiscal mexicano que la auditoría describe (IVA y retenciones) es la pieza que Intuit no quiso mantener.
3. **Orden de conciliación: match, regla, nuevo.** Este flujo de tres pasos es simple y aplica a depósitos bancarios contra rentas esperadas. Conecta con la tabla `bank_transaction_matches` del plan Ola 0 (tarea B8) y con el manejo de depósitos sin identificar que vi en Casandra, Vivook y Comunidad Feliz.
4. **Transacciones ligadas.** El patrón `LinkedTxn` (un pago se aplica a varias facturas y una factura recibe varios pagos) es el mismo problema que `aplicaAbono` y `reparto_abonos` en Zatu. Vale como referencia de cómo modelar la aplicación de pagos con trazabilidad en ambos sentidos. Se relaciona con la tarea B3 (origen y referencia externa en las asignaciones).
5. **Separar capturar de pagar.** QuickBooks lo deja para el plan Advanced, y DoorLoop lo maneja con su matriz de permisos. Para Zatu, un permiso de "registrar egreso" distinto de "aprobar y pagar" cubre el control interno básico para administradores con varios colaboradores.
6. **Si Zatu ofrece API o integraciones:** webhooks con firma, límites por empresa, lotes de 30 y paginación con máximo 1,000 son parámetros de referencia ya probados por un producto con millones de usuarios. Es una decisión de diseño temprana que cuesta poco.
7. **Exportación contable.** Contpaqi es un conector que Vivook ofrece. Una exportación de pólizas en formato que un contador mexicano pueda importar le quita fricción al contador, que según lo que me contaste es quien se encarga de la facturación de tus clientes.
8. **Presupuesto.** QuickBooks lo coloca en Plus, y Vivook y DoorLoop también lo ofrecen. Zatu puede ofrecerlo en el plan intermedio.

## 11. Qué falta

- Documentación oficial de la API en developer.intuit.com (límites, entidades) leída directamente.
- Qué plan exacto incluye bills y bills recurrentes.
- Precios oficiales posteriores al 1 de agosto de 2026 (las fuentes se contradicen en Essentials, Plus y Advanced).
- Ventana de retención de CDC.
- Qué hace QuickBooks con depósitos de renta parcial, mora y cargos recurrentes por inquilino. Las guías de terceros hablan de reembolsos y pagos parciales como un dolor, pero ninguna describe una función específica.
- Si Intuit Enterprise Suite tiene módulos de bienes raíces.

## 12. Fuentes consultadas

- quickbooks.intuit.com (planes y precios en español, ayuda "custom roles" de QBO Advanced)
- static.developer.intuit.com (documentación de transacciones ligadas)
- Guías de API: dev.to/zuplo, finlens.app, satvasolutions.com, apis.io, adapters.io, zeroic.in, coefficient.io
- Precios: imprest.ai, fitsmallbusiness.com, toollers.com, costbench.com, erpresearch.com, gappsy.com, layer3labs.io
- Conciliación: Redmond Accounting, firmofthefuture.com, finlens.app, bankreconciler.app, layernext.ai
- Egresos: coraltreetech.com, gentlefrog.com, fondo.com, reedcorp.tax, money-meals-magic.com
- Arrendadores: baselane.com, landlordsledger.com, taxstra.com, clarybook.com, rentredi.com, theclose.com, saleswise.ai
- México: blog.alegra.com, bind.com.mx, kordata.it, expertopyme.com, instagram.com/quickbooksmx
- Empresa: Reuters vía Yahoo Finance, dealroom.co, Wikipedia (Mailchimp), Fast Company, swotpal.com, beancount.io, vhiz.ai
