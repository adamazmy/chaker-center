/* Chaker Center: shared page script.
 * Fill in the clinic's numbers below (country code + number, digits only, e.g. "201001234567").
 * Until they are set, every WhatsApp and Call button opens the Contact page instead,
 * and the booking card says plainly that nothing was sent.
 */
const CLINIC = {
  whatsapp: '',
  phone: ''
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
