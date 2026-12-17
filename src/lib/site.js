// Small helpers shared by every page. You shouldn't need to edit this file.

export const CATS = {
  cap: { name: 'Capitalism', short: 'Private owners, selling things for profit.' },
  mix: { name: 'Mixed', short: 'Some of each.' },
  wel: { name: 'Government pays or provides', short: 'Taxes fund it, but nobody new owns anything.' },
  pub: { name: 'Public service', short: 'Government runs it, taxes pay for it, nobody sells it.' },
  soc: { name: 'Public or worker-owned business', short: 'The government, the workers or the members own a business.' },
};

// Dot colour on the chart: public services share the grey of "government pays".
export const dot = (cat) => (cat === 'pub' ? 'wel' : cat);
export const chipLabel = (x) => x.label || CATS[x.cat].name;

const base = import.meta.env.BASE_URL.replace(/\/$/, '');
/** Build an internal link that works on any host, e.g. url('/learn/') */
export const url = (path = '/') => base + path;

const esc = (s) =>
  String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);

/** Turn "[1]" markers in copy into small links to that entry's sources. */
export function rich(text, sources = []) {
  return esc(text).replace(/\s?\[(\d+)\]/g, (m, n) => {
    const s = sources[n - 1];
    if (!s) return '';
    return `<a class="cite" href="${esc(s.url)}" rel="noopener" title="${esc(s.label)}" aria-label="Source: ${esc(s.label)}">[${n}]</a>`;
  });
}
/** Same copy with the "[1]" markers removed (for meta descriptions, the game, etc.) */
export const plain = (text) => String(text).replace(/\s?\[\d+\]/g, '');
