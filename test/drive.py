"""drives a car along given lines at several places on the track: drive.py <folder>   (does it get through, does it touch anything, does it stay on the road)"""
import asyncio,json,sys; sys.path.insert(0,'/home/claude/bgame/test')
src=open('/home/claude/bgame/test/same.py').read(); INIT=src.split('INIT="""')[1].split('""".replace')[0].replace('@MAP@','d2')
from playwright.async_api import async_playwright
RUN="""(W)=>{const d=window.__dbg,drv=d.drv,V=d.THREE.Vector3,K=d.keys,res=[];if(d.SOLID.ensure)d.SOLID.ensure();performance.now=(()=>{let t=1e5;window.__adv=x=>{t+=x};return()=>t})();d.setDrive(true,true);drv.auto=false;
 const f=new V();
 const go=(line,spd,off,tag,each)=>{const L=line.map((p,i)=>{const a=line[Math.max(0,i-1)],b=line[Math.min(line.length-1,i+1)],l=Math.hypot(b[0]-a[0],b[1]-a[1])||1;return [p[0]-(b[1]-a[1])/l*off,p[1]+(b[0]-a[0])/l*off]});
  const h0=Math.atan2(-(L[1][1]-L[0][1]),L[1][0]-L[0][0]);d.setBody(L[0][0],((d.surfaceAt(L[0][0],L[0][1],tag.includes('wheel')?4.7:3.4)||{}).y||3)+.02,L[0][1],h0,spd);let k=0,touch=0,off2=0,minv=99,n=0,dead=0;drv.hold=false;
  for(;n<1500;n++){window.__adv(1000/60);let bd=1e9;for(let i=k;i<Math.min(L.length,k+12);i++){const q=Math.hypot(L[i][0]-drv.p.x,L[i][1]-drv.p.z);if(q<bd){bd=q;k=i}}if(k>=L.length-2)break;
   let j=k,al=0;while(j<L.length-1&&al<1.6+spd*.12){al+=Math.hypot(L[j+1][0]-L[j][0],L[j+1][1]-L[j][1]);j++}f.set(1,0,0).applyQuaternion(drv.q);const dx=L[j][0]-drv.p.x,dz=L[j][1]-drv.p.z,cr=f.x*dz-f.z*dx,dt=f.x*dx+f.z*dz,an=Math.atan2(cr,dt);
   for(const q in K)K[q]=typeof K[q]==='number'?0:false;K.gt=Math.max(-1,Math.min(1,-an*2.6));const v=Math.hypot(drv.v.x,drv.v.z);K.gf=v<spd?Math.min(1,(spd-v)*.8+.25):v>spd+1?-.5:0;if(each)each(n);const x0=drv.p.x,z0=drv.p.z;d.simTick(1/60);
   if((drv.dbg||{}).rail)touch++;if(v<minv&&n>20)minv=v;if(bd>1.2)off2++;if(v<.25&&n>40){if(++dead>90)break}else dead=0;if(drv.p.y<2.5)return tag+': FELL at '+drv.p.x.toFixed(1)+','+drv.p.z.toFixed(1)}
  return tag+(k>=L.length-2?': through':': STOPPED at '+drv.p.x.toFixed(1)+','+drv.p.z.toFixed(1))+' ticks '+n+' rail '+touch+' slowest '+minv.toFixed(1)+' off the line '+off2};
 const wk=d.stations.find(q=>q.key==='wacker'),roads=d.SURF.filter(s=>s.type==='road'),near=(p,x,z,r)=>Math.hypot(p.x-x,p.z-z)<r;
 const lanes=roads.filter(s=>near(s.P[0],3.6,26.2,3.4)&&near(s.P[s.n-1],18.4,38.7,3.4)).map(s=>s.P.slice(0,s.n).map(p=>[p.x,p.z]));res.push('lanes '+lanes.length);
 if(W.includes('lanes'))for(let i=0;i<lanes.length;i++)for(const open of [1,0]){let ok=[];const c=[];for(let li=0;li<4;li++){ }
   for(const off of open?[-.3,-.15,0,.15,.3]:[0,.3])for(const sp of [3,9]){const L0=lanes[i],a=L0[0],b=L0[4],l=Math.hypot(b[0]-a[0],b[1]-a[1]),ux=(b[0]-a[0])/l,uz=(b[1]-a[1])/l,L=[];for(let q=11;q>0;q--)L.push([a[0]-ux*q*.25,a[1]-uz*q*.25]);L.push(...L0.slice(0,Math.floor(L0.length*.92)));
     ok.push(go(L,sp,off,'lane '+i+(open?' open':' shut')+' off '+off+' v '+sp,()=>{wk.prog=1;wk.open=open?W.map[i]:(W.map[i]+1)%4}))}res.push(...ok)}
 if(W.includes('bends')){const X=W.lines;for(const [nm,L] of Object.entries(X))for(const off of [-1.2,-.8,-.4,0,.4,.8,1.2])for(const sp of [4,9])res.push(go(L,sp,off,nm+' off '+off+' v '+sp))}
 return res}"""
