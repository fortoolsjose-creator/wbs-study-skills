# AppFolio: estudio completo del sitio público y de productos

Fecha: 10 de diciembre de 2026. Fuentes:
- Descarga directa de appfolio.com: portada, `/pricing` y `/property-manager/free-demo`, con sus cabeceras (`home.html`, `pricing.html`, `free-demo.html`, `h.txt` en esta carpeta).
- Comunicados y llamadas de resultados de AppFolio (ir.appfolioinc.com).
- Blog de producto de AppFolio y reseñas de terceros.

Cada dato lleva una etiqueta: **Observado** (visto en el código o las cabeceras), **Derivado** (calculado a partir de lo observado) o **Inferido** (mi interpretación).

## 1. Cómo está construido el sitio

| Elemento | Hallazgo | Base |
|---|---|---|
| Front-end | Nuxt (Vue): archivos en `/_nuxt/` con 44 menciones a Nuxt y la página renderizada en el servidor. | Observado |
| CMS | Storyblok, un CMS headless. Su dominio está permitido para incrustar el sitio en la política de seguridad (CSP), sirve para la vista previa del editor. | Observado (CSP) / Derivado |
| Servidor y CDN | La cabecera `server: appfolio` es propia y no expone el CDN. Tiene HSTS con subdominios. | Observado |
| Analítica | Google Tag Manager (`GTM-WMXJVG`), Optimizely para pruebas A/B, Bizible (Adobe Marketo Measure) para atribución de marketing y LinkedIn. | Observado |
| Formularios | Bizible y los campos `formId` apuntan a Marketo, que suele ir con Bizible. `learn.appfolio.com` parece su dominio de páginas de campaña. | Inferido |
| Demos interactivas | Navattic, que ofrece recorridos de producto en los que se puede hacer clic. | Observado |
| Consentimiento y privacidad | DataGrail (`api.consentjs.datagrail.io`) y un formulario "Do Not Sell or Share" en `privacy.appfolio.com`. | Observado |
| Recursos de marca | Brandfolder (`cdn.brandfolder.io`). | Observado |
| Tamaño | La portada pesa 125 KB y tiene 57 enlaces únicos. Es mucho más ligera que RealPage (276 KB y 310 enlaces). | Observado / Derivado |

## 2. Estructura del sitio y navegación

**Menú principal:** Products · Why AppFolio · Resources · Pricing · Login · Contact Us · **Book a Free Demo**. *Observado*

- **Producto (Property Manager):** Overview (Performance Platform), Workflow Automation, Resident Experience, Accounting & Reporting, Marketing & Leasing, Maintenance, Communication & Service e Integrations & Partnerships (AppFolio Stack). *Observado*
- **Más productos:** Investment Management, Realm-X AI y What's New. *Observado*
- **Mercados:** Multifamily, Single-Family, Student Housing, Affordable Housing, Community Associations (HOA), Commercial e Investment Management. *Observado*
- **Mensaje central:** "Real Estate Performance Management (RPM)", con un banner superior "The RPM Model is your map to performance". *Observado*
- **Prueba social:** casos de clientes (Atlas, Breeden, Granite) y un benchmark report descargable. *Observado*
- **Accesos:** seis portales distintos, uno para cada tipo de usuario: Property Manager, Investment Manager, residentes (FolioSpace), propietarios, proveedores e inversionistas. *Observado*

## 3. Productos y precios

**Precios públicos (página /pricing)** *(Observado)*

| Plan | Desde | Para quién | Añade |
|---|---|---|---|
| **Core** | $1.49 por unidad al mes (mínimo 50 unidades y un gasto mínimo) | Cualquier gestora | Contabilidad e informes, marketing y arrendamiento, órdenes de trabajo, inspecciones, comunicación, integraciones estándar de Stack, Realm-X, órdenes de compra e inventario |
| **Plus** | $3.20 por unidad al mes | Carteras en crecimiento y complejas | Vivienda asequible y estudiantil, presupuestos avanzados, campos personalizados, Realm-X Flows, integraciones premium, API de solo lectura, Accounting Performer (captura de facturas y cierre) |
| **Max** | $5.00 por unidad al mes | Operadores grandes | Leasing CRM, Leasing Signals, API de lectura y escritura, gestor de éxito dedicado, Accounting Performer (presupuestos) |

