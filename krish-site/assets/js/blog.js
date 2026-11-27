/* Light script for blog pages: menu, reading progress, reveals. No libraries, so articles stay fast. */
{
  const d = document, $ = (s, c = d) => c.querySelector(s), $$ = (s, c = d) => [...c.querySelectorAll(s)];
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* preview hosts without folder indexes: point clean links at index.html */
  if (/claude|anthropic/i.test(location.hostname) || location.protocol === 'file:')
    $$('a[href]').forEach(a => { const h = a.getAttribute('href'); if (!/^(https?:|mailto:|tel:|#)/.test(h) && /\/(#.*)?$/.test(h)) a.setAttribute('href', h.replace(/\/(#.*)?$/, '/index.html$1')); });

  /* mobile menu */
  const burger = $('.burger'), menu = $('#mobileMenu');
  if (burger) {
    burger.addEventListener('click', () => { const open = menu.hidden; menu.hidden = !open; burger.setAttribute('aria-expanded', open); });
    menu.addEventListener('click', e => { if (e.target.closest('a')) { menu.hidden = true; burger.setAttribute('aria-expanded', 'false'); } });
  }

  /* reading progress bar */
  const bar = $('.playhead i');
  const onScroll = () => {
    const max = d.documentElement.scrollHeight - innerHeight;
    if (bar) bar.style.transform = `scaleX(${max > 0 ? scrollY / max : 0})`;
  };
  addEventListener('scroll', onScroll, { passive: true }); onScroll();

  /* active table-of-contents link */
  const tocLinks = $$('.toc a');
  if (tocLinks.length && 'IntersectionObserver' in window) {
    const tocIO = new IntersectionObserver(es => es.forEach(e => {
      if (e.isIntersecting) tocLinks.forEach(a => a.classList.toggle('on', a.getAttribute('href') === '#' + e.target.id));
    }), { rootMargin: '-20% 0px -70% 0px' });
    $$('.art-body h2[id]').forEach(h => tocIO.observe(h));
  }

  /* reveals */
  const items = $$('.reveal');
  if (reduce || !('IntersectionObserver' in window)) items.forEach(el => el.classList.add('in'));
  else {
    const revealIO = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); revealIO.unobserve(e.target); } }), { rootMargin: '0px 0px -10% 0px' });
    items.forEach(el => revealIO.observe(el));
  }
}
