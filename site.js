/* Shared navigation, theme and automatic App Store review localization. */
(function () {
  var root = document.documentElement;
  var themeButton = document.getElementById('themeToggle');
  if (themeButton) {
    themeButton.addEventListener('click', function () {
      var next = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
      root.setAttribute('data-theme', next);
      themeButton.setAttribute('aria-label', next === 'dark' ? (themeButton.getAttribute('data-label-light') || 'Use light theme') : (themeButton.getAttribute('data-label-dark') || 'Use dark theme'));
      try { localStorage.setItem('ff-web-theme', next); } catch (e) {}
    });
  }

  var menuButton = document.getElementById('menuToggle');
  var mobileNav = document.getElementById('mobileNav');
  if (menuButton && mobileNav) {
    function setMenu(open) {
      menuButton.setAttribute('aria-expanded', String(open));
      menuButton.setAttribute('aria-label', open ? (menuButton.getAttribute('data-label-close') || 'Close menu') : (menuButton.getAttribute('data-label-open') || 'Open menu'));
      mobileNav.hidden = !open;
      var use = menuButton.querySelector('use');
      if (use) use.setAttribute('href', (open ? '/assets/icons.svg#close' : '/assets/icons.svg#menu'));
    }
    menuButton.addEventListener('click', function () {
      setMenu(menuButton.getAttribute('aria-expanded') !== 'true');
    });
    mobileNav.querySelectorAll('a').forEach(function (link) {
      link.addEventListener('click', function () { setMenu(false); });
    });
    document.addEventListener('keydown', function (event) {
      if (event.key === 'Escape' && menuButton.getAttribute('aria-expanded') === 'true') {
        setMenu(false);
        menuButton.focus();
      }
    });
  }

  var data = window.FF_REVIEWS;
  var cards = document.querySelectorAll('.review[data-review-index]');
  if (!data || !cards.length) return;

  var supported = Object.keys(data.translations);
  var names = {
    en: 'English', da: 'Dansk', nl: 'Nederlands', fi: 'Suomi', fr: 'Français', de: 'Deutsch',
    it: 'Italiano', nb: 'Norsk (bokmål)', pl: 'Polski', pt: 'Português', es: 'Español', sv: 'Svenska'
  };
  var select = document.getElementById('reviewLanguage');
  var status = document.getElementById('reviewLanguageStatus');
  var storageKey = 'ff-review-language';

  function normalize(tag) {
    var code = String(tag || '').toLowerCase().replace('_', '-').split('-')[0];
    if (code === 'no' || code === 'nn') return 'nb';
    return code;
  }
  function automaticLanguage() {
    var preferred = navigator.languages && navigator.languages.length ? navigator.languages : [navigator.language || 'en'];
    for (var i = 0; i < preferred.length; i += 1) {
      var code = normalize(preferred[i]);
      if (supported.indexOf(code) !== -1) return code;
    }
    return 'en';
  }
  function storedLanguage() {
    try {
      var value = localStorage.getItem(storageKey);
      return value === 'auto' || supported.indexOf(value) !== -1 ? value : 'auto';
    } catch (e) { return 'auto'; }
  }

  /* On the Norwegian page (lang="nb") the reviews default to Norwegian and the controls speak Norwegian. */
  var nbPage = normalize(document.documentElement.getAttribute('lang')) === 'nb';
  var text = nbPage
    ? { auto: 'Automatisk', original: 'Vis original', translation: 'Vis oversettelse', originalOf: 'Vis original av anmeldelse ', translationOf: 'Vis oversettelse av anmeldelse ' }
    : { auto: 'Automatic', original: 'View original', translation: 'View translation', originalOf: 'View original review ', translationOf: 'View translation of review ' };
  var auto = nbPage ? 'nb' : automaticLanguage();
  var choice = storedLanguage();
  if (select) {
    var autoOption = select.querySelector('option[value="auto"]');
    if (autoOption) autoOption.textContent = text.auto + ' (' + (nbPage ? names[auto].replace(/ \(.*\)/, '') : names[auto]) + ')';
    select.value = choice;
  }

  function renderReviews() {
    var language = choice === 'auto' ? auto : choice;
    cards.forEach(function (card) {
      var index = Number(card.getAttribute('data-review-index'));
      var original = data.originals[index];
      var translated = data.translations[language] && data.translations[language][index];
      var hasTranslation = Boolean(translated);
      var quote = card.querySelector('blockquote');
      var note = card.querySelector('.translate-note');
      var button = card.querySelector('.review-toggle');
      var showingOriginal = false;

      function renderCard() {
        var useOriginal = showingOriginal || !hasTranslation;
        quote.textContent = useOriginal ? original.text : translated;
        quote.setAttribute('lang', useOriginal ? original.language : language);
        note.classList.toggle('visible', !useOriginal && hasTranslation);
        button.hidden = !hasTranslation;
        button.textContent = showingOriginal ? text.translation : text.original;
        button.setAttribute('aria-pressed', showingOriginal ? 'true' : 'false');
        button.setAttribute('aria-label', nbPage ? (showingOriginal ? text.translationOf : text.originalOf) + (index + 1) : (showingOriginal ? 'View translation of' : 'View original') + ' review ' + (index + 1));
      }
      button.onclick = function () {
        showingOriginal = !showingOriginal;
        renderCard();
      };
      renderCard();
    });
    if (status) {
      status.textContent = nbPage
        ? (choice === 'auto' ? 'Automatisk valgt: anmeldelsene vises på ' : 'Anmeldelsene vises på ') + names[language] + ' der det finnes en oversettelse. Originalen er alltid ett trykk unna.'
        : (choice === 'auto' ? 'Automatically showing ' : 'Showing ') + names[language] +
        ' where a translation is available. Every original review remains one tap away.';
    }
  }

  if (select) {
    select.addEventListener('change', function () {
      choice = select.value;
      try { localStorage.setItem(storageKey, choice); } catch (e) {}
      renderReviews();
    });
  }
  renderReviews();
})();

