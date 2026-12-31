/* Shared content for the three Manney Got The Shot concepts.
   Every fact here comes from her current site (Dec 2026). Each page styles this markup its own way. */
window.MGTS = {
  book: 'https://www.manneygottheshot.com/booking',
  socials: [
    ['Instagram', 'https://www.instagram.com/manneygottheshot'],
    ['TikTok', 'https://www.tiktok.com/@manneygottheshot'],
    ['YouTube', 'https://youtube.com/@manneygottheshot'],
    ['Threads', 'https://www.threads.com/@manneygottheshot'],
    ['Facebook', 'https://www.facebook.com/share/1FeN2P5XX9/']
  ],
  work: [
    { cat: 'Weddings', clips: ['bride', 'walk', 'bouquet', 'crew', 'party'] },
    { cat: 'Civil weddings', clips: ['court', 'civil'] },
    { cat: 'Proposals', clips: ['propose'] },
    { cat: 'Showers', clips: ['shower', 'squad', 'kente'] },
    { cat: 'Parties', clips: ['glam', 'red', 'spray', 'money', 'stage', 'dance'] }
  ],
  steps: [
    ['Before', 'A consultation, your inspo videos in the DMs, and which platforms you want to post on.'],
    ['During', 'Real-time capture on a Sony ZV-E10, an iPhone 17 Pro Max and a gimbal, working around your photographer and videographer.'],
    ['After', 'Curated Reels and TikToks in your hands within 24 to 72 hours, posted with you or sent to you.']
  ],
  packages: [
    { name: 'Wedding', price: '$800', unit: 'flat', line: 'Up to 4 hours of coverage on your wedding day.', tag: 'Her specialty' },
    { name: 'Event', price: '$750', unit: 'flat', line: 'Up to 5 hours of coverage, 1 to 2 edited Reels or TikToks.' },
    { name: 'Wedding BTS', price: '$125', unit: 'per hour', line: 'Raw, unedited behind-the-scenes footage for the whole day.' }
  ],
  reviews: [
    ['Manney had so much creativity and vision! Especially as a bride who is introverted and on the shy side, I felt so comfortable. She understood the assignment and was there from beginning to end.', 'Vickianna'],
    ['The final content exceeded our expectations! What stood out the most was the highlights she captured (candid and off-script moments), the turnaround time, and the quality!', 'Marc & Maxine'],
    ["What stood out to us was Manney and her team's great communication, creativity, and proactiveness in capturing the best moments of our event.", 'Carla & Michael']
  ],
  faq: [
    ['Do you replace my photographer or videographer?', 'No. MGTS works alongside them. The focus is social content in real time, not long-form film.'],
    ['How soon do I get my content?', 'Fresh clips come through the event, and curated content usually lands within 24 to 72 hours.'],
    ['What events do you cover?', 'Weddings first, plus proposals, showers, birthdays, gender reveals, corporate events, photo shoots and memorials.'],
    ['Do you travel?', 'Yes. Destination events are welcome, and travel fees depend on the location.'],
    ['Is the content watermarked?', 'Yes, every piece carries the MGTS watermark. Final Reels without it are an extra $500.'],
    ['How far ahead should I book?', 'Two to six months, especially in peak wedding season. Last-minute dates happen when the calendar allows.']
  ]
};

