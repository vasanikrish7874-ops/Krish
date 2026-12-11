/* Krish Vasani site engine. Vanilla JS + GSAP/ScrollTrigger/SplitText + Lenis, all self-hosted. */
{
  const d = document, root = d.documentElement;
  const $ = (s, c = d) => c.querySelector(s);
  const $$ = (s, c = d) => [...c.querySelectorAll(s)];
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const fine = matchMedia('(pointer: fine)').matches;
  const hasGsap = typeof window.gsap !== 'undefined';
  const KV = window.KV || { work: [], featured: [], categories: [], reviews: [], posts: [] };
  const BASE = (() => { const s = d.currentScript && d.currentScript.src; return s ? new URL('../../', s).href : '/'; })();
  const isSub = d.body.classList.contains('sub');
  const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

  /* ---------- render: work (from YouTube playlists), formats, reviews ---------- */
  /* Videos play everywhere except inside the Claude preview viewer, which blocks YouTube. */
  const LIVE = /^https?:$/.test(location.protocol) && !/claude|anthropic/i.test(location.hostname);
  let ytBlocked = !LIVE;
  /* If the host's security policy blocks the YouTube player (e.g. a preview viewer), fall back to the thumbnail note. */
  d.addEventListener('securitypolicyviolation', e => { if (/youtube/.test(e.blockedURI || '') || e.effectiveDirective === 'frame-src') { ytBlocked = true; const sc = d.querySelector('#playerScreen iframe'); if (sc && window._ytFallback) window._ytFallback(); } });
  const grid = $('#workGrid'), chips = $('#chips'), moreBtn = $('#showAll');
  const cat = k => KV.categories.find(c => c.key === k) || { label: k, kind: k };
  const HUES = { saas: [262, 320], motion: [220, 45], short: [30, 340], long: [200, 260], ai: [280, 50], ugc: [160, 210], event: [42, 230], game: [300, 190] };
  const grad = t => { const [a, b] = HUES[t] || [230, 40]; return `radial-gradient(80% 90% at 20% 20%,hsl(${a} 80% 55%) 0%,transparent 60%),radial-gradient(70% 80% at 90% 90%,hsl(${b} 85% 55%) 0%,transparent 60%),hsl(${a} 50% 12%)`; };
  const thumb = w => `${BASE}assets/img/work/${w.id}.webp`;
  const ytUrl = w => w.v ? `https://www.youtube.com/shorts/${w.id}` : `https://www.youtube.com/watch?v=${w.id}`;
  const mmss = n => `${Math.floor(n / 60)}:${String(n % 60).padStart(2, '0')}`;
  const LIMIT = grid ? +(grid.dataset.limit || 0) : 0;
  const order = [...KV.featured.map(id => KV.work.find(w => w.id === id)).filter(Boolean), ...KV.work.filter(w => !KV.featured.includes(w.id))].slice(0, LIMIT || undefined);
  const poster = w => `<span class="poster${w.v ? ' is-v' : ''}"><span class="bg" style="--g:${grad(w.type)}"></span>`
    + (w.v ? `<img class="blur" src="${thumb(w)}" alt="" loading="lazy" decoding="async" onerror="this.remove()">` : '')
    + `<img class="th" src="${thumb(w)}" alt="${esc(w.t)}, ${esc(cat(w.type).kind)} by Krish Vasani" width="${w.v ? 270 : 640}" height="${w.v ? 480 : 360}" loading="lazy" decoding="async" onerror="this.remove()">`
    + `<span class="shine"></span>${w.v ? '<span class="p-fmt">Short</span>' : ''}<span class="p-play" aria-hidden="true"></span></span>`;
  if (grid) grid.innerHTML = order.map(w => `
    <li class="card reveal" data-type="${esc(w.type)}" data-feat="${LIMIT || KV.featured.includes(w.id) ? 1 : 0}">
      <button class="card-btn" type="button" data-id="${esc(w.id)}" aria-label="Play ${esc(w.t)}, ${esc(cat(w.type).kind)}">
        ${poster(w)}
        <span class="card-meta"><b>${esc(w.t)}</b><span>${mmss(w.d)} · ${esc(cat(w.type).kind)}</span></span>
      </button>
    </li>`).join('');

  const count = k => KV.work.filter(w => w.type === k).length;
  if (chips) chips.innerHTML = [`<button class="chip on" data-f="all" aria-pressed="true">All<sup>${KV.work.length}</sup></button>`]
    .concat(KV.categories.filter(c => count(c.key)).map(c => `<button class="chip" data-f="${c.key}" aria-pressed="false">${esc(c.label)}<sup>${count(c.key)}</sup></button>`)).join('');

  let filter = 'all', showAll = false;
  const visible = c => filter === 'all' ? (showAll || c.dataset.feat === '1') : c.dataset.type === filter;
  const syncMore = () => {
    if (!moreBtn) return;
    moreBtn.parentElement.hidden = filter !== 'all';
    moreBtn.textContent = showAll ? 'Show featured only' : `Show all ${KV.work.length} videos`;
    moreBtn.setAttribute('aria-expanded', showAll);
  };
  if (grid) $$('.card', grid).forEach(c => { c.hidden = !visible(c); });
  syncMore();

  if ($('#wsFormats')) { $('#wsFormats').innerHTML = KV.categories.filter(c => count(c.key)).map(c =>
    `<li><button type="button" class="ws-f" data-f="${c.key}"><span>${esc(c.label)}</span><b>${count(c.key)}</b></button></li>`).join('');
  $('#wsFormats').addEventListener('click', e => {
    const b = e.target.closest('.ws-f'); if (!b) return;
    const chip = $(`.chip[data-f="${b.dataset.f}"]`, chips); if (chip) chip.click();
    const top = $('#work'); if (!top) return; if (window.lenis) lenis.scrollTo(top, { offset: -70 }); else top.scrollIntoView();
  }); }

  const starRow = '<span class="stars" aria-label="5 out of 5 stars">★★★★★</span>';
  const revGrid = $('#revGrid');
  if (revGrid) revGrid.innerHTML = KV.reviews.slice(0, +(revGrid.dataset.limit || 0) || undefined).map(r => r.quote
    ? `<figure class="rev reveal${r.featured ? ' rev-main' : ''}">${starRow}<blockquote><p>${esc(r.quote)}</p></blockquote>
        <figcaption><span class="rev-av" aria-hidden="true">${esc(r.name[0])}</span><span><b>${esc(r.name)}</b><small>${esc(r.role)}</small></span><span class="rev-src">${esc(r.source)}</span></figcaption></figure>`
    : `<div class="rev rev-mini reveal">${starRow}<p><b>5.0</b>${esc(r.job)}</p><small>${esc(r.name)} · ${esc(r.source)}</small></div>`).join('');

  if ($('#blogGrid')) $('#blogGrid').innerHTML = KV.posts.slice(0, 3).map(p => `
    <li class="post reveal"><a href="${BASE}blog/${esc(p.slug)}/">
      <img class="post-cover" src="${BASE}assets/img/covers/${esc(p.slug)}.svg" alt="" width="640" height="360" loading="lazy" decoding="async">
      <span class="post-tag">${esc(p.tag)}</span><h3>${esc(p.title)}</h3><p>${esc(p.excerpt)}</p>
      <span class="post-more">Read note <span aria-hidden="true">→</span></span>
    </a></li>`).join('');

  /* ---------- preview hosts without folder indexes: point clean links at index.html ---------- */
  if (!LIVE)
    $$('a[href]').forEach(a => { const h = a.getAttribute('href'); if (!/^(https?:|mailto:|tel:|#)/.test(h) && /\/(#.*)?$/.test(h)) a.setAttribute('href', h.replace(/\/(#.*)?$/, '/index.html$1')); });

  /* ---------- filters + view toggle ---------- */
  const applyFilter = () => {
    const cards = $$('.card', grid);
    const done = () => { cards.forEach(c => { c.hidden = !visible(c); }); syncMore(); if (hasGsap) ScrollTrigger.refresh(); };
    if (hasGsap && !reduce) {
      gsap.to(cards.filter(c => !c.hidden), { opacity: 0, y: 16, duration: .2, stagger: .01, onComplete: () => {
        done();
        gsap.fromTo(cards.filter(c => !c.hidden), { opacity: 0, y: 24, scale: .97 }, { opacity: 1, y: 0, scale: 1, duration: .6, ease: 'expo.out', stagger: .03 });
      } });
    } else { done(); cards.forEach(c => { c.style.opacity = 1; }); }
  };
  if (chips) chips.addEventListener('click', e => {
    const b = e.target.closest('.chip'); if (!b) return;
    $$('.chip', chips).forEach(c => { c.classList.toggle('on', c === b); c.setAttribute('aria-pressed', c === b); });
    filter = b.dataset.f; applyFilter();
  });
  if (moreBtn) moreBtn.addEventListener('click', () => { showAll = !showAll; applyFilter(); });
  $$('.vt').forEach(b => b.addEventListener('click', () => {
    $$('.vt').forEach(x => { x.classList.toggle('on', x === b); x.setAttribute('aria-pressed', x === b); });
    if (grid) grid.classList.toggle('is-list', b.dataset.view === 'list');
    if (hasGsap) ScrollTrigger.refresh();
  }));

  /* ---------- dialogs: player + reader ---------- */
  const player = $('#player'), screen = $('#playerScreen');
  if (player) {
  const openDialog = dlg => { dlg.showModal(); if (window.lenis) lenis.stop(); };
  const closeDialog = dlg => { dlg.close(); };
  [player].forEach(dlg => {
    dlg.addEventListener('close', () => { if (dlg === player) screen.innerHTML = ''; if (window.lenis) lenis.start(); });
    dlg.addEventListener('click', e => { if (e.target === dlg) closeDialog(dlg); });
    $('.mon-close', dlg).addEventListener('click', () => closeDialog(dlg));
  });
  const fallbackHTML = w => `<div class="player-soon"><img src="${BASE}assets/img/work/${esc(w.id)}.webp" alt="" onerror="this.remove()"><span class="ps-in"><span class="ps-dot" aria-hidden="true"></span><span>The preview viewer blocks YouTube. On the live site this plays right here.</span></span></div>`;
  let queue = [], qi = 0;
  const showClip = () => {
    const w = queue[qi];
    player.classList.toggle('is-v', !!w.v);
    screen.classList.toggle('v916', !!w.v);
    window._ytFallback = () => { screen.innerHTML = fallbackHTML(w); };
    screen.innerHTML = !ytBlocked
      ? `<iframe src="https://www.youtube.com/embed/${esc(w.id)}?autoplay=1&rel=0&playsinline=1" title="${esc(w.t)}" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share; fullscreen" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>`
      : fallbackHTML(w);
    $('#playerTitle').textContent = w.t;
    $('#playerType').textContent = w.meta;
    $('#playerYT').href = ytUrl(w);
    $('#playerCount').textContent = queue.length > 1 ? `${qi + 1} of ${queue.length}` : '';
    $$('.mon-nav', player).forEach(n => { n.hidden = queue.length < 2; });
  };
  const playVideo = (list, index) => { queue = list; qi = index; showClip(); if (!player.open) openDialog(player); };
  const step = dir => { if (queue.length < 2) return; qi = (qi + dir + queue.length) % queue.length; showClip(); };
  $('.mon-nav.prev', player).addEventListener('click', () => step(-1));
  $('.mon-nav.next', player).addEventListener('click', () => step(1));
  player.addEventListener('keydown', e => { if (e.key === 'ArrowLeft') step(-1); if (e.key === 'ArrowRight') step(1); });
  const asClip = w => ({ ...w, meta: `${cat(w.type).kind} · ${w.v ? '9:16' : '16:9'} · ${mmss(w.d)}` });
  $('#playerHire').addEventListener('click', () => { player.close(); const t = $('#contact'); if (!t) { location.href = BASE + 'hire-video-editor/#contact'; return; } setTimeout(() => { if (window.lenis) { lenis.start(); lenis.scrollTo(t, { offset: -70, duration: 1.2 }); } else t.scrollIntoView(); }, 60); });
  if (grid) grid.addEventListener('click', e => {
    const b = e.target.closest('.card-btn'); if (!b) return;
    const ids = $$('.card:not([hidden]) .card-btn', grid).map(x => x.dataset.id);
    const list = ids.map(id => asClip(KV.work.find(x => x.id === id)));
    playVideo(list, Math.max(0, ids.indexOf(b.dataset.id)));
  });
  const reelBtn = $('#reelBtn');
  if (reelBtn) reelBtn.addEventListener('click', () => playVideo([{ id: KV.showreel, t: 'Showreel', meta: `Editing and motion design · 16:9 · ${mmss(KV.showreelLength)}` }], 0));
  }

  /* ---------- contact choosers: email (Gmail, Outlook, app, copy) and phone (WhatsApp, call, copy) ---------- */
  {
    let open = null, from = null;
    const subj = encodeURIComponent('Video project');
    const place = () => {
      if (!open || !from) return;
      const r = from.getBoundingClientRect(), w = Math.min(300, innerWidth - 24);
      open.style.width = w + 'px';
      open.style.left = Math.max(12, Math.min(innerWidth - w - 12, r.left + r.width / 2 - w / 2)) + 'px';
      const h = open.offsetHeight || 260, below = r.bottom + 10;
      open.style.top = (below + h > innerHeight - 12 ? Math.max(12, r.top - h - 10) : below) + 'px';
    };
    const close = (refocus) => { if (!open) return; open.hidden = true; from.setAttribute('aria-expanded', 'false'); if (refocus) from.focus(); open = from = null; };
    $$('[data-chooser]').forEach(t => t.addEventListener('click', e => {
      e.preventDefault();
      const menu = $('#' + t.dataset.chooser); if (!menu) return;
      const same = open === menu; close(); if (same) return;
      if (t.dataset.email) {
        const to = t.dataset.email;
        $('[data-mm=gmail]', menu).href = `https://mail.google.com/mail/?view=cm&fs=1&to=${to}&su=${subj}`;
        $('[data-mm=outlook]', menu).href = `https://outlook.live.com/mail/0/deeplink/compose?to=${to}&subject=${subj}`;
        $('[data-mm=app]', menu).href = `mailto:${to}?subject=${subj}`;
      }
      open = menu; from = t; menu.hidden = false; t.setAttribute('aria-expanded', 'true'); place();
      $('a,button', menu).focus({ preventScroll: true });
    }));
    $$('[data-menu] [data-copyval]').forEach(b => b.addEventListener('click', async () => {
      const sp = $('span', b), label = sp.textContent;
      try { await navigator.clipboard.writeText(b.dataset.copyval); sp.textContent = 'Copied'; } catch { sp.textContent = b.dataset.copyval; }
      setTimeout(() => { sp.textContent = label; close(); }, 1400);
    }));
    $$('[data-menu] a').forEach(a => a.addEventListener('click', () => setTimeout(close, 150)));
    d.addEventListener('click', e => { if (open && !open.contains(e.target) && !e.target.closest('[data-chooser]')) close(); });
    d.addEventListener('keydown', e => { if (e.key === 'Escape') close(true); });
    addEventListener('scroll', place, { passive: true });
  }

  /* ---------- copy email ---------- */
  $$('.copy').forEach(b => b.addEventListener('click', async () => {
    const t = b.textContent;
    try { await navigator.clipboard.writeText(b.dataset.copy); b.textContent = 'Copied'; }
    catch { b.textContent = b.dataset.copy; }
    b.classList.add('done'); setTimeout(() => { b.textContent = t; b.classList.remove('done'); }, 2200);
  }));

  /* hero client card: one client at a time, changes every 5 seconds, pauses on hover or focus */
  {
    const box = $('.hero-clients'), items = box ? $$('.hc', box) : [], dots = box ? $$('.hc-dots i', box) : [];
    if (items.length > 1) {
      let i = 0, paused = false;
      const show = n => { items.forEach((el, k) => el.classList.toggle('is-on', k === n)); dots.forEach((el, k) => el.classList.toggle('on', k === n)); };
      setInterval(() => { if (!paused && !d.hidden) { i = (i + 1) % items.length; show(i); } }, 5000);
      ['pointerenter', 'focusin'].forEach(ev => box.addEventListener(ev, () => { paused = true; }));
      ['pointerleave', 'focusout'].forEach(ev => box.addEventListener(ev, () => { paused = false; }));
    }
  }

  /* timecode badge appears once the visitor scrolls past the hero */
  const hudToggle = () => root.classList.toggle('past-hero', scrollY > innerHeight * .5);
  addEventListener('scroll', hudToggle, { passive: true }); hudToggle();

  /* ---------- mobile menu ---------- */
  const burger = $('.burger'), menu = $('#mobileMenu');
  const setMenu = open => { burger.setAttribute('aria-expanded', open); menu.hidden = !open; if (window.lenis) open ? lenis.stop() : lenis.start(); };
  if (burger && menu && !isSub) {
    burger.addEventListener('click', () => setMenu(menu.hidden));
    menu.addEventListener('click', e => { if (e.target.closest('a')) setMenu(false); });
  }

  /* ---------- starfield (drifts down, reacts to scroll speed + cursor) ---------- */
  const cv = $('#stars'), ctx = cv && cv.getContext('2d');
  let W = 0, H = 0, stars = [], vel = 0, mx = 0, my = 0;
  const DPR = Math.min(devicePixelRatio || 1, 1.5);
  const sizeStars = () => {
    W = cv.clientWidth; H = cv.clientHeight; cv.width = W * DPR; cv.height = H * DPR; ctx.setTransform(DPR, 0, 0, DPR, 0, 0);
    const n = Math.min(260, Math.round(W * H / 6500));
    stars = Array.from({ length: n }, () => ({ x: Math.random() * W, y: Math.random() * H, z: Math.random() * .9 + .1, t: Math.random() * 6.28 }));
  };
  const drawStars = dt => {
    ctx.clearRect(0, 0, W, H);
    for (const s of stars) {
      s.y += (0.06 + vel * 0.6) * s.z * dt;
      s.t += 0.002 * dt;
      if (s.y > H + 4) { s.y = -4; s.x = Math.random() * W; }
      if (s.y < -4) { s.y = H + 4; s.x = Math.random() * W; }
      const px = s.x + mx * s.z * 14, py = s.y + my * s.z * 14;
      const a = (0.35 + Math.sin(s.t) * 0.25) * s.z + 0.15;
      ctx.fillStyle = s.z > .85 ? `rgba(255,214,140,${a})` : `rgba(220,228,255,${a})`;
      const r = s.z * 1.3;
      ctx.fillRect(px, py, r, r);
    }
  };
  if (cv) {
  sizeStars();
  addEventListener('resize', () => { clearTimeout(sizeStars.t); sizeStars.t = setTimeout(sizeStars, 150); });
  if (reduce) drawStars(0);
  else {
    let last = performance.now();
    const loop = now => { const dt = Math.min(now - last, 50); last = now; vel *= 0.92; drawStars(dt); requestAnimationFrame(loop); };
    requestAnimationFrame(loop);
    if (fine) addEventListener('pointermove', e => { mx = e.clientX / innerWidth - .5; my = e.clientY / innerHeight - .5; }, { passive: true });
  }
  }

  /* ---------- no GSAP or reduced motion: show everything and stop ---------- */
  const finishStatic = () => {
    root.classList.add('no-loader');
    $$('.reveal').forEach(el => { el.style.opacity = 1; });
    $$('.count').forEach(el => { el.textContent = el.dataset.to; });
    $$('.step').forEach(s => s.classList.add('is-on'));
  };
  if (!hasGsap || reduce) { finishStatic(); }
  else (d.fonts ? d.fonts.ready : Promise.resolve()).then(() => {
    gsap.registerPlugin(ScrollTrigger, SplitText);
    const EASE = 'expo.out';

    /* smooth scroll */
    const lenis = window.lenis = new Lenis({ duration: 1.15, easing: t => Math.min(1, 1.001 - Math.pow(2, -10 * t)) });
    lenis.on('scroll', e => { ScrollTrigger.update(); vel = Math.max(-6, Math.min(6, e.velocity * 0.08)); });
    gsap.ticker.add(t => lenis.raf(t * 1000)); gsap.ticker.lagSmoothing(0);
    $$('a[href^="#"]').forEach(a => a.addEventListener('click', e => {
      const id = a.getAttribute('href'); if (id.length < 2) return;
      const t = $(id); if (!t) return; e.preventDefault(); lenis.start(); lenis.scrollTo(t, { offset: -70, duration: 1.4 });
    }));

    /* split headlines into words */
    const splits = $$('.split').map(el => new SplitText(el, { type: 'words', wordsClass: 'word' }));
    splits.forEach(s => s.words.forEach(w => { w.innerHTML = `<span class="wi" style="display:inline-block">${w.innerHTML}</span>`; }));

    /* hero intro, played after loader */
    const heroIntro = () => {
      const tl = gsap.timeline({ defaults: { ease: EASE } });
      tl.from('.status', { y: 20, opacity: 0, duration: .8 })
        .from('#heroTitle .wi', { yPercent: 110, duration: 1.2, stagger: .08 }, '-=.6')
        .from('.hero-sub, .hero-lede', { y: 24, opacity: 0, duration: 1, stagger: .1 }, '-=.9')
        .fromTo('.hero-cta .btn', { y: 20, opacity: 0 }, { y: 0, opacity: 1, duration: .9, stagger: .08, clearProps: 'opacity' }, '-=.8')
        .from('.hero-proof li', { y: 16, opacity: 0, duration: .8, stagger: .08 }, '-=.6')
        .from('.frame', { clipPath: 'inset(100% 0 0 0 round 28px)', duration: 1.4, ease: 'expo.inOut' }, .1)
        .from('.frame img', { scale: 1.25, yPercent: 8, duration: 1.8 }, .4)
        .from('.halo', { opacity: 0, scale: .6, duration: 2 }, .4)
        .from('.tl-strip', { y: 40, opacity: 0, duration: 1 }, .9)
        .fromTo('.nav', { y: -30, opacity: 0 }, { y: 0, opacity: 1, duration: 1, clearProps: 'transform,opacity' }, .3);
    };

    /* no preloader: play the hero intro straight away */
    root.classList.add('no-loader'); heroIntro();

    /* hero scroll: portrait drifts, copy lifts away */
    gsap.to('.frame img', { yPercent: 10, scale: 1.06, ease: 'none', scrollTrigger: { trigger: '.hero', start: 'top top', end: 'bottom top', scrub: true } });
    gsap.fromTo('.hero-copy > *', { y: 0, opacity: 1 }, { y: -80, opacity: .2, ease: 'none', immediateRender: false, scrollTrigger: { trigger: '.hero', start: '30% top', end: 'bottom top', scrub: true } });
    gsap.to('.halo', { scale: 1.3, opacity: .4, ease: 'none', scrollTrigger: { trigger: '.hero', start: 'top top', end: 'bottom top', scrub: true } });

    /* nebula moves subtly with the page */
    gsap.to('.nebula i:nth-child(1)', { yPercent: 60, xPercent: 20, ease: 'none', scrollTrigger: { start: 0, end: 'max', scrub: 1.5 } });
    gsap.to('.nebula i:nth-child(2)', { yPercent: -40, xPercent: -25, ease: 'none', scrollTrigger: { start: 0, end: 'max', scrub: 1.5 } });
    gsap.to('.nebula i:nth-child(3)', { yPercent: -90, ease: 'none', scrollTrigger: { start: 0, end: 'max', scrub: 1.5 } });

    /* playhead + timecode: the page is a 2-minute timeline */
    const tc = $('#tc'), RUNTIME = 120 * 25;
    const pad = n => String(n).padStart(2, '0');
    ScrollTrigger.create({ start: 0, end: 'max', onUpdate: s => {
      gsap.set('.playhead i', { scaleX: s.progress });
      const f = Math.round(s.progress * RUNTIME);
      tc.textContent = `00:${pad(Math.floor(f / 1500))}:${pad(Math.floor(f / 25) % 60)}:${pad(f % 25)}`;
    } });

    /* nav: glass after hero, hides on scroll down */
    const nav = $('.nav');
    ScrollTrigger.create({ start: 80, end: 'max', onUpdate: s => {
      nav.classList.toggle('is-scrolled', s.scroll() > 80);
      nav.classList.toggle('is-hidden', s.direction === 1 && s.scroll() > 600 && menu.hidden);
    }, onLeaveBack: () => nav.classList.remove('is-scrolled', 'is-hidden') });
    $$('.nav-links a').forEach(a => {
      const h = a.getAttribute('href'); if (!h.startsWith('#')) return; const sec = $(h); if (!sec) return;
      ScrollTrigger.create({ trigger: sec, start: 'top 50%', end: 'bottom 50%', onToggle: s => a.classList.toggle('is-active', s.isActive) });
    });

    /* ticker: endless, speeds up and skews with scroll */
    $$('.ticker-row').forEach(row => {
      const inner = $('.ticker-inner', row);
      row.append(inner.cloneNode(true), inner.cloneNode(true));
      row.lastChild.setAttribute('aria-hidden', 'true'); row.children[1].setAttribute('aria-hidden', 'true');
      const dir = +row.dataset.dir, wdt = () => inner.offsetWidth;
      let x = dir < 0 ? 0 : -wdt();
      gsap.ticker.add((t, dt) => {
        const w = wdt(); x += dir * (0.05 + Math.abs(vel) * 0.25) * dt;
        if (x <= -w) x += w; if (x > 0) x -= w;
        row.style.transform = `translate3d(${x}px,0,0) skewX(${(-vel * 1.2).toFixed(2)}deg)`;
      });
    });

    /* section morph-in: fade + rise + scale + de-blur */
    const revealIO = new IntersectionObserver(entries => {
      const els = entries.filter(e => e.isIntersecting).map(e => e.target);
      if (!els.length) return;
      els.forEach(el => revealIO.unobserve(el));
      gsap.fromTo(els, { opacity: 0, y: 48, scale: .97, filter: 'blur(10px)' },
        { opacity: 1, y: 0, scale: 1, filter: 'blur(0px)', duration: 1.1, ease: EASE, stagger: .08, clearProps: 'filter,transform' });
    }, { rootMargin: '0px 0px -12% 0px' });
    $$('.reveal').forEach(el => revealIO.observe(el));

    /* counters */
    /* The HTML carries the final numbers, so visitors and crawlers without JS never see zeros.
       Only counters still below the fold are reset to 0 and counted up when they scroll into view. */
    $$('.count').forEach(el => {
      if (el.getBoundingClientRect().top < innerHeight * 0.9) return;
      el.textContent = '0';
      const o = { v: 0 };
      ScrollTrigger.create({ trigger: el, start: 'top 90%', once: true,
        onEnter: () => gsap.to(o, { v: +el.dataset.to, duration: 1.8, ease: 'power3.out', onUpdate: () => { el.textContent = Math.round(o.v); } }) });
    });


    /* process: line fills, steps light up; pinned on wide screens */
    const steps = $$('.step');
    const procAnim = (pin) => {
      const tl = gsap.timeline({ scrollTrigger: { trigger: '.process', start: pin ? 'top top' : 'top 70%', end: pin ? '+=70%' : 'bottom 60%', scrub: .6, pin: pin ? '.proc-pin' : false,
        onUpdate: s => steps.forEach((st, i) => st.classList.toggle('is-on', s.progress >= i / steps.length + .02)) } });
      tl.to('.proc-line i', { scaleX: 1, ease: 'none' });
      if (pin) tl.from(steps, { y: 60, opacity: .25, stagger: .25, ease: 'power2.out' }, 0);
    };
    if ($('.process')) ScrollTrigger.matchMedia({ '(min-width: 1081px)': () => procAnim(true), '(max-width: 1080px)': () => procAnim(false) });

    /* contact headline */
    gsap.from('.contact-title .wi', { yPercent: 110, duration: 1.2, ease: EASE, stagger: .07, scrollTrigger: { trigger: '.contact-title', start: 'top 85%' } });

    /* footer name rises */
    gsap.from('.foot-name', { yPercent: 40, opacity: 0, ease: 'none', scrollTrigger: { trigger: '.footer', start: 'top bottom', end: 'bottom bottom', scrub: true } });

    /* custom cursor + magnetic buttons */
    if (fine) {
      const cur = $('.cursor'), dot = $('.cursor-dot'), ring = $('.cursor-ring');
      const qx = gsap.quickTo(ring, 'x', { duration: .45, ease: 'power3' }), qy = gsap.quickTo(ring, 'y', { duration: .45, ease: 'power3' });
      addEventListener('pointermove', e => { cur.classList.add('is-on'); gsap.set(dot, { x: e.clientX, y: e.clientY }); qx(e.clientX); qy(e.clientY); }, { passive: true });
      d.addEventListener('pointerover', e => {
        cur.classList.toggle('is-play', !!e.target.closest('.card-btn'));
        cur.classList.toggle('is-link', !e.target.closest('.card-btn') && !!e.target.closest('a,button,summary'));
      });
      $$('.magnetic').forEach(b => {
        const mxq = gsap.quickTo(b, 'x', { duration: .5, ease: 'elastic.out(1,.4)' }), myq = gsap.quickTo(b, 'y', { duration: .5, ease: 'elastic.out(1,.4)' });
        b.addEventListener('pointermove', e => { const r = b.getBoundingClientRect(); mxq((e.clientX - r.left - r.width / 2) * .3); myq((e.clientY - r.top - r.height / 2) * .4); });
        b.addEventListener('pointerleave', () => { mxq(0); myq(0); });
      });
    }

    ScrollTrigger.sort();
    ScrollTrigger.refresh();

    /* arriving with #section (e.g. from a blog page): re-scroll once pins have added their height */
    if (location.hash.length > 1) {
      const target = $(location.hash);
      if (target) requestAnimationFrame(() => { lenis.scrollTo(target, { offset: -70, immediate: true, force: true }); ScrollTrigger.update(); });
    }
  });
}

/* ---------- contact form: emails the enquiry via Web3Forms (stays on page) ---------- */
const W3F_KEY = 'e00becf5-90db-4c29-95ad-4a4c54c38567';
(() => {
  const f = document.getElementById('contactForm');
  if (!f) return;
  const status = f.querySelector('.cf-status');
  const btn = f.querySelector('.cf-send');
  const say = (t, cls) => { status.textContent = t; status.className = 'cf-status ' + (cls || ''); };
  /* arriving from a service page (?service=saas#contact): preselect that service */
  const SVC = { short: 'Short-form video editing', motion: 'Motion graphics', saas: 'SaaS or product video', ugc: 'UGC or ad creatives', corporate: 'Corporate or event video', ai: 'AI video' };
  const want = SVC[new URLSearchParams(location.search).get('service')];
  const sel = f.querySelector('[name=service]');
  if (want && sel && [...sel.options].some(o => o.value === want || o.text === want)) sel.value = want;
  /* arriving from a package card (?package=saas-demo): fill service, details and budget, then show the form */
  const PKG = { 'short-form': { svc: 'Short-form video editing', name: 'Short Form Pack', price: 'from $20' }, 'saas-demo': { svc: 'SaaS or product video', name: 'SaaS Demo Pack', price: '$100 to $1000' }, 'long-form': { svc: 'YouTube or long-form editing', name: 'Long Form Pack', price: 'from $60 per 2 minutes' }, 'motion-graphics': { svc: 'Motion graphics', name: 'Motion Graphics Pack', price: 'from $50' }, 'ugc-ads': { svc: 'UGC or ad creatives', name: 'UGC and Ad Pack', price: 'from $50' }, 'corporate': { svc: 'Corporate or event video', name: 'Corporate Pack', price: 'from $100' }, 'ai-video': { svc: 'AI video', name: 'AI Video Pack', price: 'from $30' } };
  const pk = PKG[new URLSearchParams(location.search).get('package')];
  if (pk) {
    if (sel && [...sel.options].some(o => o.text === pk.svc)) sel.value = pk.svc;
    const msg = f.querySelector('[name=message]'), bud = f.querySelector('[name=budget]'), pkf = f.querySelector('[name=package]');
    if (msg && !msg.value.trim()) msg.value = 'Package: ' + pk.name + ' (' + pk.price + '). ';
    if (bud && !bud.value.trim()) bud.value = pk.price;
    if (pkf) pkf.value = pk.name + ' (' + pk.price + ')';
    const go = () => { const t = document.getElementById('contact'); if (!t) return; if (window.lenis) lenis.scrollTo(t, { offset: -70, duration: 1.1 }); else t.scrollIntoView(); };
    if (document.readyState === 'complete') setTimeout(go, 400); else addEventListener('load', () => setTimeout(go, 400));
  }
  const WA_FALLBACK = 'https://wa.me/917874239879?text=' + encodeURIComponent('Hi Krish, the contact form on your site did not send. My project: ');
  const fail = (t) => {
    say(t, 'err');
    const a = document.createElement('a');
    a.className = 'btn btn-sm cf-wa'; a.href = WA_FALLBACK; a.target = '_blank'; a.rel = 'noopener'; a.textContent = 'Send it on WhatsApp instead';
    status.append(' ', a);
  };
  f.addEventListener('submit', async (e) => {
    e.preventDefault();
    f.querySelectorAll('.cf-field').forEach(l => l.classList.remove('is-bad'));
    let ok = true;
    f.querySelectorAll('[required]').forEach(el => {
      const v = el.value.trim();
      const bad = !v || (el.type === 'email' && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v));
      if (bad) { ok = false; el.closest('.cf-field').classList.add('is-bad'); }
    });
    const ref = f.querySelector('[name=reference]');
    if (ref.value.trim() && !/^https?:\/\//i.test(ref.value.trim())) ref.value = 'https://' + ref.value.trim();
    if (!ok) { say('Please fill in your name, a valid email and the project details.', 'err'); return; }
    if (f.querySelector('[name=_honey]').value) return;
    if (/claude|anthropic/i.test(location.hostname) || !/^https?:$/.test(location.protocol)) { say('Preview only: this viewer blocks sending. On krishvasani.com this form emails Krish directly.', 'err'); return; }
    btn.disabled = true; say('Sending...');
    const v = n => (f.querySelector(`[name=${n}]`)?.value || '').trim();
    const payload = {
      access_key: W3F_KEY,
      subject: 'New project enquiry from ' + v('name') + ' (krishvasani.com)',
      from_name: 'krishvasani.com',
      replyto: v('email'),
      Name: v('name'), Email: v('email'), Service: v('service'), Package: v('package') || '-',
      Budget: v('budget') || '-', Reference: v('reference') || '-', Message: v('message'),
      botcheck: ''
    };
    const ctl = new AbortController(); const t = setTimeout(() => ctl.abort(), 15000);
    try {
      const r = await fetch('https://api.web3forms.com/submit', {
        method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
        body: JSON.stringify(payload), signal: ctl.signal
      });
      const j = await r.json().catch(() => ({}));
      if (!r.ok || !j.success) throw new Error(j.message || 'failed');
      f.reset(); say('Message sent! Thanks, I will reply within 24 hours.', 'ok');
    } catch (err) {
      fail('Could not send right now. Please try again, email vasanikrish7874@gmail.com, or send it on WhatsApp.');
    } finally { clearTimeout(t); btn.disabled = false; }
  });
})();
