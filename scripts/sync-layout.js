const fs = require('fs');
const path = require('path');
const layoutConfig = require('../site/js/layout-config.js');

const ROOT = path.resolve(__dirname, '..');
const SITE_DIR = path.join(ROOT, 'site');

function syncPage(file) {
  const filePath = path.join(SITE_DIR, file);
  if (!fs.existsSync(filePath)) {
    console.log(`⏭️  Skipped ${file} (not created yet)`);
    return;
  }

  let html = fs.readFileSync(filePath, 'utf8');
  const activePage = layoutConfig.detectActivePage(file);

  const headerHtml = layoutConfig.renderHeaderHTML(activePage, 'zh');
  const mobileNavHtml = layoutConfig.renderMobileNavHTML(activePage, 'zh');
  const footerHtml = layoutConfig.renderFooterHTML(activePage, 'zh');

  // Ensure publication-modes.css is loaded right after style.css
  if (!html.includes('css/publication-modes.css')) {
    if (/<link[^>]+href="css\/style\.css[^"]*"[^>]*>/i.test(html)) {
      html = html.replace(
        /(<link[^>]+href="css\/style\.css[^"]*"[^>]*>)/i,
        '$1\n  <link rel="stylesheet" href="css/publication-modes.css" />'
      );
    } else if (/<\/head>/i.test(html)) {
      html = html.replace(/<\/head>/i, '  <link rel="stylesheet" href="css/publication-modes.css" />\n</head>');
    }
  }

  // Ensure layout-config.js is loaded right before layout.js
  if (!html.includes('js/layout-config.js')) {
    if (/<script[^>]+src="js\/layout\.js[^"]*"[^>]*><\/script>/i.test(html)) {
      html = html.replace(
        /(<script[^>]+src="js\/layout\.js[^"]*"[^>]*><\/script>)/i,
        '<script src="js/layout-config.js"></script>\n  $1'
      );
    } else if (/<\/body>/i.test(html)) {
      html = html.replace(
        /<\/body>/i,
        '  <script src="js/layout-config.js"></script>\n  <script src="js/layout.js"></script>\n</body>'
      );
    }
  }

  if (/<header[^>]*id="site-header"[\s\S]*?<\/header>/i.test(html)) {
    html = html.replace(/<header[^>]*id="site-header"[\s\S]*?<\/header>/i, headerHtml);
  }
  if (/<nav[^>]*id="site-mobile-nav"[\s\S]*?<\/nav>/i.test(html)) {
    html = html.replace(/<nav[^>]*id="site-mobile-nav"[\s\S]*?<\/nav>/i, mobileNavHtml);
  }
  if (/<footer[^>]*id="site-footer"[\s\S]*?<\/footer>/i.test(html)) {
    html = html.replace(/<footer[^>]*id="site-footer"[\s\S]*?<\/footer>/i, footerHtml);
  }

  fs.writeFileSync(filePath, html, 'utf8');
  console.log(`✅ Synced SSOT layout into site/${file} (active: ${activePage})`);
}

layoutConfig.FORMAL_PAGES.forEach(syncPage);
