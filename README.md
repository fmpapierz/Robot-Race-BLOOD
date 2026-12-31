# Robot Race – Blood version

The Chicago Robot Race, with its driving engine written in [Blood](https://github.com/anomalyco/blood) and compiled to WebAssembly.
Play it: open `index.html` (one file, everything is in it) or the GitHub Pages address of this repository.

It is the same game as the first version, on purpose: the same main menu, music, sounds, multiplayer, chat, voice, night, winter, maps, leaderboard, tutorial and developer menu.
What is different is underneath:

| Written in Blood (`engine/`) | |
|---|---|
| `ground.blood` | what is under any point of the track: roads, platforms, belts, tiles, bridges |
| `body.blood` | the car as a rigid body: springs, tyres, guard rails, shell, posts, walls, the swinging axes |
| `trees.blood` | the nearest wall, roof or beam out of 1.3 million triangles of the town |
| `hands.blood` | motors, boost tank, drift, jumps, and the Rocket League way of driving |
| `bump.blood` | car against car |
| `vec.blood`, `math.blood`, `car.blood`, `io.blood`, `root.blood`, `host.blood` | the sums, the car's numbers, and what the page may ask |

The pictures, menus and the network are the first version's own code, untouched. `web/bridge.js` is the door between the two.

## Its own lobbies, leaderboard and admin

Players of this version meet each other, not the players of the first version. Its administrator's site is [Robot-Admin-Blood](https://github.com/fmpapierz/Robot-Admin-Blood).
Settings, name and best times are taken over from the first version the first time this one is opened in the same browser, and are its own from then on.

## Making it

`build.sh` checks and builds the engine (`BLOOD_BIN` is the folder with the `blood` program), `tools/mkblood.py <the first version's index.html>` makes `out/index.html`.

## Is it really the same?

`test/same.py` opens both games side by side, throws both cars about the track in the same way, presses the same keys, and compares position, speed and spin after every tick, to the last digit.
Any difference at all stops it.