window.renderSections = function (el, opts) {
  const D = window.MGTS, o = opts || {};
  const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const clip = n => `<figure class="clip"><video muted loop playsinline preload="none" data-poster="m/g/${n}.jpg" data-src="m/g/${n}.mp4"></video></figure>`;
  el.innerHTML = `
  <section class="s-intro" id="what">
    <p class="kicker">Real-time content for weddings and events</p>
    <h2>Your photographer shoots the album. <em>Manney shoots what you post tonight.</em></h2>
    <p class="lede">Manney Got The Shot (MGTS) films the Reels, TikToks, candids and behind-the-scenes moments of your day while it is happening, then hands them over ready to post.</p>
  </section>
  <section class="s-steps" id="how">
    <h2>How it works</h2>
    <ol>${D.steps.map(([t, d], i) => `<li><span class="n">${t}</span><p>${esc(d)}</p></li>`).join('')}</ol>
  </section>
  <section class="s-work" id="work">
    ${o.work === 'drift' ? `<div class="head"><h2>The work</h2><div class="tabs" role="tablist"><button role="tab" aria-selected="true" data-i="-1">All</button>${D.work.map((w, i) => `<button role="tab" aria-selected="false" data-i="${i}">${w.cat}</button>`).join('')}</div></div>
    <div class="drift" aria-label="Clips from her events"></div>` : `<div class="head"><h2>The work</h2><div class="tabs" role="tablist">${D.work.map((w, i) => `<button role="tab" aria-selected="${i === 0}" data-i="${i}">${w.cat}</button>`).join('')}</div></div>
    ${D.work.map((w, i) => `<div class="rail" data-i="${i}" ${i ? 'hidden' : ''}>${w.clips.map(clip).join('')}</div>`).join('')}`}
  </section>
  <section class="s-pack" id="packages">
    ${o.pack === 'rows' ? `
    <div class="phead"><h2>Packages</h2><p>Starting prices. The final quote moves with your hours and travel.</p></div>
    <div class="plist">${D.packages.map((p, i) => `<article class="prow${i ? '' : ' lead'}"><div class="pn"><h3>${p.name}</h3>${p.tag ? `<span>${p.tag}</span>` : ''}</div><p class="pd">${esc(p.line)}</p><p class="pp"><small>From</small><b>${p.price}</b><small>${p.unit}</small></p><a class="btn" href="${D.book}">Request</a></article>`).join('')}</div>
    <ul class="addons"><li><b>+$500</b>Final Reels without the MGTS watermark</li><li><b>Travel</b>Destination events welcome, fee set by location</li><li><b>Timing</b>Book 2 to 6 months ahead in wedding season</li></ul>` : `
    <h2>Packages</h2>
    <div class="cards">${D.packages.map(p => `<article><h3>${p.name}</h3><p class="price"><small>From</small> ${p.price} <small>${p.unit}</small></p><p>${esc(p.line)}</p><a class="btn" href="${D.book}">Request this</a></article>`).join('')}</div>
    <p class="fine">Pricing moves with hours and travel. Final Reels without the watermark are an extra $500.</p>`}
  </section>
  <section class="s-rev" id="reviews">
    <h2>What clients say</h2>
    <div class="quotes">${D.reviews.map(([q, n]) => `<blockquote><p>${esc(q)}</p><cite>${esc(n)}</cite></blockquote>`).join('')}</div>
  </section>
  <section class="s-about" id="about">
    <img src="m/g/p-behind.jpg" width="960" height="1280" decoding="async" alt="Manney filming a bridal party, seen from behind in her MANNEYGOTTHESHOT shirt" loading="lazy">
    <div>
      <h2>Behind the shot</h2>
      <p>Manuela "Manney" Yeboah grew up in a family that filmed everything: birthdays, school events, dance recitals, a study-abroad trip to Israel. She started MGTS in 2020 and made it official in 2023, to keep those moments for other families, one story, one reel, one event at a time.</p>
      <p class="verse">"I can do all things through Christ who strengthens me." Philippians 4:13</p>
    </div>
  </section>
  <section class="s-faq" id="faq">
    <h2>Questions</h2>
    ${D.faq.map(([q, a]) => `<details><summary>${esc(q)}</summary><p>${esc(a)}</p></details>`).join('')}
  </section>
  <section class="s-cta" id="book">
    <h2>Book 2 to 6 months out</h2>
    <a class="btn big" href="${D.book}">Tell me about your event</a>
    <p>Prefer to talk first? Book a quick consultation from the same page.</p>
  </section>
  <footer class="s-foot">
    <p class="mark">@MANNEYGOTTHESHOT</p>
    <nav>${D.socials.map(([n, u]) => `<a href="${u}">${n}</a>`).join('')}</nav>
    <p class="concept">Concept by Issachar Solutions for Manney Got The Shot. Every clip and photo is her own work, shown here as a concept preview.</p>
  </footer>`;

  if (o.work === 'drift') { mountDrift(el, D); watchVideos(el); return; }
  // tabs
  const tabs = el.querySelectorAll('.tabs button'), rails = el.querySelectorAll('.rail');
  tabs.forEach(b => b.addEventListener('click', () => {
    tabs.forEach(t => t.setAttribute('aria-selected', t === b));
    rails.forEach(r => { r.hidden = r.dataset.i !== b.dataset.i; });
    watchVideos(el);
  }));
  watchVideos(el);
};

