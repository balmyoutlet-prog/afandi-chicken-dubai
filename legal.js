/* Language toggle for policy pages; shares the home page's saved preference. */
(function () {
  'use strict';
  var KEY = 'affandi-lang-v2';
  var root = document.documentElement;
  var btn = document.getElementById('languageSwitch');
  function apply(lang, remember) {
    root.lang = lang;
    root.dir = lang === 'ar' ? 'rtl' : 'ltr';
    if (btn) btn.textContent = lang === 'ar' ? 'EN' : 'ع';
    if (remember) {
      try { localStorage.setItem(KEY, lang); localStorage.setItem('affandi-language-seen-v2', '1'); } catch (_) {}
    }
  }
  apply(root.lang === 'en' ? 'en' : 'ar', false);
  if (btn) btn.addEventListener('click', function () { apply(root.lang === 'ar' ? 'en' : 'ar', true); });
})();
