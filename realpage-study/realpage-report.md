# RealPage: estudio completo del sitio público y de productos

Fecha: 10 de diciembre de 2026. Fuentes: descarga directa de la página de inicio de realpage.com con sus cabeceras (`home.html`, `h.txt` en esta carpeta), el fragmento del formulario de ventas, páginas de realpage.com indexadas por buscadores, el Departamento de Justicia de EE. UU. (DOJ) y el Federal Register, y reseñas independientes (AppFolio, Quickbase, G2, MeltFlex, Hardly Vacant).

Cada dato lleva una etiqueta: **Observado** (visto directamente en el código o en las cabeceras), **Derivado** (calculado a partir de lo observado) o **Inferido** (mi interpretación).

## 1. Cómo está construido el sitio

| Elemento | Hallazgo | Base |
|---|---|---|
| CDN y bots | Akamai: cabecera `x-akamai-transformed` y cookies `_abck` y `bm_sz` de Akamai Bot Manager. Al contrario que Yardi, la página se sirve sin desafío a una petición normal. | Observado |
| Balanceador | F5 BIG-IP, por la cookie `BIGipServerMARKETING`. | Observado |
| Backend | Una aplicación PHP con sesiones (`realpage_session`) y un token CSRF. Por esos nombres, lo más probable es Laravel. | Observado / Inferido |
| Front-end | Bootstrap (clases `nav-item`, `btn btn-primary`, `d-grid`) y JavaScript propio con módulos `FormModal` y `PopUpBanner`. Hay una referencia a Vue. | Observado |
| Archivos estáticos | `s.realpage.com`, su propio dominio de recursos. | Observado |
| Analítica y marketing | Google Tag Manager (`GTM-MDKXBGH`), Microsoft Clarity, Bing UET, LinkedIn Insight y Salesforce Pardot (`pi.pardot.com`, cuenta 704303). Las cookies propias `rp_utm` y `rp_vid` guardan el origen de cada visita. | Observado |
| Chat de ventas | Qualified, que aparece 21 veces en la página. | Observado |
| Consentimiento | OneTrust (`cdn.cookielaw.org`). Pardot solo se carga en la categoría de cookies C0004 (publicidad), es decir, después del consentimiento. | Observado |
| Otros | accessiBe (`acsbapp`) para accesibilidad, reCAPTCHA y vídeo de Brightcove. La política de seguridad del contenido (CSP) deja incrustar el sitio en Seismic (material de ventas) y en yieldstar.com. | Observado |
| Tamaño | La página de inicio pesa 276 KB y tiene 310 enlaces únicos. | Observado |

## 2. Estructura del sitio y navegación

Los enlaces de la página de inicio se reparten así: `/solutions/` 186, `/insights-analytics/` 23, `/utility-management/` 18, `/platforms/` 17, `/support/` 14, `/investment-management/` 13, `/company/` 12. *Derivado*

**Cinco plataformas** son la columna del menú *(Observado)*:
1. **Demand Operations**: captar y convertir prospectos. Incluye DemandX, Demand Generation, Demand Marketing, Contact Center y Front Office.
2. **Resident Experience**: experiencia del residente. Incluye el portal, los pagos en línea, el reporte de rentas, los seguros y Smart Building (IoT y control de accesos).
3. **Property Operations**: operación de la propiedad. Incluye OneSite, Accounting, Leasing, Spend Management, Source-to-Pay y Vendor Payments.
4. **Portfolio Intelligence**: análisis de portafolio, con Insights & Analytics, Investment Management y RealPage Explore (datos de rentas y ocupación).
5. **Lumina AI Suite**: Lumina AI Workforce (agentes de IA, entre ellos un AI Resident Agent disponible 24/7), Lumina Ascent (inteligencia operativa) y Lumina Connect (acceso controlado a los datos desde herramientas de BI, almacenes de datos e IA). RealPage se presenta como "el primer sistema operativo con IA para multifamily".

**Mercados** *(Observado)*: Multifamily, Affordable Housing, Single-Family, Student, Senior, Military, Commercial, Community Associations, Institutional y Mixed Portfolios.

**Otras secciones**: Utility Management, Sustainability Services, Waste Management, Vendor Marketplace, Vendor Credentialing, RealPage Exchange (integraciones para terceros), Training, Support, SmartSource IT y Careers.

