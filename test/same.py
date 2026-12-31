#!/usr/bin/env python3
"""The game this version was made from and the Blood version, side by side: the same hands on the keys, the same throws on the track, tick by tick, compared to the last digit.
   usage: same.py [ticks] [seed] [mode]"""
import asyncio,json,sys
from playwright.async_api import async_playwright
T=int(sys.argv[1]) if len(sys.argv)>1 else 3000; SEED=int(sys.argv[2]) if len(sys.argv)>2 else 1; MODE=sys.argv[3] if len(sys.argv)>3 else "mix"; MAP=sys.argv[4] if len(sys.argv)>4 else "d2"
INIT="""(()=>{let s=12345;window.__seed=v=>{s=v>>>0};Math.random=()=>{s=(s+0x6D2B79F5)>>>0;let t=s;t=Math.imul(t^t>>>15,t|1);t^=t+Math.imul(t^t>>>7,t|61);return((t^t>>>14)>>>0)/4294967296};
 const q=[];window.requestAnimationFrame=f=>{q.push(f);return q.length};window.__q=q;
 let vt=0;window.__vt=v=>{vt=v};const p0=performance.now.bind(performance);window.__real=p0;try{localStorage.setItem('crr-def-d2','1');localStorage.setItem('rt_map','@MAP@')}catch(e){}})();""".replace('@MAP@',MAP)
RUN="""([T,SEED,MODE])=>{const d=window.__dbg,drv=d.drv,out=[],V=d.THREE.Vector3;window.__seed(77);
 let r=SEED*7919;const R=()=>{r=(r*1103515245+12345)&0x7fffffff;return r/0x7fffffff};
 if(d.SOLID.ensure)d.SOLID.ensure();const info=d.SOLID.info();
 performance.now=(()=>{let t=1e5;window.__adv=x=>{t+=x};return()=>t})();
 d.setDrive(true,true);const K=d.keys;const f64=new Float64Array(1),u32=new Uint32Array(f64.buffer);let h=2166136261;const mix=x=>{f64[0]=x;h=Math.imul(h^u32[0],16777619);h=Math.imul(h^u32[1],16777619)};
 const roads=d.SURF.filter(s=>s.type==='road');const C0=JSON.stringify(d.CFG);
 const throwCar=()=>{const s=roads[Math.floor(R()*roads.length)],i=Math.floor(R()*s.n),p=s.P[i],t=s.T[i];let hh=Math.atan2(-t.z,t.x),y=s.Y[i],x=p.x,z=p.z;const k=R();
   if(k<.25){y+=R()*3;hh+=R()*6}else if(k<.4){x+=(R()-.5)*8;z+=(R()-.5)*8;y+=R()*4}else if(k<.5){x=d.TBL.x0+R()*(d.TBL.x1-d.TBL.x0);z=d.TBL.z0+R()*(d.TBL.z1-d.TBL.z0);y=R()*12}else if(k<.7){const st=d.stations[Math.floor(R()*d.stations.length)];const q=new V();st.g.getWorldPosition(q);x=q.x+(R()-.3)*8;z=q.z+(R()-.5)*8;y=3+R()*3}
   d.setBody(x,y,z,hh,R()*6);if(R()<.3)drv.q.set(R()-.5,R()-.5,R()-.5,R()-.5).normalize();if(R()<.3)drv.w.set(R()*8-4,R()*8-4,R()*8-4);if(R()<.3)drv.v.set(R()*24-12,R()*10-5,R()*24-12)};
 const throwAxes=()=>{const ax=d.stations.find(q=>q.key==='axes').g,q=new V(R()*8,0,(R()-.5)*1.2);ax.localToWorld(q);const e=new V(1,0,0).transformDirection(ax.matrixWorld);d.setBody(q.x,3+R()*.6,q.z,Math.atan2(-e.z,e.x)+(R()-.5)*2,R()*4)};
 const O={p:new V(),q:new d.THREE.Quaternion(),v:new V(),w:new V(),ov:null,stuck:false};let bumps=0;
 const t0=window.__real();let tt=0;
 const eggs={bomb:()=>d.EGG.setHell(),planes:()=>d.EGG.setCrashed(),grid:()=>d.setGrid(6)};if(eggs[MODE.split('+')[1]]){eggs[MODE.split('+')[1]]();MODE='mix'}
 for(let n=0;n<T;n++){const dt=n%97===0?.05:n%13===0?.0123:1/60;window.__adv(dt*1000);
   if(MODE==='mix'||MODE==='axes'){if(n%180===0){if(R()<.2||MODE==='axes')throwAxes();else throwCar();if(n%720===0){d.CFG.rl=Math.floor(R()*3);d.CFG.arcade=R()<.7;drv.auto=R()<.5;drv.free=R()<.5;d.CFG.instant=R()<.5;drv.spd=R()<.3?1+R()*2:1;drv.unl=R()<.5;d.railH=R()<.3?.08:.16}}
     if(n%11===0){K.w=R()<.75;K.s=R()<.2;K.a=R()<.3;K.d=R()<.3;K.boost=R()<.35;K.jump=R()<.2;K.drift=R()<.1;K.gf=R()<.2?R()*2-1:0;K.gt=R()<.2?R()*2-1:0;K.gp=R()<.2?R()*2-1:0}
     if(n%720===500){drv.fly=true;drv.flyCol=true}if(n%720===640){drv.fly=false}}
   if(MODE==='cars'){if(n%40===0){const q=new V(R()*2.4-1.2,R()*.6-.3,R()*2.4-1.2);O.p.set(drv.p.x+q.x,drv.p.y-.38+q.y,drv.p.z+q.z);O.q.set(R()*.2,R()*2-1,R()*.2,R()*2-1).normalize();O.v.set(R()*8-4,0,R()*8-4);O.w.set(0,R()*4-2,0);O.ov=R()<.6?new V():null;O.stuck=R()<.2;if(R()<.2)O.ct=0}
     O.p.addScaledVector(O.v,dt);if(n%400===0){d.setBody(-9+R()*4,3,-1+R()*2,R()*6,R()*5);d.CFG.rl=R()<.5?1:0}K.w=R()<.8;K.a=R()<.3;const j=d.bumpCar(O,dt);if(j>0||O.ct===.25)bumps++;mix(j);mix(O.nx||0);mix(O.ct||0);mix(O.cd);if(O.ov){mix(O.ov.x);mix(O.ov.y);mix(O.ov.z)}}
   const a=window.__real();d.simTick(dt);if(d.SOLID.watch)d.SOLID.watch(dt);tt+=window.__real()-a;
   for(const v of[drv.p,drv.v,drv.w])mix(v.x),mix(v.y),mix(v.z);mix(drv.q.x);mix(drv.q.w);mix(drv.uL);mix(drv.boost);mix(drv.ng);mix(drv.onTrack);mix(drv.jumps);
   out.push([h>>>0,drv.p.x,drv.p.y,drv.p.z,drv.v.x,drv.v.y,drv.v.z,drv.w.x,drv.w.y,drv.w.z,drv.ng,drv.calm?1:0,(drv.dbg||{}).rail|0,(drv.dbg||{}).corner|0,d.SOLID.info().hits,drv.mode==='place'?1:0,drv.axeHit,drv.rlOn?1:0,drv.uL,drv.uR,drv.clr,drv.sHit||0])}
 return JSON.stringify({map:d.LAYOUT,surf:d.SURF.length,info,after:d.SOLID.info(),ms:tt/T,bumps,out,revived:d.ENG?d.ENG.revived:-1})}"""
