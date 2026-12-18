import { getCollection, type CollectionEntry } from 'astro:content';

export const difficultyLabel: Record<string, string> = {
	easy: 'Easy',
	medium: 'Medium',
	hard: 'Hard',
	insane: 'Insane',
};

export const osLabel: Record<string, string> = {
	linux: 'Linux',
	windows: 'Windows',
};

/** Todas las entradas de docs cuyo slug vive bajo writeups/, con data completa. */
export async function getWriteups(): Promise<CollectionEntry<'docs'>[]> {
	const docs = await getCollection('docs', (entry) => entry.id.startsWith('writeups/'));
	return docs.sort((a, b) => {
		const da = a.data.date ? new Date(a.data.date).getTime() : 0;
		const db = b.data.date ? new Date(b.data.date).getTime() : 0;
		return db - da;
	});
}
