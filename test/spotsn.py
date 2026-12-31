"""pictures of the places on the list: spots.py <folder> <out.png>"""
import asyncio,sys; sys.path.insert(0,'/home/claude/bgame/test'); from pg import *
from PIL import Image
S=[("top lanes",(18.5,14,41.6),(18.5,3,41.5)),("top round",(11.7,20,-22),(11.7,3,-22.1)),("top wheel",(17.5,13,14.6),(17.5,3,14.5)),("top slide",(-18.5,13,43.1),(-18.5,3,43)),("nose A",(3.6,6,-29),(6,3,-24.3)),("nose B",(20.3,6,-17),(17.4,3,-20.3)),("wall close",(20.3,4.6,-16.6),(20.3,3,-12.5)),("wheel close",(19.8,6.5,10.5),(16.8,3,15.4)),("lanes inner",(20,6.5,40),(15.8,3,43)),("lanes outer",(17.5,6.5,38.5),(22.5,3,42.5)),("slide close",(-13.2,6.5,46.5),(-17.3,3,42.5)),("tiles close",(13.5,5.2,15.5),(9.5,3,9.5)),("axes close",(-19.5,5.6,8),(-19.5,3,0)),("wacker close",(1,5,24),(5,3,28)),("into roundabout",(3.4,14,-31),(8,3,-22)),("out of roundabout",(20.5,12,-31),(18,3,-20)),("pop-up wall",(20.3,6.5,-20.5),(20.3,3,-12)),("after wheel",(20.5,10,6),(17,3,17)),("up down platforms",(16,7,17.5),(8,3,8)),("Lower Wacker in",(-1,7.5,19),(4,3,27)),("after lanes",(14,10,34),(20,3,42)),("into Chicago bridge",(24,7,44),(12,3,45)),("sliding bridge",(3,7,46),(-9,3,46)),("after sliding",(-10,10,46),(-19,3,41)),("axes",(-19.5,8,14),(-19.5,3,-2)),("spinning platform",(-6,9,-45.5),(3,3,-44))]
async def main():
    async with async_playwright() as p:
        b=await browser(p); g=await page(b,'http://localhost:8791/'+sys.argv[1]+'/index.html',1280,760); await g.wait_for_function("window.__ready",timeout=200000,polling=500); await g.wait_for_timeout(4000)
        print(await enter(g)); await g.evaluate("document.querySelector('#mSP').click()"); await g.wait_for_timeout(2500)
        if await g.evaluate("!!document.querySelector('#mName')"): await g.evaluate("document.querySelector('#mOk').click()"); await g.wait_for_timeout(2000)
        await g.evaluate("document.querySelector('#mGo').click()")
        for i in range(80):
            await g.wait_for_timeout(1000)
            if await g.evaluate("window.__dbg.drv.on&&!window.__dbg.drv.hold&&window.__dbg.simT>1"): break
        await g.wait_for_timeout(6000); print(await g.evaluate("[!!window.__dbg.scene,!!window.__dbg.renderer,!!window.__dbg.camera,Object.keys(window.__dbg.GFIX||{}),window.__dbg.GFIX&&window.__dbg.GFIX.n]"))
        await g.evaluate("window.__dbg.NIGHT&&window.__dbg.NIGHT.set(true)"); await g.wait_for_timeout(9000)
        ims=[]
        for n,c,t in S:
            if len(sys.argv)>3 and not any(k in n for k in sys.argv[3].split(',')): continue
            u=await g.evaluate("([c,t])=>{const d=window.__dbg,R=d.renderer,pr=R.getPixelRatio(),k=d.camera.clone();R.setPixelRatio(1.5);k.up.set(0,1,0);k.fov=60;k.clearViewOffset&&k.clearViewOffset();k.position.set(...c);k.lookAt(...t);k.updateProjectionMatrix();k.updateMatrixWorld(true);d.renderer.setRenderTarget(null);d.renderer.render(d.scene,k);const u=R.domElement.toDataURL('image/jpeg',.9);R.setPixelRatio(pr);return u}",[c,t]); f=f'/tmp/s_{len(ims)}.jpg'; open(f,'wb').write(__import__('base64').b64decode(u.split(',')[1])); ims.append(Image.open(f).convert('RGB'))
        await b.close(); w,h=ims[0].size; k=min(3,len(ims)); o=Image.new('RGB',(w*k,h*((len(ims)+k-1)//k)))
        for i,m in enumerate(ims): o.paste(m,((i%k)*w,(i//k)*h))
        o.save(sys.argv[2])
asyncio.run(main())
