import asyncio,base64,json
from playwright.async_api import async_playwright
code=base64.urlsafe_b64encode(json.dumps({"system":"Apex","gateway":"wss://rprotocol-de.rithmic.com:443","user":"testuser","account":"A1"}).encode()).decode()
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();pg=await b.new_page(viewport={'width':390,'height':844});errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto('file:///home/claude/kallax/vt-mobile/index.html');await pg.wait_for_timeout(1200)
    print(await pg.evaluate("document.getElementById('hAcc').textContent+' | '+document.getElementById('acs').textContent"))
    await pg.screenshot(path='/tmp/p1.png')
    await pg.evaluate("document.getElementById('gear').click()");await pg.wait_for_timeout(200)
    await pg.evaluate("document.querySelector('#settings [data-ac]').click()");await pg.wait_for_timeout(300)
    await pg.evaluate("document.querySelector('#settings [data-ac]').click()");await pg.wait_for_timeout(300)
    await pg.evaluate("document.querySelector('#settings [data-ac]').click()");await pg.wait_for_timeout(300)
    print(await pg.evaluate("document.querySelector('#lgc h3')&&document.querySelector('#lgc h3').textContent"))
    await pg.evaluate("document.querySelector('[data-lgf=Rithmic]').click()")
    await pg.fill('#lgcode',code);await pg.click('#lgcodeb');await pg.wait_for_timeout(200)
    print(await pg.evaluate("[lgu.value,lgsys.value,lggw.value,lgerr.textContent]"))
    print(errs);await b.close()
asyncio.run(main())
