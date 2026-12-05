// 랄프 점검: 삼각형을 많이 쓰는 메시 순위. 학교 폴더에서 `node tests/run.js <이 파일 절대경로> /tmp/tr`. 데스크톱(mid) 한 화면.
module.exports = async ({ browser, base }) => {
  const page = await browser.newPage({ viewport: { width: 1280, height: 800 } });
  await page.goto(base + "index.html?gfx=" + (process.env.GFX || "mid") + (process.env.QS || ""), { waitUntil: "commit" });
  await page.waitForFunction(() => window.__g && window.__g.player, null, { timeout: 90000 });
  await page.waitForTimeout(6000);
  const rows = await page.evaluate(() => {
    const K = window.__g, M = {};
    K.scene.traverseVisible(o => {
      if (!o.isMesh && !o.isInstancedMesh) return; const g = o.geometry; if (!g || !g.attributes.position) return;
      const t = (g.index ? g.index.count : g.attributes.position.count) / 3 * (o.isInstancedMesh ? o.count : 1);
      let n = o.name, p = o.parent; while (!n && p) { n = p.name ? p.name + "/" : ""; p = p.parent; } n = n || ("?" + (o.material && o.material.type));
      M[n] = M[n] || [0, 0]; M[n][0] += t; M[n][1]++;
    });
    return { all: K.renderer.info.render.triangles, calls: K.renderer.info.render.calls, top: Object.entries(M).sort((a, b) => b[1][0] - a[1][0]).slice(0, 18).map(([k, v]) => k + " " + Math.round(v[0] / 1000) + "k x" + v[1]) };
  });
  console.log(JSON.stringify(rows, null, 1));
};
