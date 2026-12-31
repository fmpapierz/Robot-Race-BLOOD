"""pictures of the places on the list: spots.py <folder> <out.png>"""
import asyncio,sys; sys.path.insert(0,'/home/claude/bgame/test'); from pg import *
from PIL import Image
S=[("l0 top",(4.6,7.5,23.3),(4.61,3,23.31)),("l0 side",(7.2,4.6,20.9),(4.6,3,23.4)),("l3 top",(0.9,7.5,27.0),(0.91,3,27.01)),("l3 side",(-2.0,4.6,28.0),(0.9,3,27.0)),("tile exit",(3.2,6.5,2.0),(4.6,3,3.6)),("approach",(-.6,5.2,21.2),(3.4,3,25.6))]
async def main():
    async with async_playwright() as p:
        b=await browser(p); g=await page(b,'http://localhost:8791/'+sys.argv[1]+'/index.html',560,340); await g.wait_for_function("window.__ready",timeout=200000,polling=500); await g.wait_for_timeout(4000)
        print(await enter(g)); await g.evaluate("document.querySelector('#mSP').click()"); await g.wait_for_timeout(2500)
        if await g.evaluate("!!document.querySelector('#mName')"): await g.evaluate("document.querySelector('#mOk').click()"); await g.wait_for_timeout(2000)
        await g.evaluate("document.querySelector('#mGo').click()")
        for i in range(80):
            await g.wait_for_timeout(1000)
            if await g.evaluate("window.__dbg.drv.on&&!window.__dbg.drv.hold&&window.__dbg.simT>1"): break
        await g.wait_for_timeout(6000); print(await g.evaluate("[!!window.__dbg.scene,!!window.__dbg.renderer,!!window.__dbg.camera,Object.keys(window.__dbg.GFIX||{}),window.__dbg.GFIX&&window.__dbg.GFIX.n]"))
        ims=[]
        for n,c,t in S:
            if len(sys.argv)>3 and not any(k in n for k in sys.argv[3].split(',')): continue
            u=await g.evaluate("([c,t])=>{const d=window.__dbg,R=d.renderer,pr=R.getPixelRatio(),k=d.camera.clone();R.setPixelRatio(2);k.up.set(0,1,0);k.fov=60;k.clearViewOffset&&k.clearViewOffset();k.position.set(...c);k.lookAt(...t);k.updateProjectionMatrix();k.updateMatrixWorld(true);d.renderer.setRenderTarget(null);d.renderer.render(d.scene,k);const u=R.domElement.toDataURL('image/jpeg',.9);R.setPixelRatio(pr);return u}",[c,t]); f=f'/tmp/s_{len(ims)}.jpg'; open(f,'wb').write(__import__('base64').b64decode(u.split(',')[1])); ims.append(Image.open(f).convert('RGB'))
        await b.close(); w,h=ims[0].size; k=min(3,len(ims)); o=Image.new('RGB',(w*k,h*((len(ims)+k-1)//k)))
        for i,m in enumerate(ims): o.paste(m,((i%k)*w,(i//k)*h))
        o.save(sys.argv[2])
asyncio.run(main())
