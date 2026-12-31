# الشخصيات واللفلات والثيمات
from playwright.sync_api import sync_playwright
from stub import STUB
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch();errs=[];g=b.new_context(viewport={'width':390,'height':844}).new_page();g.on('pageerror',lambda e:errs.append(str(e)));g.on('response',lambda r:errs.append(r.url) if r.status>=400 else None)
    g.add_init_script(STUB);g.goto('http://127.0.0.1:8765/web.html');g.wait_for_timeout(1000)
    g.click('#acc');g.fill('#an','علي');g.fill('#ap','secret1');g.click('#ag1');g.wait_for_timeout(1200);print('editor',g.inner_text('#sh h2'));g.screenshot(path='e0.png')
    g.click('[data-tb=ht]');g.wait_for_timeout(500);print('hats',g.locator('.gr2 button').count(),'locked',g.locator('.gr2 [data-lk]').count());g.locator('.gr2 [data-lk]').first.click();print('toast',g.inner_text('#toast'))
    g.locator('.gr2 button').nth(2).click();g.wait_for_timeout(400);g.screenshot(path='e1.png');g.click('[data-tb=hr]');g.wait_for_timeout(400);g.locator('.gr2 button').nth(4).click();g.locator('[data-c=hc]').nth(4).click();g.wait_for_timeout(400);g.screenshot(path='e2.png');g.click('[data-tb=ft]');g.wait_for_timeout(300);g.locator('.gr2 button').nth(5).click();g.wait_for_timeout(300);g.click('#sv');g.wait_for_timeout(900)
    u=g.evaluate("Object.values(D.users)[0]");print('saved',u['lk']);g.wait_for_timeout(1500);g.screenshot(path='e3.png');g.click('#rwd');g.wait_for_timeout(300);g.screenshot(path='e4.png');print('rows',g.locator('.rw li').count());g.click('#sh [data-x]')
    # لعبة وفوز يرفع اللفل
    g.evaluate("()=>{const u=Object.keys(D.users)[0];D.users[u].s={g:9,w:4};}");g.reload if 0 else None
    g.click('#solo');g.wait_for_timeout(1500);print('seat face',g.evaluate("document.querySelector('#bar .chr').style.backgroundImage.slice(0,12)"));g.screenshot(path='e5.png')
    g.evaluate("()=>{const s=QD.G.s;s.win=0;s.log.push({i:999,k:'win',a:{p:0,n:3}});s.ver++;QD.play()}");g.wait_for_timeout(900);g.screenshot(path='e6.png');print('gain',g.inner_text('.gx'),'|',g.inner_text('.xp b'));g.click('#hm');print(errs,g.evaluate('[...(window.QD_MISS||[])]'))
    c=Image.new('RGB',(2790,844))
    for i in range(7):c.paste(Image.open(f'e{i}.png'),(i*400,0))
    c.save('zz.png')
