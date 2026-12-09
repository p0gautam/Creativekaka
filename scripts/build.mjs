import { cp, mkdir, readdir, readFile, writeFile } from 'node:fs/promises';
import { fileURLToPath } from 'node:url';
import path from 'node:path';

const root = fileURLToPath(new URL('../', import.meta.url));
const source = path.join(root, 'senepol-media');
const output = path.join(root, 'dist');
await mkdir(output, { recursive: true });

// Publish only website files, never workspace credentials, scripts or backups.
await cp(source, output, {
  recursive: true,
  filter: file => !path.basename(file).startsWith('.') && !file.endsWith('.bak')
});

// Directory indexes support clean URLs on static hosts without a server.
for (const file of await readdir(source)) {
  if (!file.endsWith('.html')) continue;
  const html = (await readFile(path.join(source, file), 'utf8')).replace(
    /\b(src|href)=(['"])(?![a-z][a-z\d+.-]*:|\/|#)([^'"]+)\2/gi,
    (_, attr, quote, value) => `${attr}=${quote}/${value}${quote}`
  );
  await writeFile(path.join(output, file), html);
  if (file !== 'index.html') {
    const directory = path.join(output, file.slice(0, -5));
    await mkdir(directory, { recursive: true });
    await writeFile(path.join(directory, 'index.html'), html);
  }
}
await cp(path.join(root, 'server.mjs'), path.join(output, 'server.mjs'));
console.log('Website built in dist/. Node entry file: server.mjs.');
