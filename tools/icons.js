// Render favicon PNGs and the social share image from the brand SVGs.
// node tools/icons.js   (uses the pre-installed Playwright Chromium)
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const ROOT = path.resolve(__dirname, '..');
const B = path.join(ROOT, 'src/assets/brand');
const fav = fs.readFileSync(path.join(B, 'favicon.svg'), 'utf8');
const logo = fs.readFileSync(path.join(B, 'logo-iron-reverse.svg'), 'utf8');
const font = 'file://' + path.join(ROOT, 'src/assets/fonts/archivo.woff2');
const mono = 'file://' + path.join(ROOT, 'src/assets/fonts/plex-mono-500.woff2');
const photo = 'file://' + path.join(ROOT, 'src/assets/img/horizontal-cedar-gate-1280.webp');

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ deviceScaleFactor: 1 });

  for (const [name, size, pad, bg] of [['favicon-32.png', 32, 0, null], ['apple-touch-icon.png', 180, 22, '#17191B']]) {
    const inner = bg ? fav.replace('rx="12"', 'rx="0"') : fav;
    await page.setViewportSize({ width: size, height: size });
    await page.setContent(`<html><body style="margin:0;background:${bg || 'transparent'}"><div style="width:${size}px;height:${size}px;display:grid;place-items:center">
      <div style="width:${size - pad * 2}px;height:${size - pad * 2}px">${inner.replace('<svg ', `<svg width="${size - pad * 2}" height="${size - pad * 2}" `)}</div></div></body></html>`);
    await page.screenshot({ path: path.join(B, name), omitBackground: !bg });
  }

  await page.setViewportSize({ width: 1200, height: 630 });
  const card = `<html><head><style>
    @font-face{font-family:A;src:url(${font}) format("woff2");font-weight:100 900;font-stretch:62% 125%}
    @font-face{font-family:M;src:url(${mono}) format("woff2")}
    body{margin:0;width:1200px;height:630px;background:#17191B;color:#F4F1EA;font-family:A;overflow:hidden;position:relative}
    .ph{position:absolute;inset:0 0 0 430px;background:url(${photo}) 40% 60%/cover}
    .ph::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,#17191B 0%,rgba(23,25,27,.55) 35%,rgba(23,25,27,0) 70%)}
    .sl{position:absolute;inset:0;background:repeating-linear-gradient(90deg,rgba(255,255,255,.03) 0 1px,transparent 1px 30px)}
    .in{position:absolute;left:72px;top:70px;bottom:64px;width:620px;display:flex;flex-direction:column}
    .lg svg{height:58px;width:auto}
    h1{font-stretch:112%;font-weight:760;font-size:78px;line-height:1;letter-spacing:-.02em;margin:auto 0 22px}
    p{font-family:M;font-size:17px;letter-spacing:.12em;text-transform:uppercase;color:#D58049;margin:0;display:flex;gap:14px;align-items:center}
    p::before{content:"";width:28px;height:2px;background:currentColor}
  </style></head><body><div class="ph"></div><div class="sl"></div><div class="in"><div class="lg">${logo}</div>
  <h1>Set deep.<br>Built straight.</h1><p>Dallas–Fort Worth · since 1988</p></div></body></html>`;
  const tmp = path.join(require('os').tmpdir(), 'cf-og.html');
  fs.writeFileSync(tmp, card);
  await page.goto('file://' + tmp);
  await page.waitForTimeout(400);
  await page.screenshot({ path: path.join(B, 'og.jpg'), type: 'jpeg', quality: 86 });
  await browser.close();
  console.log('icons + og written');
})();
