from playwright.sync_api import sync_playwright
from stub import STUB
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch();errs=[];g=b.new_context(viewport={'width':390,'height':844}).new_page();g.on('pageerror',lambda e:errs.append(str(e)));g.add_init_script(STUB);g.goto('http://127.0.0.1:8765/web.html');g.wait_for_timeout(700)
    g.click('#acc');g.fill('#an','سارة');g.fill('#ap','secret1');g.click('#ag1');g.wait_for_timeout(600);g.click('[data-g="1"]');g.click('[data-tb=ht]');print('girl hats',g.locator('.gr2 button').count());g.click('#rnd');g.wait_for_timeout(300);g.click('#sv');g.wait_for_timeout(900);print(g.evaluate("Object.values(D.users)[0].lk"));g.screenshot(path='q0.png');g.click('#sh [data-x]')
    g.evaluate("()=>{Cloud.me.s={g:0,w:0};Cloud.me.o={g:5,w:1};}");g.click('#solo');g.wait_for_timeout(900);print('verb f',g.evaluate("QD.G.s.P[0].f"));g.evaluate("()=>{const s=QD.G.s;s.win=0;s.log.push({i:999,k:'win',a:{p:0,n:3}});s.ver++;QD.play()}");g.wait_for_timeout(1300);g.screenshot(path='q1.png');g.click('#hm')
    g.evaluate("()=>{Cloud.me.s={g:0,w:0};Cloud.me.o={g:30,w:20};}");g.click('#solo');g.wait_for_timeout(500);g.click('#t-set');g.wait_for_timeout(400);g.screenshot(path='q2.png');print('locked themes',g.locator('.ths [data-lk]').count());g.click('.ths [data-th="3"]');g.wait_for_timeout(300);g.screenshot(path='q3.png');g.click('#sh [data-x]');g.click('#t-out');g.click('#q');g.wait_for_timeout(300);g.screenshot(path='q4.png');print(errs,g.evaluate('[...(window.QD_MISS||[])]'))
    c=Image.new('RGB',(1990,844));[c.paste(Image.open(f'q{i}.png'),(i*400,0)) for i in range(5)];c.save('zz.png')