## 3. Productos por tipo de cliente

| Tipo de cliente | Productos principales |
|---|---|
| Multifamily mediano y grande | OneSite, que es el sistema central de gestión (contabilidad, arrendamiento, residentes y mantenimiento), más las cinco plataformas y la suite Lumina AI |
| Menos de 2,000 unidades | RealPage Essentials ("Managing less than 2,000 units? Get started with Essentials") |
| Carteras pequeñas, sobre todo single-family | Buildium, que RealPage compró en 2019. Tiene precios publicados: Essential ~$62, Growth ~$192 y Premium ~$400 al mes. Lumina AI exige Premium. |
| Affordable housing, tax credit y militar | Módulos de OneSite para cumplimiento normativo y programas de vivienda |
| Estudiantes y senior | Módulos de OneSite por segmento y una solución propia para senior living |
| Commercial y mixed-use | OneSite commercial y mixed-use |
| Todos los segmentos | Utility Management, seguros para inquilinos, Vendor Marketplace, gestión de compras e inversión |
| Precios de renta | AI Revenue Management y YieldStar (ver la nota legal) |

**Nota legal:** el DOJ demandó a RealPage por coordinación algorítmica de precios de renta con YieldStar y AIRM. RealPage llegó a un acuerdo el 24 de noviembre de 2025, sin multa y sin admitir culpa. El acuerdo formaliza cambios en el producto, entre ellos dejar de compartir datos no públicos de competidores. La propuesta de sentencia final salió en el Federal Register el 16 de julio de 2026. *Observado (fuentes oficiales)*

## 4. Llamadas a la acción y camino a ventas

- **Botón principal "Contact Sales"**, en la cabecera, el menú móvil y el pie de página. Abre un formulario en ventana modal (`data-modal-form-id="2next"`) etiquetado internamente como **"Tier 1"**. Lo envía a un formulario de Pardot en `success.realpage.com`. *Observado*
- **Teléfono de ventas:** 1-877-325-7243. Los avisos de "gracias" del formulario remiten a soporte a quien en realidad es inquilino. *Observado*
- **Chat de Qualified** en la página, para hablar con ventas en vivo. *Observado*
- **"Explore …"** lleva de cada plataforma a su página: Demand Operations, Resident Experience, Property Operations, Portfolio Intelligence y Lumina AI. *Observado*
- **Contenido para atraer clientes:** whitepapers, un blog con comparativas ("Best Property Management Software 2026", donde OneSite sale primero) y datos públicos de RealPage Explore. *Observado*
- **Accesos para clientes existentes:** Login, Client Login Directory, el Customer Portal (Salesforce Experience Cloud, `realpage.my.site.com`) y Support. *Observado*
- **Embudo deducido:** el contenido y el SEO atraen visitas, que se rastrean con UTM y Pardot. Desde ahí se ofrecen el chat de Qualified o "Contact Sales", que crea un prospecto en Pardot y Salesforce. Luego viene la llamada de ventas. OneSite no tiene precio público; Buildium sí, con alta directa. *Inferido*

## Comparación rápida con Yardi

| | RealPage | Yardi |
|---|---|---|
| CMS y stack | Aplicación PHP propia (probablemente Laravel) con Bootstrap | WordPress, probablemente en WordPress VIP |
| CDN y bots | Akamai, sin bloquear una visita normal | Cloudflare, con desafío a navegadores automatizados |
| Plataforma grande | OneSite y cinco plataformas con Lumina AI | Voyager con las suites Elevate y RentCafe |
| Plataforma para carteras pequeñas | Buildium y Essentials | Breeze y Breeze Premier |
| Precios públicos | Solo Buildium | Solo Breeze |
| Mensaje central | Sistema operativo con IA | Plataforma única con una base de datos |

## Pendiente
- **Campos del formulario de ventas:** el fragmento `contact-sales.html` solo trae el texto de agradecimiento, y los campos se crean con JavaScript. Verlos requiere un navegador.
- **Qué etiquetas se activan dentro de GTM:** depende de que el visitante acepte las cookies.
- **Precios de OneSite y Essentials:** no se publican.
