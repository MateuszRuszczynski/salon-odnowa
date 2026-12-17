/* =============================================
   ODNOWA – main.js
   Nawigacja, hamburger menu, formularz kontaktowy
   ============================================= */

/* ── Hamburger menu ── */
const burger = document.querySelector('.nav__burger');
const navLinks = document.querySelector('.nav__links');

if (burger && navLinks) {
  burger.addEventListener('click', () => {
    const isOpen = navLinks.classList.toggle('is-open');
    burger.setAttribute('aria-expanded', isOpen);
  });

  // Zamknij menu po kliknięciu w link
  navLinks.querySelectorAll('a').forEach(link => {
    link.addEventListener('click', () => {
      navLinks.classList.remove('is-open');
      burger.setAttribute('aria-expanded', 'false');
    });
  });
}

/* ── Aktywny link w nawigacji przy scroll ── */
const sections = document.querySelectorAll('section[id]');
const navItems = document.querySelectorAll('.nav__links a[href^="#"]');

function updateActiveNav() {
  let current = '';
  sections.forEach(section => {
    const sectionTop = section.offsetTop - 80;
    if (window.scrollY >= sectionTop) {
      current = section.getAttribute('id');
    }
  });

  navItems.forEach(link => {
    link.classList.remove('is-active');
    if (link.getAttribute('href') === `#${current}`) {
      link.classList.add('is-active');
    }
  });
}

window.addEventListener('scroll', updateActiveNav, { passive: true });

/* ── Formularz kontaktowy ── */
const contactForm = document.getElementById('contact-form');
const formStatus = document.getElementById('form-status');

if (contactForm && formStatus) {
  contactForm.addEventListener('submit', async (e) => {
    e.preventDefault();

    const submitBtn = contactForm.querySelector('[type="submit"]');
    submitBtn.disabled = true;
    submitBtn.textContent = 'Wysyłanie…';
    formStatus.textContent = '';
    formStatus.className = 'form-status';

    const payload = {
      name:    contactForm.name.value.trim(),
      phone:   contactForm.phone.value.trim(),
      email:   contactForm.email.value.trim(),
      message: contactForm.message.value.trim(),
    };

    try {
      const response = await fetch('/api/contact', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload),
      });

      if (response.ok) {
        formStatus.textContent = 'Wiadomość wysłana! Odezwę się najszybciej jak mogę.';
        formStatus.classList.add('form-status--success');
        contactForm.reset();
      } else {
        throw new Error('server_error');
      }
    } catch {
      formStatus.textContent = 'Coś poszło nie tak. Spróbuj ponownie lub zadzwoń pod 789 324 044.';
      formStatus.classList.add('form-status--error');
    } finally {
      submitBtn.disabled = false;
      submitBtn.textContent = 'Wyślij wiadomość';
    }
  });
}
