# Who Owns It?

A small website that explains socialism and capitalism with one question: who owns the businesses, and who pays? It sorts real examples (the Post Office, Medicare, Amazon, Denmark, China) by that question, and it doesn't take a side on which system is better.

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
| Colors and fonts | top of `src/styles/global.css` (the font is loaded in `src/layouts/Base.astro`) |
| Page layouts | `src/pages/` |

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

## Put it online

**Before you launch:** open `astro.config.mjs` and change `https://whoownsit.example` to your real web address. Share previews, the sitemap and the game's "Copy result" link all use it.

### Vercel (easiest)

1. Go to vercel.com and sign in with GitHub.
2. Choose "Add New Project" and pick this repo.
3. Click Deploy. Vercel recognizes Astro, so there's nothing to set up.

Every push to `main` updates the site.

### GitHub Pages (also free)

1. In the repo on GitHub, go to Settings, then Pages.
2. Under Source, choose "GitHub Actions".
3. Push to `main`. The workflow in `.github/workflows/deploy.yml` builds and publishes it.

If you use a custom domain with GitHub Pages, set `site` in `astro.config.mjs` and delete the two `SITE_URL` and `BASE_PATH` lines in the workflow file.

## Corrections

Every page links to a GitHub issue form (`.github/ISSUE_TEMPLATE/correction.md`) where readers can report a mistake with a source.

## The share picture

`public/og.png` is the image that shows up when someone shares a link. To remake it, run `python3 scripts/make-og.py` (needs Python with Pillow).
