import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';

// CHANGE THIS to your real domain once you have one.
const SITE = process.env.SITE_URL || 'https://whoownsit.example';
// Only needed for GitHub Pages project sites (the workflow sets it for you).
const BASE = process.env.BASE_PATH || '/';

export default defineConfig({
  site: SITE,
  base: BASE,
  trailingSlash: 'always',
  integrations: [sitemap()],
});
