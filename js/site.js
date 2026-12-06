/* Chaker Center: shared page script.
 * The clinic's numbers (country code + number, digits only). If either is emptied,
 * its buttons fall back to the Contact page and the booking card says nothing was sent.
 */
const CLINIC = {
  whatsapp: '201005183943', // +20 100 518 3943 (0100 518 3943), the booking WhatsApp
  phone: '20222407943'      // 02 2240 7943, Heliopolis: the number every "Call" button dials
};

(() => {
  /* WhatsApp links: [data-wa] carries the opening message */
  const waUrl = (text) => `https://wa.me/${CLINIC.whatsapp}?text=${encodeURIComponent(text)}`;
  if (CLINIC.whatsapp) {
    document.querySelectorAll('a[data-wa]').forEach((a) => {
      a.href = waUrl(a.dataset.wa);
      a.target = '_blank';
      a.rel = 'noopener';
    });
  }

  /* Call links: [data-tel] */
  if (CLINIC.phone) {
    document.querySelectorAll('a[data-tel]').forEach((a) => { a.href = `tel:+${CLINIC.phone}`; });
  }

  /* Booking card: composes a WhatsApp message, never claims a booking */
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
      if (!CLINIC.whatsapp) {
        help.textContent = form.dataset.msgUnset;
        return;
      }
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

  /* Services: each treatment opens in a sheet. The address follows it (services.html#biofibre),
   * so a link from another page opens the right one and the phone's back button closes it. */
  const sheets = [...document.querySelectorAll('dialog.sheet')];
  if (sheets.length && typeof HTMLDialogElement === 'function') {
    const done = new WeakSet();
    const byId = (id) => sheets.find((d) => d.id === id);
    const current = () => sheets.find((d) => d.open);
    /* After a sheet closes: focus its card, and step back past the sheet's history entry */
    const settle = (d) => {
      if (done.has(d)) return;
      done.add(d);
      const card = document.querySelector(`[data-sheet="${d.id}"]`);
      if (card) card.focus({ preventScroll: true });
      if (history.state && history.state.sheet) history.back();
    };
    const hide = (d) => { if (d.open) { d.close(); settle(d); } };
    const show = (id, how) => {
      const d = byId(id);
      const cur = current();
      if (!d || cur === d) return;
      if (cur) { done.add(cur); cur.close(); }
      done.delete(d);
      d.showModal();
      d.querySelector('.sheet__body').scrollTop = 0;
      if (how === 'push') history.pushState({ sheet: id }, '', `#${id}`);
      else if (how === 'replace') history.replaceState({ sheet: id }, '', `#${id}`);
    };
    sheets.forEach((d) => {
      d.addEventListener('cancel', (e) => { e.preventDefault(); hide(d); });
      d.addEventListener('close', () => settle(d));
      d.addEventListener('click', (e) => {
        if (e.target === d) { hide(d); return; }
        if (e.target.closest('[data-close]')) { hide(d); return; }
        const go = e.target.closest('[data-go]');
        if (go) show(go.dataset.go, 'replace');
      });
    });
    document.querySelectorAll('a[data-sheet]').forEach((a) => a.addEventListener('click', (e) => {
      e.preventDefault();
      show(a.dataset.sheet, 'push');
    }));
    const fromHash = () => {
      let id;
      try { id = decodeURIComponent(location.hash.slice(1)); } catch { return false; } /* a malformed #... is ignored */
      if (!byId(id)) return false;
      history.replaceState(null, '', location.pathname + location.search);
      show(id, 'push');
      return true;
    };
    window.addEventListener('popstate', () => {
      const want = history.state && history.state.sheet;
      const cur = current();
      if (want) show(want, 'none');
      else if (!fromHash() && cur) hide(cur);
    });
    fromHash();
  }

  /* Close the phone menu after a link inside it is chosen */
  document.querySelectorAll('details.menu').forEach((menu) => {
    menu.addEventListener('click', (e) => { if (e.target.closest('a')) menu.open = false; });
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && menu.open) { menu.open = false; menu.querySelector('summary').focus(); } });
  });

  /* One reveal: sections settle in once as they arrive */
  const items = document.querySelectorAll('[data-reveal]');
  if (!('IntersectionObserver' in window)) { items.forEach((el) => el.classList.add('is-in')); return; }
  const io = new IntersectionObserver((entries) => entries.forEach((en) => {
    if (en.isIntersecting) { en.target.classList.add('is-in'); io.unobserve(en.target); }
  }), { rootMargin: '0px 0px -8% 0px' });
  items.forEach((el) => io.observe(el));
})();
