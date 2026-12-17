import rss from '@astrojs/rss';
import { SITE } from '../config';
import { getReviews, getWriteups } from '../utils';

export async function GET(context) {
  const writeups = await getWriteups();
  const reviews = await getReviews();
  const items = [
    ...writeups.map((w) => ({
      title: w.data.title,
      description: w.data.description,
      pubDate: w.data.date,
      categories: [w.data.ctf, w.data.category, ...w.data.tags],
      link: `/writeups/${w.id}/`,
    })),
    ...reviews.map((r) => ({
      title: r.data.title,
      description: r.data.description,
      pubDate: r.data.date,
      categories: ['Review', r.data.cert, ...r.data.tags],
      link: `/reviews/${r.id}/`,
    })),
  ].sort((a, b) => b.pubDate.valueOf() - a.pubDate.valueOf());
  return rss({
    title: `${SITE.name} · Scrolls`,
    description: SITE.description,
    site: context.site,
    items,
  });
}
