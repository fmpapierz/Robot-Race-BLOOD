"""the administrator and a single-player game: the list, watching, the follow camera, pictures on it, orders, chat, joining, leaving; and the fresh map after a crash"""
import asyncio,sys,json,os; sys.path.insert(0,'/home/claude/bgame/test'); from pg import *
from mp import CL,until
U='http://localhost:8791/'+(sys.argv[1] if len(sys.argv)>1 else 'gn/')
KEY="""async()=>{const k=await crypto.subtle.generateKey({name:'Ed25519'},true,['sign','verify']);return [await crypto.subtle.exportKey('jwk',k.privateKey),(await crypto.subtle.exportKey('jwk',k.publicKey)).x]}"""
W="t=>{const b=[...document.querySelectorAll('#gAdmP button')].find(b=>b.textContent.trim().includes(t));if(!b)return 'missing '+t;b.click();return 'ok '+t}"
PANEL="document.querySelector('#gAdmP').innerText.slice(0,700).replace(/\\n/g,' / ')"
async def single(A):
    await A.evaluate(CL,'#mSP'); await A.wait_for_timeout(2500)
    if await A.evaluate("!!document.querySelector('#mName')"): await A.evaluate("()=>{document.querySelector('#mName').value='Anna';document.querySelector('#mOk').click()}"); await A.wait_for_timeout(2000)
    await A.evaluate(CL,'#mGo'); return await until(A,"window.__dbg.drv.on&&!window.__dbg.drv.hold&&window.__dbg.simT>1",120)
async def memes(r):
    f='/tmp/srv/Robot-Admin-Blood/memes/'+r.request.url.split('/memes/')[-1].split('?')[0]
    if os.path.exists(f): await r.fulfill(path=f,headers={'access-control-allow-origin':'*'})
    else: await r.abort()
async def lean(r):   # (this machine's memory does not hold two games with every explosion's programs made ready: left out here, freeze.py tests that part)
    q=await r.fetch(); h=await q.text(); a='if (E && E.rehearse) {'; assert h.count(a)==1; await r.fulfill(body=h.replace(a,'if (false) {'),content_type='text/html')
