(() => {
  const root = document.body;
  const themeButtons = document.querySelectorAll('[data-theme-toggle]');
  const menuButton = document.querySelector('[data-menu-toggle]');
  const navigation = document.querySelector('[data-navigation]');

  let lightTheme = false;
  try {
    lightTheme = localStorage.getItem('sudheer-theme') === 'light';
  } catch {
    // Theme still works for this page when browser storage is unavailable.
  }

  const applyTheme = (light) => {
    lightTheme = light;
    root.classList.toggle('theme-light', light);
    themeButtons.forEach((button) => {
      const label = light ? 'Switch to dark theme' : 'Switch to light theme';
      button.setAttribute('aria-pressed', String(light));
      button.setAttribute('aria-label', label);
      const srLabel = button.querySelector('.lamp-sr-label');
      if (srLabel) srLabel.textContent = label;
    });
    try {
      localStorage.setItem('sudheer-theme', light ? 'light' : 'dark');
    } catch {
      // A storage error must not stop the theme toggle.
    }
  };

  applyTheme(lightTheme);
  themeButtons.forEach((button) => {
    button.addEventListener('click', () => {
      button.classList.remove('is-pulled');
      // Restart the short cord movement so every pull is visible.
      void button.offsetWidth;
      button.classList.add('is-pulled');
      applyTheme(!lightTheme);
      window.setTimeout(() => button.classList.remove('is-pulled'), 320);
    });
  });

  if (menuButton && navigation) {
    const closeMenu = () => {
      navigation.classList.remove('is-open');
      menuButton.setAttribute('aria-expanded', 'false');
      menuButton.setAttribute('aria-label', 'Open navigation');
    };
    menuButton.addEventListener('click', () => {
      const isOpen = menuButton.getAttribute('aria-expanded') === 'true';
      menuButton.setAttribute('aria-expanded', String(!isOpen));
      menuButton.setAttribute('aria-label', isOpen ? 'Open navigation' : 'Close navigation');
      navigation.classList.toggle('is-open', !isOpen);
    });
    navigation.querySelectorAll('a').forEach((link) => link.addEventListener('click', closeMenu));
    document.addEventListener('keydown', (event) => {
      if (event.key === 'Escape') closeMenu();
    });
    window.addEventListener('resize', () => {
      if (window.innerWidth > 700) closeMenu();
    });
  }

  const mainImage = document.getElementById('mainImage');
  if (mainImage) {
    const caption = document.getElementById('mainImageCaption');
    document.querySelectorAll('[data-gallery-image]').forEach((button) => {
      button.addEventListener('click', () => {
        mainImage.src = button.dataset.src;
        mainImage.alt = button.dataset.alt || 'Project image';
        if (caption) caption.textContent = button.dataset.caption || button.dataset.alt || '';
        document.querySelectorAll('[data-gallery-image]').forEach((item) => {
          const selected = item === button;
          item.classList.toggle('is-active', selected);
          item.setAttribute('aria-pressed', String(selected));
        });
      });
    });
  }
})();
