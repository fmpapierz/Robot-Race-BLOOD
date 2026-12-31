"""where the time goes in the explosions: every picture's own work (drawing itself switched off), the long ones with what they did, and every program made for the graphics card on the way"""
import asyncio,sys,json; sys.path.insert(0,'/home/claude/bgame/test'); from pg import *
U='http://localhost:8791/'+(sys.argv[1] if len(sys.argv)>1 else 'old/'); KIND=sys.argv[2] if len(sys.argv)>2 else 'nuke'; SEC=int(sys.argv[3]) if len(sys.argv)>3 else 60
INIT="""(()=>{const P=WebGL2RenderingContext.prototype;for(const k of['drawElements','drawArrays','drawElementsInstanced','drawArraysInstanced','drawRangeElements']){const f=P[k];P[k]=function(...a){if(window.__nodraw)return;return f.apply(this,a)}}
 window.__link=[];const l=P.linkProgram;P.linkProgram=function(p){window.__link.push(performance.now());return l.call(this,p)};const b=P.bufferData;window.__up=0;P.bufferData=function(t,d,...r){window.__up+=(d&&d.byteLength)||0;return b.call(this,t,d,...r)};
 for(const k of['texImage2D','texSubImage2D']){const f=P[k];P[k]=function(...a){const t=performance.now();const r=f.apply(this,a);window.__tex=(window.__tex||0)+performance.now()-t;return r}}
 const R=window.requestAnimationFrame.bind(window);window.__fr=[];window.requestAnimationFrame=f=>R(t=>{const a=performance.now(),n=window.__link.length,u=window.__up,x=window.__tex||0;f(t);const e=performance.now()-a;if(window.__rec&&(e>40||window.__link.length>n))window.__fr.push([Math.round(a-window.__rec),Math.round(e),window.__link.length-n,Math.round((window.__up-u)/1e5)/10,Math.round((window.__tex||0)-x)])});})()"""
async def main():
    async with async_playwright() as p:
        b=await browser(p); c=await b.new_context(viewport={'width':900,'height':500}); await c.add_init_script(INIT); g=await page(b,U,ctx=c,name='F'); print(await enter(g))
        await g.evaluate("document.querySelector('#mSP').click()"); await g.wait_for_timeout(2500)
        if await g.evaluate("!!document.querySelector('#mName')"): await g.evaluate("document.querySelector('#mOk').click()"); await g.wait_for_timeout(2000)
        await g.evaluate("window.__nodraw=true;document.querySelector('#mGo').click()")
        for i in range(80):
            await g.wait_for_timeout(1000)
            if await g.evaluate("window.__dbg.drv.on&&!window.__dbg.drv.hold&&window.__dbg.simT>1"): break
        await g.wait_for_timeout(8000); cd=await c.new_cdp_session(g); await cd.send('Profiler.enable'); await cd.send('Profiler.setSamplingInterval',{'interval':1000}); await cd.send('Profiler.start'); p0=await g.evaluate('performance.now()')
        print('programs before',await g.evaluate("window.__dbg.renderer.info.programs.length")); print("started",await g.evaluate("k=>{window.__rec=performance.now();const A=window.__dbg.CITY.AIR,d=window.__dbg;if(k==='plane'){const P=d.PILOT;P.start();const b=d.PILLARS.filter(p=>p.city&&p.y1-p.y0>3&&p.hx>.5&&p.hz>.5)[window.__bn=(window.__bn||0)+3];P.st.v.set(3,0,1);P.st.p.set(b.x,(b.y0+b.y1)/2,b.z);return [b.x,b.z,b.y1]}return [window.__dbg.EGG.trigger(k),window.__dbg.EGG.crashed,A&&A.planes.length]}",KIND)); await g.wait_for_timeout(SEC*1000)
        pr=(await cd.send('Profiler.stop'))['profile']; fr=await g.evaluate("window.__fr"); print('programs after',await g.evaluate("window.__dbg.renderer.info.programs.length"),'film over',await g.evaluate("!window.__dbg.EGG.on"))
        for f in fr: print('at %.1fs took %d ms, programs %d, MB sent %.1f, pictures %d ms'%(f[0]/1000,f[1],f[2],f[3],f[4]))
        # who was busy in the long pictures
        N={n['id']:n for n in pr['nodes']}; par={c:n['id'] for n in pr['nodes'] for c in n.get('children',[])}; t=pr['startTime']; tot={}; own={}
        off=None
        for s,dt in zip(pr['samples'],pr['timeDeltas']):
            t+=dt; seen=set(); k=s
            while k:
                n=N[k]['callFrame']; nm=n['functionName'] or '(anon)'; key=f"{nm}:{n['lineNumber']}:{n['columnNumber']}"
                if key not in seen: seen.add(key); tot[key]=tot.get(key,0)+dt
                k=par.get(k)
        json.dump(pr,open('/tmp/prof.json','w'))
        rec=await g.evaluate('window.__rec'); T=pr['startTime']; ev=[]; t=T
        for q,dt in zip(pr['samples'],pr['timeDeltas']): t+=dt; ev.append(((t-T)/1000+p0,q,dt))
        for f in sorted([f for f in fr if f[1]>=90],key=lambda f:-f[1])[:14]:
            a=f[0]+rec; w={}
            for tm,q,dt in ev:
                if a<=tm<=a+f[1]:
                    seen=set(); k=q
                    while k:
                        n=N[k]['callFrame']; key=f"{n['functionName'] or '(anon)'}:{n['lineNumber']}"
                        if key not in seen: seen.add(key); w[key]=w.get(key,0)+dt
                        k=par.get(k)
            print('--- at %.1fs %d ms (%d programs):'%(f[0]/1000,f[1],f[2]),', '.join(f'{k} {round(v/1000)}' for k,v in sorted(w.items(),key=lambda q:-q[1])[3:26]))
        print(g.errs); await b.close()
asyncio.run(main())
