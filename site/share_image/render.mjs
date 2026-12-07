import { createRequire } from 'node:module';
import path from 'node:path';
import { pathToFileURL } from 'node:url';
const req = createRequire(import.meta.url);
const pw = req(process.env.PW);
const b = await pw.chromium.launch({ headless: true, executablePath: process.env.CHROME });
const p = await b.newPage({ viewport: { width: 1200, height: 630 }, deviceScaleFactor: 1 });
for (const l of ['en', 'ar']) {
  await p.goto(pathToFileURL(path.resolve('share-' + l + '.html')).href);
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(300);
  await p.screenshot({ path: `out-${l}.png` });
}
await b.close();
