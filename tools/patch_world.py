"""Takes the world code of the game this version was made from, and puts the Blood engine where its own driving code was. Every place is looked for exactly once, or this stops."""
import re, base64
def one(s, a, b, what=None):
    n = s.count(a); assert n == 1, (n, (what or a)[:140]); return s.replace(a, b)
def cut(s, a, b, new):
    """from the start of `a` up to the start of `b`"""
    assert s.count(a) == 1, (s.count(a), a[:120]); i = s.index(a); j = s.index(b, i + len(a)); return s[:i] + new + s[j:]
def patch(w, root):
    wasm = base64.b64encode(open(root + '/build/engine.wasm', 'rb').read()).decode()
    io = open(root + '/web/io.js').read().rstrip(); bridge = open(root + '/web/bridge.js').read().rstrip()
    # the ground: the engine's answer
    w = cut(w, "function surfaceAt(x, z, yRef) {", "// ---------- road builder ----------", "const surfaceAt = (x, z, yRef) => ENG.at(x, z, yRef);\n\n" + f'const ENGINE_B64 = "{wasm}";\n' + io + "\n" + bridge + "\n\n")
    w = one(w, "Math.abs(x - cx) <= hx && Math.abs(z - cz) <= hz, o);", "Math.abs(x - cx) <= hx && Math.abs(z - cz) <= hz, { ...o, rect: [hx, hz, cx, cz] });")
    w = one(w, "x * x + z * z <= R * R, o);", "x * x + z * z <= R * R, { ...o, disc: R * R });")
    # the fixed guard rails, in the order they are found
    w = one(w, "const RAILG = new Map(), DRAILS = [], rkey", "const RAILG = new Map(), RAILSEG = [], DRAILS = [], rkey")
    w = one(w, "k === 0, k + 2 === ln.length];\n", "k === 0, k + 2 === ln.length]; RAILSEG.push(sg);\n")
    w = one(w, "PILG = new Map(), PN = [], PFOOT = [[1, 1], [1, -1], [-1, 1], [-1, -1], [1, 0], [-1, 0], [0, 1], [0, -1]];", "PILG = new Map();")
    # the rigid body's helpers, and the ground probes
    w = cut(w, "function invI(t, out) {", "const lowPlane = (x, z, y) =>", "/* (what the car's points stand on, read back from the engine after every tick) */\nconst GP = Array.from({ length: 4 * WS }, () => new ENG.probe()), GB = BODY.map(() => new ENG.probe());   // GP: six points on each tyre (two along its lowest line, four up its front and back); GB: the body points\n")
    w = cut(w, "// six points on wheel i (a short cylinder)", "function setAxes() {", "const C35 = Math.cos(.61), S35 = Math.sin(.61), C65 = Math.cos(1.13), S65 = Math.sin(1.13);\n")
    w = one(w, "], BLR = [], BLN = 100, BLC = [new V3(0, -2.383, 0), new V3(0, -1.05, 0)], BLRAD = [0.719, 0.814];", "], BLR = [], BLN = 100;")
    w = cut(w, "// the car as the axes see it, measured from its own model", "const _svS = new THREE.Vector3()", "ENG.open(Float64Array.from([BODY.length, BOXC.length, BLKP.length, BLADE.length, BLN, ...[...WLOC, ...BODY, ...BOXC, ...BLKP, ...BLADE].flatMap(v => [v.x, v.y, v.z]), ...BLR]), Float64Array.from(RAILSEG.flat().map(Number)), DRAILS.reduce((n, d) => n + d.lines.length, 0));\n")
    w = cut(w, "const _svS = new THREE.Vector3()", "// guard rails are low bumps that a tyre rolls up and over.", "drv.sv = new THREE.Vector3();\n")
    w = cut(w, "function railLift(x, y, z, wide) {", "function roadHop() {", "\n")
    # car against car
    w = cut(w, "const _b1 = new V3(), _b2 = new V3(), _b3 = new V3(), _b4 = new V3(), _b5 = new V3(), _bq = new THREE.Quaternion(), ZERO3 = new V3();", "// ---------- the wide start (the game, with several players) ----------", "const bumpCar = (o, dt) => drv.on && drv.mode === "+'"drive"'+" ? ENG.bump(o, dt) : (o.cd = Math.max(0, (o.cd || 0) - dt), 0);   /* (engine/bump.blood) */\n")
    # Rocket League's handling
    w = cut(w, "const RLU = 1.36 / 1.18, RLC = {", "function driveTick(dt) {", "const RLU = 1.36 / 1.18, RLPACE = CP.vmax * 1.3 / (14.1 * RLU);   /* (all of the above: engine/hands.blood) */\n")
    w = cut(w, "  const f = clamp((keys.w ? 1 : 0) - (keys.s ? 1 : 0) + (keys.gf || 0), -1, 1), tr0", "  /* (round 103) AND IF IT STILL SITS THERE", "  const { f, low } = ENG.drive(dt); if (ENG.trace) ENG.trace(f, low);\n")
    # the still things
    w = one(w, " near(A) all", "", "x") if False else w
    w = cut(w, "  const C = SPH.map(() => ({ on: false", "  let A = null, B = null;", "")
    w = one(w, "const finish = (pos, k, list, ends) => {", "const finish = (pos, k, list, ends) => { const H = finish0(pos, k, list, ends); ENG.keep(H); return H; }, finish0 = (pos, k, list, ends) => {")
    w = one(w, "EX.length = 0; const M = build(all);", "EX.forEach(ENG.letGo); EX.length = 0; const M = build(all);")
    w = cut(w, "  const hit = { point: new V3(), distance: 0, faceIndex: 0 }, best = {", "  S.dbg = () =>", "  const meshIdx = (H, f) => { f = Math.floor(H.geo.index.getX(f * 3) / 3); const e = H.ends; let lo = 0, hi = e.length - 1; while (lo < hi) { const m = (lo + hi + 1) >> 1; if (e[m] <= f) lo = m; else hi = m - 1; } return lo; };\n  S.ask = near => { near(raceOnly() ? TR : A, null); for (const h of BS) near(h, h.box); for (const h of EX) near(h, null); };   /* (the search itself: engine/trees.blood) */\n")
    w = one(w, "({ A, B, TR, BS, EX, C, surfaceAt });", "({ A, B, TR, BS, EX, surfaceAt });")
    w = cut(w, "  S.last = []; const rec = (H, f, pt) =>", "  /* (round 83) all of it let go again", "")
    w = one(w, "for (const H of [A, ...BS, ...EX]) if (H && H.geo) H.geo.dispose();", "for (const H of [A, TR, ...BS, ...EX]) if (H && H.geo) { H.geo.dispose(); ENG.letGo(H); }")
    w = one(w, "  /* (round 129) */ S.lighten = () => {", "  S.letGo = H => ENG.letGo(H);\n  /* (round 129) */ S.lighten = () => {")
    w = one(w, "window.__dbg = { RAILG,", "window.__dbg = { ENG, RAILG,")
    return w
