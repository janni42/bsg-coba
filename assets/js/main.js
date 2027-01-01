const navToggle = document.querySelector('.nav-toggle');
const siteNav = document.querySelector('.site-nav');
if (navToggle && siteNav) {
  navToggle.addEventListener('click', () => {
    const open = siteNav.classList.toggle('open');
    navToggle.setAttribute('aria-expanded', String(open));
  });
}
document.querySelectorAll('#year').forEach(el => el.textContent = new Date().getFullYear());
const form = document.querySelector('#training-form');
if (form) {
  const date = document.querySelector('#training-date');
  const name = document.querySelector('#name');
  const note = document.querySelector('#form-note');
  const button = form.querySelector('button[type="submit"]');
  const buttonLabel = button.textContent;

  // Format local calendar dates without shifting them to UTC.
  function localDate(d) {
    return [d.getFullYear(), String(d.getMonth() + 1).padStart(2, '0'), String(d.getDate()).padStart(2, '0')].join('-');
  }
  function setDefaultDate() {
    const today = new Date();
    date.min = localDate(today);
    const monday = new Date(today);
    monday.setDate(today.getDate() + (8 - today.getDay()) % 7);
    date.value = localDate(monday);
    date.setCustomValidity('');
  }
  function validateDate() {
    const isMonday = date.value && new Date(date.value + 'T12:00:00').getDay() === 1;
    date.setCustomValidity(date.value && !isMonday ? 'Bitte wähle einen Montag aus.' : '');
  }
  function validateName() {
    name.setCustomValidity(name.value && !name.value.trim() ? 'Bitte gib deinen Namen ein.' : '');
  }
  function status(message, type = '') {
    note.textContent = message;
    note.classList.remove('success', 'error');
    if (type) note.classList.add(type);
  }
  setDefaultDate();
  date.addEventListener('input', validateDate);
  name.addEventListener('input', validateName);

  // Let the browser submit the form normally. Form.taxi's response page
  // confirms actual acceptance; no cross-origin JSON response is needed.
  form.addEventListener('submit', event => {
    if (button.disabled) {
      event.preventDefault();
      return;
    }
    validateDate();
    validateName();
    if (!form.reportValidity()) {
      event.preventDefault();
      return;
    }
    name.value = name.value.trim();
    button.disabled = true;
    button.textContent = 'Wird gesendet …';
    form.setAttribute('aria-busy', 'true');
    status('Deine Anmeldung wird gesendet …');
  });

  // Restore the controls if the visitor returns with the browser's Back button.
  window.addEventListener('pageshow', () => {
    button.disabled = false;
    button.textContent = buttonLabel;
    form.removeAttribute('aria-busy');
    status('');
  });
}
