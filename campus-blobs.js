/* campus-blobs.js: 그림자를 못 쓰는 기기(휴대폰 gfx=low, 또는 자동 품질 조절로 그림자를 끈 때)에서 나, 걷는 사람, 차 밑에
   부드러운 둥근 그늘을 깔아 땅에 붙어 보이게 한다. 해가 낮으면 해 반대쪽으로 조금 늘어진다. 밤과 건물 안에선 옅게.
   InstancedMesh 하나(그리기 호출 1번), 1초에 20번 고친다. 그림자가 켜진 기기에선 숨긴다. API: KRPG.blobs {mesh, count} */
(function () {
  "use strict";
  const K = window.KRPG;
  K.onBuilt(function () {
    const T = K.T, MAX = 140;
    const cv = document.createElement("canvas"); cv.width = cv.height = 64; const g = cv.getContext("2d");
    const grd = g.createRadialGradient(32, 32, 2, 32, 32, 31); grd.addColorStop(0, "rgba(0,0,0,1)"); grd.addColorStop(.5, "rgba(0,0,0,.6)"); grd.addColorStop(1, "rgba(0,0,0,0)");
    g.fillStyle = grd; g.fillRect(0, 0, 64, 64); const tex = new T.CanvasTexture(cv);
    const mat = new T.MeshBasicMaterial({ map: tex, color: 0x000000, transparent: true, opacity: .4, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2 });
    const mesh = new T.InstancedMesh(new T.PlaneGeometry(1, 1).rotateX(-Math.PI / 2), mat, MAX);
    mesh.instanceMatrix.setUsage(T.DynamicDrawUsage); mesh.frustumCulled = false; mesh.renderOrder = 1; mesh.count = 0; mesh.visible = false; mesh.name = "blob-shadows";
    K.scene.add(mesh);
    const state = K.blobs = { mesh, count: 0 };
    const M = new T.Matrix4(), Q = new T.Quaternion(), P = new T.Vector3(), S = new T.Vector3(), UP = new T.Vector3(0, 1, 0);
    let acc = 0;
    K.onFrame(function (dt) {
      acc += dt; if (acc < .05) return; acc = 0;
      const R = K.renderer, me = K.player?.pos;
      const need = !!me && !(R?.shadowMap?.enabled && K.sun?.castShadow) && !K.inside;
      mesh.visible = need; if (!need) return;
      const sd = K.sunDir, h = K.clock?.hour ?? 12, day = h > 6.5 && h < 18.5;
      // 해가 낮을수록 해 반대쪽으로 길게(최대 1.8배), 밤엔 둥글고 옅게
      const stretch = day && sd ? Math.min(1.8, 1 / Math.max(.55, sd.y)) : 1, yaw = day && sd ? Math.atan2(-sd.x, -sd.z) : 0, push = (stretch - 1) * .5;
      mat.opacity = day ? .42 * (K.weather?.light ?? 1) : .22;
      let n = 0;
      const put = (x, z, w, l) => {
        if (n >= MAX) return; const y = (K.hAt ? K.hAt(x, z) : 0) + .05;
        Q.setFromAxisAngle(UP, yaw); P.set(x + Math.sin(yaw) * l * push, y, z + Math.cos(yaw) * l * push); M.compose(P, Q, S.set(w, 1, l * stretch)); mesh.setMatrixAt(n++, M);
      };
      if (!K.vehicles?.active && K.player.mesh?.visible) put(me.x, me.z, .9, .9);
      for (const p of K.combat?.pedestrians || []) {
        if (!p.position || p.driver) continue;
        if (Math.abs(p.position.x - me.x) > 70 || Math.abs(p.position.z - me.z) > 70) continue;
        const s = p.stature || 1; put(p.position.x, p.position.z, .85 * s, .85 * s);
      }
      for (const v of K.vehicles?.fleet || []) {
        if (!v.mesh?.visible || v.alt > 1) continue;
        if (Math.abs(v.x - me.x) > 90 || Math.abs(v.z - me.z) > 90) continue;
        const L = (v.spec?.length || 4.5) * 1.1, W = (v.spec?.width || 1.8) * 1.25, y = (K.hAt ? K.hAt(v.x, v.z) : 0) + .05;
        if (n >= MAX) break; Q.setFromAxisAngle(UP, v.yaw); P.set(v.x, y, v.z); M.compose(P, Q, S.set(W, 1, L)); mesh.setMatrixAt(n++, M);
      }
      mesh.count = state.count = n; mesh.instanceMatrix.needsUpdate = true;
    });
  });
})();