// The work as drifting rows: each row slides sideways, the next row the other way.
// Hover (mouse) or touch stops a row; a finger or trackpad can also slide it by hand.
// Clips keep playing while they move; only the ones in view play.
window.mountDrift = function (el, D) {
  const box = el.querySelector('.drift'), tabs = el.querySelectorAll('.tabs button');
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const GAP = 12, SPEED = .4; // pixels per frame at 60 fps
  let rows = [], near = false, current = -1, lastW = 0;
  const card = n => `<figure class="clip"><video muted loop playsinline preload="none" data-poster="m/g/${n}.jpg" data-src="m/g/${n}.mp4"></video></figure>`;
  // play or pause each clip as it moves in and out of view
  const seen = new IntersectionObserver(es => es.forEach(e => {
    const v = e.target;
    if (e.isIntersecting) { fill(v, true); if (!reduce) v.play().catch(() => {}); } else v.pause();
  }), { threshold: .25 });
  // still frame first; the video file itself starts loading when the clip is about to show
  function fill(v, load) {
    if (!v.poster && v.dataset.poster) v.poster = v.dataset.poster;
    if (!v.getAttribute('src')) v.src = v.dataset.src;
    if (load && v.preload !== 'auto') v.preload = 'auto';
  }
  // when the section gets close, put every still in place and start loading the first clips of each row
  function warm() {
    rows.forEach(st => st.track.querySelectorAll('video').forEach((v, i) => fill(v, i < 3)));
  }
  new IntersectionObserver(es => { if (es[0].isIntersecting && !near) { near = true; warm(); } }, { rootMargin: '1400px 0px' }).observe(box);
  let onScreen = true;
  new IntersectionObserver(es => { onScreen = es[0].isIntersecting; }, { rootMargin: '200px 0px' }).observe(box);

  function wrap(st) { while (st.x <= -st.copyW) st.x += st.copyW; while (st.x > 0) st.x -= st.copyW; }
  function bind(st) {
    const row = st.row; let down = false, lastX = 0;
    row.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') st.paused = true; });
    row.addEventListener('pointerleave', e => { if (e.pointerType === 'mouse') st.paused = false; });
    row.addEventListener('pointerdown', e => { st.paused = true; clearTimeout(st.t); down = true; lastX = e.clientX; });
    row.addEventListener('pointermove', e => { if (!down) return; st.x += e.clientX - lastX; lastX = e.clientX; wrap(st); });
    const up = e => { if (!down) return; down = false; if (e.pointerType !== 'mouse') st.t = setTimeout(() => { st.paused = false; }, 1500); };
    row.addEventListener('pointerup', up); row.addEventListener('pointercancel', up);
    row.addEventListener('wheel', e => { if (Math.abs(e.deltaX) > Math.abs(e.deltaY)) { e.preventDefault(); st.x -= e.deltaX; wrap(st); } }, { passive: false });
  }
  function build(i) {
    current = i;
    rows.forEach(st => st.track.querySelectorAll('video').forEach(v => { seen.unobserve(v); v.pause(); v.removeAttribute('src'); v.load && v.load(); }));
    box.innerHTML = '';
    const list = i < 0 ? D.work.flatMap(w => w.clips) : D.work[i].clips;
    const parts = list.length >= 4 ? [list.filter((_, k) => k % 2 === 0), list.filter((_, k) => k % 2)] : [list];
    lastW = box.clientWidth;
    rows = parts.map((p, r) => {
      const row = document.createElement('div'), track = document.createElement('div');
      row.className = 'mrow'; track.className = 'mtrack'; row.appendChild(track); box.appendChild(row);
      track.innerHTML = p.map(card).join('');
      const copyW = track.scrollWidth + GAP, W = row.clientWidth;
      const st = { row, track, copyW, x: 0, dir: r % 2 ? 1 : -1, paused: false, moving: false };
      if (copyW - GAP > W) {
        const copies = Math.ceil(W / copyW) + 2;
        track.innerHTML = Array.from({ length: copies }, () => p.map(card).join('')).join('');
        if (!reduce) { st.moving = true; st.x = st.dir > 0 ? -copyW / 2 : 0; bind(st); } else row.classList.add('scroll');
      } else row.classList.add('static');
      track.querySelectorAll('video').forEach(v => seen.observe(v));
      return st;
    });
    if (near) warm();
  }
  let last = performance.now();
  function step(now) {
    const dt = Math.min(now - last, 50) / 16.7; last = now;
    if (onScreen) rows.forEach(st => {
      if (!st.moving) return;
      if (!st.paused) { st.x += st.dir * SPEED * dt; wrap(st); }
      st.track.style.transform = `translate3d(${st.x.toFixed(2)}px,0,0)`;
    });
    requestAnimationFrame(step);
  }
  tabs.forEach(b => b.addEventListener('click', () => {
    tabs.forEach(t => t.setAttribute('aria-selected', t === b));
    build(+b.dataset.i);
  }));
  let rt; addEventListener('resize', () => { clearTimeout(rt); rt = setTimeout(() => { if (Math.abs(box.clientWidth - lastW) > 40) build(current); }, 250); });
  build(-1);
  if (!reduce) requestAnimationFrame(step);
};

// clips load a screen ahead of time (still frame first, then the video), and only the ones in view play
window.watchVideos = function (root) {
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (!window._mgtsNear) {
    window._mgtsNear = new IntersectionObserver(es => es.forEach(e => {
      if (!e.isIntersecting) return;
      const v = e.target;
      if (v.dataset.poster && !v.poster) v.poster = v.dataset.poster;
      if (v.dataset.src && !v.getAttribute('src')) { v.preload = 'auto'; v.src = v.dataset.src; }
      window._mgtsNear.unobserve(v);
    }), { rootMargin: '900px 600px' });
    window._mgtsSeen = new IntersectionObserver(es => es.forEach(e => {
      const v = e.target;
      if (e.isIntersecting) { if (!v.getAttribute('src') && v.dataset.src) { v.poster = v.dataset.poster || ''; v.src = v.dataset.src; } if (!reduce) v.play().catch(() => {}); }
      else v.pause();
    }), { threshold: .2 });
  }
  (root || document).querySelectorAll('video[data-src]').forEach(v => { window._mgtsNear.observe(v); window._mgtsSeen.observe(v); });
};

// header turns solid once the hero has scrolled away
window.solidHeader = function (cls) {
  const h = document.querySelector('header'), more = document.getElementById('more');
  const f = () => h.classList.toggle(cls || 'solid', more.getBoundingClientRect().top < 70);
  addEventListener('scroll', f, { passive: true }); f();
};
