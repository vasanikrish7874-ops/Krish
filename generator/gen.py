import re, json, html, os
from posts import POSTS as OLD
from posts_a import POSTS_A
from posts_b import POSTS_B
from posts_c import POSTS_C
from posts_d import POSTS_D
from posts_e import POSTS_E
from posts_f import POSTS_F
from posts_g import POSTS_G
from posts_h import POSTS_H
from posts_i import POSTS_I
from posts_j import POSTS_J
from posts_k import POSTS_K
from posts_p import POSTS_P
for _p in OLD: _p.setdefault("date", "2026-11-23")
NEW = POSTS_A + POSTS_B + POSTS_C + POSTS_D + POSTS_E
for _p in NEW: _p.setdefault("date", "2026-11-27")
NEW2 = POSTS_F + POSTS_G + POSTS_H + POSTS_I + POSTS_J
for _p in NEW2: _p.setdefault("date", "2026-11-28")
for _p in POSTS_K: _p.setdefault("date", "2026-12-05")
for _p in POSTS_P: _p.setdefault("date", "2026-12-26")
POSTS = POSTS_P + POSTS_K + NEW + NEW2 + OLD
_seen = set()
for _p in POSTS:
    assert _p["slug"] not in _seen, _p["slug"]; _seen.add(_p["slug"])

# ---------- Phase 1 (2026-11-30): consolidation, redirects, internal links ----------
# Merged posts: their source text stays in posts*.py, but no page, card, related link or sitemap entry
# is generated for them. vercel.json must hold the same map as permanent (308) redirects.
REDIRECTS = {
    "caption-styles-for-short-form": "animated-caption-timing",
    "motion-graphics-for-saas": "saas-explainer-video-guide",
}
# Dec 11 2026: posts removed from the site (cheap lead and generic hiring guides). Source text stays in
# posts*.py but nothing is generated. Each URL 308 redirects to the page given here (see vercel.json).
# The two older merged posts that pointed at removed posts now go straight to the final page (no chains).
REMOVED = {
    "how-much-does-a-video-editor-cost": "hire-video-editor/",
    "video-editing-packages-explained": "services/",
    "hire-video-editor-from-india": "about/",
    "fiverr-vs-upwork-vs-direct-video-editor": "hire-video-editor/",
    "freelance-video-editor-vs-agency": "hire-video-editor/",
    "monthly-video-editing-retainer": "services/",
    "outsource-video-editing-guide": "hire-video-editor/",
    "in-house-vs-freelance-video-editor": "hire-video-editor/",
    "motion-graphics-templates-vs-custom": "services/motion-graphics/",
    "paid-test-project-for-video-editors": "hire-video-editor/",
    "how-to-hire-a-video-editor": "hire-video-editor/",
    "hire-short-form-video-editor": "services/short-form-video-editing/",
    "hire-youtube-video-editor": "services/short-form-video-editing/",
    "hire-motion-graphics-designer": "services/motion-graphics/",
    "hire-ugc-video-editor": "services/ugc-ad-creative-editing/",
    "hire-podcast-video-editor": "services/short-form-video-editing/",
    "questions-to-ask-before-hiring-a-video-editor": "hire-video-editor/",
    "video-editor-job-description-template": "hire-video-editor/",
    "red-flags-when-hiring-a-video-editor": "hire-video-editor/",
    "video-editor-vs-videographer": "services/",
    "freelance-video-editor-rates-2026": "hire-video-editor/",
    "affordable-video-editing-what-you-get": "services/",
}
ALL_POSTS = POSTS
POSTS = [_p for _p in ALL_POSTS if _p["slug"] not in REDIRECTS and _p["slug"] not in REMOVED]
LIVE = {_p["slug"] for _p in POSTS}
# Dec 11 2026: the "Hiring" topic is shown as "Working with an editor" (no "hire" in visible headings).
for _p in ALL_POSTS:
    if _p["tag"] == "Hiring": _p["tag"] = "Working with an editor"
assert all(src in _seen for src in list(REDIRECTS) + list(REMOVED)), "unknown redirect source"
assert all(dst in LIVE for dst in REDIRECTS.values()), "redirect target must be a live post"
# vercel.json must hold exactly these redirects
_vr = {r["source"]: r["destination"] for r in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "krish-site", "vercel.json")))["redirects"]}
_want = {f"/blog/{k}/": f"/blog/{v}/" for k, v in REDIRECTS.items()}
_want.update({f"/blog/{k}/": "/" + v for k, v in REMOVED.items()})
assert _vr == _want, ("vercel.json redirects out of sync", set(_vr.items()) ^ set(_want.items()))

# One contextual link per post: (exact phrase already in the post body, target path). The phrase is
# escaped like all other text; only that first match is wrapped in <a>. No new words are added.
INLINE_LINKS = {
    "tiktok-video-editing-tips": ("brand videos", "services/short-form-video-editing/"),
    "youtube-shorts-editing-guide": ("Reframe horizontal footage to vertical", "services/short-form-video-editing/"),
    "instagram-reels-for-business": ("A simple Reel every week", "services/short-form-video-editing/"),
    "short-form-content-plan-for-brands": ("short-form editor", "services/short-form-video-editing/"),
    "data-visualization-motion-graphics": ("Movement shows change", "services/motion-graphics/"),
    "explainer-video-animation-styles": ("Kinetic typography", "services/motion-graphics/"),
    "saas-onboarding-videos": ("first task walkthrough", "services/saas-video-editing/"),
    "app-promo-video-guide": ("Animate screen changes", "services/saas-video-editing/"),
    "product-launch-video-checklist": ("Main video for the website and announcement", "services/saas-video-editing/"),
    "video-ad-creative-tips": ("Several creatives", "services/ugc-ad-creative-editing/"),
    "video-editor-for-ecommerce-brands": ("UGC", "services/ugc-ad-creative-editing/"),
    "youtube-ads-editing": ("Show the product solving it", "services/ugc-ad-creative-editing/"),
    "testimonial-video-editing": ("strongest quotes", "services/corporate-video-editing/"),
    "webinar-to-short-clips": ("Reframe speakers and slides", "services/corporate-video-editing/"),
    "linkedin-video-editor-for-b2b": ("Event recaps", "services/corporate-video-editing/"),
    "ai-avatar-videos-for-business": ("AI-generated", "services/ai-video/"),
    "ai-b-roll-generation": ("AI-generated", "services/ai-video/"),
    "ai-tools-video-editors-use": ("Generating concept shots", "services/ai-video/"),
}
# Pinned "Keep reading" cross-links (filled up to 3 by the usual tag rule).
RELATED = {
    "podcast-video-editing-guide": ["repurpose-podcast-into-shorts"],
    "repurpose-podcast-into-shorts": ["podcast-video-editing-guide"],
    "reels-vs-tiktok-vs-youtube-shorts-editing": ["tiktok-video-editing-tips", "youtube-shorts-editing-guide", "instagram-reels-for-business", "best-video-length-for-reels"],
    "tiktok-video-editing-tips": ["reels-vs-tiktok-vs-youtube-shorts-editing"],
    "youtube-shorts-editing-guide": ["reels-vs-tiktok-vs-youtube-shorts-editing"],
    "instagram-reels-for-business": ["reels-vs-tiktok-vs-youtube-shorts-editing"],
    "best-video-length-for-reels": ["reels-vs-tiktok-vs-youtube-shorts-editing"],
    "video-editor-for-ecommerce-brands": ["ecommerce-product-video-ads"],
    "ecommerce-product-video-ads": ["video-editor-for-ecommerce-brands"],
    "youtube-video-editing-workflow": ["youtube-video-editing-checklist"],
    "youtube-video-editing-checklist": ["youtube-video-editing-workflow"],
    "pacing-retention-cuts": ["youtube-retention-editing"],
    "youtube-retention-editing": ["pacing-retention-cuts"],
    "video-hook-first-3-seconds": ["hook-variations-for-ad-testing"],
    "hook-variations-for-ad-testing": ["video-hook-first-3-seconds"],
    "video-editor-portfolio-2026": ["video-editor-portfolio-what-to-look-for"],
    "video-editor-portfolio-what-to-look-for": ["video-editor-portfolio-2026"],
    "short-form-content-plan-for-brands": ["instagram-reels-for-business"],
}
for _s, _rel in RELATED.items():
    assert _s in LIVE and all(_r in LIVE for _r in _rel), ("related must use live posts", _s)
HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.abspath(os.environ.get("KRISH_SITE", os.path.join(HERE, "..", "krish-site")))
BASE = "https://krishvasani.com/"
DATE = "2026-11-23"
import datetime as _dt
def nice_date(d):
    return _dt.date.fromisoformat(d).strftime("%b %d, %Y").replace(" 0", " ")
ASSET_V = "20261211a"
# UI panel artwork: one cover per blog post, one panel per service (see covers.py)
from covers import post_cover, service_panel
os.makedirs(f"{SITE}/assets/img/covers", exist_ok=True); os.makedirs(f"{SITE}/assets/img/panels", exist_ok=True)
for _p in POSTS:
    open(f"{SITE}/assets/img/covers/{_p['slug']}.svg", "w").write(post_cover(_p["slug"], "Hiring" if _p["tag"] == "Working with an editor" else _p["tag"]))
