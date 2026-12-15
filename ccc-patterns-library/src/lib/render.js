// Renders pattern illustrations and social cards to PNG.
//   node lib/render.js out/render.json out/public/free-crochet-patterns/img
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');

const [, , jsonPath, outDir] = process.argv;
const data = JSON.parse(fs.readFileSync(jsonPath, 'utf8'));
fs.mkdirSync(outDir, { recursive: true });

const FONTS = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Instrument+Serif:ital@0;1&display=block">';

function artPage(svg) {
  return `<!doctype html><html><head>${FONTS}<style>html,body{margin:0;background:#fcf2ec}
  #a{width:640px;height:360px}#a svg{width:640px;height:360px;display:block}</style></head>
  <body><div id="a">${svg}</div></body></html>`;
}

function cardPage(c) {
  const title = c.title.toLowerCase();
  return `<!doctype html><html><head>${FONTS}<style>
  html,body{margin:0}
  #c{width:1200px;height:630px;box-sizing:border-box;position:relative;overflow:hidden;
     background:linear-gradient(135deg,#fdf5f0 0%,#fbe6e4 100%);font-family:Inter,sans-serif;color:#2d211a;
     -webkit-font-smoothing:antialiased;font-feature-settings:"cv11","ss01"}
  .l{position:absolute;left:72px;top:72px;width:520px;height:486px;display:flex;flex-direction:column}
  .k{font-size:17px;font-weight:500;letter-spacing:.26em;text-transform:uppercase;color:#6e5e52}
  h1{margin:28px 0 0;font-family:"Instrument Serif",Georgia,serif;font-weight:400;font-size:78px;line-height:.98;
     letter-spacing:-.01em}
  .n{margin-top:22px;font-size:24px;color:#6e5e52}
  .u{margin-top:auto;font-size:22px;font-weight:600;color:#b8636f}
  .r{position:absolute;right:64px;top:140px;width:520px;height:292px;border-radius:22px;overflow:hidden;
     border:3px solid #fff;box-shadow:0 14px 40px rgba(184,99,111,.18)}
  .r svg{width:520px;height:292.5px;display:block}
  </style></head><body><div id="c"><div class="l"><div class="k">cozy crochet club</div><h1>${title}</h1>
  <div class="n">${c.count} free patterns · no sign-up</div><div class="u">cozycrochet.club</div></div>
  <div class="r">${c.svg}</div></div></body></html>`;
}

(async () => {
  const browser = await chromium.launch();
  const ctx2 = await browser.newContext({ deviceScaleFactor: 2, viewport: { width: 700, height: 400 } });
  const ctx1 = await browser.newContext({ deviceScaleFactor: 1, viewport: { width: 1300, height: 700 } });
  const p2 = await ctx2.newPage();
  const p1 = await ctx1.newPage();
  for (const p of data.patterns) {
    for (const [pg, suffix] of [[p2, ''], [p1, '-sm']]) {
      await pg.setContent(artPage(p.svg), { waitUntil: 'networkidle' });
      await pg.evaluate(() => document.fonts.ready);
      await pg.locator('#a').screenshot({ path: path.join(outDir, `${p.slug}${suffix}.png`) });
    }
  }
  let tiles = 0;
  for (const c of data.cards) {
    await p1.setContent(cardPage(c), { waitUntil: 'networkidle' });
    await p1.evaluate(() => document.fonts.ready);
    await p1.locator('#c').screenshot({ path: path.join(outDir, `cat-${c.slug}.png`) });
    if (c.slug === 'all') continue;
    await p1.setContent(artPage(c.svg), { waitUntil: 'networkidle' });
    await p1.evaluate(() => document.fonts.ready);
    await p1.locator('#a').screenshot({ path: path.join(outDir, `tile-${c.slug}.png`) });
    tiles++;
  }
  await browser.close();
  console.log('rendered', data.patterns.length * 2 + data.cards.length + tiles, 'images');
})();
