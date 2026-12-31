"""the developer menu, the admin site's hand-over of the key, night, the settings, the kinds of driving, a race to the finish"""
import asyncio,sys,json; sys.path.insert(0,'/home/claude/bgame/test'); from pg import *
U='http://localhost:8791/'+(sys.argv[1] if len(sys.argv)>1 else 'Robot-Race-BLOOD/')
async def main():
    async with async_playwright() as p:
        b=await browser(p); g=await page(b,U,1100,620,name='D'); print('menu',await enter(g))
        # the secret taps
        seq=['#uDot']*12+['.stars span[data-s="4"]']*5+['.stars span[data-s="3"]']*5+['.stars span[data-s="2"]']*5+['.stars span[data-s="1"]']*5+['#uC0']*5+['#uC1']*5+['#uC2']*5+['#uC3']*5
        await g.evaluate("""s=>{for(const q of s){const e=document.querySelector(q);if(!e)throw new Error('no '+q);e.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true,cancelable:true,pointerId:1}))}}""",seq)
        print('taps',await g.evaluate("JSON.stringify(window.__unlock())")); await g.evaluate("document.querySelector('#uRobot').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true,cancelable:true,pointerId:1}))"); await g.wait_for_timeout(5600); print('dev',await g.evaluate("JSON.stringify(window.__unlock())"))
        await g.evaluate("document.querySelector('#mSP').click()"); await g.wait_for_timeout(2500); print(await g.evaluate("[...document.querySelectorAll('button')].filter(b=>b.getBoundingClientRect().width>0).map(b=>(b.id||'-')+':'+b.textContent.trim().slice(0,22)).join(' | ')")); 
        if await g.evaluate("!!document.querySelector('#mName')"): await g.evaluate("document.querySelector('#mName').value='Dana';document.querySelector('#mOk').click()"); await g.wait_for_timeout(2500); print(await g.evaluate("[...document.querySelectorAll('button')].filter(b=>b.getBoundingClientRect().width>0).map(b=>(b.id||'-')+':'+b.textContent.trim().slice(0,22)).join(' | ')"))
        await g.screenshot(path='/tmp/dev0.png')
        await g.evaluate("document.querySelector('#mGo').click()")
        for i in range(80):
            await g.wait_for_timeout(1500)
            if await g.evaluate("window.__dbg.drv.on&&!window.__dbg.drv.hold&&window.__dbg.simT>1"): break
        print('driving after',i); await g.wait_for_timeout(1500); await g.screenshot(path='/tmp/dev1.png')
        print(await g.evaluate("JSON.stringify([...document.querySelectorAll('input,select,button')].filter(e=>e.getBoundingClientRect().width>0).map(e=>(e.id||e.className||'')+'/'+(e.textContent.trim()||e.type).slice(0,20)).slice(0,120))"))
        B=await g.evaluate("[...document.querySelectorAll('#gDev button,.gDev button,[class*=dev] button')].map(b=>b.textContent.trim())"); D=['Unlimited boost','Fly','Fly: collisions','Fly: collisions','Fly','▲ Up','Next view','Free camera','Chase camera','Freeze everyone','Freeze everyone','Car to just before the line','After the airliners','Back to normal','After the bomb','Back to normal','Play: airliners','Play: bomb','Finish now']
        for t in D:
            r=await g.evaluate("t=>{const b=[...document.querySelectorAll('button')].find(b=>b.textContent.trim()===t&&b.getBoundingClientRect().width>0);if(!b)return 'missing';b.click();return 'ok'}",t); await g.evaluate("window.__dbg.keys.w=true"); await g.wait_for_timeout(2500)
            print(t,r,await g.evaluate("(()=>{const d=window.__dbg,v=d.drv;return JSON.stringify([v.mode,v.p.x.toFixed(1),v.p.y.toFixed(1),v.p.z.toFixed(1),+v.v.length().toFixed(1),v.unl,!!v.fly,d.ENG?d.ENG.revived:0])})()"))
        await g.screenshot(path='/tmp/dev2.png'); print('errors',g.errs); await b.close()
asyncio.run(main())
