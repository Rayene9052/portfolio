# Rayene Knani · Security Engineer & CTF Player

Personal site and blog for CTF writeups ("scrolls") and projects ("missions"). It uses a dark, Naruto Shippuden-inspired theme with original SVG art: a blood moon with a turning eye pattern, red clouds, crows, a headband logo, falling leaves and chakra embers.

Built with [Astro](https://astro.build) and served as static files by nginx in Docker.

## Run it

You only need Docker. Node is not required on your machine.

**Production** (nginx, http://localhost:8080):

```bash
docker compose up -d --build
```

**Development** (live reload, http://localhost:4321):

```bash
docker compose -f docker-compose.dev.yml up
```

To deploy on a real domain, copy `.env.example` to `.env` and set `SITE_URL` (used for canonical links and RSS) and `PORT`.

## Write a new writeup

Add a Markdown file to `src/content/writeups/`. The filename becomes the URL.

```markdown
---
title: "Challenge name: one-line hook"
description: "What the bug is and how you got the flag."
date: 2026-11-01
ctf: Some CTF 2026
category: Web            # Web, Crypto, Pwn, Reverse, Forensics, OSINT, Misc, Multi
difficulty: Medium       # Easy | Easy-Medium | Medium | Medium-Hard | Hard | Insane (omit for event recaps)
tags: [ssti, jinja2]
source: https://github.com/Rayene9052/...   # optional
---

## Recon
...
```

Difficulty is shown as a ninja mission rank: Easy = D, Easy-Medium = C, Medium = B, Medium-Hard/Hard = A, Insane = S. Without a difficulty, the post shows the 巻 scroll badge (for event recaps).

Put images in `public/images/` and reference them as `/images/name.png`.

## Add a project

Add a Markdown file to `src/content/projects/` with `title`, `description`, `date`, `stack`, `repo`, `rank` (S–D) and `featured: true` to pin it to the home page.

## Personalize

- `src/config.ts`: name, links, tagline, email and the "Jutsu arsenal" skills.
- `src/pages/about.astro`: bio and timeline.
- `src/styles/global.css`: colors (`--orange`, `--red`, ...) and fonts.

## Structure

```
src/
  components/   Hero, Sharingan, RedCloud, Headband, ChakraField (canvas), cards, nav
  content/      writeups/ and projects/ (Markdown)
  layouts/      Base and Post (reading layout with TOC and progress bar)
  pages/        home, writeups, projects, about, 404, rss.xml
Dockerfile               multi-stage: node build → nginx
docker-compose.yml       production
docker-compose.dev.yml   dev server with live reload
nginx.conf               gzip, caching, security headers
```

Naruto is © Masashi Kishimoto / Shueisha. This is a fan-styled personal site and all artwork in it is original SVG.
