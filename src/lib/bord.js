// The dashboard's own frame settings (name, footer). Projects have theirs in the layouts.
import { bord } from './site.js';
export const bordShell = {
  name: "Jay's Bord",
  tagline: 'Small sites about big arguments.',
  home: bord('/'),
  og: '/og-bord.png',
  ogAlt: "Jay's Bord: small sites about big arguments.",
  icon: '/favicon-bord.svg',
  nav: [],
  footNote: 'Small sites about big arguments. I don\'t pick a winner on any of them.',
  footLinks: [
    [bord('/who-owns-it/'), 'Who Owns It?'],
    [bord('/who-gets-what/'), 'Who Gets What?'],
    ['https://github.com/jayshock94/socialism-or-capitalism', 'The code'],
  ],
};
