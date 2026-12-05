// 랄프 점검: 학교 저장소에서 `node tests/run.js <이 파일> /tmp/out`. 콘솔 오류, 첫 화면 내려받기 양, 그리기 호출을 한 줄 JSON으로.
module.exports = async ({ browser, base, out }) => {
  for (const [name, opts, q] of [["desktop", { viewport: { width: 1280, height: 800 } }, "?gfx=mid"], ["phone", { viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true }, "?gfx=low&lang=en"]]) {
    const page = await browser.newPage(opts), errs = []; let bytes = 0, reqs = 0;
    page.on("pageerror", e => errs.push(e.message)); page.on("console", m => { if (m.type() === "error") errs.push(m.text()); });
    page.on("requestfinished", async q => { reqs++; try { const z = await q.sizes(); bytes += z.responseBodySize; } catch (e) {} });
    const t0 = Date.now();
    await page.goto(base + "index.html" + q, { waitUntil: "commit" });
    await page.waitForFunction(() => window.__g && window.__g.player, null, { timeout: 90000 });
    const ready = Date.now() - t0;
    await page.waitForTimeout(4000); await page.waitForLoadState("networkidle").catch(() => {});
    const info = await page.evaluate(() => { const K = window.__g, r = K.renderer.info.render; return { b: K.buildings.length, calls: r.calls, tris: r.triangles, geo: K.renderer.info.memory.geometries, tex: K.renderer.info.memory.textures }; });
    console.log("PROBE", name, JSON.stringify({ ...info, kb: Math.round(bytes / 1024), reqs, readyMs: ready, errs: errs.slice(0, 5) }));
    await page.screenshot({ path: `${out}/${name}.png` });
    await page.close();
  }
};
