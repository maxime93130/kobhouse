/* Blunder Academy, boss 01: Master Halloran. Move-choice layer on top of the engine's candidate list.
   All tuning lives in CHAIRS. cp values are from Halloran's point of view. */
var CHAIRS = {
  oak:   {name: 'Oak',   depth: 2, multipv: 10, window: 190, slip: 0.24, slipWindow: 520, greed: 0.75, mateSight: 1, seal: 'MOSS'},
  iron:  {name: 'Iron',  depth: 3, multipv: 8,  window: 130, slip: 0.15, slipWindow: 380, greed: 0.88, mateSight: 2, seal: 'RUST'},
  crown: {name: 'Crown', depth: 5, multipv: 6,  window: 80,  slip: 0.08, slipWindow: 240, greed: 0.97, mateSight: 4, seal: 'GILT'}
};
var PV = {p: 1, n: 3, b: 3, r: 5, q: 9, k: 0};
function material(g, color) {
  var s = 0, b = g.board();
  for (var r = 0; r < 8; r++) for (var f = 0; f < 8; f++) { var p = b[r][f]; if (p && p.color === color) s += PV[p.type]; }
  return s;
}
function parseInfo(line) {
  var m = /multipv (\d+) score (cp|mate) (-?\d+).* pv (\S+)/.exec(line); if (!m) return null;
  var d = /^info depth (\d+)/.exec(line);
  var v = parseInt(m[3], 10), cp = m[2] === 'cp' ? v : (v > 0 ? 100000 - v : -100000 - v);
  return {depth: d ? +d[1] : 0, idx: +m[1], cp: cp, mate: m[2] === 'mate' ? v : 0, uci: m[4]};
}
/* g: chess.js game with Halloran (black) to move. cands: [{uci, cp, mate}] sorted best first. Returns a chess.js verbose move. */
function chooseMove(g, cands, chairKey, rnd) {
  rnd = rnd || Math.random;
  var C = CHAIRS[chairKey], legal = g.moves({verbose: true}), byUci = {};
  legal.forEach(function (m) { byUci[m.from + m.to + (m.promotion || '')] = m; });
  var pool = [];
  cands.forEach(function (c) { var m = byUci[c.uci]; if (m) pool.push({m: m, cp: c.cp, mate: c.mate}); });
  if (!pool.length) return legal[Math.floor(rnd() * legal.length)];
  pool.sort(function (a, b) { return b.cp - a.cp; });
  var best = pool[0];
  if (best.mate > 0 && best.mate <= C.mateSight) return best.m;            // he sees the mate
  var ahead = material(g, 'b') - material(g, 'w');
  // 1. Halloran takes whatever is left hanging: a capture the engine rates about as good as the best move
  var grabs = pool.filter(function (x) { return x.m.captured && x.cp >= best.cp - 30 && x.cp > -60; });
  if (grabs.length) {
    if (rnd() < C.greed) { grabs.sort(function (a, b) { return PV[b.m.captured] - PV[a.m.captured] || b.cp - a.cp; }); return grabs[0].m; }
    pool = pool.filter(function (x) { return grabs.indexOf(x) < 0; });      // he did not notice this time
    if (!pool.length) return grabs[0].m;
    best = pool[0];
  }
  // 2. Once five points up, he puts down his tea and plays the best move
  if (ahead >= 5) return best.m;
  // 3. Otherwise a quiet move near the top; sometimes a slip
  var win = rnd() < C.slip ? C.slipWindow : C.window, total = 0;
  var opts = pool.filter(function (x) { return x.cp >= best.cp - win; }).map(function (x) {
    var w = Math.exp(-(best.cp - x.cp) / (win / 2));
    var rank = parseInt(x.m.to[1], 10);
    if (!x.m.captured && rank <= 4) w *= 0.25;                               // he does not come to you
    if (x.m.san.indexOf('+') >= 0) w *= 0.25;                                // he does not start anything
    total += w; return {m: x.m, w: w};
  });
  var r = rnd() * total;
  for (var i = 0; i < opts.length; i++) { r -= opts[i].w; if (r <= 0) return opts[i].m; }
  return opts[opts.length - 1].m;
}
if (typeof module !== 'undefined') module.exports = {CHAIRS: CHAIRS, parseInfo: parseInfo, chooseMove: chooseMove, material: material, PV: PV};