import math
def spl(P,n=14):
    o=[]
    for i in range(len(P)-1):
        p0,p1,p2,p3=P[max(0,i-1)],P[i],P[i+1],P[min(len(P)-1,i+2)]
        for k in range(n):
            t=k/n; o.append([.5*((2*p1[a])+(-p0[a]+p2[a])*t+(2*p0[a]-5*p1[a]+4*p2[a]-p3[a])*t*t+(-p0[a]+3*p1[a]-3*p2[a]+p3[a])*t**3) for a in(0,1)])
    return o+[P[-1]]
R=6.27; ar=lambda a0,a1,r=4.2:[[11.7+r*math.cos(math.radians(a)),-22.6+r*math.sin(math.radians(a))] for a in range(a0,a1,(1 if a1>a0 else -1)*15)]
LINES={"into and round (left)":spl([[3.4,-30],[3.4,-26],[4.6,-21.5]]+ar(140,40)+[[17.2,-22.4],[19.5,-21.2],[20.3,-19],[20.3,-14],[20.3,-10]]),
 "over the top":spl([[3.4,-30],[3.4,-26.5],[5.2,-24.2]]+ar(200,310)+[[18.3,-24.2],[20,-21.5],[20.3,-19],[20.3,-14],[20.3,-10]]),
 "after the wheel":spl([[20.3,11.6],[20.3,13],[19.6,16],[17.4,17.4],[15.2,16.6],[13.5,14.4]]),
 "after the lanes":spl([[15.6,35.6],[17.9,38],[19.6,40.8],[19.9,43.5],[18.2,45.6],[15,46],[10,46]]),
 "after the sliding bridge":spl([[-12.5,46],[-16,45.9],[-18.6,44.4],[-19.4,41.5],[-19.4,38]])}
async def main():
    W=sys.argv[2] if len(sys.argv)>2 else 'lanes,bends'
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"]); pg=await b.new_page(viewport={"width":320,"height":200}); await pg.add_init_script(INIT); pg.on("pageerror",lambda e:print("ERR",str(e)[:400]))
        await pg.route("**/*",lambda r: r.continue_() if "localhost" in r.request.url else r.abort()); await pg.goto(f"http://localhost:8791/{sys.argv[1]}/index.html"); await pg.wait_for_function("window.__dbg&&window.__ready&&window.__dbg.SOLID",timeout=280000,polling=300); await pg.wait_for_timeout(3000)
        for m in ([0,1,2,3],):
            r=await pg.evaluate("a=>{const W=Object.assign([...a.w],{map:a.m,lines:a.l});return ("+RUN+")(W)}",{"w":W.split(','),"m":m,"l":LINES}); [print(x) for x in r]
        await b.close()
asyncio.run(main())
