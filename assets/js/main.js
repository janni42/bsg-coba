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
  form.addEventListener('submit', event => {
    event.preventDefault();
    const note = document.querySelector('#form-note');
    note.textContent = 'Das Formular ist noch nicht versandbereit. Vor dem Livegang muss ein Formulardienst angeschlossen werden.';
  });
}