async def main():
    async with async_playwright() as p:
        b=await browser(p); t=await (await b.new_context()).new_page(); 
        await t.goto('http://localhost:8791/'); jwk,pub=await t.evaluate(KEY); await t.close()
        async def mk(n,w,h):
            c=await b.new_context(viewport={'width':w,'height':h}); await c.add_init_script(f"window.ADMIN_PUB='{pub}';try{{localStorage.setItem('crr-gfx',JSON.stringify({{mode:0,auto:0,n:1}}))}}catch(e){{}}"); await c.route('**/memes/**',memes); g=await page(b,U,ctx=c,name=n); return g
        A=await mk('player',400,260); print('menu',await enter(A)); print('racing',await single(A)); D=await mk('admin',640,400); print('menu',await enter(D))
        print('unlock',await D.evaluate("async j=>window.__ADM.unlock(await crypto.subtle.importKey('jwk',j,{name:'Ed25519'},false,['sign']))",jwk)); await D.wait_for_timeout(2500); await D.evaluate("document.querySelector('#gAdmP').classList.contains('on')||document.querySelector('#gAdmB').click()"); await D.wait_for_timeout(2500); print('PANEL',await D.evaluate(PANEL))
        print('shared before anyone looks:',await A.evaluate("!!window.__SOLO.R")); print(await D.evaluate(W,'Watch')); await until(D,"window.__rem.size>0",20); await A.evaluate("window.__dbg.keys.w=true"); await D.wait_for_timeout(4000); print('cars seen',await D.evaluate("window.__rem.size"),'BAR',await D.evaluate("(document.querySelector('#gAW')||{}).innerText"))
        print('PANEL',await D.evaluate(PANEL)); print('player told?',await A.evaluate("document.body.innerText.includes('joined your game')"))
        print(await D.evaluate(W,'Follow')); await D.wait_for_timeout(1500); d=await D.evaluate("(()=>{const r=[...window.__rem.values()][0].m.position,c=window.__dbg.camera.position;return Math.hypot(r.x-c.x,r.z-c.z)})()"); print('camera to car',round(d,2))
        await until(D,"!!document.querySelector('[data-meme]')",20); n0=await D.evaluate("window.__dbg.scene.children.length"); print(await D.evaluate("(()=>{const b=document.querySelector('[data-meme]');if(!b)return 'no memes';b.click();return 'meme '+b.dataset.meme})()")); await D.wait_for_timeout(1100); await D.screenshot(path='/tmp/solo_meme_admin.png'); await A.screenshot(path='/tmp/solo_meme_player.png'); await D.wait_for_timeout(3500)
        print(await D.evaluate(W,'Duck')); await D.wait_for_timeout(700); await D.screenshot(path='/tmp/solo_duck_admin.png'); await D.wait_for_timeout(2500); print('left over in the scene',await D.evaluate("window.__dbg.scene.children.length")-n0)
        await A.wait_for_timeout(500); v0=await A.evaluate("window.__dbg.drv.v.length()"); print(await D.evaluate(W,'Freeze')); await A.wait_for_timeout(3500); print('speed before',round(v0,2),'frozen',await A.evaluate("+window.__dbg.drv.v.length().toFixed(3)")); await D.evaluate(W,'Unfreeze'); await A.wait_for_timeout(1500)
        await D.evaluate("()=>{document.querySelector('#gChatIn').value='hello from the admin';document.querySelector('#gChatSend').click()}"); await A.wait_for_timeout(2500); print('player chat:',await A.evaluate("document.querySelector('#gChatLog').innerText")); await A.evaluate("()=>{document.querySelector('#gChatIn').value='hi, who is this';document.querySelector('#gChatSend').click()}"); await A.wait_for_timeout(2500); print('admin chat:',await D.evaluate("document.querySelector('#gChatLog').innerText.replace(/\\n/g,' | ')"))
        print(await D.evaluate("(()=>{const b=document.querySelector('[data-aw=leave]');b.click();return 'left'})()")); await D.wait_for_timeout(5000)
        await D.evaluate("document.querySelector('#gAdmP').classList.contains('on')||document.querySelector('#gAdmB').click()"); await D.wait_for_timeout(2500); print(await D.evaluate(W,'Join')); print('admin racing',await until(D,"window.__dbg.drv.on&&!window.__dbg.drv.hold&&window.__rem.size>0",60),await D.evaluate("JSON.stringify(window.__net())")[:500] if False else ''); await A.wait_for_timeout(1500)
        print('cars: player sees',await A.evaluate("window.__rem.size"),'admin sees',await D.evaluate("window.__rem.size"),'| told:',await A.evaluate("document.body.innerText.includes('joined your game')"))
        # put the admin's car behind the player's and push
        await A.evaluate("window.__dbg.keys.w=false"); await A.wait_for_timeout(2500); q=await A.evaluate("(()=>{const D=window.__dbg.drv,f=new window.__dbg.THREE.Vector3(1,0,0).applyQuaternion(D.q);D.v.set(0,0,0);return [D.p.x,D.p.y,D.p.z,f.x,f.z]})()"); a0=q[:3]
        await D.evaluate("q=>{const d=window.__dbg;d.setBody(q[0]-q[3]*2.6,q[1]-.3,q[2]-q[4]*2.6,Math.atan2(-q[4],q[3]),4);d.keys.w=true}",q); await A.wait_for_timeout(2500); await D.evaluate("window.__dbg.keys.w=false"); a1=await A.evaluate("(()=>{const D=window.__dbg.drv;return [D.p.x,D.p.y,D.p.z]})()"); print('player pushed by',round(((a1[0]-a0[0])**2+(a1[2]-a0[2])**2)**.5,2)); await D.screenshot(path='/tmp/solo_join.png'); await A.screenshot(path='/tmp/solo_join_player.png')
        # the player crashes an aeroplane, goes to the menu and starts again: a clean map
        await A.evaluate("""()=>{const d=window.__dbg,P=d.PILOT;P.start();const b=d.PILLARS.filter(p=>p.city&&p.y1-p.y0>3&&p.hx>.5&&p.hz>.5)[3];P.st.v.set(3,0,1);P.st.p.set(b.x,(b.y0+b.y1)/2,b.z)}"""); await A.wait_for_timeout(3000); print('wreckage',await A.evaluate("[window.__dbg.PILOT.wrecks(),window.__dbg.EGG.undo.length,window.__dbg.FX.bodies.length]"))
        await A.evaluate("()=>{const b=document.querySelector('#gQuit');b.click();setTimeout(()=>b.click(),300)}"); print('player in the menu',await until(A,"(()=>{const b=document.querySelector('#mSP');return !!b&&b.getBoundingClientRect().width>0})()",20)); await D.wait_for_timeout(9000); print('admin after the player left:',await D.evaluate("[!!document.querySelector('#mSP'),window.__net().code]"))
        print('again',await single(A)); print('wreckage now',await A.evaluate("[window.__dbg.PILOT.wrecks(),window.__dbg.EGG.undo.length,window.__dbg.FX.bodies.length]"))
        print('errors',A.errs,D.errs); await b.close()
if __name__=='__main__': asyncio.run(main())
