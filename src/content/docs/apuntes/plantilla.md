---
title: Cómo uso esta sección
description: Plantilla de referencia para futuros apuntes.
---

Esta página es solo un ejemplo de cómo se ve un apunte normal (sin badges de
OS/dificultad, porque no es un write-up de máquina).

Para añadir un apunte nuevo:

1. Crea un archivo `.md` o `.mdx` dentro de `src/content/docs/apuntes/`.
2. Ponle un `title` en el frontmatter. El resto es Markdown normal.
3. Aparecerá solo en el sidebar, sin tocar ningún archivo de configuración.

Para añadir un write-up nuevo, el proceso es igual pero dentro de
`src/content/docs/writeups/`, agregando además `os`, `difficulty`, `platform`,
`date`, `updated` y `tags` en el frontmatter — eso es lo que alimenta tanto los
badges automáticos como los filtros de la página `/writeups/`.
