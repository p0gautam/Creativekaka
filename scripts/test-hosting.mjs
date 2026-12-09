import assert from 'node:assert/strict';
import { once } from 'node:events';
process.env.PORT = '0';
const { server } = await import('../server.mjs');
if (!server.listening) await once(server, 'listening');
const base = `http://127.0.0.1:${server.address().port}`;
try {
  for (const route of ['/', '/travel', '/real-estate', '/media-production', '/about', '/admin/', '/admin/admin.js', '/site.css']) {
    const response = await fetch(base + route);
    assert.equal(response.status, 200, route);
  }
  for (const route of ['/.env.admin-credentials', '/backend/schema.sql', '/server.mjs', '/%2e%2e%5c.env.admin-credentials']) {
    assert.equal((await fetch(base + route)).status, 404, route);
  }
  assert.equal((await fetch(base + '/', {method:'HEAD'})).status, 200);
  assert.equal((await fetch(base + '/', {method:'POST'})).status, 405);
  console.log('PASS: website, admin, assets, HEAD, method and private-file protections.');
} finally { server.closeAllConnections(); await new Promise(resolve => server.close(resolve)); }
