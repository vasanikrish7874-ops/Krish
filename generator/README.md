# Site generator for krishvasani.com

`gen.py` builds the blog posts, blog index, service pages, hire page and `sitemap.xml`
inside `../krish-site/`. Content lives in `posts*.py` and `services.py`. The icon sprite lives in `sprite_data.py`.

Run from this folder (Python 3, standard library only):

    python3 gen.py

Edit content here, not in the generated HTML, or the next run overwrites it.

Hand-maintained files (gen.py never writes them): `krish-site/index.html` (gen.py patches parts of it in place),
`krish-site/404.html`, `krish-site/assets/js/content.js`, `krish-site/llms.txt`, `krish-site/vercel.json`.

Merged posts are listed in `REDIRECTS` in gen.py. Their text stays in `posts*.py`, but no page is generated for them,
and gen.py stops with an error unless `krish-site/vercel.json` has the same permanent redirects.

Vercel's Root Directory is `krish-site`, so this folder is never deployed.
