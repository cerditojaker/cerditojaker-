# cerditojaker

Blog de write-ups y apuntes de ciberseguridad. Construido con Astro + Starlight.

## Desarrollo local

```bash
npm install
npm run dev
```

## Añadir un write-up nuevo

Crea un archivo en `src/content/docs/writeups/nombre-maquina.md` con este frontmatter:

```yaml
---
title: NombreMaquina
os: linux # o windows
difficulty: easy # easy | medium | hard | insane
platform: htb # htb | thm | vulnhub | otro
date: 2026-01-01
updated: 2026-01-01
tags: [tag1, tag2]
---
```

Aparece automáticamente en el sidebar, en `/writeups/` (con filtros) y con sus
badges en la cabecera del post. No hay que tocar ningún archivo de config.

## Personalizar el banner del sidebar

Edita `src/site.config.ts` (nombre y descripción corta). Para poner tu foto o
avatar, agrega un archivo `avatar.png`, `.jpg` o `.webp` dentro de
`src/assets/profile/` — se detecta solo, no hay que tocar código. Este banner
solo aparece en páginas con sidebar (write-ups y apuntes), no en la portada,
que usa el layout "splash" a pantalla completa.

## Poner una imagen en las tarjetas de la portada

Agrega `writeups.png` (o `.jpg`/`.webp`) y/o `apuntes.png` dentro de
`src/assets/cards/`. Si no existen, se usa un icono genérico de respaldo.

## Poner una imagen/avatar en un write-up

En el frontmatter del write-up agrega `image: ./nombre-del-archivo.png`, con
la imagen guardada junto al archivo `.md` (o con una ruta relativa a donde
esté). Aparece como portada arriba del título del post y como miniatura en el
listado de `/writeups/`. Si no la pones, se muestra un cuadro con la inicial
del nombre de la máquina.

## Añadir un apunte nuevo

Igual, pero dentro de `src/content/docs/apuntes/`, sin los campos de arriba.

## Despliegue (Vercel)

1. Sube este proyecto a un repo de GitHub.
2. En Vercel: "Add New Project" → importa el repo → framework preset "Astro"
   (se detecta solo) → Deploy.
3. Cada `git push` despliega solo. Las ramas/PRs generan preview deployments.
4. En el proyecto de Vercel, añade tu dominio (`cerditojaker.dev` o el que
   elijas) en Settings → Domains.

## Búsqueda

El buscador de la barra superior ya funciona out of the box (Pagefind,
integrado en Starlight): indexa todo el texto de write-ups y apuntes al hacer
build. Si más adelante quieres algo más "grep" (coincidencias por línea,
regex), se puede construir aparte — el índice de Pagefind ya cubre el caso de
"buscar una palabra en todo el sitio" que pediste.
