"""two players of the Blood version over a relay: a lobby, night, ready, the start, driving, chat, a bump"""
import asyncio,sys,json; sys.path.insert(0,'/home/claude/bgame/test'); from pg import *
U='http://localhost:8791/'+(sys.argv[1] if len(sys.argv)>1 else 'Robot-Race-BLOOD/')
CL="(q)=>{const b=document.querySelector(q);if(!b)return 'none '+q;b.click();return 'ok'}"
BT="()=>[...document.querySelectorAll('button')].filter(b=>b.getBoundingClientRect().width>0).map(b=>(b.id||'-')+':'+b.textContent.trim().slice(0,22)).join(' | ')"
async def until(g,js,t=60):
    for i in range(t*2):
        if await g.evaluate(js): return True
        await g.wait_for_timeout(500)
    return False
async def main():
    async with async_playwright() as p:
        b=await browser(p); A=await page(b,U,480,300,name='A'); print('A menu',await enter(A)); B=await page(b,U,480,300,name='B'); print('B menu',await enter(B))
        for g,n in ((A,'Anna'),(B,'Ben')):
            print(await g.evaluate(CL,'#mMP')); await until(g,"!!document.querySelector('#mName,#mHost')",20)
            if await g.evaluate("!!document.querySelector('#mName')"): await g.evaluate("n=>{document.querySelector('#mName').value=n;document.querySelector('#mOk').click()}",n)
            await g.wait_for_timeout(1500); print(n,await g.evaluate(BT))
        print('host',await A.evaluate(CL,'#mHost')); await A.wait_for_timeout(2500); print('A',await A.evaluate(BT))
        if await A.evaluate("!!document.querySelector('#gNt')"): print('night',await A.evaluate(CL,'#gNt'))
        await A.wait_for_timeout(800)
        for q in ('#lS','#mGo','#mOk'):
            if await A.evaluate("q=>!!document.querySelector(q)",q): print('A press',q,await A.evaluate(CL,q)); break
        await A.wait_for_timeout(3000); print('A',await A.evaluate(BT)); await A.screenshot(path='/tmp/mpA0.png')
        print('B sees',await until(B,"!!document.querySelector('[data-j]')",40)); print('join',await B.evaluate(CL,'[data-j]')); await B.wait_for_timeout(3000); print('B',await B.evaluate(BT)); print('ready',await B.evaluate(CL,'#lR')); await until(A,"(()=>{const b=document.querySelector('#lS');return b&&!b.disabled})()",20); print('A',await A.evaluate(BT))
        print('start',await A.evaluate(CL,'#lS'))
        for i in range(60):
            await A.wait_for_timeout(2000); s=[await g.evaluate("(()=>{const d=window.__dbg;return [window.__net().phase,window.__net().isHost,d.drv.on,d.drv.hold,d.NIGHT.on,+d.simT.toFixed(1),d.drv.p.x.toFixed(2),d.drv.p.z.toFixed(2)]})()") for g in (A,B)]
            if i%4==0: print(s)
            if all(x[2] and not x[3] for x in s): break
        print(s); await A.evaluate("()=>{document.querySelector('#gChatIn').value='hello from Anna';document.querySelector('#gChatSend').click()}"); await B.evaluate("()=>{document.querySelector('#gChatIn').value='hi Anna, Ben here';document.querySelector('#gChatSend').click()}")
        for g in (A,B): await g.evaluate("window.__dbg.keys.w=true")
        await A.wait_for_timeout(9000)
        for g,n in ((A,'A'),(B,'B')):
            print(n,await g.evaluate("(()=>{const d=window.__dbg;return JSON.stringify({p:[d.drv.p.x,d.drv.p.y,d.drv.p.z].map(v=>+v.toFixed(2)),v:+d.drv.v.length().toFixed(2),ng:d.drv.ng,eng:d.ENG?[d.ENG.ticks,d.ENG.revived]:0,chat:document.querySelector('#gChatLog').innerText.slice(0,200)})})()")); await g.screenshot(path=f'/tmp/mp{n}.png')
        print('errors',A.errs,B.errs); await b.close()
if __name__=="__main__": asyncio.run(main())