Cada plan lleva un botón "Get a Quote". Los mínimos solo se confirman al hablar con ventas.

**IA: Realm-X** *(Observado, blog y comunicados de AppFolio)*
- Es un agente: recibe un objetivo, arma un plan con los datos del portafolio y lo ejecuta (mensajes masivos, órdenes de trabajo, facturas, alertas de morosidad).
- Los **Realm-X Flows** son automatizaciones que el propio usuario puede construir.
- Los **Performers** son agentes por área. Accounting tiene captura de facturas, cierre y presupuestos, y la conciliación está por llegar. Maintenance documenta y cierra órdenes de trabajo listas para facturar.

**Servicios de valor añadido:** FolioGuard (protección de riesgo y seguros), FolioScreen (evaluación de inquilinos) y pagos en línea. *Observado*

**Escala del negocio** *(Observado, resultados públicos)*
- Ingresos del 3T 2026: $295.7 M, un 19% más que el año anterior.
- Unidades en la plataforma: 9.6 M (2T 2026).
- Los servicios de valor añadido generaron $219 M en el trimestre (+22%).
- Casi 1 de cada 3 unidades está en un plan premium (Plus o Max).
- Ingresos previstos para 2026: alrededor de $1,120 M.

## 4. Llamadas a la acción y camino a ventas

- **"Book a Free Demo"** es el botón principal. Aparece en la cabecera y en el menú y lleva a `/property-manager/free-demo`. *Observado*
- **La página de demo** dice "Schedule a demo to find out what's possible" y avisa "* Indicates a required field". Los campos los crea JavaScript; el formulario sería de Marketo (inferido por Bizible). *Observado / Inferido*
- **"Get a Quote"** en cada plan de precios. *Observado*
- **"Contact Us"** (`/resources/contact`). *Observado*
- **Recorridos con Navattic:** el visitante prueba el producto antes de pedir la demo. *Observado*
- **Contenido para atraer clientes:** blog con comparativas propias ("Best Property Management Software 2026", donde AppFolio sale primero), benchmark report, eventos y casos de clientes. *Observado*
- **Embudo deducido:** contenido y SEO, luego precios públicos y recorridos de Navattic, después "Book a Free Demo" o "Get a Quote", con el formulario en Marketo y Bizible atribuyendo de qué canal vino cada prospecto, y al final ventas. *Inferido*

## Comparación con Yardi y RealPage

| | AppFolio | RealPage | Yardi |
|---|---|---|---|
| Stack web | Nuxt (Vue) con el CMS headless Storyblok | PHP propio (probablemente Laravel) con Bootstrap | WordPress (probablemente VIP) |
| Bots | Sin desafío | Akamai, sin bloquear | Cloudflare, con desafío |
| Marketing | Marketo (inferido), Bizible, Optimizely, Navattic | Pardot, Qualified, Clarity | No observable |
| Precios públicos | Sí, los 3 planes ($1.49, $3.20 y $5.00 por unidad) | Solo Buildium | Solo Breeze |
| Llamada principal | "Book a Free Demo" | "Contact Sales" | Explorar soluciones, luego demo |
| IA | Realm-X: agente, Flows y Performers | Lumina AI Suite | Elevate / IQ |
| Mensaje | Gestión del desempeño (RPM) | Sistema operativo con IA | Plataforma única |

## Pendiente
- Campos exactos del formulario de demo (se crean con JavaScript).
- Gasto mínimo mensual real de cada plan.
- Qué etiquetas se activan dentro de GTM después del consentimiento.
