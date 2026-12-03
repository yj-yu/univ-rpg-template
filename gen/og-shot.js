// 링크 미리보기 그림(og.jpg)용 화면: 1200x630, 화면 단추를 숨기고 시작 자리에서 조금 높이 본 캠퍼스.
// node tests/run.js gen/og-shot.js <출력폴더>   → <출력폴더>/og.png, school.json (gen/og.py가 쓴다)
module.exports = async ({ browser, base, out }) => {
  const page = await browser.newPage({ viewport: { width: 1200, height: 630 } });
  await page.goto(base + "index.html?gfx=high&server=off&weather=off&lang=ko", { waitUntil: "commit" });
  await page.waitForFunction(() => window.__g && window.__g.player, null, { timeout: 150000 });
  await page.waitForTimeout(5000);
  await page.evaluate(() => {
    const cv = window.__g.renderer.domElement, st = document.createElement("style");
    st.textContent = "body *{visibility:hidden!important} #og-cv,#og-band,#og-band *{visibility:visible!important}"; document.head.append(st); cv.id = "og-cv";
    const c = SCHOOL.colors || {}, b = document.createElement("div"); b.id = "og-band";
    b.style.cssText = `position:fixed;left:0;bottom:0;right:0;padding:22px 40px 26px;background:linear-gradient(90deg,${c.main || "#1d3557"}ee 0%,${c.main || "#1d3557"}aa 60%,transparent);color:#fff;font-family:system-ui,'Noto Sans CJK KR',sans-serif;z-index:99`;
    b.innerHTML = `<div style="font-size:54px;font-weight:800;letter-spacing:-1px">${document.title}</div><div style="font-size:24px;opacity:.92;margin-top:4px">캠퍼스를 걸어 다니는 3D RPG  <span style="color:${c.accent || "#ffd166"}">비공식 팬 게임</span></div>`;
    document.body.append(b);
  });
  await page.evaluate(() => { const c = window.__g.player.cam; c.pitch = .32; c.dist = 26; window.__g.closeCard && window.__g.closeCard(); });
  await page.waitForTimeout(2500);
  await page.screenshot({ path: `${out}/og.png` });
  const info = await page.evaluate(() => ({ short: SCHOOL.short, colors: SCHOOL.colors || {}, title: document.title }));
  require("fs").writeFileSync(`${out}/school.json`, JSON.stringify(info));
};