for _k in ("short", "motion", "saas", "ugc", "corporate", "ai"):
    open(f"{SITE}/assets/img/panels/{_k}.svg", "w").write(service_panel(_k))
def cover_img(p, slug, cls="post-cover"):
    return f'<img class="{cls}" src="{p}assets/img/covers/{slug}.svg" alt="" width="640" height="360" loading="lazy" decoding="async">'
from sprite_data import SPRITE_SVG as SPRITE  # same content as sprite.svg, stored as a Python string
E = html.escape

home = open(f"{SITE}/index.html").read()
LOGO = re.search(r'<svg viewBox="0 0 64 64" width="38".*?</svg>', home, re.S).group(0)

SOCIALS = [
  ("wa", "WhatsApp", "https://wa.me/917874239879"),
  ("li", "LinkedIn", "https://www.linkedin.com/in/vasanikrish"),
  ("ig", "Instagram", "https://www.instagram.com/vasani._.krish/"),
  ("be", "Behance", "https://www.behance.net/krishvasani"),
  ("yt", "YouTube", "https://www.youtube.com/@KrishInstinctEdits"),
  ("up", "Upwork", "https://www.upwork.com/freelancers/~0138cc799514eaa2b2"),
  ("fv", "Fiverr", "https://www.fiverr.com/vasanikrish"),
  ("qu", "Quora", "https://www.quora.com/profile/Krish-Vasani-7/"),
  ("rd", "Reddit", "https://www.reddit.com/user/Krish_Vasani/"),
  ("x", "X", "https://x.com/VasaniKrish_21"),
  ("hn", "Hashnode", "https://hashnode.com/@krishvasani"),
  ("gh", "GitHub", "https://github.com/vasanikrish7874-ops"),
]
PROFILES = [
  ("dev.to", "https://dev.to/vasanikrish"), ("Medium", "https://medium.com/@krishvasani"), ("Substack", "https://substack.com/@krishvasani78"),
  ("Blogger", "https://krishvasani78.blogspot.com/"), ("WordPress.com", "https://krishvasani78.wordpress.com/"), ("Stage 32", "https://www.stage32.com/profile/krish-vasani"),
  ("Dribbble", "https://dribbble.com/krishvasani"), ("Pexels", "https://www.pexels.com/@krish-vasani-2152172680/"), ("Pinterest", "https://in.pinterest.com/krishvasani08/"),
  ("Vimeo", "https://vimeo.com/user266377606"), ("Muzli Me", "https://me.muz.li/krishvasani"), ("Indie Hackers", "https://www.indiehackers.com/krishvasani"),
  ("Flipboard", "https://flipboard.com/@krishvasani"), ("Google Sites", "https://sites.google.com/view/krishvasani/home"), ("Contra", "https://contra.com/krish_vasani_quibfqm2"),
  ("X", "https://x.com/VasaniKrish_21"), ("Behance", "https://www.behance.net/krishvasani"), ("Hashnode", "https://hashnode.com/@krishvasani"),
  ("Quora", "https://www.quora.com/profile/Krish-Vasani-7/"), ("Reddit", "https://www.reddit.com/user/Krish_Vasani/"), ("GitHub", "https://github.com/vasanikrish7874-ops"),
]
ICON_FILE = {"dev.to": "dev-to", "Medium": "medium", "Substack": "substack", "Blogger": "blogger", "WordPress.com": "wordpress", "Stage 32": "stage-32",
  "Dribbble": "dribbble", "Pexels": "pexels", "Pinterest": "pinterest", "Vimeo": "vimeo", "Muzli Me": "muzli", "Indie Hackers": "indie-hackers",
  "Flipboard": "flipboard", "Google Sites": "google-sites", "Contra": "contra",
  "X": "x", "Behance": "behance", "Hashnode": "hashnode", "Quora": "quora", "Reddit": "reddit", "GitHub": "github",
  "After Effects": "after-effects", "Premiere Pro": "premiere-pro", "DaVinci Resolve": "davinci-resolve", "Photoshop": "photoshop", "Illustrator": "illustrator",
  "CapCut": "capcut", "Higgsfield": "higgsfield", "Google Flow": "google-flow", "ElevenLabs": "elevenlabs", "Kling AI": "kling-ai"}
def ico(name, p="", cls="bico"):
    return f'<img class="{cls}" src="{p}assets/img/icons/{ICON_FILE[name]}.png?v={ASSET_V}" alt="" width="64" height="64" loading="lazy" decoding="async">'
def profiles(cls="profiles", p=""):
    return f'<ul class="{cls}">' + "".join(f'<li><a href="{u}" target="_blank" rel="noopener me">{ico(n, p)}{E(n)}<svg aria-hidden="true"><use href="#i-arrow"/></svg></a></li>' for n, u in PROFILES) + '</ul>'
def icons(cls="socials"):
    li = "".join(f'<li><a class="soc soc-{k}" href="{u}" rel="noopener me" target="_blank" aria-label="{n}" title="{n}"><svg aria-hidden="true"><use href="#i-{k}"/></svg></a></li>' for k, n, u in SOCIALS)
    return f'<ul class="{cls}">{li}</ul>'

FOOT_COLS = [
  ("Work with me", [("hire-video-editor/", "Work with me"), ("services/#packages", "Packages"), ("about/#pricing", "Pricing"), ("hire-video-editor/#contact", "Contact")]),
  ("Explore", [("about/", "About"), ("work/", "Work"), ("services/", "All services"), ("process/", "Process"), ("faq/", "FAQ"), ("blog/", "Blog")]),
  ("Services", [("services/short-form-video-editing/", "Short-form editing"), ("services/motion-graphics/", "Motion graphics"), ("services/saas-video-editing/", "SaaS videos"), ("services/ugc-ad-creative-editing/", "UGC ad editing"), ("services/ai-video/", "AI video"), ("services/corporate-video-editing/", "Corporate videos")]),
  ("Guides", [("blog/", "All articles"), ("blog/#t-working-with-an-editor", "Working with an editor"), ("blog/#t-short-form", "Short-form tips"), ("blog/#t-youtube", "YouTube editing"), ("blog/#t-motion", "Motion design")]),
]
WA_FLOAT = '<a class="wa-float" href="https://wa.me/917874239879" target="_blank" rel="noopener" aria-label="Chat with Krish on WhatsApp" title="Chat on WhatsApp"><svg aria-hidden="true"><use href="#i-wa"/></svg></a>'
def footer(p):
    cols = ""
    for head, links in FOOT_COLS:
        items = "".join(f'<li><a href="{p + u}">{t}</a></li>' for u, t in links)
        cols += f'<div class="foot-col"><p class="foot-h">{head}</p><ul>{items}</ul></div>'
    return f'''<footer class="footer">
  <div class="foot-top">
    <a class="logo" href="{p or "#top"}" aria-label="Krish Vasani, home">{LOGO}<span>Krish Vasani</span></a>
    {icons()}
  </div>
  <nav class="foot-cols" aria-label="Footer">{cols}</nav>
  <nav class="foot-profiles" aria-label="Krish Vasani on other platforms"><p class="foot-h">Find me on</p>{profiles("profiles", p)}</nav>
  <p class="foot-name" aria-hidden="true">KRISH VASANI</p>
  <div class="foot-bottom">
    <p>Freelance video editor and motion graphics designer. Based in Rajkot, India. Working worldwide.</p>
    <p>© 2026 Krish Vasani</p>
  </div>
</footer>
{WA_FLOAT}'''

def NAV_LINKS(p):
    return [("About", f"{p}about/"), ("Work", f"{p}work/"), ("Services", f"{p}services/"), ("Pricing", f"{p}services/#packages"), ("Process", f"{p}process/"), ("Blog", f"{p}blog/"), ("FAQ", f"{p}faq/")]
def nav(p, active=""):
    links = NAV_LINKS(p)
    ACT = ' class="is-active" aria-current="page"'
    lis = "".join(f'<li><a href="{h}"{ACT if t == active else ""}>{t}</a></li>' for t, h in links)
    mob = "".join(f'<a href="{h}">{t}</a>' for t, h in links)
    return f'''<header class="nav is-scrolled" id="top">
  <a class="logo" href="{p}" aria-label="Krish Vasani, home">{LOGO}<span>Krish Vasani</span></a>
  <nav aria-label="Main"><ul class="nav-links">{lis}</ul></nav>
  <a class="btn btn-sm" href="{p}hire-video-editor/">Work with me</a>
  <button class="burger" aria-label="Open menu" aria-expanded="false" aria-controls="mobileMenu"><span></span><span></span></button>
</header>
<div class="mobile-menu" id="mobileMenu" hidden>{mob}<a href="{p}hire-video-editor/">Work with me</a></div>'''

