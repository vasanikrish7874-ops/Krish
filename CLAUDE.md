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
- Content lives in `generator/posts*.py` (blog posts, including `posts_k.py`), `generator/services.py` (service pages), `generator/pages.py` (copy for About, Work, Services, Process, FAQ, the tools list and the "why clients hire me" block) and `generator/sprite_data.py` (icon sprite).
- Section pages `/about/`, `/work/`, `/services/`, `/process/` and `/faq/` are written by `write_page()` in `gen.py`. The homepage is a short hub that links to them.
- `generator/covers.py` draws the SVG cover for every blog post (`assets/img/covers/<slug>.svg`) and the panel for every service (`assets/img/panels/<key>.svg`). Each cover is unique per slug; add a motif to a tag's pool rather than reusing a cover.
- Tool and profile icons are user supplied PNGs in `krish-site/assets/img/icons/` (128px rounded tiles), mapped by name in `ICON_FILE` in `gen.py`. Do not draw or fetch brand logos; replace a file only with one the owner provides.
- Homepage markers filled by `gen.py`: `<!-- gen:why -->`, `<!-- gen:tools -->`, `<!-- gen:faq -->`, `<!-- gen:services -->`. The footer and the floating WhatsApp button (`WA_FLOAT`) come from `footer()` on every page.
- Profile links (`PROFILES` in `gen.py`) appear on the hire page and in the footer, open in a new tab, and must not duplicate the socials in `SOCIALS`. No hidden links, link exchanges or paid links.
- Merged posts are listed in `REDIRECTS` in `gen.py`. Their text stays in `posts*.py` but no page is generated. `gen.py` stops with an error unless `krish-site/vercel.json` has the same permanent (308) redirects.
- In-body links are written in the content itself with `[anchor](blog/slug/)`, `[anchor](services/slug/)` or `[anchor](hire-video-editor/)` markup, in both `posts*.py` and `services.py`. `gen.py` escapes the text, then turns the markup into links and stops if a target is not a live page (so no link can point at a redirect).
- `INLINE_LINKS` in `gen.py` is the older fallback: one service link on an existing phrase for posts that do not carry their own link markup. Pinned "Keep reading" lists are set in `RELATED` in `gen.py`.
- Hand-maintained files that `gen.py` does not write: `krish-site/index.html` (gen.py patches parts of it in place), `krish-site/404.html`, `krish-site/assets/js/content.js`, `krish-site/llms.txt`, `krish-site/robots.txt`, `krish-site/vercel.json`.
- Cache busting: bump `ASSET_V` in `gen.py` and the `?v=` values in `index.html` and `404.html` together when CSS or JS changes.
- Contact form: Web3Forms (client-side access key in `assets/js/main.js`). Messages go to vasanikrish7874@gmail.com.

## Content and copy

- No em dashes in site copy. Do not name employers or schools on the site.
- Keep `llms.txt` guide counts and links in step with the live posts.

## Dec 11 2026 update rules
- Prices appear only as set in `PRICES` and `PACKAGES` in `generator/pages.py` (About #pricing, Services #packages, a price line near each service page CTA). The flexible price line is `FLEX`. Never add other numbers.
- Banned words anywhere on the site (titles, meta, headings, body): cheap, cheapest, affordable, budget, low cost, low price, inexpensive, bargain, discount, free, save money, cost cutting, plus "hire from India" cost framing, "without paying agency rates" and "tight budget". The contact form field label "Budget" and the `FLEX` line are the only exceptions.
- Visible buttons and headings say "Work with me", never "Hire". URLs keep `hire-video-editor/`.
- Package buttons link to `hire-video-editor/?package=<slug>`; `main.js` fills service, project details, budget and a hidden package field, and shows a WhatsApp fallback if sending fails.
- 20 posts were removed on Dec 11 2026 (`REMOVED` in `gen.py`); each 308 redirects to the page listed there and in `vercel.json`. Never link to them.
- Flags in `krish-site/assets/img/flags/` come from the MIT licensed flag-icons package.

## Dec 26 2026 update rules
- 20 premium posts live from Krish's drafts in generator/posts_p.py (POSTS_P, date 2026-12-26). Bodies are kept as written. They have no Quick answer box or Key takeaways (answer and takeaways are None); "intro" holds the opening paragraphs after the lede.
- Existing posts' "Keep reading" lists, the hire page guides list and the hire page industry list draw only from posts that existed before Dec 26, so adding posts does not change older pages.
- Social links: SOCIALS (round icon buttons) gained X, Hashnode and GitHub; PROFILES ("Find me on") gained X, Behance, Hashnode, Quora, Reddit and GitHub at the end. Tile icons are official Simple Icons glyphs (CC0) in assets/img/icons; button icons are symbols in sprite_data.py.
- Outside links in post text are allowed only for URLs listed in EXT_LINKS in gen.py (currently the Flowjam guide in saas-onboarding-videos).
