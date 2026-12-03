// 학교 공용 길 고리. KAIST의 차, 주먹, 수배, 셔틀 코드(vehicles.js 등)는 KAIST 지도에 맞춘
// 고리와 함수를 기대하므로, 여기서 학교마다 campus.json 길(D.r)로 같은 모양을 만들어 준다.
(() => {
  "use strict";
  const K = window.KRPG;
  // 차가 다니는 길 종류. vehicles.js의 makeRoute가 이 기준으로 길을 고른다.
  K.ROUTE_TYPES = /^(unclassified|service|residential|tertiary|secondary|living_street)$/;
  const HALF = { motorway:7, trunk:6, primary:5.5, secondary:4.5, tertiary:3.5, unclassified:3.2,
    residential:2.9, living_street:2.4, service:2.1, footway:1.05, pedestrian:2, path:.7, cycleway:1.4, track:1.5, steps:.9 };
  K.walkHeightAt = (x, z) => K.hAt(x, z);
  K.waterAt = () => null;
  K.waterIslandAt = () => null;
  K.accessibleWaterIslands = new Set();

  K.onBuilt(() => {
    // 걷는 사람들(combat.js)이 붙을 건물: KAIST 건물 번호 대신 이 학교의 이름 있는 캠퍼스 건물에서 고른다.
    // 모든 접속자가 같은 사람을 보도록 이름순으로 정하고, 서로 60m 넘게 떨어진 곳만 쓴다.
    if (!window.CampusPeople) {
      const rank = { lecture: 0, library: 0, food: 0, club: 1, dorm: 1, admin: 2, lab: 2 };
      const cands = K.buildings.filter(B => B.b.in && B.b.n).sort((a, b) => (rank[a.b.k] ?? 3) - (rank[b.b.k] ?? 3) || (a.b.n < b.b.n ? -1 : a.b.n > b.b.n ? 1 : 0));
      const picked = [];
      for (const B of cands) { if (picked.length >= 24) break; if (picked.some(o => Math.hypot(o.c[0] - B.c[0], o.c[1] - B.c[1]) < 60)) continue; if (picked.some(o => o.b.n === B.b.n)) continue; picked.push(B); }
      window.CampusPeople = {
        anchors: picked.slice(0, 8).map((B, i) => [B.b.n, i % 2 ? 0 : 36, i % 2 ? 30 : 0]),
        foot: picked.map((B, i) => [B.b.n, i < 6 ? 3 : 2]),
        meet: picked.slice(0, 6).map(B => B.b.n)
      };
    }
  });
  K.onBuilt(() => {
    const roads = K.D.r || [];
    // 길 조각 격자: roadAt(x,z)는 그 자리를 덮는 가장 넓은 길의 종류를 돌려준다
    const CELL = 16, grid = new Map(), key = (i, j) => i + "," + j;
    for (const r of roads) {
      const h = HALF[r.t]; if (!h) continue;
      for (let k = 1; k < r.p.length; k++) {
        const a = r.p[k - 1], b = r.p[k];
        const i0 = Math.floor((Math.min(a[0], b[0]) - h) / CELL), i1 = Math.floor((Math.max(a[0], b[0]) + h) / CELL);
        const j0 = Math.floor((Math.min(a[1], b[1]) - h) / CELL), j1 = Math.floor((Math.max(a[1], b[1]) + h) / CELL);
        const seg = { a, b, h, t: r.t };
        for (let i = i0; i <= i1; i++) for (let j = j0; j <= j1; j++) {
          const c = key(i, j); if (!grid.has(c)) grid.set(c, []); grid.get(c).push(seg);
        }
      }
    }
    K.roadAt = (x, z) => {
      const list = grid.get(key(Math.floor(x / CELL), Math.floor(z / CELL)));
      if (!list) return null;
      let best = null;
      for (const s of list) {
        const dx = s.b[0] - s.a[0], dz = s.b[1] - s.a[1], L = dx * dx + dz * dz || 1;
        const t = Math.max(0, Math.min(1, ((x - s.a[0]) * dx + (z - s.a[1]) * dz) / L));
        const d = Math.hypot(s.a[0] + dx * t - x, s.a[1] + dz * t - z);
        if (d <= s.h && (!best || s.h > best.h)) best = s;
      }
      return best ? { type: best.t, surfaceY: K.hAt(x, z), bridge: false, waterCrossing: false } : null;
    };

    // 차길 그래프: 여러 길이 만나는 꼭짓점과 길 끝을 마디로, 그 사이 길을 변으로
    const streets = roads.filter(r => K.ROUTE_TYPES.test(r.t) && r.p.length > 1 &&
      !(r.p[0][0] === r.p[r.p.length - 1][0] && r.p[0][1] === r.p[r.p.length - 1][1]));
    const pk = p => p[0] + "," + p[1], count = new Map();
    for (const r of streets) for (const p of new Set(r.p.map(pk))) count.set(p, (count.get(p) || 0) + 1);
    const node = new Map(), adj = new Map();
    const edges = [];
    for (const r of streets) {
      let last = 0, len = 0;
      for (let k = 1; k < r.p.length; k++) {
        len += Math.hypot(r.p[k][0] - r.p[k - 1][0], r.p[k][1] - r.p[k - 1][1]);
        const end = k === r.p.length - 1;
        if (!end && count.get(pk(r.p[k])) < 2) continue;
        const a = r.p[last], b = r.p[k], ka = pk(a), kb = pk(b);
        // 같은 두 마디를 잇는 길이 둘이면 makeRoute가 헷갈리니 첫 것만
        if (ka !== kb && !edges.some(e => (e.ka === ka && e.kb === kb) || (e.ka === kb && e.kb === ka))) {
          node.set(ka, a); node.set(kb, b);
          const e = { ka, kb, len, id: edges.length };
          edges.push(e);
          for (const [u, v] of [[ka, kb], [kb, ka]]) { if (!adj.has(u)) adj.set(u, []); adj.get(u).push([v, e]); }
        }
        last = k; len = 0;
      }
    }
    // 신장 나무를 만들고 나무 밖 변 하나마다 고리 하나
    const parent = new Map(), pedge = new Map(), depth = new Map(), cycles = [];
    for (const root of adj.keys()) {
      if (depth.has(root)) continue;
      depth.set(root, 0); const q = [root];
      while (q.length) {
        const u = q.shift();
        for (const [v, e] of adj.get(u)) if (!depth.has(v)) { depth.set(v, depth.get(u) + 1); parent.set(v, u); pedge.set(v, e); q.push(v); }
      }
    }
    const treeEdges = new Set([...pedge.values()].map(e => e.id));
    for (const e of edges) {
      if (treeEdges.has(e.id)) continue;
      let u = e.ka, v = e.kb; const left = [u], right = [v]; let len = e.len;
      while (u !== v) {
        if (depth.get(u) >= depth.get(v)) { len += pedge.get(u).len; u = parent.get(u); left.push(u); }
        else { len += pedge.get(v).len; v = parent.get(v); right.push(v); }
      }
      if (u === undefined) continue;
      const loop = left.concat(right.slice(0, -1).reverse(), [left[0]]);
      if (new Set(loop).size !== loop.length - 1 || loop.length < 4) continue;
      let cx = 0, cz = 0; for (const k of loop) { cx += node.get(k)[0]; cz += node.get(k)[1]; }
      cycles.push({ len, keys: loop, cx: cx / loop.length, cz: cz / loop.length });
    }
    // 고리가 실제로 이어지는지 makeRoute와 같은 방법으로 확인
    const on = (r, p) => r.p.some(q => q[0] === p[0] && q[1] === p[1]);
    const valid = c => c.keys.every((k, i) => i === 0 || streets.some(r => on(r, node.get(c.keys[i - 1])) && on(r, node.get(k))) &&
      (() => { const a = node.get(c.keys[i - 1]), b = node.get(k), r = streets.find(r => on(r, a) && on(r, b));
        return r.p.findIndex(q => q[0] === a[0] && q[1] === a[1]) !== r.p.findIndex(q => q[0] === b[0] && q[1] === b[1]); })());
    let pool = cycles.filter(c => c.len > 250 && c.len < 3500).filter(valid);
    if (pool.length < 2) pool = cycles.filter(c => c.len > 60).filter(valid);
    pool.sort((a, b) => b.len - a.len);
    // 가장 긴 고리는 셔틀, 나머지는 서로 멀리 떨어진 것부터
    const pick = [];
    for (const c of pool) {
      if (pick.length >= 8) break;
      if (pick.every(p => Math.hypot(p.cx - c.cx, p.cz - c.cz) > 120)) pick.push(c);
    }
    for (const c of pool) { if (pick.length >= 8) break; if (!pick.includes(c)) pick.push(c); }
    while (pick.length && pick.length < 8) pick.push(pick[pick.length % Math.max(1, pick.length)]);
    const pts = c => c ? c.keys.map(k => node.get(k)) : null;
    const names = ["olev", "east", "west", "north", "research", "clinic", "southwest", "forecourt"];
    K.schoolRoutes = {};
    names.forEach((n, i) => K.schoolRoutes[n] = pts(pick[i]));
    if (!pick.length) console.warn("school-routes: 차가 돌 고리를 찾지 못함");

    // 셔틀 정류장: 고리를 8칸으로 나눠 가까운 이름 있는 건물을 정류장 이름으로
    K.createShuttleRoute = (rs, makeRoute) => {
      const route = makeRoute("olev", rs, K.schoolRoutes.olev);
      const named = (K.D.b || []).filter(b => b.n && b.c);
      const used = new Set(), stops = [];
      for (let i = 0; i < 8; i++) {
        const s = route.length * (i + .5) / 8, lane = route.at(s), before = route.at(s - 2), after = route.at(s + 2);
        const dx = after.x - before.x, dz = after.z - before.z, L = Math.hypot(dx, dz) || 1;
        let best = null, bd = 160;
        for (const b of named) { const d = Math.hypot(b.c[0] - lane.x, b.c[1] - lane.z); if (d < bd && !used.has(b.n)) { bd = d; best = b; } }
        if (best) used.add(best.n);
        const name = best ? best.n : "정류장 " + (i + 1);
        stops.push({ id: "S" + (i + 1), name, en: best ? (best.en || best.n) : "Stop " + (i + 1), s,
          x: lane.x - 3.5 * dz / L, z: lane.z + 3.5 * dx / L });
      }
      route.stops = stops;
      return route;
    };
  });
})();
// 도움말 카드에 KAIST 판 운전, 싸움 조작을 더한다
(window.KRPG.helpLines = window.KRPG.helpLines || []).push(
  I18N.L("E: 차 타기, 내리기 (사람이 탄 차는 끌어내고 탄다)", "E: get in or out of a car (pulls out the driver if there is one)"),
  I18N.L("운전: W 가속, S 후진, A/D 핸들, Space 브레이크", "Driving: W to accelerate, S to reverse, A/D to steer, Space to brake"),
  I18N.L("F: 주먹. 사람이나 차를 치면 수배 별이 붙고 순찰차가 온다", "F: punch. Hitting people or cars earns wanted stars and patrol cars come"),
  I18N.L("셔틀 정류장에서 E: 셔틀 운전 아르바이트", "E at a shuttle stop: take a shuttle driving shift"));
window.KRPG.helpLines.push(I18N.L("멀티: 같은 방 코드를 넣은 친구와 같은 캠퍼스에서 논다(방마다 16명)", "Online: play on the same campus with friends who enter the same room code (16 per room)"));