def head(p, title, desc, url, schema, ogtype="article"):
    return f'''<!DOCTYPE html>
<html lang="en" data-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="author" content="Krish Vasani">
<meta name="theme-color" content="#070b1a">
<meta property="og:type" content="{ogtype}">
<meta property="og:site_name" content="Krish Vasani">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}assets/img/og-share.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:alt" content="Krish Vasani, freelance video editor and motion designer">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{E(title)}">
<meta name="twitter:description" content="{E(desc)}">
<meta name="twitter:image" content="{BASE}assets/img/og-share.jpg">
<link rel="icon" href="{p}favicon.ico" sizes="48x48">
<link rel="icon" href="{p}favicon-96x96.png" type="image/png" sizes="96x96">
<link rel="icon" href="{p}favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{p}apple-touch-icon.png">
<link rel="manifest" href="{p}site.webmanifest">
<link rel="preload" href="{p}assets/fonts/intertight.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{p}assets/fonts/manrope.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{p}assets/css/style.css?v={ASSET_V}">
<script>document.documentElement.classList.add("js")</script>
<script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script>
</head>
<body class="sub">
<a class="skip" href="#main">Skip to content</a>
{SPRITE}
<div class="sub-bg" aria-hidden="true"></div>
<div class="playhead" aria-hidden="true"><i></i></div>
'''

AUTHOR = {"@type": "Person", "@id": BASE + "#person", "name": "Krish Vasani", "url": BASE}

from services import SERVICES
SVC_SLUGS = {sv["slug"] for sv in SERVICES}
LINK_RE = re.compile(r"\[([^\]]+)\]\(((?:blog|services)/([a-z0-9-]+)/|hire-video-editor/|about/#pricing|services/#packages)\)")
def rich(text, p):
    """Escape text, then turn [anchor](blog/slug/), [anchor](services/slug/) or [anchor](hire-video-editor/)
    markup into links. Every target must be a live page, so no link can point at a redirect."""
    def rep(m):
        kind, slug = m.group(2).split("/")[0], m.group(3)
        if slug is None: kind = "anchor"
        if kind == "blog": assert slug in LIVE, ("link target is not a live post", m.group(2))
        elif kind == "services": assert slug in SVC_SLUGS, ("link target is not a service page", m.group(2))
        return f'<a href="{p}{m.group(2)}">{m.group(1)}</a>'
    return EXT_RE.sub(ext, LINK_RE.sub(rep, E(text)))
# Outside links are allowed only for the exact URLs listed here.
EXT_LINKS = {"https://www.flowjam.com/blog/ai-onboarding-videos"}
EXT_RE = re.compile(r"\[([^\]]+)\]\((https://[^)\s]+)\)")
def ext(m):
    assert m.group(2) in EXT_LINKS, ("outside link not in EXT_LINKS", m.group(2))
    return f'<a href="{m.group(2)}" target="_blank" rel="noopener">{m.group(1)}</a>'
def plain(text):
    return EXT_RE.sub(lambda m: m.group(1), LINK_RE.sub(lambda m: m.group(1), text))

def linkify(text, link, p):
    """Escape text (with link markup), then wrap the first whole-phrase match of link[0] in an internal link (once per post)."""
    out = rich(text, p)
    if not link or link["done"]:
        return out
    m = re.search(r"(?<![\w-])" + re.escape(E(link["phrase"])) + r"(?![\w-])", out)
    if not m:
        return out
    link["done"] = True
    return out[:m.start()] + f'<a href="{p}{link["href"]}">{m.group(0)}</a>' + out[m.end():]

def block(b, link=None, p=""):
    if isinstance(b, list):
        return "<ul class=\"art-list\">" + "".join(f"<li>{linkify(x, link, p)}</li>" for x in b) + "</ul>"
    return f"<p>{linkify(b, link, p)}</p>"

def TK(t):
    if not t: return ""
    return '<section class="takeaways" aria-labelledby="tk"><h2 id="tk">Key takeaways</h2><ul>' + "".join(f"<li>{E(x)}</li>" for x in t) + '</ul></section>'
def slugify(s): return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")

# ---------- post pages ----------
for i, po in enumerate(POSTS):
    p = "../../"
    url = f"{BASE}blog/{po['slug']}/"
    words = sum(len(plain(x if isinstance(x, str) else " ".join(x)).split()) for _, bs in po["sections"] for x in bs) + sum(len(plain(x).split()) for x in po.get("intro") or []) + len((po["answer"] or "").split())
    modified = po.get("updated", po["date"])
    mins = max(2, round(words / 220))
    schema = {"@context": "https://schema.org", "@graph": [
        {"@type": "BlogPosting", "@id": url + "#article", "headline": po["title"], "description": po["desc"], "url": url,
         "mainEntityOfPage": url, "datePublished": po["date"], "dateModified": modified, "author": AUTHOR, "publisher": AUTHOR,
         "image": BASE + "assets/img/og-share.jpg", "inLanguage": "en", "wordCount": words, "articleSection": po["tag"],
         "isPartOf": {"@type": "Blog", "@id": BASE + "blog/#blog", "name": "Notes on editing"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE},
            {"@type": "ListItem", "position": 2, "name": "Blog", "item": BASE + "blog/"},
            {"@type": "ListItem", "position": 3, "name": po["h1"], "item": url}]}]}
    toc = "".join(f'<li><a href="#{slugify(h)}">{E(h)}</a></li>' for h, _ in po["sections"])
    link = None
    if po["slug"] in INLINE_LINKS:
        _ph, _href = INLINE_LINKS[po["slug"]]
        assert _href.startswith("services/") and os.path.isdir(f"{SITE}/{_href}") or _href[5:-1] in LIVE, ("bad link target", _href)
        link = {"phrase": _ph, "href": _href, "done": False}
    body = "".join(f'<h2 id="{slugify(h)}">{E(h)}</h2>' + "".join(block(b, link, p) for b in bs) for h, bs in po["sections"])
    assert link is None or link["done"], ("inline link phrase not found", po["slug"], link)
    # Existing posts keep their related lists as before: they draw only from the posts that existed before Dec 26.
    _pool = POSTS if po in POSTS_P else [r for r in POSTS if r not in POSTS_P]
    _i = _pool.index(po)
    same = [r for r in _pool if r["tag"] == po["tag"] and r is not po]
    rest = [_pool[(_i + k) % len(_pool)] for k in range(1, len(_pool))]
    related = [r for r in POSTS if r["slug"] in RELATED.get(po["slug"], [])]
    related.sort(key=lambda r: RELATED[po["slug"]].index(r["slug"]))
    for r in same + rest:
        if len(related) >= 3: break
        if r is not po and r not in related: related.append(r)
    rel = "".join(f'<li class="post"><a href="{p}blog/{r["slug"]}/">{cover_img(p, r["slug"])}<span class="post-tag">{E(r["tag"])}</span><h3>{E(r["h1"])}</h3><p>{E(r["lede"])}</p><span class="post-more">Read <span aria-hidden="true">→</span></span></a></li>' for r in related)
    page = head(p, f'{po["title"]} | Krish Vasani', po["desc"], url, schema) + nav(p, "Blog") + f'''
<main id="main" class="article-wrap">
  <article class="article">
    <nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="{p}">Home</a></li><li><a href="{p}blog/">Blog</a></li><li aria-current="page">{E(po["tag"])}</li></ol></nav>
    <header class="art-head">
      <span class="post-tag">{E(po["tag"])}</span>
      <h1>{E(po["h1"])}</h1>
      <p class="art-lede">{E(po["lede"])}</p>
      <p class="art-meta"><span>By Krish Vasani</span><span>{mins} min read</span><time datetime="{po["date"]}">{nice_date(po["date"])}</time>{f'<span>Updated <time datetime="{modified}">{nice_date(modified)}</time></span>' if modified != po["date"] else ""}</p>
    </header>
    <figure class="art-cover">{cover_img(p, po["slug"], "art-cover-img")}</figure>
    {f'<aside class="answer" aria-label="Quick answer"><b>Quick answer</b><p>{E(po["answer"])}</p></aside>' if po["answer"] else ""}
    <div class="art-grid">
      <nav class="toc" aria-label="On this page"><b>On this page</b><ol>{toc}</ol></nav>
      <div class="art-body">
        {"".join(block(b, link, p) for b in po.get("intro") or [])}{body}
        {TK(po["takeaways"])}
        <section class="art-cta"><h2>Need an editor who does this for you?</h2><p>I edit short-form, motion graphics, SaaS and ad videos for clients worldwide.</p><div class="hero-cta"><a class="btn" href="{p}hire-video-editor/">Work with me <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a><a class="btn btn-ghost" href="{p}work/">See the work</a></div></section>
      </div>
    </div>
  </article>
  <section class="related" aria-labelledby="relT"><h2 id="relT">Keep reading</h2><ul class="blog-grid">{rel}</ul></section>
</main>
{footer(p)}
<script src="{p}assets/js/blog.js?v={ASSET_V}" defer></script>
</body>
</html>
'''
    os.makedirs(f"{SITE}/blog/{po['slug']}", exist_ok=True)
    open(f"{SITE}/blog/{po['slug']}/index.html", "w").write(page)

