from playwright.sync_api import sync_playwright
from stub import STUB
from PIL import Image
LK=['0.6.0.2.0.0.2.3.6','1.2.6.0.14.4.0.0.13','0.8.8.0.9.13.35.0.21','1.3.3.0.0.0.13.5.11','0.1.4.1.7.4.28.0.26']
with sync_playwright() as p:
    b=p.chromium.launch();errs=[]
    for k,(w,h,th,lg) in enumerate([(390,844,3,'ar'),(1280,800,8,'en'),(390,844,2,'ar'),(1280,800,10,'ar')]):
        g=b.new_context(viewport={'width':w,'height':h}).new_page();g.on('pageerror',lambda e:errs.append(str(e)));g.on('response',lambda r:errs.append(r.url) if r.status>=400 else None);g.add_init_script(STUB+"localStorage.setItem('qd3-opt',JSON.stringify({v:5,n:5,foes:[0,1,3,4,5],name:'\u0639\u0644\u064a',st:%d,lang:'%s'}))"%([0,4,2,1][k],lg));g.goto('http://127.0.0.1:8765/web.html');g.wait_for_timeout(700)
        g.click('#acc');g.fill('#ap','secret1');g.click('#ag1');g.wait_for_timeout(700)
        g.evaluate("([L,th])=>{const U=Object.keys(D.users)[0];Cloud.me.s={g:40,w:20};Cloud.me.o={g:k=100,w:80};D.users[U]=Object.assign(D.users[U],{s:Cloud.me.s,o:Cloud.me.o,lk:L[2]});Cloud.me.lk=L[2];L.forEach((l,i)=>D.users['x'+i]={n:'p'+i,av:0,lk:l,s:{g:20*(i+1),w:10*(i+1)},o:{g:30*(i+1),w:20*(i+1)}});QD.opt.th=th}".replace('k=100','100'),[LK,th])
        if k==0:g.locator('#sh [data-x]').click();g.click('#acc');g.wait_for_timeout(1500);g.screenshot(path='q9.png')
        g.locator('#sh [data-x]').click();g.wait_for_timeout(100);g.click('#solo');g.wait_for_timeout(150);g.evaluate("()=>{QD.G.s.P.forEach((p,i)=>{if(i)p.u='x'+(i-1)});QD.play()}");g.wait_for_timeout(5000);g.screenshot(path=f'q{k}.png')
        if k in(2,3):
            g.evaluate("()=>{Cloud.me.s={g:0,w:0};Cloud.me.o={g:9,w:4};const s=QD.G.s;s.win=0;s.log.push({i:999,k:'win',a:{p:0,n:3}});s.ver++;QD.play()}");g.wait_for_timeout(1200);g.screenshot(path=f'q{k+2}.png')
        print(k,errs,g.evaluate('[...(window.QD_MISS||[])]'),g.evaluate('document.documentElement.scrollWidth'))
    c=Image.new('RGB',(1600,844));[c.paste(Image.open(f'q{n}.png'),(i*400,0)) for i,n in enumerate((9,0,2,4))];c.save('zz.png');c=Image.new('RGB',(1280,1610));c.paste(Image.open('q1.png'),(0,0));c.paste(Image.open('q3.png'),(0,810));c.save('zy.png')
