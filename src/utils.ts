import { getCollection } from 'astro:content';

export type Rank = 'S' | 'A' | 'B' | 'C' | 'D';

// CTF difficulty → ninja mission rank.
const RANKS: Record<string, Rank> = {
  Easy: 'D',
  'Easy-Medium': 'C',
  Medium: 'B',
  'Medium-Hard': 'A',
  Hard: 'A',
  Insane: 'S',
};

export const rankOf = (difficulty?: string): Rank | undefined =>
  difficulty ? RANKS[difficulty] : undefined;

export const formatDate = (d: Date) =>
  d.toLocaleDateString('en-GB', { day: '2-digit', month: 'short', year: 'numeric' });

export const readingTime = (body = '') =>
  Math.max(1, Math.round(body.trim().split(/\s+/).length / 220));

export async function getWriteups() {
  const all = await getCollection('writeups', ({ data }) => !data.draft);
  return all.sort((a, b) => b.data.date.valueOf() - a.data.date.valueOf());
}

export async function getProjects() {
  const all = await getCollection('projects', ({ data }) => !data.draft);
  return all.sort(
    (a, b) =>
      Number(b.data.featured) - Number(a.data.featured) ||
      b.data.date.valueOf() - a.data.date.valueOf(),
  );
}

export async function getReviews() {
  const all = await getCollection('reviews', ({ data }) => !data.draft);
  return all.sort((a, b) => b.data.date.valueOf() - a.data.date.valueOf());
}

// Points of an Archimedean spiral, used for the Uzumaki-style logo and headband.
export function spiralPath(turns = 2.6, step = 0.18, scale = 1.6) {
  let d = '';
  for (let t = 0; t <= turns * Math.PI * 2; t += step) {
    const r = scale * t;
    const x = (r * Math.cos(t)).toFixed(2);
    const y = (r * Math.sin(t)).toFixed(2);
    d += d ? ` L${x},${y}` : `M${x},${y}`;
  }
  return d;
}
