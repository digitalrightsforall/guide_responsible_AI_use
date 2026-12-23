/**
 * Shared Site Layout & Theme/Language Runtime
 * Single source of truth templates come from window.SiteLayoutConfig (layout-config.js).
 */
(function () {
  const cfg = window.SiteLayoutConfig;
  if (!cfg) {
    console.error('[layout.js] SiteLayoutConfig missing. Load js/layout-config.js before js/layout.js.');
    return;
  }

  const activePage = cfg.detectActivePage(window.location.pathname);

  function getSavedLang() {
    const raw = localStorage.getItem('rai_lang') || localStorage.getItem('lang') || 'zh';
    return raw === 'en' ? 'en' : 'zh';
  }

  function applyLayoutText(lang) {
    const l = lang === 'en' ? 'en' : 'zh';
    const t = cfg.layoutI18n[l];
    const setText = (id, text) => {
      const el = document.getElementById(id);
      if (el) el.textContent = text;
    };

    setText('nav-brand-title', t.brandTitle);
    setText('nav-brand-sub', t.brandSub);
    setText('nav-link-guide', t.navGuide);
    setText('nav-link-default-check', t.navDefaultCheck);
    setText('nav-link-library', t.navLibrary);
    setText('nav-link-incidents', t.navIncidents);
    setText('m-nav-guide', t.navGuide);
    setText('m-nav-default-check', t.navDefaultCheck);
    setText('m-nav-library', t.navLibrary);
    setText('m-nav-incidents', t.navIncidents);
    setText('t-lang-btn', t.langBtnText);

    setText('footer-brand-title', t.footerBrandTitle);
    setText('footer-brand-mission', t.footerBrandMission);
    setText('footer-link-guide', t.navGuide);
    setText('footer-link-default-check', t.navDefaultCheck);
    setText('footer-link-library', t.navLibrary);
    setText('footer-link-incidents', t.navIncidents);
    setText('footer-link-methodology', t.footerMethodology);
    setText('footer-link-watch', t.footerWatch);
    setText('footer-link-putongren', t.footerPutongren);
    setText('footer-link-license', t.footerLicense);
    setText('footer-link-github', t.footerGithub);
    setText('footer-copyright', t.footerCopyright);

    const langBtn = document.getElementById('lang-toggle-btn');
    if (langBtn) langBtn.setAttribute('aria-label', t.langAriaLabel);

    const themeBtn = document.getElementById('theme-toggle-btn');
    if (themeBtn) themeBtn.setAttribute('aria-label', t.themeAriaLabel);

    document.documentElement.lang = l === 'en' ? 'en' : 'zh-CN';
  }

  function applyTheme(theme) {
    if (theme === 'dark') {
      document.documentElement.classList.add('dark');
    } else {
      document.documentElement.classList.remove('dark');
    }
    localStorage.setItem('theme', theme);
  }

  function injectHeaderAndFooter() {
    const lang = getSavedLang();

    const headerEl = document.getElementById('site-header');
    if (headerEl) {
      headerEl.outerHTML = cfg.renderHeaderHTML(activePage, lang);
    }

    const mobileNavEl = document.getElementById('site-mobile-nav');
    if (mobileNavEl) {
      mobileNavEl.outerHTML = cfg.renderMobileNavHTML(activePage, lang);
    }

    const footerEl = document.getElementById('site-footer');
    if (footerEl) {
      footerEl.outerHTML = cfg.renderFooterHTML(activePage, lang);
    }
  }

  function setupControls() {
    const langBtn = document.getElementById('lang-toggle-btn');
    if (langBtn && !langBtn.dataset.wired) {
      langBtn.dataset.wired = 'true';
      langBtn.addEventListener('click', () => {
        const current = getSavedLang();
        const next = current === 'zh' ? 'en' : 'zh';
        localStorage.setItem('rai_lang', next);
        localStorage.setItem('lang', next);
        applyLayoutText(next);
        window.dispatchEvent(new CustomEvent('site-language-change', { detail: { lang: next } }));
      });
    }

    const themeBtn = document.getElementById('theme-toggle-btn');
    if (themeBtn && !themeBtn.dataset.wired) {
      themeBtn.dataset.wired = 'true';
      themeBtn.addEventListener('click', () => {
        const isDark = document.documentElement.classList.contains('dark');
        applyTheme(isDark ? 'light' : 'dark');
      });
    }
  }

  function init() {
    const savedTheme =
      localStorage.getItem('theme') ||
      (window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light');
    applyTheme(savedTheme);

    injectHeaderAndFooter();
    applyLayoutText(getSavedLang());
    setupControls();
  }

  window.siteLayout = {
    init,
    applyLayoutText,
    getSavedLang,
    activePage
  };

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
