(() => {
  const toggle = document.querySelector('.nav-toggle');
  const nav = document.querySelector('.site-nav');
  const menu = document.querySelector('.service-menu');
  const closeMenu = (restoreFocus = false) => {
    toggle.setAttribute('aria-expanded', 'false');
    toggle.setAttribute('aria-label', 'Open menu');
    nav.classList.remove('is-open');
    if (menu) menu.open = false;
    if (restoreFocus) toggle.focus();
  };
  toggle.addEventListener('click', () => {
    const open = toggle.getAttribute('aria-expanded') !== 'true';
    toggle.setAttribute('aria-expanded', String(open));
    toggle.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    nav.classList.toggle('is-open', open);
  });
  nav.addEventListener('click', event => {
    if (event.target.closest('a')) closeMenu();
  });
  document.addEventListener('keydown', event => {
    if (event.key === 'Escape' && toggle.getAttribute('aria-expanded') === 'true') closeMenu(true);
  });
  document.addEventListener('click', event => {
    if (!event.target.closest('.site-header')) closeMenu();
  });
  document.addEventListener('focusin', event => {
    if (!event.target.closest('.site-header')) closeMenu();
  });
  matchMedia('(min-width: 901px)').addEventListener('change', () => closeMenu());

  const form = document.querySelector('#contact-form');
  if (!form) return;
  const confirmation = document.querySelector('#form-confirm');
  const phone = form.querySelector('[name="phone"]');
  phone.addEventListener('input', () => phone.setCustomValidity(''));
  let started = false;
  form.addEventListener('focusin', () => {
    if (!started) {
      started = true;
      (window.dataLayer ||= []).push({ event: 'form_start', form_id: form.dataset.context });
    }
  });
  const unfit = document.querySelector('#form-unfit');
  const hideMessages = () => {
    confirmation.classList.remove('show');
    if (unfit) unfit.classList.remove('show');
  };
  const unfitText = {
    budget: 'Right now we work with businesses that can spend at least ₹50,000 a month on ads. Below that, it is hard to get enough enquiries to see what works. We would be happy to talk when your budget grows.',
    type: 'Right now we only work with tour & travel companies, real estate businesses and clinics (dental, physiotherapy and hair).'
  };
  form.addEventListener('input', hideMessages);
  form.addEventListener('change', hideMessages);
  form.addEventListener('submit', event => {
    event.preventDefault();
    const digits = phone.value.replace(/\D/g, '');
    phone.setCustomValidity(digits.length >= 10 && digits.length <= 15 ? '' : 'Please enter a valid mobile number, including the country code if needed.');
    if (!form.reportValidity()) return;
    for (const field of form.querySelectorAll('[required]')) {
      if (!field.value.trim()) {
        field.setCustomValidity('Please fill in this field.');
        field.reportValidity();
        field.addEventListener('input', () => field.setCustomValidity(''), { once: true });
        return;
      }
    }
    const unfitOption = [...form.querySelectorAll('select')].map(s => s.selectedOptions[0]).find(o => o && o.dataset.unfit);
    if (unfitOption && unfit) {
      confirmation.classList.remove('show');
      unfit.querySelector('p').textContent = unfitText[unfitOption.dataset.unfit];
      unfit.classList.add('show');
      unfit.focus({ preventScroll: true });
      unfit.scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'nearest' });
      (window.dataLayer ||= []).push({ event: 'enquiry_not_fit', form_id: form.dataset.context, reason: unfitOption.dataset.unfit });
      return;
    }
    if (unfit) unfit.classList.remove('show');
    const lines = [`Hi Creative Kaka, I'd like to discuss ${form.dataset.context}.`, ''];
    for (const field of form.querySelectorAll('input:not([type=hidden]), select, textarea')) {
      if (!field.value.trim()) continue;
      const label = form.querySelector(`label[for="${field.id}"]`).textContent.replace(' *', '').trim();
      const value = field.tagName === 'SELECT' ? field.selectedOptions[0].textContent : field.value.trim();
      lines.push(`${label}: ${value}`);
    }
    document.querySelector('#form-wa').href = 'https://wa.me/917073059882?text=' + encodeURIComponent(lines.join('\n'));
    confirmation.classList.add('show');
    confirmation.focus({ preventScroll: true });
    confirmation.scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'nearest' });
    (window.dataLayer ||= []).push({ event: 'enquiry_prepared', form_id: form.dataset.context });
  });
})();
