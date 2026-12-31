"""what a frame costs on a phone: perf.py <folder> <land|port> [seconds] [level]   (an iPhone's screen and touch; drawing itself switched off: this is the processor's share, draw calls and triangles besides)"""
import asyncio,sys,json; sys.path.insert(0,'/home/claude/bgame/test'); from pg import *
U='http://localhost:8791/'+sys.argv[1]; L=sys.argv[2]=='land'; SEC=int(sys.argv[3]) if len(sys.argv)>3 else 25; LEV=int(sys.argv[4]) if len(sys.argv)>4 else 3
INIT="""(()=>{const P=WebGL2RenderingContext.prototype;window.__gl={};{const ge=HTMLCanvasElement.prototype.getContext;HTMLCanvasElement.prototype.getContext=function(...a){const g=ge.apply(this,a);if(g&&g.getExtension&&!g.__mx){g.__mx=1;const x=g.getExtension("WEBGL_multi_draw");if(x){const f=x.multiDrawElementsWEBGL;x.multiDrawElementsWEBGL=function(m,c,co,t,o,oo,n){window.__gl.draw=(window.__gl.draw||0)+1;let s=0;for(let i=0;i<n;i++)s+=c[co+i];window.__gl.tri=(window.__gl.tri||0)+s/3;window.__gl.rng=(window.__gl.rng||0)+n;if(window.__nodraw)return;return f.apply(this,arguments)}}}return g}}for(const k of['drawElements','drawArrays','drawElementsInstanced','drawArraysInstanced','drawRangeElements']){const f=P[k];P[k]=function(...a){window.__gl.draw=(window.__gl.draw||0)+1;const n=(a[1]===undefined?0:(k==='drawArrays'||k==='drawArraysInstanced'?a[2]:a[1]))*(k.endsWith('Instanced')?a[a.length-1]:1);window.__gl.tri=(window.__gl.tri||0)+n/3;if(window.__nodraw)return;return f.apply(this,a)}}
 for(const k of Object.getOwnPropertyNames(P)){if(!/^(uniform|bind|use|vertexAttrib|bufferSub|bufferData|enable|disable|depth|blend|cull|polygon|activeTex|tex|color|stencil|viewport|scissor|clear)/.test(k))continue;let f;try{f=P[k]}catch(e){continue}if(typeof f!=='function')continue;P[k]=function(...a){window.__gl.all=(window.__gl.all||0)+1;return f.apply(this,a)}}
 const R=window.requestAnimationFrame.bind(window);window.__fr=[];window.requestAnimationFrame=f=>R(t=>{const g=Object.assign({},window.__gl),a=performance.now();f(t);const e=performance.now()-a;if(window.__rec)window.__fr.push([e,(window.__gl.draw||0)-(g.draw||0),(window.__gl.tri||0)-(g.tri||0),(window.__gl.all||0)-(g.all||0)])});
 try{localStorage.setItem('crr-gfx',JSON.stringify({mode:%d,auto:%d,n:1}));localStorage.setItem('crr-name','Test')}catch(e){}})()"""%(LEV,LEV)
UA="Mozilla/5.0 (iPhone; CPU iPhone OS 18_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.0 Mobile/15E148 Safari/604.1"
INIT=INIT+";try{localStorage.setItem('blood:in','1');localStorage.setItem('blood:crr-hz','1')}catch(e){};"
async def main():
    async with async_playwright() as p:
        b=await browser(p); c=await b.new_context(viewport={'width':932,'height':430} if L else {'width':430,'height':932},device_scale_factor=3,is_mobile=True,has_touch=True,user_agent=UA); await c.add_init_script(INIT); g=await page(b,U,ctx=c,name='P'); print(await enter(g))
        await g.evaluate("window.__nodraw=true;document.querySelector('#mSP').click()"); await g.wait_for_timeout(2500)
        if await g.evaluate("!!document.querySelector('#mName')"): await g.evaluate("document.querySelector('#mOk').click()"); await g.wait_for_timeout(2000)
        await g.evaluate("document.querySelector('#mGo').click()")
        for i in range(90):
            await g.wait_for_timeout(1000)
            if await g.evaluate("window.__dbg.drv.on&&!window.__dbg.drv.hold&&window.__dbg.simT>1"): break
        await g.wait_for_timeout(9000)
        print('level',await g.evaluate("[window.__dbg.PERF.level,window.__dbg.renderer.getPixelRatio(),window.__dbg.renderer.domElement.width,window.__dbg.renderer.domElement.height,window.__dbg.camera.fov]")); cd=await c.new_cdp_session(g); await cd.send('Profiler.enable'); await cd.send('Profiler.setSamplingInterval',{'interval':500})
        S=[('driving on the track',"()=>{const d=window.__dbg;d.keys.w=true;window.__st=setInterval(()=>{d.drv.auto=true},200)}"),('riding round the whole course',"()=>{clearInterval(window.__st);const d=window.__dbg;d.keys.w=false;d.setDrive(false);d.setFollow(true)}")]
        CAL="()=>{let b=1e9;for(let q=0;q<7;q++){const t=performance.now();let x=0;for(let i=0;i<3e6;i++)x=(x*31+i)%1000003;b=Math.min(b,performance.now()-t)}return b}"
        for nm,js in S:
            c0=await g.evaluate(CAL)
            await g.evaluate(js); await g.wait_for_timeout(1500); await g.evaluate("window.__fr=[];window.__rec=1"); await cd.send('Profiler.start'); await g.wait_for_timeout(SEC*1000); pr=(await cd.send('Profiler.stop'))['profile']; fr=await g.evaluate("window.__rec=0,window.__fr"); fr=[f for f in fr if f[1]>0] or fr
            v=sorted(f[0] for f in fr); n=len(v); A=lambda k:sum(f[k] for f in fr)/n
            c1=await g.evaluate(CAL); print(f"   machine speed {c0:.1f}/{c1:.1f} ms; whole frame at a speed of 20: {A(0)*40/(c0+c1):.2f} ms"); print(f"== {nm}: {n} frames in {SEC}s; processor ms a frame: middle {v[n//2]:.2f}  95% {v[int(n*.95)]:.2f}  worst {v[-1]:.1f}; draw calls {A(1):.0f}, triangles {A(2)/1e3:.0f}k, other gl calls {A(3):.0f}")
            N={q['id']:q for q in pr['nodes']}; par={c2:q['id'] for q in pr['nodes'] for c2 in q.get('children',[])}; tot={}; own={}
            for s,dt in zip(pr['samples'],pr['timeDeltas']):
                q=N[s]['callFrame']; key=f"{q['functionName'] or '(anon)'}:{q['lineNumber']}"; own[key]=own.get(key,0)+dt; seen=set(); k=s
                while k:
                    q=N[k]['callFrame']; key=f"{q['functionName'] or '(anon)'}:{q['lineNumber']}"
                    if key not in seen: seen.add(key); tot[key]=tot.get(key,0)+dt
                    k=par.get(k)
            print(' whole ms/frame:',', '.join(f'{k} {v/1000/n:.2f}' for k,v in sorted(tot.items(),key=lambda q:-q[1])[2:52])); print(' own ms/frame:',', '.join(f'{k} {v/1000/n:.2f}' for k,v in sorted(own.items(),key=lambda q:-q[1])[:40]))
        print(g.errs); await b.close()
asyncio.run(main())
