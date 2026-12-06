import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

const writeups = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/writeups' }),
  schema: z.object({
    title: z.string(),
    description: z.string(),
    date: z.coerce.date(),
    ctf: z.string(),
    category: z.string(),
    difficulty: z
      .enum(['Easy', 'Easy-Medium', 'Medium', 'Medium-Hard', 'Hard', 'Insane'])
      .optional(),
    tags: z.array(z.string()).default([]),
    source: z.string().url().optional(),
    cover: z.string().optional(),
    // An event overview: shown as the event's intro on the writeups page, not as a challenge.
    recap: z.boolean().default(false),
    draft: z.boolean().default(false),
  }),
});

const projects = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/projects' }),
  schema: z.object({
    title: z.string(),
    description: z.string(),
    date: z.coerce.date(),
    stack: z.array(z.string()).default([]),
    repo: z.string().url().optional(),
    demo: z.string().url().optional(),
    cover: z.string().optional(),
    featured: z.boolean().default(false),
    rank: z.enum(['S', 'A', 'B', 'C', 'D']).default('B'),
    draft: z.boolean().default(false),
  }),
});

export const collections = { writeups, projects };