# ---------- blog index ----------
p = "../"
url = BASE + "blog/"
schema = {"@context": "https://schema.org", "@graph": [
    {"@type": "Blog", "@id": url + "#blog", "name": "Notes on editing", "url": url, "author": AUTHOR,
     "description": "Video editing notes by Krish Vasani on hooks, captions, pacing, motion graphics and working with an editor.",
     "blogPost": [{"@type": "BlogPosting", "headline": po["title"], "url": f"{url}{po['slug']}/", "datePublished": po["date"]} for po in POSTS]},
    {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": url}]}]}
TAG_ORDER = ["Working with an editor", "Industries", "Short-form", "YouTube", "Ads", "SaaS", "Motion", "AI video", "Corporate", "Tools", "Trends", "Portfolio"]
TAGS = [t for t in TAG_ORDER if any(x["tag"] == t for x in POSTS)] + sorted({x["tag"] for x in POSTS} - set(TAG_ORDER))
chips = "".join(f'<li><a href="#t-{slugify(t)}">{E(t)} <span>{sum(1 for x in POSTS if x["tag"]==t)}</span></a></li>' for t in TAGS)
groups = ""
for t in TAGS:
    cards = "".join(f'<li class="post reveal"><a href="{p}blog/{po["slug"]}/">{cover_img(p, po["slug"])}<span class="post-tag">{E(po["tag"])}</span><h3>{E(po["h1"])}</h3><p>{E(po["lede"])}</p><span class="post-more">Read note <span aria-hidden="true">→</span></span></a></li>' for po in POSTS if po["tag"] == t)
    groups += f'<section class="blog-group" id="t-{slugify(t)}" aria-labelledby="h-{slugify(t)}"><h2 id="h-{slugify(t)}">{E(t)}</h2><ul class="blog-grid">{cards}</ul></section>'
page = head(p, "Video Editing Blog: Short-Form, YouTube, SaaS and Motion Graphics Guides | Krish Vasani", "Practical video editing guides by video editor and motion graphics designer Krish Vasani: Reels and Shorts, YouTube retention, SaaS explainers, motion graphics, UGC ads, AI video and working with an editor.", url, schema, "website") + nav(p, "Blog") + f'''
<main id="main" class="band blog-index">
  <header class="blog-hero">
    <nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="{p}">Home</a></li><li aria-current="page">Blog</li></ol></nav>
    <h1>Notes on editing</h1>
    <p>Practical guides on hiring a video editor, short-form, YouTube, motion graphics, SaaS videos, ads and AI video.</p>
    <nav class="blog-tags" aria-label="Topics"><ul>{chips}</ul></nav>
  </header>
  {groups}
</main>
{footer(p)}
<script src="{p}assets/js/blog.js?v={ASSET_V}" defer></script>
</body>
</html>
'''
open(f"{SITE}/blog/index.html", "w").write(page)

from pages import DESIGNATION, WHY, TOOLS_EDIT, TOOLS_AI, STEPS, PROCESS_INFO, FAQ_ALL, CLIENT_WORK
from pages import FLEX, PRICES, PRICE, PACKAGES, LANGUAGES, COUNTRIES

def cap(s): return s[:1].upper() + s[1:]
def pricing_html(p):
    rows = "".join(f'<li><span>{E(n)}</span><b>{E(cap(v))}</b></li>' for _, n, v in PRICES)
    return f'''<section class="band page-band" id="pricing" aria-labelledby="prT"><div class="sec-head reveal"><h2 id="prT">Pricing</h2><p>Starting prices in USD for every kind of video.</p></div>
  <div class="price-box svc-box reveal"><ul class="price-list">{rows}</ul><p class="price-flex">{E(FLEX)}</p><p class="hub-more"><a class="btn magnetic" href="{p}services/#packages">See packages {ARROW}</a></p></div>
</section>'''
def packages_html(p):
    cards = ""
    for slug, name, price, line, bullets, _opt, pop in PACKAGES:
        badge = '<span class="pk-badge">Most popular</span>' if pop else ""
        lis = "".join(f"<li>{E(b)}</li>" for b in bullets)
        cards += f'''<li class="pk-card reveal{' pk-pop' if pop else ''}">{badge}<h3>{E(name)}</h3><p class="pk-price">{E(cap(price))}</p><p class="pk-line">{E(line)}</p><ul class="pk-list">{lis}</ul><a class="btn{'' if pop else ' btn-ghost'}" href="{p}hire-video-editor/?package={slug}">Choose this package</a></li>'''
    return f'''<section class="band page-band" id="packages" aria-labelledby="pkT"><div class="sec-head reveal"><h2 id="pkT">What we offer</h2><p>One package per service. Pick one and the form fills itself in.</p></div>
  <ul class="pk-grid">{cards}</ul>
  <p class="price-flex pk-flex reveal">{E(FLEX)}</p>
  <div class="pk-custom svc-box reveal"><p>Need a monthly batch or a mix of these? Tell me what you need and we will build a custom package.</p><a class="btn magnetic" href="{p}hire-video-editor/#contact">Build a custom package {ARROW}</a></div>
</section>'''
def countries_html(p):
    cells = "".join(f'<li><img src="{p}assets/img/flags/{c}.svg" alt="" width="28" height="21" loading="lazy" decoding="async"><span><b>{E(n)}</b><small>{E(l)}</small></span></li>' for c, n, l in COUNTRIES)
    return f'''<section class="band page-band" id="clients" aria-labelledby="ctT"><div class="sec-head reveal"><h2 id="ctT">Where my clients are</h2><p>I work with brands and startups in 25 countries.</p></div>
  <p class="ct-langs reveal"><b>Languages across these countries:</b> {E(LANGUAGES)}.</p>
  <ul class="ct-grid reveal">{cells}</ul>
</section>'''
def why_html():
    return '<div class="why-grid">' + "".join(f'<article class="why-card reveal"><i>0{i+1}</i><b>{E(t)}</b><p>{E(d)}</p></article>' for i, (t, d) in enumerate(WHY)) + '</div>'
def tools_html(compact=False, p=""):
    chip = lambda n, mono, hue, tip="": f'<li class="tchip"{" title=" + chr(34) + E(tip) + chr(34) if tip else ""}>{ico(n, p, "tico timg")}{E(n)}</li>'
    edit = "".join(chip(n, m, h) for n, m, h in TOOLS_EDIT)
    ai = "".join(chip(n, m, h, d) for n, m, h, d in TOOLS_AI)
    if compact:
        return f'<div class="tool-groups compact"><div><p class="tg-h">Editing and design</p><ul class="tchips" aria-label="Editing and design tools">{edit}</ul></div><div><p class="tg-h">AI tools</p><ul class="tchips" aria-label="AI tools">{ai}</ul></div></div>'
    ai_cards = "".join(f'<li>{ico(n, p, "tico timg")}<span><b>{E(n)}</b><span>{E(d)}</span></span></li>' for n, m, h, d in TOOLS_AI)
    return f'<div class="tool-groups"><div><p class="tg-h">Editing and design</p><ul class="tchips" aria-label="Editing and design tools">{edit}</ul></div><div><p class="tg-h">AI tools</p><ul class="ai-tools" aria-label="AI tools">{ai_cards}</ul></div></div>'
def faq_html(items, p=""):
    return '<div class="faq-list">' + "".join(f'<details class="reveal"><summary>{E(q)}</summary><p>{rich(a, p)}</p></details>' for q, a in items) + '</div>'
# ---------- homepage updates ----------
h = home
h = re.sub(r'<svg xmlns="http://www.w3.org/2000/svg" style="display:none" aria-hidden="true">.*?</svg>\n?', '', h, count=1, flags=re.S)
if 'id="i-wa"' not in h:
    h = h.replace('<a class="skip" href="#main">Skip to content</a>', '<a class="skip" href="#main">Skip to content</a>\n' + SPRITE, 1)
# nav label
h = h.replace('<li><a href="#blog">Notes</a></li>', '<li><a href="#blog">Blog</a></li>').replace('<a href="#blog">Notes</a>', '<a href="#blog">Blog</a>')
# hire order + icons
h = re.sub(r'<ul class="hire-links">.*?</ul>', '<ul class="hire-links">' + "".join(
    f'<li><a href="{u}" rel="noopener" target="_blank"><span class="hl-name"><svg aria-hidden="true"><use href="#i-{k}"/></svg>{n}</span><svg class="hl-arrow" aria-hidden="true"><use href="#i-arrow"/></svg></a></li>'
    for k, n, u in SOCIALS[:3]) + '</ul>', h, flags=re.S)
# footer icons
h = re.sub(r'<ul class="socials">.*?</ul>', icons(), h, flags=re.S)
# contact: email chooser hook + icon row
h = h.replace('<a class="tile-big" href="mailto:vasanikrish7874@gmail.com">', '<a class="tile-big" href="mailto:vasanikrish7874@gmail.com" data-email="vasanikrish7874@gmail.com" aria-haspopup="menu">')
h = re.sub(r'<ul class="socials big">.*?</ul>', icons("socials big"), h, flags=re.S)
if 'contact-socials' not in h:
    h = h.replace('  </section>\n</main>', f'    <div class="contact-socials reveal"><p>Or find me on</p>{icons("socials big")}</div>\n  </section>\n</main>', 1)
# blog section: link to index
if 'blog-all' not in h:
    h = h.replace('<ul class="blog-grid" id="blogGrid"></ul>', '<ul class="blog-grid" id="blogGrid"></ul>\n    <p class="blog-all reveal"><a class="btn btn-ghost magnetic" href="blog/">All notes <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a></p>')
# remove reader dialog
h = re.sub(r'<!-- Blog reader dialog -->.*?</dialog>\n', '', h, flags=re.S)
# mail chooser
if 'id="mailMenu"' not in h:
    h = h.replace('<!-- Video player dialog -->', '''<!-- Email chooser -->
<div class="mailmenu" id="mailMenu" role="menu" aria-label="Send an email" hidden>
  <p class="mm-title">Email Krish</p>
  <a role="menuitem" data-mm="gmail" href="#" target="_blank" rel="noopener"><svg aria-hidden="true"><use href="#i-gm"/></svg>Open in Gmail</a>
  <a role="menuitem" data-mm="outlook" href="#" target="_blank" rel="noopener"><svg aria-hidden="true"><use href="#i-ol"/></svg>Open in Outlook</a>
  <a role="menuitem" data-mm="app" href="#"><svg aria-hidden="true"><use href="#i-mail"/></svg>Default mail app</a>
  <button role="menuitem" type="button" data-mm="copy"><svg aria-hidden="true"><use href="#i-copy"/></svg><span>Copy address</span></button>
</div>

<!-- Video player dialog -->''')
h = re.sub(r'<footer class="footer">.*?</footer>\n(?:<a class="wa-float".*?</a>\n)?', lambda m: footer("") + "\n", h, count=1, flags=re.S)
def _fill(src, name, inner):
    pat = re.compile(r"(<!-- gen:%s -->).*?(<!-- /gen:%s -->)" % (name, name), re.S)
    assert pat.search(src), ("missing homepage marker", name)
    return pat.sub(lambda m: m.group(1) + inner + m.group(2), src, count=1)
h = _fill(h, "why", why_html())
h = _fill(h, "tools", tools_html(compact=True))
h = _fill(h, "faq", faq_html(FAQ_ALL[:3]))
h = _fill(h, "services", '<ul class="svc-cards">' + "".join(f'<li class="svc-card reveal"><a href="services/{sv["slug"]}/"><img class="svc-panel" src="assets/img/panels/{sv["key"]}.svg" alt="" width="640" height="360" loading="lazy" decoding="async"><b>{E(sv["name"])}</b><p>{E(sv["lede"])}</p><span>Explore service →</span></a></li>' for sv in SERVICES) + '</ul>')
open(f"{SITE}/index.html", "w").write(h)

# ---------- service pages ----------
from services import SERVICES
cjs = open(f"{SITE}/assets/js/content.js").read()
VIDS = []
for m in re.finditer(r'\{ id: "([\w-]{11})", t: "([^"]+)",\s+type: "(\w+)"(, v: true)?, d: (\d+) \}', cjs):
    VIDS.append(dict(id=m.group(1), t=m.group(2), type=m.group(3), v=bool(m.group(4)), d=int(m.group(5))))
KIND = {"saas": "SaaS animation", "motion": "Motion graphics", "short": "Short-form edit", "long": "Long-form edit", "ai": "AI video", "ugc": "UGC ad", "event": "Event promo", "game": "Game promo"}
def mmss(n): return f"{n//60}:{n%60:02d}"
_rv = re.search(r'\{ quote: "([^"]+)",\s+name: "([^"]+)", role: "([^"]+)", source: "([^"]+)"', cjs)
REVIEW = dict(quote=_rv.group(1), name=_rv.group(2), role=_rv.group(3), source=_rv.group(4)) if _rv else None
VBYID = {v["id"]: v for v in VIDS}
WA = "https://wa.me/917874239879"
def card(v, p, kinds={}):
    """One portfolio card: poster, title and length; opens the video on YouTube."""
    return f'''<li class="card"><a class="card-btn" href="{'https://www.youtube.com/shorts/' if v['v'] else 'https://www.youtube.com/watch?v='}{v['id']}" rel="noopener" target="_blank" aria-label="Watch {E(v['t'])} on YouTube"><span class="poster{' is-v' if v['v'] else ''}">{'<img class="blur" src="'+p+'assets/img/work/'+v['id']+'.webp" alt="" loading="lazy">' if v['v'] else ''}<img class="th" src="{p}assets/img/work/{v['id']}.webp" alt="{E(v['t'])}, {kinds.get(v['id'], KIND[v['type']])} by Krish Vasani" loading="lazy"><span class="p-play" aria-hidden="true"></span></span><span class="card-meta"><b>{E(v['t'])}</b><span>{mmss(v['d'])} · {kinds.get(v['id'], KIND[v['type']])}</span></span></a></li>'''

def client_box(clients):
    """Named client projects with a short factual note and public links (approved for portfolio use)."""
    if not clients: return ""
    items = "".join(f'<li><b>{E(c["name"])}</b> ({E(c["kind"])}). {E(c["text"])} ' + " · ".join(f'<a href="{u}" target="_blank" rel="noopener">{E(t)}</a>' for t, u in c["links"]) + "</li>" for c in clients)
    return f'<section class="svc-box reveal svc-solo" aria-labelledby="clT"><h2 id="clT">Client projects</h2><ul class="art-list">{items}</ul></section>'

for sv in SERVICES:
    p = "../../"
    url = f"{BASE}services/{sv['slug']}/"
    if sv.get("examples"):
        assert all(i in VBYID for i in sv["examples"]), ("unknown example video", sv["slug"])
        vids = [VBYID[i] for i in sv["examples"]]
    else:
        vids = [v for v in VIDS if v["type"] in sv["cats"]][:6]
    cards = "".join(card(v, p, sv.get("kinds", {})) for v in vids)
    clients = client_box(sv.get("clients"))
    _g = [next(po for po in POSTS if po["slug"] == s) for s in sv.get("guides", [])]
    guides_nav = (f'<nav class="svc-more" aria-label="Related guides"><h2>Related guides</h2><ul>' + "".join(f'<li><a href="{p}blog/{g["slug"]}/">{E(g["h1"])} <svg aria-hidden="true"><use href="#i-arrow"/></svg></a></li>' for g in _g) + '</ul></nav>') if _g else ""
    others = "".join(f'<li><a href="{p}services/{o["slug"]}/">{E(o["name"])} <svg aria-hidden="true"><use href="#i-arrow"/></svg></a></li>' for o in SERVICES if o is not sv)
    start = f'{p}hire-video-editor/?service={sv["key"]}#contact'
    schema = {"@context": "https://schema.org", "@graph": [
        {"@type": "Service", "@id": url + "#service", "name": sv["h1"][0].upper() + sv["h1"][1:], "serviceType": sv["name"], "description": sv["desc"], "url": url,
         "image": BASE + "assets/img/og-share.jpg", "provider": AUTHOR, "areaServed": {"@type": "Place", "name": "Worldwide"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE},
            {"@type": "ListItem", "position": 2, "name": "Hire a video editor", "item": BASE + "hire-video-editor/"},
            {"@type": "ListItem", "position": 3, "name": sv["name"], "item": url}]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in sv["faq"]]}]}
    review = ""
    if sv.get("review") and REVIEW:
        review = f'''<section class="svc-box reveal svc-solo" aria-labelledby="rvT"><h2 id="rvT">What a client said</h2><blockquote class="svc-quote"><p>{E(REVIEW["quote"])}</p><footer>{E(REVIEW["name"])}, {E(REVIEW["role"])} ({E(REVIEW["source"])} review)</footer></blockquote></section>'''
    steps = "".join(f"<li><b>{E(h)}.</b> {E(t)}</li>" for h, t in sv["process"])
    approach = "".join(f"<p>{rich(x, p)}</p>" for x in sv["approach"])
    page = head(p, f'{sv["title"]} | Krish Vasani', sv["desc"], url, schema, "website") + nav(p, "Services") + f'''
<main id="main" class="article-wrap svc">
  <div class="article">
    <nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="{p}">Home</a></li><li><a href="{p}hire-video-editor/">Work with me</a></li><li aria-current="page">{E(sv["name"])}</li></ol></nav>
    <header class="art-head">
      <span class="post-tag">Service</span>
      <h1>{E(sv["h1"][0].upper() + sv["h1"][1:])}</h1>
      <p class="art-lede">{E(sv["lede"])}</p>
      <div class="hero-cta"><a class="btn" href="{start}">Start a project <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a><a class="btn btn-ghost" href="#examples">See examples</a></div>
    </header>
    <figure class="art-cover"><img class="art-cover-img" src="{p}assets/img/panels/{sv["key"]}.svg" alt="" width="640" height="360" loading="lazy" decoding="async"></figure>
    <aside class="answer" aria-label="In short"><b>In short</b><p>{E(sv["answer"])}</p></aside>
    <section class="svc-box reveal svc-solo" aria-labelledby="apT"><h2 id="apT">{E(sv["approach_h"])}</h2><div class="svc-text">{approach}</div></section>
    <div class="svc-cols">
      <section class="svc-box reveal" aria-labelledby="get"><h2 id="get">What you get</h2><ul class="art-list">{"".join(f"<li>{E(x)}</li>" for x in sv["get"])}</ul></section>
      <section class="svc-box reveal" aria-labelledby="for"><h2 id="for">Who it is for</h2><ul class="art-list">{"".join(f"<li>{E(x)}</li>" for x in sv["for"])}</ul></section>
      <section class="svc-box reveal" aria-labelledby="fmt"><h2 id="fmt">Formats I deliver</h2><ul class="art-list">{"".join(f"<li>{E(x)}</li>" for x in sv["formats"])}</ul></section>
      <section class="svc-box reveal" aria-labelledby="need"><h2 id="need">What I need from you</h2><ul class="art-list">{"".join(f"<li>{E(x)}</li>" for x in sv["need"])}</ul></section>
    </div>
    <section class="svc-box reveal svc-solo" aria-labelledby="howT"><h2 id="howT">How a project works</h2><ol class="art-list">{steps}</ol></section>
    {clients}<section class="svc-ex" id="examples" aria-labelledby="exT"><h2 id="exT">{E(sv["examples_h"])}</h2><p class="svc-note">Real projects from my portfolio. Each card opens the video on YouTube.</p><ul class="work-grid">{cards}</ul></section>
    {review}
    <section class="faq svc-faq" aria-labelledby="fq"><h2 id="fq">{E(sv["faq_h"])}</h2><div class="faq-list">{"".join(f"<details><summary>{E(q)}</summary><p>{rich(a, p)}</p></details>" for q, a in sv["faq"])}</div></section>
    {guides_nav}
    <section class="art-cta"><h2>{E(sv["cta_h"])}</h2><p>{E(sv["cta_p"])}</p><div class="svc-price"><p><span>Price</span><b>{E(cap(PRICE[sv["key"]]))}</b></p><p class="price-flex">{E(FLEX)}</p><a class="ulink" href="{p}services/#packages">See the package</a></div><p class="svc-trust">100% Job Success on Upwork, 5.0 rating from 3 reviews. Working with clients worldwide from Rajkot, India.</p><div class="hero-cta"><a class="btn" href="{start}">Start a project <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a><a class="btn btn-ghost" href="{WA}" target="_blank" rel="noopener">WhatsApp me</a></div></section>
    <nav class="svc-more" aria-label="Other services"><h2>Other services</h2><ul>{others}</ul></nav>
  </div>
</main>
{footer(p)}
<script src="{p}assets/js/blog.js?v={ASSET_V}" defer></script>
</body>
</html>
'''
    os.makedirs(f"{SITE}/services/{sv['slug']}", exist_ok=True)
    open(f"{SITE}/services/{sv['slug']}/index.html", "w").write(page)
print("services", len(SERVICES), "videos parsed", len(VIDS))


# ---------- section pages and hire page (Dec 2026 restructure) ----------
ARROW = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
_home_now = open(f"{SITE}/index.html").read()
def _block(src, start_pat, end_pat):
    i = src.index(start_pat); j = src.index(end_pat, i) + len(end_pat); return src[i:j]
CONTACT_HTML = _block(_home_now, '<section class="band contact" id="contact"', '</section>')
MENUS_HTML = _block(_home_now, '<!-- Email chooser -->', '<!-- Video player: program monitor -->').replace('<!-- Video player: program monitor -->', '')
PLAYER_HTML = _block(_home_now, '<!-- Video player: program monitor -->', '</dialog>')
def relink(html_, p):
    """Homepage blocks use links relative to the site root; make them work from a subfolder."""
    return re.sub(r'href="(?!https?:|mailto:|tel:|#|/)([^"]*)"', lambda m: f'href="{p}{m.group(1)}"', html_).replace('src="assets/', f'src="{p}assets/')

def steps_html():
    return '<div class="proc-track"><div class="proc-line" aria-hidden="true"><i style="transform:scaleX(1)"></i></div><ol class="proc-steps">' + "".join(f'<li class="step is-on"><span class="step-tc">{E(tc)}</span><h3>{E(h)}</h3><p>{E(t)}</p></li>' for tc, h, t in STEPS) + '</ol></div>'
def client_work_html(p):
    return '<ul class="art-list">' + "".join(f'<li><b>{E(n)}</b> ({E(k)}). {E(t)} ' + " · ".join(f'<a href="{u}" target="_blank" rel="noopener">{E(lt)}</a>' for lt, u in links) + '</li>' for n, k, t, links in CLIENT_WORK) + '</ul>'
def cta_html(p, h="Ready to start your video?", t="Tell me about your video and I'll reply within a day with a plan."):
    return f'<section class="art-cta reveal"><h2>{E(h)}</h2><p>{E(t)}</p><div class="hero-cta"><a class="btn" href="{p}hire-video-editor/#contact">Start a project {ARROW}</a><a class="btn btn-ghost" href="{WA}" target="_blank" rel="noopener">WhatsApp me</a></div></section>'
def crumbs(p, name):
    return f'<nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="{p}">Home</a></li><li aria-current="page">{E(name)}</li></ol></nav>'
def crumb_schema(url, name):
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": BASE}, {"@type": "ListItem", "position": 2, "name": name, "item": url}]}
def scripts(p, rich):
    if not rich: return f'<script src="{p}assets/js/blog.js?v={ASSET_V}" defer></script>'
    return (f'<script src="{p}assets/js/blog.js?v={ASSET_V}" defer></script>\n'
            f'<script src="{p}assets/js/content.js?v={ASSET_V}" defer></script>\n'
            f'<script src="{p}assets/js/main.js?v={ASSET_V}" defer></script>')
PERSON = {"@type": "Person", "@id": BASE + "#person", "name": "Krish Vasani", "url": BASE, "jobTitle": "Freelance " + DESIGNATION,
          "image": BASE + "assets/img/krish-cutout.webp", "address": {"@type": "PostalAddress", "addressLocality": "Rajkot", "addressCountry": "IN"},
          "knowsAbout": ["Video editing", "Motion graphics", "Short-form video", "SaaS explainer videos", "UGC ads", "AI video"],
          "sameAs": [u for k, n, u in SOCIALS if k != "wa"]}
def write_page(slug, title, desc, name, schema_extra, body, active="", rich=True, extra=""):
    p = "../"
    url = f"{BASE}{slug}/"
    schema = {"@context": "https://schema.org", "@graph": [{"@type": "WebPage", "@id": url + "#page", "url": url, "name": title, "description": desc, "isPartOf": {"@id": BASE + "#website"}, "about": {"@id": BASE + "#person"}}, crumb_schema(url, name)] + schema_extra}
    page = head(p, title, desc, url, schema, "website") + nav(p, active) + f"""
<main id="main" class="page-top">
{body}
</main>
{footer(p)}
{extra}
{scripts(p, rich)}
</body>
</html>
"""
    os.makedirs(f"{SITE}/{slug}", exist_ok=True)
    open(f"{SITE}/{slug}/index.html", "w").write(page)

# /about/
p = "../"
write_page("about", "About Krish Vasani | Video Editor and Motion Graphics Designer",
  "Meet Krish Vasani, a freelance video editor and motion graphics designer from Rajkot, India with 1000+ videos edited for brands, SaaS startups and creators worldwide.",
  "About", [PERSON], f"""<div class="band page-band">
  <section class="about-hero reveal" aria-label="My story">
    <div class="about-main">
      <header class="page-head">{crumbs(p, "About")}<h1>About Krish Vasani</h1><p class="about-lede">{E(DESIGNATION)}, editing for brands, startups and creators worldwide from Rajkot, India.</p></header>
      <p>I'm Krish Vasani, a video editor and motion graphics designer. For 2+ years I've edited for SaaS startups, apps, brands and creators around the world, and I have edited 1000+ videos so far: product launches, motion graphics, Reels, Shorts, ads and event recaps.</p>
      <p>Every cut is made for one job: keeping your viewer watching till the end. That means a strong hook, tight pacing, clean sound and captions people can read with the sound off. Because I handle both the edit and the motion graphics, your videos keep one consistent style from the first frame to the end card.</p>
      <div class="hero-cta"><a class="btn magnetic" href="{p}hire-video-editor/">Work with me {ARROW}</a><a class="btn btn-ghost magnetic" href="{p}work/">See my work</a></div>
      <ul class="stats about-stats" aria-label="Highlights">
        <li class="stat"><strong>2+</strong><small>Years editing</small></li>
        <li class="stat"><strong>1000+</strong><small>Videos edited</small></li>
        <li class="stat"><strong>100%</strong><small>Job Success on Upwork</small></li>
      </ul>
    </div>
    <div class="about-photo"><img src="{p}assets/img/krish-cutout.webp" width="800" height="940" alt="Krish Vasani, video editor and motion graphics designer" loading="lazy" decoding="async"></div>
  </section>
</div>
<section class="band page-band" aria-labelledby="whyT"><div class="sec-head reveal"><h2 id="whyT">Why clients work with me</h2><p>What you can expect on every project.</p></div>{why_html()}</section>
<section class="band page-band" aria-labelledby="toolsT"><div class="sec-head reveal"><h2 id="toolsT">Tools I use</h2><p>Industry editing software, plus AI tools when a project needs generated shots or voiceover.</p></div><div class="reveal">{tools_html(p=p)}</div></section>
<section class="band page-band" aria-labelledby="cwT"><div class="sec-head reveal"><h2 id="cwT">Recent client work</h2><p>Projects clients approved for my portfolio.</p></div><div class="svc-box reveal svc-solo">{client_work_html(p)}</div></section>
{countries_html(p)}
{pricing_html(p)}
<section class="band reviews page-band" id="reviews" aria-labelledby="revTitle"><div class="sec-head reveal"><h2 id="revTitle">Clients say</h2><p>Every job so far: 5.0 stars.</p></div><div class="rev-grid" id="revGrid"></div></section>
<div class="band page-band">{cta_html(p)}</div>""", "About")

# /work/
write_page("work", "Video Editing Portfolio | Work by Krish Vasani",
  "Video editing and motion graphics portfolio by Krish Vasani: SaaS animation, motion graphics, short-form Reels, UGC ads, AI video and event videos from 1000+ videos edited.",
  "Work", [{"@type": "CollectionPage", "@id": BASE + "work/#collection", "name": "Video editing portfolio", "url": BASE + "work/", "author": {"@id": BASE + "#person"}}],
  f"""<section class="band work page-band" id="work" aria-labelledby="workTitle">
  <header class="page-head">{crumbs(p, "Work")}<h1 id="workTitle">Video editing portfolio</h1><p>Selected work from 1000+ videos edited: SaaS animation, motion graphics, short-form, UGC ads, AI video and events. Tap a card to play.</p></header>
  <div class="work-tools reveal">
    <div class="chips" role="group" aria-label="Filter work by type" id="chips"></div>
    <div class="view-toggle" role="group" aria-label="Layout"><button class="vt on" data-view="grid" aria-pressed="true">Grid</button><button class="vt" data-view="list" aria-pressed="false">List</button></div>
  </div>
  <ul class="work-grid" id="workGrid"></ul>
  <p class="work-more"><button class="btn btn-ghost magnetic" type="button" id="showAll" aria-expanded="false"></button></p>
  <div class="workstats reveal" aria-labelledby="wsTitle">
    <div class="ws-head"><h2 id="wsTitle" class="h3">Work so far</h2></div>
    <ul class="ws-nums"><li><strong>1000+</strong><small>Videos edited</small></li><li><strong>8</strong><small>Video formats</small></li><li><strong>5.0</strong><small>Client rating</small></li></ul>
    <ul class="ws-formats" id="wsFormats"></ul>
  </div>
  <div class="fullport reveal">
    <div class="fp-copy"><h2 class="h3">Want to see everything?</h2><p>The full portfolio: every project, every format.</p></div>
    <div class="fp-links"><a class="btn magnetic" href="https://drive.google.com/drive/folders/18C-raRfWS1MRroLgGJE3vk1vB7G6b79E" rel="noopener" target="_blank">Full portfolio {ARROW}</a><a class="btn btn-ghost magnetic" href="{p}services/">See services</a></div>
  </div>
</section>
<nav class="band page-band svc-more" aria-labelledby="bsT"><h2 id="bsT" class="h3">Browse by service</h2><ul>{"".join(f'<li><a href="{p}services/{sv["slug"]}/">{E(sv["name"])} <svg aria-hidden="true"><use href="#i-arrow"/></svg></a></li>' for sv in SERVICES)}</ul></nav>
<div class="band page-band">{cta_html(p, "Want something like this?")}</div>""", "Work", extra=relink(PLAYER_HTML, p))

# /services/
cards_s = "".join(f'<li class="svc-card reveal"><a href="{p}services/{sv["slug"]}/"><img class="svc-panel" src="{p}assets/img/panels/{sv["key"]}.svg" alt="" width="640" height="360" loading="lazy" decoding="async"><b>{E(sv["name"])}</b><p>{E(sv["lede"])}</p><span>Explore service →</span></a></li>' for sv in SERVICES)
write_page("services", "Video Editing Services | Short-form, Motion Graphics, SaaS & More | Krish Vasani",
  "Video editing services by Krish Vasani: short-form Reels and Shorts, motion graphics, SaaS and product videos, UGC ad creatives, corporate videos and AI video.",
  "Services", [{"@type": "ItemList", "name": "Video editing services", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"{BASE}services/{sv['slug']}/", "name": sv["name"]} for i, sv in enumerate(SERVICES)]}],
  f"""<div class="band page-band">
  <header class="page-head">{crumbs(p, "Services")}<h1>Video editing services</h1><p>From 15 second hooks to launch films. Pick the service that matches your video, or tell me what you are making and I'll suggest the right fit.</p></header>
  <ul class="svc-cards">{cards_s}</ul>
</div>
{packages_html(p)}
<section class="band page-band" aria-labelledby="fitT"><div class="sec-head reveal"><h2 id="fitT">Not sure which service fits?</h2><p>Most projects mix a little of everything.</p></div>
  <div class="info-grid">
    <section class="svc-box reveal"><h3>Tell me the goal</h3><p>Share where the video will be posted and what it should do. I'll recommend the format, length and style before we start.</p><p><a class="ulink" href="{p}hire-video-editor/">How working with me works</a></p></section>
    <section class="svc-box reveal"><h3>See real examples first</h3><p>Browse finished videos by type, from SaaS animation to short-form edits and UGC ads.</p><p><a class="ulink" href="{p}work/">See the portfolio</a></p></section>
  </div>
</section>
<div class="band page-band">{cta_html(p)}</div>""", "Services")

