#!/usr/bin/env python3
"""The Blood version of the game: the newest single-file game with its driving exchanged for the engine written in Blood (patch_world.py), and with a memory, a network
name and an administrator's site of its own, so that the two versions never get in each other's way. Everything else in the file stays as it is, letter for letter.
   mkblood.py [source html]    -> out/index.html, out/version.json"""
import hashlib, json, os, re, sys
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, root + '/tools'); from patch_world import patch, one
src = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/wrightrobot/index.html'
s = open(src, encoding='utf-8').read(); T = '<script type="module" onerror="window.__bootErr && __bootErr()">'
assert s.count('\n' + T) == 2, s.count(T); head, world, game = s.split('\n' + T)
# the driving
world = patch(world, root)
# the second part of the program waits for the first one, should the first have had to wait for the engine (only in browsers from before 2023)
i = world.rindex('</script>'); world = world[:i] + '\nwindow.__worldIn();\n' + world[i:]
game = '\nif (window.__worldGo) await window.__worldGo;\n' + game
# a memory of its own in the browser (both games live on the same site, and the browser keeps one memory for a site)
MEM = '''<script>
/* (31 Dec 2026) THE BLOOD VERSION lives on the same site as the first one, and a browser keeps one memory for a site. So what the game itself writes down (settings, name, results, the lobby, the
   administrator's list) gets names of its own here, and the two games never change each other's. The first time it is opened it takes over the settings, the name and the best times you already have.
   The map (rt_...) stays shared, as it always was between the game and the 3D model: a mechanism or a building moved there is moved here too.
   And the page's second program starts when the first one is through (it may have to wait a moment for the engine) */
(function () { try { var L = window.localStorage, own = /^crr-/, P = "blood:"; if (L.getItem(P + "in") !== "1") { for (var i = 0, K = []; i < L.length; i++) K.push(L.key(i)); K.forEach(function (k) { if (/^crr-(set|name|org|best|gfx|music|tut|axside|bag|intro-last|dev-pos|hint-.*|def-.*)$/.test(k)) L.setItem(P + k, L.getItem(k)); }); L.setItem(P + "in", "1"); }
  } catch (e) { own = /^crr-/; P = "blood:"; } var S = window.Storage && Storage.prototype; if (S) ["getItem", "setItem", "removeItem"].forEach(function (n) { var f = S[n]; S[n] = function (k, v) { k = own.test(k) ? P + k : k; return n === "setItem" ? f.call(this, k, v) : f.call(this, k); }; }); })();
window.__worldGo = new Promise(function (go) { window.__worldIn = function () { window.__worldGo = null; go(); }; });
</script>
'''
k = head.index('<script>\n'); head = head[:k] + MEM + head[k:]
# its own lobbies, its own leaderboard, its own administrator
game = one(game, 'chirobotrace/v1/', 'chirobotrace-blood/v1/')
game = one(game, r'/\/robot-admin\//i.test(location.pathname)', r'/\/robot-admin-blood\//i.test(location.pathname)')
game = one(game, 'https://fmpapierz.github.io/Robot-Admin/memes/', 'https://fmpapierz.github.io/Robot-Admin-Blood/memes/')
game = one(game, 'https://fmpapierz.github.io/Robot-Admin/admin-key.json', 'https://fmpapierz.github.io/Robot-Admin-Blood/admin-key.json')
s = head + '\n' + T + world + '\n' + T + game
m = re.findall(r'window\.GAME_BUILD = "([0-9a-f]{12})"', s); assert len(m) == 1 and s.count(m[0]) == 1, m
new = hashlib.sha256(('blood' + s.replace(m[0], '')).encode()).hexdigest()[:12]; s = s.replace(m[0], new)
os.makedirs(root + '/out', exist_ok=True); open(root + '/out/index.html', 'w', encoding='utf-8').write(s); json.dump({"build": new}, open(root + '/out/version.json', 'w'))
print('blood game', len(s.encode()), 'bytes; made from', m[0], '-> build', new)
