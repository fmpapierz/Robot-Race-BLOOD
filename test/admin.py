"""the admin site signs in with a trial password (its own trial key, not the real one), finds the lobby of a player of the Blood version, watches it and gives orders"""
import asyncio,sys,json; sys.path.insert(0,'/home/claude/bgame/test'); from pg import *
from mp import CL,until
S='http://localhost:8791/'; PW='a trial password only'
DER="""async pw=>{const enc=new TextEncoder(),base=await crypto.subtle.importKey('raw',enc.encode(pw),'PBKDF2',false,['deriveBits']);const seed=new Uint8Array(await crypto.subtle.deriveBits({name:'PBKDF2',hash:'SHA-256',salt:enc.encode('crr-admin|v1|Robot-Admin'),iterations:2000000},base,256));
 const pk8=new Uint8Array([0x30,0x2e,2,1,0,0x30,5,6,3,0x2b,0x65,0x70,4,0x22,4,0x20,...seed]);const k=await crypto.subtle.importKey('pkcs8',pk8,{name:'Ed25519'},true,['sign']);return (await crypto.subtle.exportKey('jwk',k)).x}"""
async def main():
    async with async_playwright() as p:
        b=await browser(p); t=await (await b.new_context()).new_page(); await t.goto(S+'Robot-Admin-Blood/memes/memes.json'); pub=await t.evaluate(DER,PW); print('trial key',pub[:8]); memes=json.loads(await t.evaluate("document.body.innerText")); await t.close(); open('/tmp/srv/Robot-Admin-Blood/admin-key.json','w').write(json.dumps({'pub':pub}))
        async def mk(u,n,w,h):
            c=await b.new_context(viewport={'width':w,'height':h}); await c.add_init_script(f"window.ADMIN_PUB='{pub}'"); return await page(b,u,ctx=c,name=n)
        A=await mk(S+'Robot-Race-BLOOD/','player',480,300); print('menu',await enter(A)); await A.evaluate(CL,'#mMP'); await A.wait_for_timeout(2500)
        if await A.evaluate("!!document.querySelector('#mName')"): await A.evaluate("()=>{document.querySelector('#mName').value='Anna';document.querySelector('#mOk').click()}")
        await until(A,"!!document.querySelector('#mHost')",20); await A.evaluate(CL,'#mHost'); await until(A,"!!document.querySelector('#lS')",20); await A.evaluate(CL,'#lS'); print('racing',await until(A,"window.__dbg.drv.on&&!window.__dbg.drv.hold&&window.__dbg.simT>1",120))
        D=await mk(S+'Robot-Admin-Blood/','admin',1100,640)
        await D.wait_for_timeout(1500); await D.fill('#pw','wrong password'); await D.click('#go'); await until(D,"/not the password/.test(document.querySelector('#msg').textContent)",40); print('wrong one:',await D.inner_text('#msg'))
        await D.fill('#pw',PW); await D.click('#go'); await D.wait_for_selector('#app iframe',timeout=60000); fr=None
        for i in range(60):
            await D.wait_for_timeout(1000); fr=next((f for f in D.frames if 'game.html' in f.url),None)
            if fr: break
        print('game inside',fr.url)
        for i in range(120):
            await D.wait_for_timeout(1500); s=await fr.evaluate("[!!document.querySelector('#gAdmP'),window.__BOOTWAIT===true,(document.querySelector('#gAdmP')||{innerText:''}).innerText.slice(0,400)]")
            await fr.evaluate("document.body.classList.contains('gAdm')&&!document.querySelector('#gAdmP').classList.contains('on')&&document.querySelector('#gAdmB').click()")
            if s[1]: await fr.evaluate("document.querySelector('#gEnter').click()")
            if s[0] and 'Anna' in s[2]: break
        print('panel:',s[2].replace('\n',' / ')); await D.screenshot(path='/tmp/adm0.png')
        W="t=>{const b=[...document.querySelectorAll('#gAdmP button')].find(b=>b.textContent.trim().includes(t));if(!b)return 'missing '+t;b.click();return 'ok '+t}"
        print(await fr.evaluate(W,'Watch')); await D.wait_for_timeout(9000); await D.screenshot(path='/tmp/adm1.png'); print(await fr.evaluate("document.querySelector('#gAdmP').innerText.slice(0,900).replace(/\\n/g,' / ')"))
        await A.evaluate("window.__dbg.keys.w=true"); await A.wait_for_timeout(1500); v0=await A.evaluate("window.__dbg.drv.v.length()"); print(await fr.evaluate(W,'Freeze')); await A.wait_for_timeout(4000); print('speed before',round(v0,2),'frozen',await A.evaluate("+window.__dbg.drv.v.length().toFixed(2)"),await A.evaluate("document.body.innerText.includes('froze')"))
        await fr.evaluate(W,'Unfreeze'); await A.wait_for_timeout(1500); print(await fr.evaluate("(()=>{const b=document.querySelector('[data-meme]');if(!b)return 'no memes';b.click();return 'meme '+b.dataset.meme+' of '+document.querySelectorAll('[data-meme]').length})()")); await A.wait_for_timeout(1200); await D.screenshot(path='/tmp/adm2.png'); await A.screenshot(path='/tmp/adm3.png'); print('errors',A.errs,D.errs); await b.close()
if __name__=='__main__': asyncio.run(main())
