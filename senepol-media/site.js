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
  const endpoint = 'https://cksuaxijtroccbknvimp.supabase.co/functions/v1/submit-enquiry';
  const publishableKey = 'sb_publishable_bM0qk32xZVWCB6qsCcQ9yw_HIFHhAxS';
  const submit = form.querySelector('[type="submit"]');
  const errorBox = document.createElement('div');
  errorBox.className = 'form-success';
  errorBox.setAttribute('role', 'alert');
  errorBox.tabIndex = -1;
  form.append(errorBox);
  const trap = document.createElement('input');
  trap.type = 'text'; trap.name = 'website'; trap.tabIndex = -1;
  trap.autocomplete = 'off'; trap.setAttribute('aria-hidden', 'true');
  trap.style.cssText = 'position:absolute;left:-10000px;width:1px;height:1px;opacity:0';
  form.append(trap);
  let pending = false, lastPayload = '', submissionId;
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
    errorBox.classList.remove('show');
    if (unfit) unfit.classList.remove('show');
  };
  const unfitText = {
    budget: 'Right now we work with businesses that can spend at least â‚¹50,000 a month on ads. Below that, it is hard to get enough enquiries to see what works. We would be happy to talk when your budget grows.',
    type: 'Right now we only work with tour & travel companies, real estate businesses and clinics (dental, physiotherapy and hair).'
  };
  form.addEventListener('input', hideMessages);
  form.addEventListener('change', hideMessages);
  form.addEventListener('submit', async event => {
    event.preventDefault();
    if (pending) return;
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
      if (field.name === 'website' || !field.value.trim()) continue;
      const label = form.querySelector(`label[for="${field.id}"]`).textContent.replace(' *', '').trim();
      const value = field.tagName === 'SELECT' ? field.selectedOptions[0].textContent : field.value.trim();
      lines.push(`${label}: ${value}`);
    }
    document.querySelector('#form-wa').href = 'https://wa.me/917073059882?text=' + encodeURIComponent(lines.join('\n'));
    const fields = Object.fromEntries(new FormData(form));
    const pick = keys => Object.fromEntries(keys.filter(k => fields[k] !== undefined).map(k => [k, fields[k]]));
    const payload = {
      ...pick(['name', 'phone', 'company', 'message', 'website']),
      page: location.pathname.replace(/\/$/, '') || '/',
      details: pick(['biz_type', 'ad_budget', 'leads_day', 'decision', 'production_type', 'timeline', 'prod_budget']),
      attribution: pick(['utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'gclid', 'fbclid'])
    };
    const fingerprint = JSON.stringify(payload);
    if (fingerprint !== lastPayload) { submissionId = crypto.randomUUID(); lastPayload = fingerprint; }
    payload.id = submissionId;
    pending = true; submit.disabled = true; submit.textContent = 'Sending…';
    form.setAttribute('aria-busy', 'true'); hideMessages();
    const controller = new AbortController();
    const timeout = setTimeout(() => controller.abort(), 20000);
    try {
      const response = await fetch(endpoint, {
        method: 'POST', headers: { 'Content-Type': 'application/json', apikey: publishableKey },
        body: JSON.stringify(payload), signal: controller.signal
      });
      const result = await response.json();
      if (!response.ok || !result.success || result.id !== submissionId) {
        throw new Error(response.status === 429 ? 'Too many enquiries. Please wait ten minutes or message us on WhatsApp.' : 'We could not confirm your enquiry. Please try again or message us on WhatsApp.');
      }
      confirmation.classList.add('show');
      confirmation.focus({ preventScroll: true });
      confirmation.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
      (window.dataLayer ||= []).push({ event: 'enquiry_submitted', form_id: form.dataset.context });
    } catch (error) {
      const message = document.createElement('p');
      message.textContent = error.name === 'AbortError' ? 'The request timed out. Please retry; the same enquiry will not be saved twice.' : (error instanceof TypeError ? 'Connection interrupted. Please try again or message us on WhatsApp.' : error.message);
      const fallback = document.querySelector('#form-wa').cloneNode(true);
      fallback.removeAttribute('id'); fallback.textContent = 'Message us on WhatsApp';
      errorBox.replaceChildren(message, fallback); errorBox.classList.add('show'); errorBox.focus();
    } finally {
      clearTimeout(timeout); pending = false; submit.disabled = false; submit.textContent = 'Submit';
      form.removeAttribute('aria-busy');
    }
  });
})();
