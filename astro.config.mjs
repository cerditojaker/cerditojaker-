// @ts-check
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';

// https://astro.build/config
export default defineConfig({
	site: 'https://cerditojaker.dev',
	integrations: [
		starlight({
			title: 'cerditojaker',
			description: 'Apuntes y write-ups de máquinas — notas de un estudiante de ciberseguridad.',
			customCss: ['./src/styles/custom.css'],
			components: {
				PageTitle: './src/components/PageTitle.astro',
				Sidebar: './src/components/Sidebar.astro',
			},
			sidebar: [
				{
					label: 'Write-ups',
					items: [
						{ label: 'Todos los write-ups', link: '/writeups/' },
						{ autogenerate: { directory: 'writeups' } },
					],
				},
				{
					label: 'Apuntes',
					items: [{ autogenerate: { directory: 'apuntes' } }],
				},
			],
		}),
	],
});
