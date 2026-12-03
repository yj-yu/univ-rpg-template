// pwa-icons.js: favicon.svg를 홈 화면 아이콘 PNG로 그린다(gen/pwa.py가 부른다).
// node gen/pwa-icons.js <학교 폴더>  → icon-192.png, icon-512.png(둥근 모서리), icon-maskable.png(가장자리까지 꽉 채움, 안전 영역 80%)
const fs = require("fs"), path = require("path");
(async () => {
  const d = path.resolve(process.argv[2]); const svg = fs.readFileSync(path.join(d, "favicon.svg"), "utf8");
  const bg = (svg.match(/<rect[^>]*fill="([^"]+)"/) || [])[1] || "#1d3557";
  const { chromium } = require("playwright"); const b = await chromium.launch(); const p = await b.newPage();
  const shot = async (size, html, file) => { await p.setViewportSize({ width: size, height: size }); await p.setContent(`<html><body style="margin:0;background:transparent">${html}</body></html>`); await p.screenshot({ path: path.join(d, file), omitBackground: true }); };
  const inner = svg.replace(/^<svg[^>]*>/, "").replace(/<\/svg>\s*$/, "");
  for (const s of [192, 512]) await shot(s, `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="${s}" height="${s}">${inner}</svg>`, `icon-${s}.png`);
  // maskable: 배경을 꽉 채우고 원래 그림을 가운데 78%로
  await shot(512, `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="512" height="512"><rect width="64" height="64" fill="${bg}"/><g transform="translate(7.04 7.04) scale(.78)">${inner}</g></svg>`, "icon-maskable.png");
  await b.close(); console.log(bg);
})().catch(e => { console.error(e); process.exit(1); });