# /process/
info = "".join(f'<section class="svc-box reveal"><h2 class="h3">{E(h)}</h2><ul class="art-list">' + "".join(f"<li>{E(x)}</li>" for x in items) + '</ul></section>' for h, items in PROCESS_INFO)
write_page("process", "How I Work | Video Editing Process from Brief to Delivery | Krish Vasani",
  "How a video editing project with Krish Vasani works: brief, first edit, timestamped review and delivery, plus what to send, how revisions work and time zones.",
  "Process", [{"@type": "HowTo", "name": "How a video editing project works", "step": [{"@type": "HowToStep", "position": i + 1, "name": h, "text": t} for i, (tc, h, t) in enumerate(STEPS)]}],
  f"""<div class="band page-band">
  <header class="page-head">{crumbs(p, "Process")}<h1>How I work</h1><p>You always know where your video is. Four clear steps, from your brief to files ready to post.</p></header>
</div>
<section class="process" id="process" aria-label="Project steps"><div class="proc-pin">{steps_html()}</div></section>
<div class="band page-band"><div class="info-grid">{info}</div></div>
<div class="band page-band">{cta_html(p, "Ready to send your brief?")}</div>""", "Process")

# /faq/
write_page("faq", "Video Editing FAQ | Hiring Krish Vasani, Turnaround, Revisions & Tools",
  "Answers to common questions about hiring Krish Vasani as your video editor: video types, clients outside India, turnaround, revisions, captions, tools and how to start.",
  "FAQ", [{"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in FAQ_ALL]}],
  f"""<section class="band faq page-band" aria-labelledby="faqT">
  <header class="page-head">{crumbs(p, "FAQ")}<h1 id="faqT">Video editing questions</h1><p>Everything clients usually ask before we start. Can't find yours? <a class="ulink" href="{WA}" target="_blank" rel="noopener">Ask me on WhatsApp</a>.</p></header>
  {faq_html(FAQ_ALL, p)}
</section>
<div class="band page-band">{cta_html(p)}</div>""", "FAQ")

# /hire-video-editor/ (same URL, title, H1 and intro; now with the contact form, email and WhatsApp tiles and the Direct card)
HFAQ = [
 ("How do I work with Krish as a video editor?", "Send a message through the contact form, WhatsApp or email with your video idea, platform and deadline. You can also hire through Upwork or Fiverr if you prefer platform payment protection."),
 ("What kind of videos do you edit?", "Short-form Reels, TikToks and YouTube Shorts, YouTube and long-form videos, motion graphics, SaaS and app explainers, UGC and paid social ads, corporate and event videos, and AI video."),
 ("Do you work with clients outside India?", "Yes. I am based in Rajkot, India (UTC+5:30) and work with brands, startups, agencies and creators worldwide, including the US, UK, Europe, Australia and the Middle East."),
 ("How fast can you deliver?", "Simple short-form edits are often delivered in one to two days. Longer YouTube edits and custom motion graphics take longer. You get a clear timeline before we start."),
 ("How much does a video cost?", "Short form edits start from $20 and SaaS videos run from $100 to $1000. Final price depends on the video length, style and revisions. Share your brief and I will send a quote. Monthly batches keep your style consistent and your schedule predictable."),
 ("Can I work with you on ongoing monthly editing?", "Yes. Many clients send footage every week and get a steady flow of edited videos in a consistent style."),
]
HKW = ["hire a video editor", "freelance video editor for hire", "video editor for hire", "short-form video editor", "Reels and TikTok editor", "YouTube video editor", "motion graphics designer for hire", "SaaS explainer video editor", "UGC ad editor", "video editor in India", "remote video editor", "video editor portfolio 2026", "video editor for real estate", "podcast video editor", "video editor for coaches", "ecommerce video editor", "video editor for startups", "white label video editing for agencies", "outsource video editing", "monthly video editing retainer", "freelance video editor rates"]
url = BASE + "hire-video-editor/"
schema_extra = [
  {"@type": "Service", "@id": url + "#service", "name": "Hire a freelance video editor and motion designer", "serviceType": "Video editing and motion graphics", "url": url, "provider": AUTHOR, "areaServed": {"@type": "Place", "name": "Worldwide"},
   "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Video editing services", "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": sv["name"], "url": f"{BASE}services/{sv['slug']}/"}} for sv in SERVICES]}},
  {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in HFAQ]}]
