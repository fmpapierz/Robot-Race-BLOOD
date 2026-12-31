"""opens the real one-file games in a browser without a network: the 3D library comes from a local copy, everything else outside is shut"""
import asyncio,os,mimetypes
from playwright.async_api import async_playwright
V='/tmp/three/node_modules/three/'
async def shut(r):
    u=r.request.url
    if 'localhost' in u or u.startswith(('data:','blob:')): return await r.fallback()
    if 'three@0.160.0/' in u:
        f=V+u.split('three@0.160.0/')[1].split('?')[0]
        if os.path.exists(f): return await r.fulfill(path=f,content_type='text/javascript',headers={'access-control-allow-origin':'*'})
        print('no file',f)
    if '/memes/' in u: return await r.fallback()
    await r.abort()
async def browser(p): return await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist","--autoplay-policy=no-user-gesture-required"])
async def page(b,url,w=960,h=540,ctx=None,name='',**k):
    c=ctx or await b.new_context(viewport={'width':w,'height':h},**k); g=await c.new_page(); g.errs=[]
    g.on('pageerror',lambda e:(g.errs.append(str(e)),print(name,'ERR',str(e)[:300]))); g.on('console',lambda m:print(name,m.type,m.text[:300]) if m.type=='error' and 'ERR_' not in m.text and 'WebSocket' not in m.text and '404' not in m.text else None)
    await g.add_init_script("window.RELAYS=['ws://localhost:8899']"); await g.route('**/*',shut); await g.goto(url,timeout=120000); return g
async def enter(g):
    """past the ENTER screen to the main menu"""
    await g.wait_for_function("window.__BOOTWAIT===true&&document.querySelector('#gEnter')",timeout=240000,polling=500); await g.wait_for_timeout(500); await g.evaluate("document.querySelector('#gEnter').click()")
    for i in range(60):
        await g.wait_for_timeout(1000)
        if await g.evaluate("(()=>{const b=document.querySelector('#mSP');return !!b&&b.getBoundingClientRect().width>0})()"): return True
        if i in(4,8,12): await g.keyboard.press('Escape')
    return False
