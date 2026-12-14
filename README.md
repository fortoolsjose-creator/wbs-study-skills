# WBS study skills

Skill para Claude pensada para estudiantes de Warwick Business School (WBS). Combina un pipeline fuerte de investigación (búsqueda y verificación de fuentes reales, revisiones de literatura, verificación de afirmaciones) con lo que enseña y pide WBS en el módulo IB1450 Core: Foundations, Skills and Debates.

A Claude skill for Warwick Business School students. It combines a research pipeline (finding and verifying real sources, literature reviews, fact-checks) with what WBS teaches and expects in IB1450.

## Qué hace

- Busca fuentes académicas, abre la página de la revista o del índice para confirmar autores, año, DOI y resumen, y entrega un dossier con referencias en Harvard.
- Escribe bibliografías anotadas, ensayos, reportes y resúmenes ejecutivos, con una autoauditoría contra los criterios de "AI slop" que mencionan los profesores.
- Entrega con cada trabajo una nota de uso de IA lista para copiar al formulario de declaración.
- Trae el paquete de IB1450: proyecto grupal de sostenibilidad, juicio profesional, fundamentos de negocio, hábitos de participación.
- Otras materias se agregan llenando `skills/deep-research-wbs/wbs/templates/module-profile.md`.

## Instalación

Claude Code, con Node instalado:

```
npx skills add fortoolsjose-creator/wbs-study-skills@deep-research-wbs -g -y
```

Instalación manual en Claude Code: copia la carpeta `skills/deep-research-wbs` a `~/.claude/skills/`.

claude.ai: comprime la carpeta `deep-research-wbs` en un `.zip`, renómbralo a `.skill` y súbelo en Settings > Capabilities > Skills.

## system-wbs: la metodología de trabajo

`skills/system-wbs` es el playbook que ordena el trabajo en cualquier tarea de WBS. Dice qué skill se invoca en cada paso (`deep-research-wbs`, `scientific-critical-thinking`, `critical-thinking-logical-reasoning`, `no-ai-slop`, `humanizer`, más `pptx`, `brainstorming` y `ux-writing` cuando hacen falta), qué sale de cada paso y qué tiene que cumplirse antes de seguir. Trae una regla de alcance: primero trabaja solo con lo que cubre el módulo y pide permiso, con una explicación simple, antes de usar temas más profesionales que el módulo no cubre. También trae el flujo para dar feedback a otro grupo y la nota de uso de IA con las skills realmente invocadas.

Incluye también la capa del WBS Assessment Success Toolkit, organizada en cinco habilidades (comprehension, analysis, critical evaluation, academic writing y reflection): una guía de trabajo por habilidad en `skills/system-wbs/references/toolkit/`, los criterios de nota verificados contra las tablas originales (`marking-criteria.md`), las reglas del libro A Rulebook for Arguments (`argument-rules.md`), plantillas en `skills/system-wbs/templates/` y un registro de cobertura (`00-index-and-coverage.md`) que dice qué archivos y páginas se leyeron y qué falta. La carpeta `references/toolkit/sources/` guarda el texto original de las unidades con marcas de página. Es material de WBS con copyright. El repo es privado, así que esta carpeta y los PDFs originales (`pdf-sources/`, para volver a ver tablas y páginas escaneadas) están incluidos. Mantén el repo privado.

Incluye un paso de ingesta de PDFs para cuando hay muchos archivos (diapositivas, lecturas, briefs): `skills/system-wbs/scripts/pdf_ingest.py` extrae el texto de todos los PDFs en local y en paralelo (120 PDFs de 40 páginas en unos 6 segundos, sin gastar tokens del modelo), guarda una caché con marcas de página, genera un índice y marca las páginas con tablas, figuras o escaneos para leerlas como imagen. Después el modelo busca y lee solo las páginas necesarias, los PDFs largos se reparten entre subagentes con modelos más baratos, y cada cita se comprueba contra su página. El texto completo queda en disco, así que no se pierde información. Requiere poppler (`pdftotext`). Detalle en `skills/system-wbs/references/pdf-intake.md`.