svc_links = "".join(f'<li><a href="{p}services/{sv["slug"]}/">{E(sv["name"])} <svg aria-hidden="true"><use href="#i-arrow"/></svg></a></li>' for sv in SERVICES)
guides = [po for po in POSTS if po["tag"] == "Working with an editor" and po not in POSTS_P][:8]
industry_links = "".join(f'<li><a href="{p}blog/{g["slug"]}/">{E(g["h1"])} <svg aria-hidden="true"><use href="#i-arrow"/></svg></a></li>' for g in POSTS if g["tag"] == "Industries" and g not in POSTS_P)
guide_links = "".join(f'<li><a href="{p}blog/{g["slug"]}/">{E(g["h1"])} <svg aria-hidden="true"><use href="#i-arrow"/></svg></a></li>' for g in guides)
HIRE_WORK = {"KsOgqJzylMQ": "App promo ad", "vjyM86us8qY": "UGC demo", "jMC8F0A9l10": "Motion graphics", "h-Q3JeqKXQY": "Event recap"}
hire_cards = "".join(card(VBYID[i], p, HIRE_WORK) for i in HIRE_WORK)
direct_links = "".join(f'<li><a href="{u}" rel="noopener" target="_blank"><span class="hl-name"><svg aria-hidden="true"><use href="#i-{k}"/></svg>{n}</span><svg class="hl-arrow" aria-hidden="true"><use href="#i-arrow"/></svg></a></li>' for k, n, u in SOCIALS[:3])
body = f"""<div class="band page-band">
  <header class="page-head">
    {crumbs(p, "Work with me")}
    <span class="post-tag">Available for new projects</span>
    <h1>Work with me: freelance video editor and motion designer</h1>
    <p>I'm Krish Vasani, a video editor and motion graphics designer from India working with brands, startups, agencies and creators worldwide. Short-form, YouTube, SaaS, ads and AI video, edited to keep people watching.</p>
    <div class="hero-cta"><a class="btn magnetic" href="#contact">Start a project {ARROW}</a><a class="btn btn-ghost magnetic" href="{p}work/">See the work</a></div>
  </header>
  <aside class="answer" aria-label="In short"><b>In short</b><p>Need a video editor for hire? Send your idea, platform and deadline. You get a plan and quote within a day, a first draft fast, clear revision rounds and files ready for every platform.</p></aside>
</div>
<section class="band hire page-band" id="hire" aria-labelledby="hireTitle">
  <div class="sec-head reveal"><h2 id="hireTitle">Work with me your way</h2><p>Direct, or on the platform you trust.</p></div>
  <div class="hire-grid two">
    <article class="hire-card direct reveal"><h3>Direct</h3><p>Fastest replies.</p><ul class="hire-links">{direct_links}</ul></article>
    <article class="hire-card reveal"><h3>Upwork</h3><p class="hire-fact"><b>100%</b> Job Success</p><p class="hire-meta">5.0 rating from 3 reviews</p><a class="btn btn-ghost btn-sm" href="https://www.upwork.com/freelancers/~0138cc799514eaa2b2" rel="noopener" target="_blank">View Upwork profile</a></article>
  </div>
</section>
{relink(CONTACT_HTML, p).replace(f'<a class="ulink" href="{p}hire-video-editor/">How working with me works</a>', '<a class="ulink" href="#how">How working with me works</a>')}
<section class="band page-band" aria-labelledby="pfT"><div class="sec-head reveal"><h2 id="pfT">Find me online</h2><p>Where I post work, notes and tutorials.</p></div><div class="reveal">{profiles("profiles big", p)}</div></section>
<section class="band svc-ex page-band" id="work" aria-labelledby="hwT"><div class="sec-head reveal"><h2 id="hwT">Selected client work</h2><p>Projects clients approved for my portfolio. Each card opens the video on YouTube.</p></div><ul class="work-grid four">{hire_cards}</ul><div class="hub-more"><a class="btn btn-ghost magnetic" href="{p}work/">See all work {ARROW}</a></div></section>
<section class="band page-band" aria-labelledby="whyT"><div class="sec-head reveal"><h2 id="whyT">Why clients work with me</h2><p>What you can expect on every project.</p></div>{why_html()}</section>
<div class="band page-band">
  <div class="info-grid">
    <section class="svc-box reveal" id="how" aria-labelledby="howT"><h2 id="howT" class="h3">How working with me works</h2><ol class="art-list"><li>Send your brief through the contact form, WhatsApp or email.</li><li>Get a plan, timeline and quote.</li><li>Share footage and assets in a shared folder.</li><li>Review the first draft and send timestamped notes.</li><li>Receive final files in every format you need.</li></ol><p><a class="ulink" href="{p}process/">More on how I work</a></p></section>
    <nav class="svc-more svc-box reveal" aria-labelledby="svT"><h2 id="svT" class="h3">Video editing services</h2><ul>{svc_links}</ul></nav>
  </div>
  <section class="faq svc-faq" aria-labelledby="fq"><h2 id="fq">Questions</h2><div class="faq-list">{"".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in HFAQ)}</div><p><a class="ulink" href="{p}faq/">All questions</a></p></section>
  <div class="info-grid">
    <nav class="svc-more svc-box" aria-label="Guides"><h2 class="h3">Guides for working with an editor</h2><ul>{guide_links}</ul></nav>
    <nav class="svc-more svc-box" aria-label="Industries"><h2 class="h3">Video editing by industry</h2><ul>{industry_links}</ul></nav>
  </div>
</div>"""
p = "../"
page = head(p, "Hire a Video Editor | Freelance Video Editor & Motion Designer for Hire | Krish Vasani",
  "Hire Krish Vasani, a freelance video editor and motion graphics designer for Reels, TikTok, YouTube, SaaS explainers, UGC ads and AI video. Working with clients worldwide from India.",
  url, {"@context": "https://schema.org", "@graph": schema_extra + [crumb_schema(url, "Hire a video editor")]}, "website").replace('<meta name="author"', '<meta name="keywords" content="' + E(", ".join(HKW)) + '">\n<meta name="author"') + nav(p, "") + f"""
<main id="main" class="page-top">
{body}
</main>
{footer(p)}
{relink(MENUS_HTML, p)}
{scripts(p, True)}
</body>
</html>
"""
os.makedirs(f"{SITE}/hire-video-editor", exist_ok=True)
open(f"{SITE}/hire-video-editor/index.html", "w").write(page)

