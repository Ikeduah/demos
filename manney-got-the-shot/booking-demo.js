/* Front row: a working demo of picks 1 and 2 for Manney Got The Shot.
   1) An inquiry gets an instant reply with the package that fits, and a follow-up if the couple goes quiet.
   2) Booking on the site: pick a package, sign, pay the deposit.
   Everything runs in this page only. Nothing is sent, saved or charged. Prices come from her own site. */
window.mountBookingDemo = function () {
  const D = window.MGTS;
  const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const money = n => '$' + n.toLocaleString('en-US');
  const DEPOSIT = .25; // example only: Manney would set her own

  const sec = document.createElement('section');
  sec.className = 's-try'; sec.id = 'try';
  sec.innerHTML = `
  <div class="thead">
    <h2>Try it like a couple would</h2>
    <p>Fill in the form as if you were booking. You get an instant reply, a follow-up if you go quiet, and you can book, sign and pay a deposit in one sitting.</p>
    <p class="demo-note"><span></span>Demo only. Nothing here is sent, saved or charged.</p>
  </div>
  <div class="tgrid">
    <div class="tcard" id="tcard"></div>
    <div class="tphone" aria-label="Chat preview">
      <div class="tp-frame"><div class="tp-screen">
        <div class="tp-top"><i>MG</i><div><b>manneygottheshot</b><span>Usually replies instantly</span></div></div>
        <div class="tp-thread" id="thread" aria-live="polite"><p class="tp-empty">Send the form to see the reply</p></div>
      </div></div>
    </div>
  </div>`;
  document.getElementById('packages').after(sec);

  const card = sec.querySelector('#tcard'), thread = sec.querySelector('#thread');
  const today = new Date(); const iso = d => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
  const nice = v => { const [y, m, d] = v.split('-').map(Number); return new Date(y, m - 1, d).toLocaleDateString('en-US', { weekday: 'long', month: 'long', day: 'numeric' }); };
  const T = { 'Wedding': ['wedding', 'weddings'], 'Proposal': ['proposal', 'proposals'], 'Bridal or baby shower': ['shower', 'showers'], 'Birthday or party': ['celebration', 'parties'], 'Other event': ['event', 'events'] };
  const lc1 = t => t.charAt(0).toLowerCase() + t.slice(1).replace(/\.$/, '');
  const S = { name: '', type: 'Wedding', date: '', venue: '', hours: 4, pkg: 0, bts: false, nowm: false, signed: '', step: 'form' };
  const pkgs = D.packages; // 0 Wedding, 1 Event, 2 Wedding BTS
  const caps = [4, 5, 0];
  const base = i => Number(pkgs[i].price.replace(/\D/g, ''));
  const fit = () => S.type === 'Wedding' ? 0 : 1;
  const total = () => { const b = S.pkg === 2 ? base(2) * S.hours : base(S.pkg); return b + (S.bts && S.pkg !== 2 ? base(2) * S.hours : 0) + (S.nowm ? 500 : 0); };
  const over = () => S.pkg !== 2 && S.hours > caps[S.pkg];

  function msg(text, who = 'them', note) {
    const empty = thread.querySelector('.tp-empty'); if (empty) empty.remove();
    const typing = document.createElement('div'); typing.className = 'tp-msg them typing'; typing.innerHTML = '<i></i><i></i><i></i>';
    if (who === 'them') thread.appendChild(typing);
    thread.scrollTop = thread.scrollHeight;
    return new Promise(r => setTimeout(() => {
      typing.remove();
      const m = document.createElement('div'); m.className = 'tp-msg ' + who;
      m.innerHTML = (note ? `<small>${esc(note)}</small>` : '') + esc(text).replace(/\n/g, '<br>');
      thread.appendChild(m); thread.scrollTop = thread.scrollHeight; r();
    }, who === 'them' ? 900 : 120));
  }

  const views = {
    form: () => `
      <p class="step">Step 1 of 2 · The inquiry</p>
      <h3>Tell me about your event</h3>
      <form id="inq" novalidate>
        <label>First name<input id="f-name" required autocomplete="off" placeholder="Ama"></label>
        <label>Event<select id="f-type">${['Wedding', 'Proposal', 'Bridal or baby shower', 'Birthday or party', 'Other event'].map(t => `<option${t === S.type ? ' selected' : ''}>${t}</option>`).join('')}</select></label>
        <div class="row2">
          <label>Date<input id="f-date" type="date" required min="${iso(today)}"></label>
          <label>Hours of coverage<select id="f-hours">${[2, 3, 4, 5, 6, 7, 8].map(h => `<option${h === S.hours ? ' selected' : ''}>${h}</option>`).join('')}</select></label>
        </div>
        <label>Venue or city<input id="f-venue" required autocomplete="off" placeholder="The Bronx"></label>
        <p class="err" id="f-err" hidden>Add your name, date and venue to send it.</p>
        <button class="btn red" type="submit">Send inquiry</button>
      </form>`,
    after: () => `
      <p class="step">What just happened</p>
      <h3>Replied in seconds, even mid-wedding</h3>
      <ul class="ticks">
        <li>The reply named the package that fits ${esc(T[S.type][1])} and its starting price.</li>
        <li>It asked one question Manney needs before the day.</li>
        <li>Manney sees the whole chat and can step in any time.</li>
      </ul>
      <div class="acts">
        <button class="btn red" id="go-book">Book this package</button>
        <button class="btn ghost" id="go-quiet">Skip ahead 2 days</button>
      </div>
      <p class="hint">Skip ahead shows the follow-up a couple gets if they go quiet.</p>`,
    pick: () => `
      <p class="step">Step 2 of 2 · Booking, 1 of 3</p>
      <h3>Pick your package</h3>
      <div class="opts" role="radiogroup">${pkgs.map((p, i) => `<label class="opt${S.pkg === i ? ' on' : ''}"><input type="radio" name="pk" id="pk-${i}" value="${i}"${S.pkg === i ? ' checked' : ''}><span><b>${p.name}</b><em>${esc(p.line)}</em></span><strong>${p.price}<small>${p.unit === 'flat' ? '' : ' / hr'}</small></strong></label>`).join('')}</div>
      <label class="tog"><input type="checkbox" id="f-bts"${S.bts ? ' checked' : ''}${S.pkg === 2 ? ' disabled' : ''}><span>Add raw behind-the-scenes footage<small>${pkgs[2].price} per hour for your ${S.hours} hours</small></span></label>
      <label class="tog"><input type="checkbox" id="f-nowm"${S.nowm ? ' checked' : ''}><span>Final Reels without the watermark<small>+$500</small></span></label>
      ${over() ? `<p class="warn">Your ${S.hours} hours is more than the ${caps[S.pkg]} in this package. Manney adds the extra time to your final quote.</p>` : ''}
      <div class="sum"><span>From</span><b>${money(total())}</b><span>Deposit today <b>${money(Math.round(total() * DEPOSIT))}</b></span></div>
      <p class="hint">The 25% deposit is an example. Manney sets her own.</p>
      <div class="acts"><button class="btn red" id="to-sign">Continue to contract</button><button class="btn ghost" id="back-after">Back</button></div>`,
    sign: () => `
      <p class="step">Step 2 of 2 · Booking, 2 of 3</p>
      <h3>Review and sign</h3>
      <div class="terms">
        <p><b>${esc(pkgs[S.pkg].name)}</b> for ${esc(S.name)}, ${esc(nice(S.date))}, ${esc(S.venue)}.</p>
        <ul>
          <li>Real-time Reels and TikToks during the event. Curated content within 24 to 72 hours.</li>
          <li>MGTS works alongside your photographer and videographer.</li>
          <li>Content carries the MGTS watermark${S.nowm ? ', except your final Reels (+$500 added)' : ''}.</li>
          <li>Travel fees may apply for events outside the area.</li>
        </ul>
        <p class="hint">Sample terms from her site. Her real contract would come from her or her lawyer.</p>
      </div>
      <label>Type your full name to sign<input id="f-sign" autocomplete="off" placeholder="Full name"></label>
      <p class="err" id="s-err" hidden>Type your name to sign.</p>
      <p class="hint">Demo signature. It isn't saved or legally binding.</p>
      <div class="acts"><button class="btn red" id="to-pay">Sign and continue</button><button class="btn ghost" id="back-pick">Back</button></div>`,
    pay: () => `
      <p class="step">Step 2 of 2 · Booking, 3 of 3</p>
      <h3>Pay your deposit</h3>
      <div class="sum"><span>Deposit today</span><b>${money(Math.round(total() * DEPOSIT))}</b><span>Balance <b>${money(total() - Math.round(total() * DEPOSIT))}</b>, due before the event</span></div>
      <div class="pays">${['Card', 'Apple Pay', 'Cash App', 'Zelle'].map(p => `<button class="pay" data-p="${p}">${p}</button>`).join('')}</div>
      <p class="hint" id="pay-note">On the real site each of these opens a secure checkout, for example Stripe. This demo takes no payment and has no card form.</p>
      <div class="acts"><button class="btn red" id="do-pay">Pay deposit (demo)</button><button class="btn ghost" id="back-sign">Back</button></div>`,
    done: () => `
      <p class="step">Booked</p>
      <h3>${esc(nice(S.date))} is yours</h3>
      <dl class="rcpt">
        <div><dt>Package</dt><dd>${esc(pkgs[S.pkg].name)}${S.bts && S.pkg !== 2 ? ' + BTS footage' : ''}${S.nowm ? ' + no watermark' : ''}</dd></div>
        <div><dt>Signed by</dt><dd>${esc(S.signed)}</dd></div>
        <div><dt>Deposit paid</dt><dd>${money(Math.round(total() * DEPOSIT))} (demo)</dd></div>
        <div><dt>Balance</dt><dd>${money(total() - Math.round(total() * DEPOSIT))}${over() ? ' plus extra hours' : ''}</dd></div>
      </dl>
      <p>No back-and-forth, no chasing. Manney gets the signed contract and the deposit, and the date comes off her calendar.</p>
      <div class="acts"><button class="btn ghost" id="restart">Start over</button></div>`
  };

  function render(step) {
    S.step = step; card.innerHTML = views[step]();
    card.classList.remove('in'); void card.offsetWidth; card.classList.add('in');
    bind();
  }
  const $ = id => card.querySelector('#' + id);
  function bind() {
    const f = $('inq');
    if (f) f.addEventListener('submit', async e => {
      e.preventDefault();
      S.name = $('f-name').value.trim(); S.type = $('f-type').value; S.date = $('f-date').value; S.venue = $('f-venue').value.trim(); S.hours = +$('f-hours').value;
      if (!S.name || !S.date || !S.venue) { $('f-err').hidden = false; return; }
      S.pkg = fit(); render('after');
      if (innerWidth < 900) sec.querySelector('.tphone').scrollIntoView({ behavior: 'smooth', block: 'center' });
      const p = pkgs[S.pkg];
      await msg(`${S.type} · ${nice(S.date)} · ${S.venue} · ${S.hours} hours`, 'me', 'Inquiry form');
      await msg(`Hi ${S.name}, thank you for reaching out about your ${T[S.type][0]}!\n\nThe ${p.name} package fits best: ${lc1(p.line)}. It starts at ${p.price}.${over() ? ` You asked for ${S.hours} hours, so Manney will add the extra time to your quote.` : ''}`, 'them', 'Instant reply');
      await msg(`Quick question so Manney can plan: will your venue be indoors, outdoors, or both? When you're ready, you can book and save your date right here.`);
    });
    const on = (id, fn) => { const el = $(id); if (el) el.addEventListener('click', fn); };
    on('go-quiet', async () => {
      $('go-quiet').disabled = true;
      await msg(`Hi ${S.name}, just checking in about ${nice(S.date)}. Dates book 2 to 6 months out in wedding season, so I didn't want you to miss yours. Want to lock it in, or have a quick call with Manney first?`, 'them', '2 days later · Follow-up');
    });
    on('go-book', () => render('pick'));
    card.querySelectorAll('input[name=pk]').forEach(r => r.addEventListener('change', () => { S.pkg = +r.value; if (S.pkg === 2) S.bts = false; render('pick'); }));
    const bts = $('f-bts'); if (bts) bts.addEventListener('change', () => { S.bts = bts.checked; render('pick'); });
    const wm = $('f-nowm'); if (wm) wm.addEventListener('change', () => { S.nowm = wm.checked; render('pick'); });
    on('back-after', () => render('after'));
    on('to-sign', () => render('sign'));
    on('back-pick', () => render('pick'));
    on('to-pay', () => { const v = $('f-sign').value.trim(); if (!v) { $('s-err').hidden = false; return; } S.signed = v; render('pay'); });
    on('back-sign', () => render('sign'));
    card.querySelectorAll('.pay').forEach(b => b.addEventListener('click', () => { card.querySelectorAll('.pay').forEach(x => x.classList.toggle('on', x === b)); }));
    on('do-pay', async () => {
      render('done');
      if (innerWidth < 900) sec.querySelector('.tphone').scrollIntoView({ behavior: 'smooth', block: 'center' });
      await msg(`You're booked, ${S.name}! Your deposit came through and your contract is signed. Manney will send a few prep questions about your ${T[S.type][0]} soon.`, 'them', 'Booking confirmed');
    });
    on('restart', () => { thread.innerHTML = '<p class="tp-empty">Send the form to see the reply</p>'; Object.assign(S, { name: '', type: 'Wedding', date: '', venue: '', hours: 4, pkg: 0, bts: false, nowm: false, signed: '' }); render('form'); });
  }
  // keep the demo's place if the page reloads while open (only in the Claude viewer)
  const hot = window.claude && window.claude.hot;
  if (hot) { hot.snapshot(() => ({ S })); }
  const boot = d => { if (d && d.S && d.S.step && d.S.step !== 'form') { Object.assign(S, d.S); render(S.step); } else render('form'); };
  if (hot && hot.ready) hot.ready(boot); else boot(hot && hot.data);

  // every booking link on this demo page opens the demo; package buttons preselect their package
  document.querySelectorAll(`a[href="${D.book}"]`).forEach(a => a.setAttribute('href', '#try'));
  document.querySelectorAll('.prow').forEach((row, i) => {
    const b = row.querySelector('.btn'); if (!b) return;
    b.addEventListener('click', e => {
      if (S.step === 'form' || S.step === 'after') return; // let them start with the inquiry
      S.pkg = i; if (i === 2) S.bts = false; render('pick');
    });
  });
};
