import { defineConfig } from 'astro/config';

// SITE_URL is used for canonical links and the RSS feed. Set it to your real domain in production.
export default defineConfig({
  site: process.env.SITE_URL || 'http://localhost:8080',
  markdown: {
    shikiConfig: { theme: 'tokyo-night', wrap: false },
  },
  vite: {
    // Docker Desktop on Windows doesn't forward file events into containers, so poll in dev.
    server: { watch: { usePolling: process.env.CHOKIDAR_USEPOLLING === 'true' } },
  },
});
