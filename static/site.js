const toggle = document.querySelector('.menu-toggle');
const nav = document.querySelector('.nav');
toggle?.addEventListener('click', () => {
  const open = nav.classList.toggle('open');
  toggle.setAttribute('aria-expanded', String(open));
});
nav?.querySelectorAll('a').forEach(link => link.addEventListener('click', () => {
  nav.classList.remove('open');
  toggle?.setAttribute('aria-expanded', 'false');
}));

const eventChoices = Array.from(document.querySelectorAll('.event-type'));
const contactForm = document.querySelector('.contact form');
if (contactForm && eventChoices.length) {
  const validateEventType = () => {
    const hasSelection = eventChoices.some(choice => choice.checked);
    eventChoices[0].setCustomValidity(hasSelection ? '' : 'Selecciona al menos un tipo de evento.');
    return hasSelection;
  };
  eventChoices.forEach(choice => choice.addEventListener('change', validateEventType));
  contactForm.addEventListener('submit', event => {
    if (!validateEventType()) {
      event.preventDefault();
      eventChoices[0].reportValidity();
    }
  });
}