async def one(p,which):
    b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
    pg=await b.new_page(viewport={"width":320,"height":200}); await pg.add_init_script(INIT)
    pg.on("pageerror",lambda e:print(which,"ERR",str(e)[:400])); pg.on("console",lambda m:print(which,m.type,m.text[:300]) if m.type=="error" and "ERR_" not in m.text and "WebSocket" not in m.text else None)
    await pg.route("**/*",lambda r: r.continue_() if "localhost" in r.request.url else r.abort())
    await pg.goto(f"http://localhost:8791/{which}/index.html")
    await pg.wait_for_function("window.__dbg&&window.__ready&&window.__dbg.SOLID",timeout=280000,polling=300); await pg.wait_for_timeout(3000)
    r=json.loads(await pg.evaluate(RUN,[T,SEED,MODE])); await b.close(); return r
async def main():
    async with async_playwright() as p:
        a,b=await asyncio.gather(one(p,"gt"),one(p,"gb"))
    print("still things",a["info"]["tris"],b["info"]["tris"],a["after"]["bH"],b["after"]["bH"],"revived",b["revived"]); print("map",a["map"],b["map"],"surfaces",a["surf"]); print("bumps",a["bumps"],b["bumps"]); print("ms a tick: old %.3f blood %.3f"%(a["ms"],b["ms"]))
    for i,(x,y) in enumerate(zip(a["out"],b["out"])):
        if x!=y: print("DIFFERENT at tick",i,"\n old  ",x,"\n blood",y); 
        if x!=y: print(" before",a["out"][i-1] if i else None); sys.exit(1)
    o=a["out"]; print("the same to the last digit in",len(o),"ticks | in the air",sum(1 for x in o if x[10]==0),"rail hits",sum(1 for x in o if x[12]),"shell",sum(1 for x in o if x[13]),"still things near",sum(1 for x in o if x[14]),"hit",sum(1 for x in o if x[21]>0),"axes",len(set(x[16] for x in o)),"placed",sum(x[15] for x in o),"rocket",sum(x[17] for x in o))
asyncio.run(main())
