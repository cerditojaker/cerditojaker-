import { defineCollection, z } from 'astro:content';
import { docsLoader } from '@astrojs/starlight/loaders';
import { docsSchema } from '@astrojs/starlight/schema';

export const collections = {
	docs: defineCollection({
		loader: docsLoader(),
		schema: docsSchema({
			extend: ({ image }) =>
				z.object({
					// Campos propios para write-ups de máquinas.
					// Todos opcionales: los apuntes "normales" no los necesitan.
					os: z.enum(['linux', 'windows']).optional(),
					difficulty: z.enum(['easy', 'medium', 'hard', 'insane']).optional(),
					platform: z.enum(['htb', 'thm', 'vulnhub', 'otro']).optional(),
					date: z.coerce.date().optional(),
					updated: z.coerce.date().optional(),
					tags: z.array(z.string()).default([]),
					// Imagen de portada/avatar de la máquina. Ruta relativa al archivo
					// .md, ej: "./dyplesher.png" con el archivo junto al write-up.
					image: image().optional(),
				}),
		}),
	}),
};
