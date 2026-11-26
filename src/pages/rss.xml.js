import rss from '@astrojs/rss';
import { SITE } from '../config';
import { getWriteups } from '../utils';

export async function GET(context) {
  const writeups = await getWriteups();
  return rss({
    title: `${SITE.name} · Scrolls`,
    description: SITE.description,
    site: context.site,
    items: writeups.map((w) => ({
      title: w.data.title,
      description: w.data.description,
      pubDate: w.data.date,
      categories: [w.data.ctf, w.data.category, ...w.data.tags],
      link: `/writeups/${w.id}/`,
    })),
  });
}
