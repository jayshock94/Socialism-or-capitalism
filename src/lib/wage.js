// Helpers for Who Gets What? (the pay-gap project on Jay's Bord).
export { rich, plain, bord } from './site.js';
const base = import.meta.env.BASE_URL.replace(/\/$/, '');
export const ROOT = '/who-gets-what';
/** Build a link inside Who Gets What?, e.g. wurl('/numbers/') */
export const wurl = (path = '/') => base + ROOT + path;

export const TOPICS = {
  women: 'Men and women',
  race: 'Race',
  class: 'Classes',
  start: 'Head starts',
  top: 'The top',
  policy: 'Policy',
  power: 'Money and power',
};

// Who is speaking. Each side gets a colour, a shape and words, never a party colour.
export const SIDES = {
  right: { name: 'Right-leaning reading', chip: 'cap' },
  left: { name: 'Left-leaning reading', chip: 'soc' },
  common: { name: 'Where both agree', chip: 'wel' },
};

export const LEANS = {
  gov: 'Government or central bank',
  neutral: 'Non-partisan',
  study: 'Academic research',
  left: 'Left-leaning',
  right: 'Right-leaning',
  trade: 'Industry or data company',
  news: 'News',
};
