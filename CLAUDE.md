# CLAUDE.md: krishvasani.com

Read this file before making any change to the website. These rules are permanent.
Do not repeat a full SEO audit unless the owner asks for one.

## Maintenance rules

1. Preserve the existing SEO structure and the Phase 1 improvements (merged posts, redirects, internal links, retitles).
2. The Python generator in `generator/` is the source of truth. Never hand-edit generated HTML when the change belongs in the generator.
3. Every new or updated page needs a unique title, meta description, H1, canonical URL and relevant structured data.
4. Update `sitemap.xml` whenever indexable pages are added, removed or change URL. Include only valid canonical URLs.
5. Keep URLs stable. If a URL must change, add a permanent redirect and update every internal link that points to it.
6. Use descriptive internal link anchors that point directly to live pages, never through a redirect.
7. Keep `robots.txt`, HTTPS, the non-www canonical domain (`https://krishvasani.com/`) and trailing-slash URLs as they are.
8. No thin, duplicate, mass-generated or keyword-stuffed content. Prioritise original, useful articles.
9. Preserve the existing design, animations, forms and functionality unless explicitly asked to change them.
10. Before deployment, back up the changes and verify the generated HTML, sitemap, metadata, redirects, broken links and site functionality.
11. Never deploy without the owner's explicit approval. Pushing to `main` deploys automatically on Vercel, so a push counts as a deployment.

## How the project is built

- Repo: `vasanikrish7874-ops/Krish`. Hosting: Vercel project `krish-site`, Root Directory `krish-site` (do not change it). `generator/` is never deployed.
- Plain static HTML. Folder routing (`page/index.html`), `trailingSlash: true` in `krish-site/vercel.json`.
- Build: `cd generator && python3 gen.py` (Python 3, standard library only). It writes blog posts, the blog index, service pages, the hire page and `sitemap.xml` into `../krish-site/`.
- Content lives in `generator/posts*.py` (blog posts), `generator/services.py` (service pages) and `generator/sprite_data.py` (icon sprite).
- Merged posts are listed in `REDIRECTS` in `gen.py`. Their text stays in `posts*.py` but no page is generated. `gen.py` stops with an error unless `krish-site/vercel.json` has the same permanent (308) redirects.
- In-body links are written in the content itself with `[anchor](blog/slug/)`, `[anchor](services/slug/)` or `[anchor](hire-video-editor/)` markup, in both `posts*.py` and `services.py`. `gen.py` escapes the text, then turns the markup into links and stops if a target is not a live page (so no link can point at a redirect).
- `INLINE_LINKS` in `gen.py` is the older fallback: one service link on an existing phrase for posts that do not carry their own link markup. Pinned "Keep reading" lists are set in `RELATED` in `gen.py`.
- Hand-maintained files that `gen.py` does not write: `krish-site/index.html` (gen.py patches parts of it in place), `krish-site/404.html`, `krish-site/assets/js/content.js`, `krish-site/llms.txt`, `krish-site/robots.txt`, `krish-site/vercel.json`.
- Cache busting: bump `ASSET_V` in `gen.py` and the `?v=` values in `index.html` and `404.html` together when CSS or JS changes.
- Contact form: Web3Forms (client-side access key in `assets/js/main.js`). Messages go to vasanikrish7874@gmail.com.

## Content and copy

- No em dashes in site copy. Do not name employers or schools on the site.
- Keep `llms.txt` guide counts and links in step with the live posts.