// Slide rows on feature pages: previous and next buttons on wider screens, arrow keys once the row has focus.
// Phones keep the swipe row and its dots.
(function () {
  var words = {
    en: ['Screens', 'Previous screens', 'Next screens'], es: ['Pantallas', 'Pantallas anteriores', 'Pantallas siguientes'],
    fr: ['Écrans', 'Écrans précédents', 'Écrans suivants'], de: ['Ansichten', 'Vorherige Ansichten', 'Nächste Ansichten'],
    it: ['Schermate', 'Schermate precedenti', 'Schermate successive'], nl: ['Schermen', 'Vorige schermen', 'Volgende schermen'],
    pt: ['Telas', 'Telas anteriores', 'Próximas telas'], pl: ['Ekrany', 'Poprzednie ekrany', 'Następne ekrany'],
    sv: ['Skärmar', 'Föregående skärmar', 'Nästa skärmar'], nb: ['Skjermer', 'Forrige skjermer', 'Neste skjermer'],
    da: ['Skærme', 'Forrige skærme', 'Næste skærme'], fi: ['Näkymät', 'Edelliset näkymät', 'Seuraavat näkymät']
  };
  var lang = (document.documentElement.lang || 'en').slice(0, 2).toLowerCase();
  var t = words[lang === 'no' ? 'nb' : lang] || words.en;
  var calm = window.matchMedia('(prefers-reduced-motion: reduce)');
  document.querySelectorAll('.lp-shot-row.lp-n8').forEach(function (row) {
    row.tabIndex = 0;
    row.setAttribute('aria-label', t[0]);
    var nav = document.createElement('div');
    nav.className = 'lp-arrows';
    var buttons = [-1, 1].map(function (dir) {
      var b = document.createElement('button');
      b.type = 'button';
      b.setAttribute('aria-label', t[dir < 0 ? 1 : 2]);
      b.textContent = dir < 0 ? '←' : '→';
      b.addEventListener('click', function () {
        var item = row.firstElementChild;
        var step = item.offsetWidth + 16;
        var count = Math.max(1, Math.floor(row.clientWidth / step));
        row.scrollBy({ left: dir * step * count, behavior: calm.matches ? 'auto' : 'smooth' });
      });
      nav.appendChild(b);
      return b;
    });
    function update() {
      var max = row.scrollWidth - row.clientWidth;
      nav.hidden = max <= 1;
      buttons[0].disabled = row.scrollLeft <= 4;
      buttons[1].disabled = row.scrollLeft >= max - 4;
    }
    row.parentNode.insertBefore(nav, row.nextSibling);
    row.addEventListener('scroll', update, { passive: true });
    window.addEventListener('resize', update, { passive: true });
    window.addEventListener('load', update);
    update();
  });
})();
