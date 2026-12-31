#!/bin/bash
# the Blood version to its two repositories: tools/pub.sh "commit title"      (first: build.sh, mkblood.py, the tests)
set -e
FOOT=$'\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01RLj1Cd3YwkAELnKRDGC241'
G="git -c user.name=fmpapierz -c user.email=fmpapierz@users.noreply.github.com"; B=/home/claude/bgame; R=/home/claude/robot-race-blood; A=/home/claude/robot-admin-blood; O=/home/claude/wrightrobot; OA=/home/claude/robot-admin
cd $R; git checkout -q -B main 2>/dev/null || true
cp $B/out/index.html $B/out/version.json $B/README.md .; cp $O/manifest.webmanifest .; mkdir -p icons; cp $O/icons/* icons/; touch .nojekyll
for d in engine web tools test; do rm -rf $d; mkdir $d; cp $B/$d/*.* $d/; done; cp $B/build.sh .; mkdir -p build; cp $B/build/engine.wasm build/
$G add -A && $G commit -q -m "$1$FOOT" && git push -q -u origin main && git push -q origin main:gh-pages && echo "Robot-Race-BLOOD $(git log --oneline | head -1)"
cd $A; git checkout -q -B main 2>/dev/null || true
cp $B/out/index.html game.html; cp $B/out/version.json .; cp $OA/admin-key.json .; mkdir -p memes; cp $OA/memes/* memes/; touch .nojekyll
python3 - "$OA" <<'P'
import sys
s = open(sys.argv[1] + '/index.html', encoding='utf-8').read()
for a, b in (('<title>Robot Race – Admin</title>', '<title>Robot Race Blood – Admin</title>'), ('<small>Chicago Robot Race</small>', '<small>Chicago Robot Race · Blood</small>')):
    assert s.count(a) == 1, a; s = s.replace(a, b)
open('index.html', 'w', encoding='utf-8').write(s)
r = open(sys.argv[1] + '/README.md', encoding='utf-8').read()
a = "# Robot Race – Admin\n\nThe administrator's console for the Chicago Robot Race game."; assert r.count(a) == 1
r = r.replace(a, "# Robot Race Blood – Admin\n\nThe administrator's console for the [Blood version](https://github.com/fmpapierz/Robot-Race-BLOOD) of the Chicago Robot Race. It is the same site as [Robot-Admin](https://github.com/fmpapierz/Robot-Admin), with the same password, but it sees and governs only the lobbies, players and leaderboard of the Blood version.")
open('README.md', 'w', encoding='utf-8').write(r)
P
$G add -A && $G commit -q -m "$1$FOOT" && git push -q -u origin main && git push -q origin main:gh-pages && echo "Robot-Admin-Blood $(git log --oneline | head -1)"
