const http = require('http');
const fs = require('fs');
const path = require('path');

const port = process.env.PORT || 3000;
const siteDir = path.join(__dirname, '../site');
const legacyRoutesPath = path.join(__dirname, '../guide/migrations/legacy-routes.json');

const redirectMap = new Map();
if (fs.existsSync(legacyRoutesPath)) {
  const legacyData = JSON.parse(fs.readFileSync(legacyRoutesPath, 'utf8'));
  for (const item of legacyData.redirects || []) {
    redirectMap.set(item.source, item);
  }
}

const mimeTypes = {
  '.html': 'text/html; charset=utf-8',
  '.js': 'text/javascript; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.json': 'application/json; charset=utf-8',
  '.svg': 'image/svg+xml',
  '.webp': 'image/webp',
  '.png': 'image/png',
  '.jpg': 'image/jpeg',
  '.ico': 'image/x-icon',
  '.xml': 'application/xml; charset=utf-8',
  '.txt': 'text/plain; charset=utf-8'
};

function handleRequest(req, res) {
  const [rawUrlPath, rawQuery = ''] = (req.url || '/').split('?');
  let reqPath = '/';
  try {
    reqPath = decodeURIComponent(rawUrlPath);
  } catch (e) {
    reqPath = rawUrlPath;
  }

  const redir = redirectMap.get(reqPath);
  if (redir) {
    const location = redir.destination + (rawQuery ? '?' + rawQuery : '');
    res.writeHead(redir.status || 301, {
      Location: location,
      'Cache-Control': 'no-store'
    });
    res.end(`Redirecting to ${location}`);
    return;
  }

  if (reqPath === '/') reqPath = '/index.html';

  const safePath = path.normalize(reqPath).replace(/^(\.\.[\/\\])+/, '');
  let filePath = path.join(siteDir, safePath);
  if (reqPath.endsWith('/') && filePath !== path.join(siteDir, 'index.html')) {
    filePath = path.join(filePath, 'index.html');
  }

  fs.stat(filePath, (err, stats) => {
    if (!err && stats.isDirectory()) {
      filePath = path.join(filePath, 'index.html');
      return fs.stat(filePath, (err2, stats2) => {
        if (err2 || !stats2.isFile()) {
          res.writeHead(404, { 'Content-Type': 'text/plain; charset=utf-8' });
          res.end('404 Not Found');
          return;
        }
        sendFile(filePath, res);
      });
    }
    if (err || !stats.isFile()) {
      res.writeHead(404, { 'Content-Type': 'text/plain; charset=utf-8' });
      res.end('404 Not Found');
      return;
    }
    sendFile(filePath, res);
  });
}

function sendFile(filePath, res) {
    const ext = path.extname(filePath).toLowerCase();
    const contentType = mimeTypes[ext] || 'application/octet-stream';

    res.writeHead(200, {
      'Content-Type': contentType,
      'Cache-Control': 'no-store, no-cache, must-revalidate, proxy-revalidate, max-age=0',
      'Pragma': 'no-cache',
      'Expires': '0',
      'Access-Control-Allow-Origin': '*'
    });

    const stream = fs.createReadStream(filePath);
    stream.pipe(res);
}

const ports = process.env.PORT ? [parseInt(process.env.PORT, 10)] : [3000, 3030];

ports.forEach((p) => {
  const srv = http.createServer(handleRequest);
  srv.listen(p, () => {
    console.log(`Server running at http://localhost:${p} (no-cache enabled)`);
  });
});