# ---------- sitemap ----------
LM = "2026-11-28"
SERVICES_LM = "2026-11-30"  # Phase 2 service page update
PAGES_LM = "2026-12-05"
urls = [(BASE, "1.0", "weekly", PAGES_LM), (BASE + "hire-video-editor/", "0.95", "monthly", PAGES_LM)] + [(f"{BASE}{s}/", pr, "monthly", PAGES_LM) for s, pr in (("about", "0.8"), ("work", "0.9"), ("services", "0.9"), ("process", "0.6"), ("faq", "0.6"))] + [(f"{BASE}services/{sv['slug']}/", "0.9", "monthly", SERVICES_LM) for sv in SERVICES] + [(BASE + "blog/", "0.8", "weekly", LM)] + [(f"{BASE}blog/{po['slug']}/", "0.7", "monthly", po.get("updated", po["date"])) for po in POSTS]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
    f"  <url><loc>{u}</loc><lastmod>{lm}</lastmod><changefreq>{c}</changefreq><priority>{pr}</priority></url>\n" for u, pr, c, lm in urls) + "</urlset>\n"
open(f"{SITE}/sitemap.xml", "w").write(sm)
# vercel.json is hand-maintained; it must carry exactly the redirect map above.
_vr = {(r["source"], r["destination"]) for r in json.load(open(f"{SITE}/vercel.json")).get("redirects", []) if r.get("permanent") is True}
assert _vr == set(_want.items()), ("vercel.json redirects out of sync (all must be permanent)", _vr ^ set(_want.items()))
for _s in REDIRECTS:
    assert f"/blog/{_s}/" not in sm and f"blog/{_s}/" not in open(f"{SITE}/assets/js/content.js").read(), _s
print("ok", len(POSTS), "posts")
