"""a phone (small touch screen), and a browser that will only build the engine in the background (before 2023): menu, race, driving"""
import asyncio,sys; sys.path.insert(0,'/home/claude/bgame/test'); from pg import *
async def main():
    async with async_playwright() as p:
        b=await browser(p); c=await b.new_context(viewport={'width':844,'height':390},has_touch=True,is_mobile=True,device_scale_factor=1,user_agent='Mozilla/5.0 (iPhone; CPU iPhone OS 26_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.0 Mobile/15E148 Safari/604.1')
        await c.add_init_script("{const M=WebAssembly.Module;WebAssembly.Module=new Proxy(M,{construct(){throw new RangeError('too large for the main thread')}})}")
        await c.add_init_script("try{if(!localStorage.getItem('seeded')){localStorage.setItem('seeded','1');localStorage.setItem('crr-name','OldName');localStorage.setItem('crr-best','{\"d2|1\":61.5}')}}catch(e){}")
        g=await page(b,'http://localhost:8791/Robot-Race-BLOOD/',ctx=c,name='phone'); print('menu',await enter(g))
        print('memory',await g.evaluate("JSON.stringify([localStorage.getItem('crr-name'),Object.keys(localStorage).filter(k=>/blood|crr/.test(k))])"))
        await g.evaluate("document.querySelector('#mSP').click()"); await g.wait_for_timeout(2500)
        if await g.evaluate("!!document.querySelector('#mName')"): print('name shown:',await g.evaluate("document.querySelector('#mName').value")); await g.evaluate("document.querySelector('#mOk').click()"); await g.wait_for_timeout(2000)
        await g.evaluate("document.querySelector('#mGo').click()")
        for i in range(80):
            await g.wait_for_timeout(1500)
            if await g.evaluate("window.__dbg.drv.on&&!window.__dbg.drv.hold&&window.__dbg.simT>1"): break
        await g.evaluate("window.__dbg.keys.w=true"); await g.wait_for_timeout(6000); print(await g.evaluate("(()=>{const d=window.__dbg;return JSON.stringify([d.ENG.ticks,d.ENG.revived,d.drv.p.x.toFixed(1),d.SOLID.info().tris])})()"))
        # what if the engine ever stopped: it is started again and the car drives on
        print(await g.evaluate("(()=>{const d=window.__dbg;const n=d.SOLID.info().tris;d.ENG.revive();const s=d.surfaceAt(d.drv.p.x,d.drv.p.z,d.drv.p.y);return JSON.stringify(['started again',d.ENG.revived,s&&s.y])})()")); x0=await g.evaluate("window.__dbg.drv.p.x"); await g.wait_for_timeout(4000); print('drives on',x0,await g.evaluate("[window.__dbg.drv.p.x,window.__dbg.ENG.revived]"))
        await g.screenshot(path='/tmp/phone.png'); print('errors',g.errs); await b.close()
asyncio.run(main())
