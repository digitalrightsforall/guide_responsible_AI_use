(function (root, factory) {
  if (typeof module === 'object' && module.exports) {
    module.exports = factory();
  } else {
    root.SiteLayoutConfig = factory();
  }
})(typeof globalThis !== 'undefined' ? globalThis : this, function () {
  'use strict';

  const FORMAL_PAGES = [
    'index.html',
    'default-check.html',
    'library.html',
    'incidents.html',
    'methodology.html',
    'default-watch.html'
  ];

  const PRIMARY_NAV_ITEMS = [
    { id: 'guide', href: 'index.html', domId: 'nav-link-guide', mobileId: 'm-nav-guide', footerId: 'footer-link-guide' },
    { id: 'default-check', href: 'default-check.html', domId: 'nav-link-default-check', mobileId: 'm-nav-default-check', footerId: 'footer-link-default-check' },
    { id: 'library', href: 'library.html', domId: 'nav-link-library', mobileId: 'm-nav-library', footerId: 'footer-link-library' },
    { id: 'incidents', href: 'incidents.html', domId: 'nav-link-incidents', mobileId: 'm-nav-incidents', footerId: 'footer-link-incidents' }
  ];

  const FOOTER_SECONDARY_LINKS = [
    { id: 'methodology', href: 'methodology.html', footerId: 'footer-link-methodology' },
    { id: 'default-watch', href: 'default-watch.html', footerId: 'footer-link-watch' }
  ];

  const layoutI18n = {
    zh: {
      brandTitle: '普通人的数字权利',
      brandSub: 'Responsible & Safe AI Use',
      navGuide: '实务指南',
      navDefaultCheck: '默认状态自检',
      navLibrary: '技能库',
      navIncidents: '真实案例库',
      langBtnText: 'EN',
      langAriaLabel: '切换至英文 / Switch to English',
      themeAriaLabel: '切换深浅色主题 / Toggle theme',
      footerBrandTitle: '普通人的数字权利 · Responsible & Safe AI Use',
      footerBrandMission: '帮助每一个普通人在机器与算法时代保护自己的权利',
      footerMethodology: '构建方法与理论图谱',
      footerWatch: 'CN-AI 默认态监测',
      footerPutongren: 'putongren.org 官网 ↗',
      footerLicense: 'MIT 开源许可',
      footerGithub: 'GitHub 仓库 ↗',
      footerCopyright:
        '© 2026 普通人的数字权利 (Digital Rights for All). 非营利开源项目 · 偏好设置仅存本地 localStorage；托管站点仅使用 Vercel Web Analytics 进行无 Cookie 聚合统计，不收集或留存个人输入内容。'
    },
    en: {
      brandTitle: 'Digital Rights for All',
      brandSub: 'Responsible & Safe AI Use',
      navGuide: 'Field Guide',
      navDefaultCheck: 'Default Check',
      navLibrary: 'Skill Library',
      navIncidents: 'Incident Casebook',
      langBtnText: '中',
      langAriaLabel: '切换至中文 / Switch to Chinese',
      themeAriaLabel: 'Toggle light/dark theme',
      footerBrandTitle: 'Digital Rights for All · Responsible & Safe AI Use',
      footerBrandMission: 'Helping everyday people protect their rights in an algorithmic world',
      footerMethodology: 'Methodology & Evidence',
      footerWatch: 'CN-AI Default Watch',
      footerPutongren: 'putongren.org ↗',
      footerLicense: 'MIT License',
      footerGithub: 'GitHub ↗',
      footerCopyright:
        '© 2026 Digital Rights for All. Non-profit open-source project · Preferences stay in localStorage; hosted site uses cookieless Vercel Web Analytics for aggregate traffic counts only and never logs prompts or personal inputs.'
    }
  };

  function detectActivePage(pathname) {
    const p = String(pathname || '').toLowerCase();
    if (p.includes('default-check')) return 'default-check';
    if (p.includes('default-watch')) return 'default-watch';
    if (p.includes('methodology')) return 'methodology';
    if (p.includes('library')) return 'library';
    if (p.includes('incidents')) return 'incidents';
    return 'guide';
  }

  function getNavLabel(t, itemId) {
    switch (itemId) {
      case 'guide': return t.navGuide;
      case 'default-check': return t.navDefaultCheck;
      case 'library': return t.navLibrary;
      case 'incidents': return t.navIncidents;
      default: return itemId;
    }
  }

  function renderHeaderHTML(activePage, lang) {
    const l = lang === 'en' ? 'en' : 'zh';
    const t = layoutI18n[l];

    const navLinks = PRIMARY_NAV_ITEMS.map((item) => {
      const isActive = activePage === item.id;
      const cls = isActive
        ? 'text-brand dark:text-brand-container font-bold border-b-2 border-brand dark:border-brand-container pb-1 whitespace-nowrap'
        : 'text-slate-600 dark:text-slate-300 hover:text-brand dark:hover:text-brand-container transition-colors whitespace-nowrap';
      const aria = isActive ? ' aria-current="page"' : '';
      return `<a href="${item.href}" class="${cls}" id="${item.domId}" data-page="${item.id}"${aria}>${getNavLabel(t, item.id)}</a>`;
    }).join('\n          ');

    return `<header id="site-header" class="sticky top-0 z-40 w-full backdrop-blur-md bg-surface/90 dark:bg-slate-950/90 border-b border-slate-200/80 dark:border-slate-800/80 transition-colors">
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
    <div class="flex items-center justify-between h-16 gap-3">
      <a href="index.html" class="flex items-center gap-3 group min-w-0">
        <div class="w-9 h-9 rounded-xl bg-brand/10 dark:bg-brand/20 flex items-center justify-center text-brand dark:text-brand-container group-hover:scale-105 transition-transform shrink-0">
          <svg class="w-5 h-5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
            <path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>
            <path d="M9 12l2 2 4-4"/>
          </svg>
        </div>
        <div class="flex flex-col min-w-0">
          <span class="font-bold text-slate-900 dark:text-white tracking-tight text-sm sm:text-base leading-none truncate" id="nav-brand-title">${t.brandTitle}</span>
          <span class="text-[11px] font-medium text-slate-500 dark:text-slate-400 tracking-wide mt-0.5 truncate" id="nav-brand-sub">${t.brandSub}</span>
        </div>
      </a>

      <nav class="hidden md:flex items-center gap-6 text-sm font-medium" aria-label="Primary navigation">
          ${navLinks}
      </nav>

      <div class="flex items-center gap-2 shrink-0">
        <button id="lang-toggle-btn" type="button" class="min-w-[44px] min-h-[44px] px-3 rounded-full text-xs font-semibold border border-slate-200 dark:border-slate-700 bg-white dark:bg-slate-900 text-slate-700 dark:text-slate-200 hover:border-brand hover:text-brand transition-colors flex items-center justify-center gap-1.5 cursor-pointer" aria-label="${t.langAriaLabel}">
          <span id="t-lang-btn">${t.langBtnText}</span>
        </button>

        <button id="theme-toggle-btn" type="button" class="min-w-[44px] min-h-[44px] rounded-full border border-slate-200 dark:border-slate-700 bg-white dark:bg-slate-900 text-slate-600 dark:text-slate-300 hover:border-brand hover:text-brand transition-colors cursor-pointer flex items-center justify-center" aria-label="${t.themeAriaLabel}">
          <svg id="theme-icon-dark" class="w-4 h-4 hidden dark:block" fill="none" viewBox="0 0 24 24" stroke="currentColor" aria-hidden="true">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 3v1m0 16v1m9-9h-1M4 12H3m15.364 6.364l-.707-.707M6.343 6.343l-.707-.707m12.728 0l-.707.707M6.343 17.657l-.707.707M16 12a4 4 0 11-8 0 4 4 0 018 0z" />
          </svg>
          <svg id="theme-icon-light" class="w-4 h-4 block dark:hidden" fill="none" viewBox="0 0 24 24" stroke="currentColor" aria-hidden="true">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M20.354 15.354A9 9 0 018.646 3.646 9.003 9.003 0 0012 21a9.003 9.003 0 008.354-5.646z" />
          </svg>
        </button>
      </div>
    </div>
  </div>
</header>`;
  }

  function renderMobileNavHTML(activePage, lang) {
    const l = lang === 'en' ? 'en' : 'zh';
    const t = layoutI18n[l];

    const links = PRIMARY_NAV_ITEMS.map((item) => {
      const isActive = activePage === item.id;
      const cls = isActive
        ? 'inline-flex items-center min-h-[44px] px-2 text-brand dark:text-brand-container font-bold border-b-2 border-brand dark:border-brand-container shrink-0 whitespace-nowrap'
        : 'inline-flex items-center min-h-[44px] px-2 text-slate-600 dark:text-slate-300 shrink-0 whitespace-nowrap';
      const aria = isActive ? ' aria-current="page"' : '';
      return `<a href="${item.href}" class="${cls}" id="${item.mobileId}" data-page="${item.id}"${aria}>${getNavLabel(t, item.id)}</a>`;
    }).join('\n  ');

    return `<nav id="site-mobile-nav" class="md:hidden border-b border-slate-200/80 dark:border-slate-800/80 bg-white/95 dark:bg-slate-950/95 px-4 flex items-center gap-3 overflow-x-auto text-xs font-medium sticky top-16 z-30 backdrop-blur-md" style="scrollbar-width:none;-webkit-overflow-scrolling:touch;" aria-label="Mobile navigation">
  ${links}
</nav>`;
  }

  function renderFooterHTML(activePage, lang) {
    const l = lang === 'en' ? 'en' : 'zh';
    const t = layoutI18n[l];

    const primaryFooterLinks = PRIMARY_NAV_ITEMS.map((item) => {
      const isActive = activePage === item.id;
      const cls = isActive
        ? 'text-brand dark:text-brand-container font-bold py-1'
        : 'hover:text-brand dark:hover:text-brand-container py-1';
      return `<a href="${item.href}" class="${cls}" id="${item.footerId}" data-page="${item.id}">${getNavLabel(t, item.id)}</a>`;
    });

    const secondaryFooterLinks = [
      `<a href="methodology.html" class="${activePage === 'methodology' ? 'text-brand dark:text-brand-container font-bold py-1' : 'hover:text-brand dark:hover:text-brand-container py-1'}" id="footer-link-methodology" data-page="methodology">${t.footerMethodology}</a>`,
      `<a href="default-watch.html" class="${activePage === 'default-watch' ? 'text-brand dark:text-brand-container font-bold py-1' : 'hover:text-brand dark:hover:text-brand-container py-1'}" id="footer-link-watch" data-page="default-watch">${t.footerWatch}</a>`,
      `<a href="https://putongren.org" target="_blank" rel="noopener noreferrer" class="hover:text-brand dark:hover:text-brand-container py-1" id="footer-link-putongren">${t.footerPutongren}</a>`,
      `<a href="LICENSE" class="hover:text-brand dark:hover:text-brand-container py-1" id="footer-link-license">${t.footerLicense}</a>`,
      `<a href="https://github.com/digitalrightsforall/guide_responsible_AI_use" target="_blank" rel="noopener noreferrer" class="hover:text-brand dark:hover:text-brand-container py-1" id="footer-link-github">${t.footerGithub}</a>`
    ];

    const allFooterLinks = primaryFooterLinks.concat(secondaryFooterLinks).join('\n          ');

    return `<footer id="site-footer" class="border-t border-slate-200/80 dark:border-slate-800/80 bg-white/80 dark:bg-slate-950/90 py-10 text-xs text-slate-500 dark:text-slate-400 mt-16">
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 space-y-6">
    <div class="flex flex-col md:flex-row items-start md:items-center justify-between gap-4">
      <div class="flex items-center gap-3">
        <div class="w-8 h-8 rounded-lg bg-brand/10 dark:bg-brand/20 flex items-center justify-center text-brand dark:text-brand-container shrink-0">
          <svg class="w-4 h-4" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
            <path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>
            <path d="M9 12l2 2 4-4"/>
          </svg>
        </div>
        <div>
          <div class="font-bold text-slate-800 dark:text-slate-200 text-sm" id="footer-brand-title">${t.footerBrandTitle}</div>
          <div class="text-[11px] text-slate-500 dark:text-slate-400" id="footer-brand-mission">${t.footerBrandMission}</div>
        </div>
      </div>
      <div class="flex flex-wrap gap-x-5 gap-y-2 text-slate-600 dark:text-slate-300 font-medium">
          ${allFooterLinks}
      </div>
    </div>
    <div class="pt-5 border-t border-slate-200/70 dark:border-slate-800/70 text-center text-slate-500 dark:text-slate-400 text-[11px] leading-relaxed" id="footer-copyright">
      ${t.footerCopyright}
    </div>
  </div>
</footer>`;
  }

  return {
    FORMAL_PAGES: FORMAL_PAGES,
    PRIMARY_NAV_ITEMS: PRIMARY_NAV_ITEMS,
    FOOTER_SECONDARY_LINKS: FOOTER_SECONDARY_LINKS,
    layoutI18n: layoutI18n,
    detectActivePage: detectActivePage,
    renderHeaderHTML: renderHeaderHTML,
    renderMobileNavHTML: renderMobileNavHTML,
    renderFooterHTML: renderFooterHTML
  };
});
