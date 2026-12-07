// Browser locale boot for Harness Dispatch (ko default, ?lang=en supported).
(() => {
  const requested = new URLSearchParams(location.search).get('lang');
  const lang = requested === 'en' ? 'en' : 'ko';
  document.documentElement.lang = lang;

  async function loadTable(code) {
    const base = document.querySelector('script[src*="i18n.js"]')?.src || location.href;
    const response = await fetch(new URL(`i18n/${code}.json`, base));
    if (!response.ok) throw new Error(`Cannot load locale ${code}: HTTP ${response.status}`);
    return response.json();
  }

  function makeT(code, table) {
    function t(key, vars = {}) {
      if (!Object.hasOwn(table, key)) throw new Error(`Missing ${code} translation: ${key}`);
      return table[key].replace(/\{(\w+)\}/g, (_, name) => String(vars[name] ?? `{${name}}`));
    }
    t.lang = code;
    for (const element of document.querySelectorAll('[data-i18n]')) {
      element.textContent = t(element.dataset.i18n);
    }
    for (const element of document.querySelectorAll('[data-i18n-label]')) {
      element.setAttribute('aria-label', t(element.dataset.i18nLabel));
    }
    return t;
  }

  window.GAI18nLoad = (code) => loadTable(code).then((table) => makeT(code, table));
  window.GAI18n = window.GAI18nLoad(lang);
})();
