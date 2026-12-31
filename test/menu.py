import asyncio,sys; sys.path.insert(0,'/home/claude/bgame/test'); from pg import *
async def main():
    async with async_playwright() as p:
        b=await browser(p)
        for n,u in (('old','old/'),('blood','Robot-Race-BLOOD/')):
            g=await page(b,'http://localhost:8791/'+u+'?relay=ws://localhost:8899',name=n)
            print(n,'menu',await enter(g)); await g.wait_for_timeout(5000); await g.screenshot(path=f'/tmp/menu_{n}.png')
            print(n,await g.evaluate("JSON.stringify([document.title,window.GAME_BUILD,Object.keys(window.MUSIC).length,document.body.innerText.length,[...document.querySelectorAll('button')].filter(b=>b.getBoundingClientRect().width>0).map(b=>b.textContent.trim().slice(0,30))])"))
            await g.close()
        await b.close()
asyncio.run(main())
