import http from 'node:http';
import { readFile, stat } from 'node:fs/promises';
import { existsSync } from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const here = path.dirname(fileURLToPath(import.meta.url));
const root = existsSync(path.join(here, 'index.html')) ? here : path.join(here, 'dist');
const types = { '.html':'text/html; charset=utf-8', '.css':'text/css; charset=utf-8', '.js':'text/javascript; charset=utf-8', '.png':'image/png', '.jpg':'image/jpeg', '.jpeg':'image/jpeg', '.svg':'image/svg+xml', '.webp':'image/webp', '.ico':'image/x-icon', '.woff2':'font/woff2', '.txt':'text/plain; charset=utf-8' };
export const server = http.createServer(async (req, res) => {
  res.setHeader('X-Content-Type-Options', 'nosniff');
  res.setHeader('Referrer-Policy', 'strict-origin-when-cross-origin');
  res.setHeader('X-Frame-Options', 'DENY');
  res.setHeader('Cache-Control', 'no-store');
  if (!['GET','HEAD'].includes(req.method)) {
    res.writeHead(405, {Allow:'GET, HEAD'}); return res.end();
  }
  try {
    const pathname = decodeURIComponent(new URL(req.url, 'http://localhost').pathname);
    if (pathname.includes('\\') || pathname.split('/').some(p => p.startsWith('.'))) {
      res.writeHead(404); return res.end();
    }
    let file = path.resolve(root, '.' + pathname);
    if (file !== root && !file.startsWith(root + path.sep)) { res.writeHead(404); return res.end(); }
    if ((await stat(file)).isDirectory()) {
      // Admin uses relative asset URLs; directory routes need the trailing slash.
      if (!pathname.endsWith('/')) {
        res.writeHead(308, {Location: encodeURI(pathname) + '/' + new URL(req.url, 'http://localhost').search}); return res.end();
      }
      file = path.join(file, 'index.html');
    }
    const type = types[path.extname(file).toLowerCase()];
    if (!type) { res.writeHead(404); return res.end(); }
    const data = await readFile(file);
    res.writeHead(200, {'Content-Type':type,'Content-Length':data.length});
    res.end(req.method === 'HEAD' ? undefined : data);
  } catch { res.writeHead(404); res.end('Not found'); }
});
server.listen(Number(process.env.PORT || 3000), '0.0.0.0', () => {
  console.log(`Creative Kaka listening on port ${server.address().port}`);
});
