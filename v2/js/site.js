/* Chaker Center v2: shared page script.
 * Fill these in when the clinic's details are ready:
 *   whatsapp: country code + number, digits only, e.g. "201001234567"
 *   phone:    country code + number, digits only
 *   mapQuery: the clinic's address or its Google Maps place name, e.g. "Chaker Center, Street, City, Egypt"
 * Until they are set, WhatsApp and Call buttons open the Contact page, the form says nothing was sent,
 * and the map frame says the address is still to come.
 */
const CLINIC = {
  whatsapp: '',
  phone: '',
  mapQuery: ''
};

(() => {
  const waUrl = (text) => `https://wa.me/${CLINIC.whatsapp}?text=${encodeURIComponent(text)}`;
  if (CLINIC.whatsapp) {
    document.querySelectorAll('a[data-wa]').forEach((a) => { a.href = waUrl(a.dataset.wa); a.target = '_blank'; a.rel = 'noopener'; });
  }
  if (CLINIC.phone) {
    document.querySelectorAll('a[data-tel]').forEach((a) => { a.href = `tel:+${CLINIC.phone}`; });
  }

  /* Map: embedded once the address is known */
  const frame = document.querySelector('[data-map]');
  if (frame && CLINIC.mapQuery) {
    const iframe = document.createElement('iframe');
    iframe.src = `https://www.google.com/maps?q=${encodeURIComponent(CLINIC.mapQuery)}&output=embed`;
    iframe.title = frame.dataset.mapTitle || 'Map';
    iframe.loading = 'lazy';
    iframe.referrerPolicy = 'no-referrer-when-downgrade';
    frame.replaceChildren(iframe);
    const dir = document.querySelector('[data-directions]');
    if (dir) { dir.href = `https://www.google.com/maps/search/?api=1&query=${encodeURIComponent(CLINIC.mapQuery)}`; dir.target = '_blank'; dir.rel = 'noopener'; }
  }

  /* The treatment shelf: narrow the rows as you type */
  document.querySelectorAll('[data-finder]').forEach((finder) => {
    const input = finder.querySelector('input');
    const count = finder.querySelector('[aria-live]');
    const list = document.getElementById(finder.dataset.finder);
    const rows = [...list.querySelectorAll('li[data-keys]')];
    const empty = list.querySelector('[data-empty]');
    const total = rows.length;
    const apply = () => {
      const q = input.value.trim().toLowerCase();
      let shown = 0;
      rows.forEach((r) => {
        const hit = !q || (r.dataset.keys + ' ' + r.textContent).toLowerCase().includes(q);
        r.hidden = !hit;
        if (hit) shown += 1;
      });
      if (empty) empty.hidden = shown !== 0;
      count.textContent = q && shown ? (finder.dataset.count || '{shown} of {total}').replace('{shown}', shown).replace('{total}', total) : '';
    };
    input.addEventListener('input', apply);
  });

  /* Booking form: writes the WhatsApp message, never claims a booking */
  document.querySelectorAll('form[data-book]').forEach((form) => {
    const help = form.querySelector('[aria-live]');
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      help.classList.remove('is-error');
      const required = [...form.querySelectorAll('[required]')];
      required.forEach((f) => f.removeAttribute('aria-invalid'));
      const bad = required.find((f) => !f.checkValidity());
      if (bad) {
        bad.setAttribute('aria-invalid', 'true');
        bad.setAttribute('aria-describedby', help.id);
        help.textContent = form.dataset.msgInvalid;
        help.classList.add('is-error');
        bad.focus();
        return;
      }
      if (!CLINIC.whatsapp) { help.textContent = form.dataset.msgUnset; return; }
      const lines = [form.dataset.msgIntro];
      form.querySelectorAll('.field').forEach((field) => {
        const input = field.querySelector('input, select, textarea');
        const value = input && input.value.trim();
        if (value) lines.push(`${field.querySelector('label').textContent.trim()}: ${input.selectedOptions ? input.selectedOptions[0].textContent.trim() : value}`);
      });
      window.open(waUrl(lines.join('\n')), '_blank', 'noopener');
      help.textContent = form.dataset.msgOpened;
    });
  });

  /* Booking bar: steps aside wherever the page already shows its own booking buttons */
  const bar = document.querySelector('.bookbar');
  const zones = document.querySelectorAll('[data-hide-bar]');
  if (bar && zones.length && 'IntersectionObserver' in window) {
    const seen = new Set();
    const io = new IntersectionObserver((entries) => {
      entries.forEach((en) => (en.isIntersecting ? seen.add(en.target) : seen.delete(en.target)));
      bar.classList.toggle('is-away', seen.size > 0);
    }, { threshold: 0.15 });
    zones.forEach((z) => io.observe(z));
  }

  /* Phone menu: close after a choice or on Escape */
  document.querySelectorAll('details.menu').forEach((menu) => {
    menu.addEventListener('click', (e) => { if (e.target.closest('a')) menu.open = false; });
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && menu.open) { menu.open = false; menu.querySelector('summary').focus(); } });
  });
})();
