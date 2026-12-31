#!/usr/bin/env python3
"""The one list of what the page and the engine tell each other. Writes engine/io.blood (where each number stands), engine/car.blood (the car and its settings, read from and written to that list) and web/io.js."""
import os,re
root=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def snake(a): return re.sub(r'([a-z0-9])([A-Z])',r'\1_\2',a).lower()
# the car: n number, b yes/no, v point, q turn, g four yes/no
CAR="""p:v q:q v:v w:v uL uR gr:g ng nG:v gx gz sv:v tick gv spd flyS:b flyv:v fh drift:b dGrip airCtl:b rlOn:b rlVr:v rlVrSet:b rlVrOk:b movHit calm:b hasCeil:b ceil clr
onTrack hasTouch:b touchY time otT axeHit inAx:b sHit sLow:b sLowY wall rail corner railTop belly jumps jumpCd jumpWas:b jHold airT boost lock:b unl:b boosting:b svOff:b st skS offA vmx boostT pushT
rJumped:b rSecond:b rHold rHoldOn:b rAirT rTsg rLock rFlip:b rFlipT rFax:v rFlipCd rHopCd rPrev:b rWasG:b rTouchT ax:v ay:v az:v qi:q low:b hits thr tr trIn pit roll""".split()
# the settings: only read by the engine
SET="""kW:b kS:b kA:b kD:b kBoost:b kJump:b kDrift:b kGf kGt kTt kGp
cRl cSteer cAccel cDSteer cDGripF cDGripR cArcade:b cVTrack cVOff cAcc cDamp cDrift:b
mass com hx hz y0 y1 wr wt iner:v mu spring damper vmax vturn
chp rsh railsOn:b cw rt deck flr tx0 tx1 tz0 tz1 solidOn:b axLen rlPace c35 s35 c65 s65 nBelly dt nPost nFn nRail nBar nBlade nAll""".split()
BLOCKS=[("ans",16),("axInv",16),("axDir",3),("post",9*96),("fn",38*128),("rails",16*32),("bar",18*40),("blade",17*16),("probe",8*24),("shell",8*128),("ball",9*12),("bump",25)]
N={"n":1,"b":1,"v":3,"q":4,"g":4}; T={"n":"f64","b":"bool","v":"engine.vec.V3","q":"engine.vec.Quat","g":"[bool; 4]"}
o=0; at=[]
def parse(L):
    r=[]
    for a in L:
        n,_,t=a.partition(":"); r.append((n,t or "n"))
    return r
car=parse(CAR); sett=parse(SET); names=set()
where={}
for n,t in car+sett:
    assert snake(n) not in names,n; names.add(snake(n)); where[n]=o; at.append((n,o)); o+=N[t]
for n,k in BLOCKS:
    assert snake(n) not in names,n; names.add(snake(n)); at.append((n,o)); o+=k
W="Written by tools/io.py: do not change it here."
io=[f"/// Where each block of numbers stands in the list that the page and the engine share. {W}","namespace engine.io",""]
for n,x in at:
    if n in dict(BLOCKS): io.append(f"pub const {snake(n).upper()}: u64 = {x}")
io.append(f"pub const ROOM: u64 = {o}")
open(root+"/engine/io.blood","w").write("\n".join(io)+"\n")
def rd(t,x):
    return {"n":f"l[{x}]","b":f"l[{x}] != 0.0","v":f"engine.vec.v3(l[{x}], l[{x+1}], l[{x+2}])","q":f"engine.vec.Quat {{ x: l[{x}], y: l[{x+1}], z: l[{x+2}], w: l[{x+3}] }}","g":f"[l[{x}] != 0.0, l[{x+1}] != 0.0, l[{x+2}] != 0.0, l[{x+3}] != 0.0]"}[t]
def wr(n,t,x):
    c="c."+snake(n)
    return {"n":[f"l[{x}] = {c}"],"b":[f"l[{x}] = engine.vec.b2f({c})"],"v":[f"l[{x+i}] = {c}.{k}" for i,k in enumerate("xyz")],"q":[f"l[{x+i}] = {c}.{k}" for i,k in enumerate("xyzw")],"g":[f"l[{x+i}] = engine.vec.b2f({c}[{i}])" for i in range(4)]}[t]
c=[f"/// The car and its settings as the engine holds them. {W}","namespace engine.car",""]
def struct(name,doc,L,save):
    c.extend([f"/// {doc}","@derive(Copy)",f"pub struct {name} {{"]+[f"    {snake(n)}: {T[t]}" for n,t in L]+["}",""])
    c.extend([f"/// Reads it from the shared list.",f"pub fn {name.lower()}_from(l: [f64]) -> {name} {{",f"    {name} {{"]+[f"        {snake(n)}: {rd(t,where[n])}" for n,t in L]+["    }","}",""])
    if save: c.extend([f"/// Writes it back.",f"pub fn {name}.save(c: {name}, mut l: [f64]) {{"]+["    "+q for n,t in L for q in wr(n,t,where[n])]+["}",""])
struct("Car","The car: its body, its wheels, its jump, its boost, and what it touched in the last tick.",car,True)
struct("Set","What the page has set: the driver's hands, the handling, the car's sizes, the track's.",sett,False)
open(root+"/engine/car.blood","w").write("\n".join(c))
js=["/* Where each number stands in the list that the page and the engine share. Written by tools/io.py. */","const IO = {"]+[f"  {n}: {x}," for n,x in at]+[f"  ROOM: {o} }};"]
os.makedirs(root+"/web",exist_ok=True); open(root+"/web/io.js","w").write("\n".join(js)+"\n"); print(len(at),"names,",o,"numbers")
