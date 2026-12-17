// Builds /robots.txt so the sitemap link always matches the `site` in astro.config.mjs.
export function GET({ site }) {
  const base = import.meta.env.BASE_URL.replace(/\/$/, '');
  return new Response(`User-agent: *\nAllow: /\n\nSitemap: ${new URL(base + '/sitemap-index.xml', site).href}\n`);
}
