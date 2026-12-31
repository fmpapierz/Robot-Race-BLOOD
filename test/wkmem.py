"""memory in a real WebKit through a visit: boot, menu, race, back to the menu, race again, menu: wkmem.py page...   (MB of the page's process and the graphics process; the graphics memory is ordinary memory on this machine, as it is on an iPhone)"""
import sys,time,subprocess,threading; sys.path.insert(0,'/home/claude/bgame/test'); from wk import WK
def rss():
    d={}
    for l in subprocess.run("ps -eo pid,args | grep -i 'WebKit.*Process' | grep -v grep",shell=True,capture_output=True,text=True).stdout.splitlines():
        pid,a=l.split(None,1); n='gpu' if 'GPU' in a else 'net' if 'Network' in a else 'web'
        try: s=open(f'/proc/{pid}/smaps_rollup').read(); v=int(s.split('Pss:')[1].split()[0])//1024
        except Exception: continue
        d[n]=max(d.get(n,0),v)
    return d.get('web',0),d.get('gpu',0)
pk=[0,0,0]; stop=False
def w():
    while not stop:
        a,b=rss()
        if a+b>pk[0]: pk[:]=[a+b,a,b]
        time.sleep(.4)
threading.Thread(target=w,daemon=True).start()
def mark(t): a,b=rss(); print(f'  {t:28s} now {a+b:5d} (page {a}, graphics {b})   highest since last {pk[0]:5d} ({pk[1]}, {pk[2]})',flush=True); pk[:]=[0,0,0]
RACES=2
for pg in sys.argv[1:]:
    k=WK(932,470); print('##',pg,flush=True)
    try:
        k.go('http://localhost:8791/version.json'); time.sleep(1); k.js("for(const p of ['','blood:']){localStorage.setItem(p+'crr-gfx',JSON.stringify({mode:3,auto:3,n:1}));localStorage.setItem(p+'crr-name','Test')}localStorage.setItem('blood:in','1')"); pk[:]=[0,0,0]
        k.go('http://localhost:8791/wk/'+pg+'?lite'); assert k.until("window.__BOOTWAIT===true",400); mark('ready, before Enter'); k.js("document.querySelector('#gEnter').click()"); k.until("(()=>{const b=document.querySelector('#mSP');return !!b&&b.getBoundingClientRect().width>0})()",60); time.sleep(6); mark('main menu')
        for r in range(RACES):
            k.js("document.querySelector('#mSP').click()"); time.sleep(3); k.js("const m=document.querySelector('#mName');if(m){m.value='Test';document.querySelector('#mOk').click()}"); time.sleep(3); mark('single player screen'); k.js("document.querySelector('#mGo').click()"); k.until("window.__dbg.drv.on&&!window.__dbg.drv.hold&&window.__dbg.simT>1",150); mark('race %d starts'%(r+1))
            time.sleep(30); mark('race %d after 30 s'%(r+1)); print('    ',k.js("const i=window.__dbg.renderer.info;return JSON.stringify([i.memory,i.programs.length])"))
            k.js("document.querySelector('#gQuit').click()"); time.sleep(.5); k.js("document.querySelector('#gQuit').click()"); time.sleep(12); mark('back in the menu')
    except Exception as e: print('  FAILED',str(e)[:300])
    finally: k.close()
    time.sleep(2)
stop=True
