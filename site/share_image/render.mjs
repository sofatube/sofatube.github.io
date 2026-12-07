// Renders the pages make.py wrote (headless Chromium) -> out-<name>.png. Run from this folder.
import { createRequire } from 'node:module';
import path from 'node:path';
import { pathToFileURL } from 'node:url';
const req = createRequire(import.meta.url);
const pw = req(process.env.PW);
const b = await pw.chromium.launch({ headless: true, executablePath: process.env.CHROME });
for (const [name, width, height] of [['share-en', 1200, 630], ['share-ar', 1200, 630], ['social-preview', 1280, 640]]) {
  const p = await b.newPage({ viewport: { width, height }, deviceScaleFactor: 1 });
  await p.goto(pathToFileURL(path.resolve(name + '.html')).href);
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(300);
  await p.screenshot({ path: `out-${name}.png` });
  await p.close();
}
await b.close();
