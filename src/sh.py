from playwright.sync_api import sync_playwright
U='file:///home/claude/qd/out/index.html'
with sync_playwright() as p:
    b=p.chromium.launch()
    for nme,w,h,n in(('D',1440,860,5),('E',1440,860,3),('P',390,844,3)):
        g=b.new_page(viewport={'width':w,'height':h},device_scale_factor=1.5 if nme!='P' else 2);g.add_init_script('window.QD_FAST=15');g.goto(U);g.click(f'[data-k=n][data-v="{n}"]');g.wait_for_timeout(300);g.screenshot(path=f'z-{nme}0.png');g.locator('#foes [data-j]').first.click();g.wait_for_timeout(400);g.screenshot(path=f'z-{nme}1.png');g.click('#sh [data-x]');g.click('#solo')
        for i in range(4000):
            t=g.evaluate("()=>{const{G,AI,E,send}=QD,s=G.s;if(s.win!=null)return 'win';if(s.turn>=13&&s.cur===0&&!s.pend&&s.plays===2&&s.P[0].hand.length>3)return 'ok';if(E.waiting(s).includes(0))send(AI.quick(s,0,3));return 0}");
            if t:break
            g.wait_for_timeout(8)
        g.evaluate('window.QD_FAST=1e6;QD.play()');g.wait_for_timeout(1800);g.evaluate("document.querySelector('#ov').hidden=true");g.screenshot(path=f'z-{nme}2.png');print(nme,t)