Con el repo privado, `npx skills add` solo funciona con acceso a tu cuenta. Instalación en Claude Code: copia `skills/system-wbs` a `~/.claude/skills/`. En claude.ai, sube `system-wbs.skill` en Settings > Capabilities > Skills.

## marketing-master-system-wbs: la rama de marketing

`skills/marketing-master-system-wbs` es la skill master de marketing, enlazada a `system-wbs`. Recibe cualquier petición de marketing, elige la fase (diagnóstico, estrategia, oferta y precio, plan y metas, ejecución, medición, operación) y la skill líder de cada fase, y añade los marcos de libro de texto que las skills instaladas no traen (4Ps y 7Ps, Sharp, Binet y Field, gobernanza). Sus referencias incluyen un mapa de skills y una lista de fuentes con nivel de verificación.

Depende de 29 skills de terceros que no están en este repo. La lista con su origen y commit está en `skills/marketing-master-system-wbs/references/skill-map.md`. Instalación en Claude Code: copia `skills/marketing-master-system-wbs` a `~/.claude/skills/`. En claude.ai, sube `marketing-master-system-wbs.skill`.

## Usar las skills en chats nuevos conectados a esta repo

Claude Code carga las skills de proyecto desde `.claude/skills/`. Esta repo lo resuelve así:

- `.claude/skills/system-wbs`, `.claude/skills/marketing-master-system-wbs` y `.claude/skills/deep-research-wbs` son enlaces simbólicos a `skills/`. Hay una sola copia de cada una.
- `.claude/skills-manifest.tsv` lista 37 skills de terceros (las 29 de marketing que dependen de la master y las 8 que usa `system-wbs`: humanizer, no-ai-slop, scientific-critical-thinking, critical-thinking-logical-reasoning, brainstorming, find-skills, ux-writing y pdf-converter). Cada fila fija el repo de origen y el commit revisado.
- `.claude/hooks/session-start.sh`, registrado en `.claude/settings.json`, instala esas skills en `~/.claude/skills` al iniciar una sesión en la nube. Descarga solo la carpeta de cada skill en el commit fijado, omite la instalación si el manifiesto no cambió y no hace fallar la sesión si una descarga falla.
- El hook se ejecuta solo en sesiones de Claude Code en la nube. En tu computadora, instala las skills con `npx skills add` o copiándolas.

Para actualizar una skill de terceros, cambia su commit en el manifiesto después de revisar el contenido nuevo. Las licencias son las de cada repo de origen. `conjoint-design` y `conjoint-diagnostics` (scdenney) no declaran licencia, así que el hook las descarga para uso personal y no se copian a esta repo.

## Uso

Escribe lo que necesitas con tus palabras, por ejemplo:

- "Necesito 8 fuentes académicas en Harvard para la sección de evidencia, sector retail, al menos 2 en contra."
- "Revisa este párrafo y dime qué le falta."
- "Hazme preguntas para repasar tacit knowledge."

Pega la frase del brief que habla del uso de IA. Si el brief prohíbe la IA para ese trabajo, la skill solo explica conceptos y enseña la habilidad.

## Importante

- Revisa siempre el brief de cada trabajo y declara el uso de IA como pida tu módulo.
- Las herramientas de verificación dependen de tu entorno. Cuando no pueden abrir las páginas, la skill lo avisa y marca las referencias como pendientes de confirmar.
- El contenido de IB1450 resume materiales de clase. Los briefs y rúbricas oficiales mandan sobre esta skill.

## Licencia y créditos

El pipeline de investigación viene de Academic Research Skills de Cheng-I Wu (https://github.com/imbad0202/academic-research-skills), licencia CC BY-NC 4.0. Este repositorio es para uso no comercial. Ver `skills/deep-research-wbs/NOTICE`.
