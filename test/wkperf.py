"""frames in a real WebKit, whose graphics calls go to another process as on an iPhone: wkperf.py page...  (a very small picture, so that this machine's lack of a graphics chip counts as little as possible)"""
import sys,time; sys.path.insert(0,'/home/claude/bgame/test'); from wk import WK
for pg in sys.argv[1:]:
    w=WK(932,470)
    try:
        w.go('http://localhost:8791/version.json'); time.sleep(1); w.js("localStorage.setItem('crr-gfx',JSON.stringify({mode:3,auto:3,n:1}));localStorage.setItem('crr-name','Test')")
        w.go('http://localhost:8791/wk/'+pg+'?lite'); assert w.until("window.__BOOTWAIT===true",300); w.js("document.querySelector('#gEnter').click()"); w.until("(()=>{const b=document.querySelector('#mSP');return !!b&&b.getBoundingClientRect().width>0})()",60); time.sleep(3); w.js("document.querySelector('#mSP').click()"); time.sleep(3)
        w.js("const m=document.querySelector('#mName');if(m){m.value='Test';document.querySelector('#mOk').click()}"); time.sleep(3); w.js("document.querySelector('#mGo').click()"); w.until("window.__dbg.drv.on&&!window.__dbg.drv.hold&&window.__dbg.simT>1",120)
        w.js("const d=window.__dbg;d.renderer.setPixelRatio(.06);window.__F=[];const R=d.renderer,f=R.render;const L=R.info;let t0=0;const r0=window.requestAnimationFrame;(function q(){r0(q);const n=performance.now();if(window.__l)window.__F.push(n-window.__l);window.__l=n})();window.__J=[];window.__RR=0;const g0=d.FRAME.c;")
        for nm,js in (('driving',"const d=window.__dbg;d.keys.w=true;window.__st=setInterval(()=>{d.drv.auto=true},200)"),('riding round',"clearInterval(window.__st);const d=window.__dbg;d.keys.w=false;d.setDrive(false);d.setFollow(true)")):
            w.js(js); time.sleep(6); w.js("window.__F=[]"); time.sleep(25); r=w.js("const F=window.__F.slice().sort((a,b)=>a-b),n=F.length;return [n,F[n>>1],F[Math.floor(n*.95)],F[n-1],window.__dbg.renderer.info.render.calls,window.__dbg.PERF.level,innerWidth,innerHeight,window.__LITE]"); print(pg,nm,'frames in 25 s:',r[0],' a frame every %.1f ms (middle) %.1f (95%%) %.1f (worst)'%tuple(r[1:4]),'calls',r[4],r[5:])
    finally: w.close()
    time.sleep(2)
