# Jay's Bord

The site at [jaysbord.com](https://jaysbord.com). The front page is a dashboard of cards, and each card opens its own small site:

| Card | Address | What it is |
| --- | --- | --- |
| Who Owns It? | `/who-owns-it/` | Socialism and capitalism, explained by one question: who owns the businesses, and who pays? |
| Who Gets What? | `/who-gets-what/` | Pay gaps in America, with how each number is counted and how the right and the left each read it. |

Neither site takes a side.

No database, no logins, no server. It's a folder of pages built from a few data files.

## Run it on your computer

You need [Node.js](https://nodejs.org) version 22 or newer. Then, in this folder:

```
npm install
npm run dev
```

Open the address it prints (usually http://localhost:4321). To make the finished site, run `npm run build`. The result lands in the `dist` folder.

## Where things live

| What | File |
| --- | --- |
| US examples (one page each) | `src/data/examples.json` |
| Myths (one page each) | `src/data/myths.json` |
| Countries (one page each) | `src/data/countries.json` |
| History timeline on the Learn page | `src/data/timeline.json` |
| "Kinds you'll hear about" on the Learn page | `src/data/variants.json` |
| Extra general sources for the Sources page | `src/data/sources.json` |
| Site name, "Last updated" date, the "Spot something wrong?" link | `src/data/site.json` |
| Look and feel | The site uses Deed, Jay's copy of the Jolt design system made for this site (a Claude design system artifact). `src/styles/deed-tokens.css` and `src/styles/deed-components.css` come from Deed and shouldn't be edited here: change Deed, then copy them over. The site's own pieces are in `src/styles/global.css`, using Deed tokens only. Fonts and icons are in `public/deed/`. |
| Who Owns It? pages | `src/pages/who-owns-it/` |
| Who Gets What? pages | `src/pages/who-gets-what/` |
| Who Gets What? content (numbers, claims, causes, sides, game) | `src/data/wage/` |
| The dashboard | `src/pages/index.astro` |
| The frame every page shares (header, footer, theme switch) | `src/layouts/Shell.astro` |
| Old links from before the dashboard | `vercel.json` sends `/learn/`, `/explore/` and the rest to `/who-owns-it/...` |

## Add or edit an example

1. Open `src/data/examples.json`.
2. Copy one whole entry, from its `{` to its `}`, and paste it after another entry. Keep a comma between entries.
3. Change the fields:

| Field | What it does |
| --- | --- |
| `slug` | The web address, like `us-postal-service`. Lowercase, dashes, no spaces. Must be unique. |
| `name` | Short name shown on charts. |
| `question` | The page title, written the way people search: "Is the Post Office socialism?" |
| `cat` | One of `cap` (capitalism), `mix` (mixed), `wel` (government pays or provides), `pub` (public service), `soc` (public or worker-owned business). |
| `label` | Optional. Replaces the category name on the little tag, like "Owned by its members". |
| `pos` | Where the dot sits, 0 (fully private) to 100 (fully public). |
| `home` | Optional. `true` puts it on the home page chart. |
| `own`, `pay` | Who owns it, who pays. |
| `answer` | The one-line answer at the top of the page. |
| `why` | The explanation. Put `[1]` right after a fact to link it to the first source, `[2]` for the second, and so on. |
| `says` | Optional list of `who` and `text` pairs for what each side says. Use `[]` for none. |
| `game` | How it appears in the sorting game: `name`, `hint`, `answers` (any of `cap`, `soc`, `wel`, `mix`) and `why`. |
| `sources` | A list of `label` and `url`. The order sets the `[1]`, `[2]` numbers. |

4. Save. The site builds a new page at `/explore/your-slug/`, adds it to the catalog, the game and the Sources page.

Myths and countries work the same way in their own files. Keep the myths balanced: the same number for the right and the left.

House rules for copy: plain words, no long dashes, every fact gets a source you have actually read, and quotes stay short.

When you change facts, update the date in `src/data/site.json`.

## Where it lives

The site is hosted on Vercel at https://jaysbord.com. Vercel watches this repo, so every push to `main` rebuilds and updates the live site within a minute or two.

The web address is set in `astro.config.mjs`. If you ever move the site to another domain, change it there too, because share previews, the sitemap and the game's "Copy result" link all use it.

## Corrections

Every page links to a GitHub issue form (`.github/ISSUE_TEMPLATE/correction.md`) where readers can report a mistake with a source.

## The share picture

`public/og.png` is the image that shows up when someone shares a link, and `public/favicon.svg` is the tab icon. To remake both, run `python3 scripts/make-og.py` (needs Python with `pip install pillow fonttools brotli`).

## Add another card to the dashboard

1. Make a folder for it in `src/pages/`, like `src/pages/my-topic/`, with an `index.astro` inside.
2. Give it a layout like `src/layouts/Wage.astro`: its name, its four nav links and its footer links.
3. Add a card for it in `src/pages/index.astro`, and a link in `src/lib/bord.js`.
